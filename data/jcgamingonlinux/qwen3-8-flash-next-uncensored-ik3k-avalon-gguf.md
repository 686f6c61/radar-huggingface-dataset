# jcgamingonlinux/Qwen3.8-Flash-Next-Uncensored-IK3K-Avalon-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-IK3K-Avalon-GGUF es una cuantizacion GGUF de un modelo Qwen3.8-Flash-Next de 125B (113.406.485.376 parametros reales segun safetensors) con arquitectura MoE de 48 capas, sometido previamente a un proceso de abliteration o "uncensoring" por parte de orcarouter. El autor de esta ficha, jcgamingonlinux, ha reempaquetado los pesos para que funcionen en el motor Avalon (freriadoc/Avalon), un fork de inferencia especializado que no decodifica los tipos de tensor exclusivos de ik_llama.cpp y que requiere su propio layout de expertos empaquetados.

El problema que resuelve es de interoperabilidad: los GGUF "uncensored" originales, construidos con ik_llama.cpp, no arrancan en Avalon. La solucion aplicada consiste en recuantizar con una receta que solo emplea tipos de tensor compartidos por ambos forks (IQ3_K, IQ4_NL, Q8_0, BF16, Q5_1), remapear los type-ids del header GGUF (IQ3_K de 138 a 43, con layout de bloque identico byte a byte) y empaquetar los expertos con el script oficial de Avalon.

Es relevante para desarrolladores que quieran ejecutar un MoE de 125B en hardware de consumo: la model card reporta decodificacion de ~37,9 t/s con decodificacion especulativa MTP en una RX 7900 XT de 20 GB, con carga en ~25 s frente a los ~80 s del cuantizado original de 33 shards. El modelo es de diciembre de 2026 y cuenta con muy poca traccion (4 descargas, 1 like), por lo que debe tratarse como un artefacto experimental de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, expertos empaquetados) |
| Parametros totales | 113.406.485.376 (~113,4B; la model card indica "125B") |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (flag `-c 262144` en el ejemplo de la model card) |
| Tipos de cuantizacion | IQ3_K (96 expertos ffn gate/up), IQ4_NL (48 ffn_down_exp), Q8_0 (666 tensores: expertos compartidos y resto global), BF16 (24 proyecciones de indexer), Q5_1 (embedding por capa) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 shards, ~101 GB, layout `blk.N.ffn_exps_packed`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 48 capas, derivado de la familia Qwen3.8-Flash-Next. La model card no detalla la composicion del dataset de entrenamiento original ni el numero de tokens, y tampoco documenta si hubo RLHF o DPO; esa informacion corresponde al modelo base de Qwen y no se reproduce en esta ficha. Lo que si se documenta es el proceso de "uncensoring" o abliteration aplicado por orcarouter, que elimina las capas de rechazo del modelo alineado.

La innovacion tecnica de esta ficha es puramente de cuantizacion y empaquetado. La receta aplicada con `llama-quantize` de ik_llama.cpp usa `--allow-requantize --estimate-imatrix --keep-split`, con matriz de importancia estimada en tiempo de cuantizacion (sin dataset externo) y una asignacion de tipos por tensor: IQ3_K para las puertas y proyecciones up de los 96 expertos, IQ4_NL para las 48 proyecciones down (porque `ne0=640` no cumple la alineacion de 256 de IQ3_K), Q8_0 para expertos compartidos y el remanente global, BF16 para las 24 proyecciones del indexer y Q5_1 para el embedding por capa. Tras la cuantizacion se remapean los type-ids del header (138 a 43) y se ejecuta `pack-experts.py` de Avalon, con una puerta de validacion que exige `0 mismatches`.

El resultado se usa junto a un draft MTP compartido (`mtp-Qwen3.8-Flash-Next-shared-IQ3K-IQ4NL-FR65k.gguf`) para decodificacion especulativa, con `--spec-type ngram-simple,draft-mtp`. El autor advierte que el draft nextn original de orca tiene tasa de aceptacion 0 y no debe usarse.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat Jninja (`--jinja` y `chat_template.jinja` proporcionados).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-Flash-Next (no verificados de forma independiente en esta ficha).
- Modo "uncensored": el proceso de abliteration elimina las negativas de rechazo del modelo alineado, lo que amplia el rango de respuestas generadas.
- Decodificacion especulativa mediante draft MTP compartido, con aceptacion reportada de ~30/47 (~64%).
- Soporte de contexto largo: hasta 262.144 tokens configurados en el ejemplo de arranque.
- Capacidades de tool calling y agentes: no documentadas en la informacion disponible.
- Capacidades multimodales, de audio o de thinking explicito: no disponibles.

## Casos de uso

- Inferencia local de un MoE de 125B en GPU de consumo: el caso principal del artefacto. Con 20 GB de VRAM en una RX 7900 XT y 30 GB de RAM, el autor reporta ~37,9 t/s en decodificacion, lo que permite usar el modelo como asistente local interactivo sin depender de la nube.
- Investigacion sobre abliteration y alineacion: util para estudiar como se comporta un modelo sin capas de rechazo en dominios sensibles, comparando respuestas con el modelo base alineado.
- Evaluacion de motores de inferencia alternativos: sirve como banco de pruebas para comparar Avalon frente a ik_llama.cpp o llama.cpp en terminos de velocidad de carga (25 s frente a 80 s) y throughput.
- Prototipado de pipelines de contexto largo: los 262.144 tokens permiten procesar documentos extensos, resumenes de repositorios o conversaciones de muchas vueltas en una sola ventana, aunque el rendimiento de prefill en hardware de consumo sera limitado.
- Generacion de codigo en local con privacidad: al ejecutarse en hardware propio, permite integrar el modelo en flujos de autocompletado o revision de codigo sin enviar el codigo a servicios externos, sujeto a la calidad real del modelo base.
- Experimentacion con decodificacion especulativa MTP: el repo documenta la combinacion de draft MTP y ngram-simple, util para estudiar tecnicas de aceleracion de decodificacion en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia del autor:

| Metrica | Valor medido |
|---|---|
| Hardware | RX 7900 XT 20 GB @238 W, ROCm 10.1, 30 GB RAM |
| Tiempo de carga | ~25 s (5 shards empaquetados) |
| Decodificacion con draft MTP | ~37,9 t/s en caliente (aceptacion ~30/47) |
| Decodificacion sin especulacion | ~29,8 t/s |
| Prefill | a la par del IQ3_KS de freriadoc en A/B |
| Coste de conversion | 2 h 30 min en CPU (16 hilos), pico ~28 GB RAM |

No se han probado en CUDA ni en multi-GPU segun la model card.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa ~101 GB en disco, pero el diseno de Avalon coloca el arena de expertos en RAM y cachea expertos en VRAM. El autor lo ejecuta con 20 GB de VRAM y 30 GB de RAM, con `GGML_CUDA_MOE_ARENA_MARGIN_MB=6144` (margen de 6 GiB).
- GPU recomendadas: RX 7900 XT (RDNA3) es el unico hardware verificado; tambien se menciona soporte HIP en RDNA3/RDNA4 y CUDA, aunque sin pruebas del autor.
- GPU de consumo: si, cabe en una RX 7900 XT de 20 GB; no hay datos para GPUs con menos VRAM.
- Despliegue: exclusivamente mediante el motor Avalon (`llama-server` de freriadoc/Avalon). No funciona con llama.cpp estandar ni con ik_llama.cpp por el layout de expertos empaquetado y el remapeo de tipos.
- Latencia y throughput: ~37,9 t/s de decodificacion con MTP y ~29,8 t/s sin el; carga en ~25 s.
- RAM: critica para el arena de expertos; mas RAM implica mas arena y menos fallos de cache de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (IK3K Avalon) | ~113,4B (MoE) | 262.144 | GGUF empaquetado, 5 shards | Apache-2.0 | Solo motor Avalon; ~101 GB |
| freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF (IQ3_KS) | mismo base (~125B MoE) | no disponible | GGUF, 33 shards | MIT (motor) / Apache-2.0 (base) | Carga ~80 s; prefill a la par |
| orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF (ik) | mismo base | no disponible | GGUF ik_llama.cpp | Apache-2.0 | No arranca en Avalon |
| Qwen3.8-Flash-Next base (alineado) | mismo base | no disponible | safetensors / GGUF | Apache-2.0 | Sin abliteration; comportamiento alineado |

No se dispone de datos de benchmarks para establecer comparaciones de calidad entre estas variantes.

## Limitaciones y advertencias

- El modelo esta "uncensored": la abliteration elimina las capas de rechazo, por lo que puede generar contenido danino, ilegal o sesgado sin filtros. No es apto para despliegues publicos sin moderacion adicional.
- Riesgo elevado de alucinacion, agravado por la cuantizacion agresiva a IQ3_K e IQ4_NL en los expertos, que degrada la fidelidad respecto al modelo en BF16.
- Compatibilidad muy restringida: solo funciona con el motor Avalon y su layout de expertos empaquetado; no es portable a llama.cpp, Ollama, vLLM ni TGI.
- Requiere descargar artefactos adicionales (draft MTP y plantilla de chat) de otro repositorio; sin ellos el rendimiento cae y el chat puede no formatearse correctamente.
- Idioma: no se documentan los idiomas soportados; el modelo base Qwen suele estar orientado a ingles y chino, pero no hay confirmacion en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y la procedencia del proceso de abliteration debe evaluarse por separado.
- Traccion minima (4 descargas, 1 like) y fecha de creacion de diciembre de 2026: sin validacion comunitaria ni pruebas en CUDA o multi-GPU.
- El autor advierte de no anadir flags extra (`--fit`, `--mmap`, `--experts-cache*`) porque provocaron cuelgues en la carga en su equipo.
- Los nombres duplicados de shard (`...-00001-of-00005-00001-of-00005.gguf`) son esperados, pero pueden confundir a herramientas de descarga automatica.

## Enlaces

- Hugging Face: https://huggingface.co/jcgamingonlinux/Qwen3.8-Flash-Next-Uncensored-IK3K-Avalon-GGUF
- Modelo base (uncensored): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor Avalon: https://github.com/freriadoc/Avalon
- GGUF Avalon de referencia y draft MTP: https://huggingface.co/freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF
- ik_llama.cpp (herramienta de cuantizacion): https://github.com/ikawrakow/ik_llama.cpp
