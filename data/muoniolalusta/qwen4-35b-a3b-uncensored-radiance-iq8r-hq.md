# Muoniolalusta/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ es un paquete de pesos cuantizados de alta precision (denominado `IQ8R-HQ` dentro del formato propietario `RAD2`) construido sobre el checkpoint sin censura AtomicChat/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B mediante una fusion de adaptador de eliminacion de rechazos (abliteration) a escala 1.8. Lo publica el usuario Muoniolalusta y esta pensado para ejecutarse en el motor Radiance, un runtime alternativo orientado a GPUs AMD RDNA4 (gfx1201), en concreto sobre dos Radeon AI PRO R9700 de 32 GiB cada una.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, con capacidad de vision (pipeline image-text-to-text), contexto entrenado de 1.048.576 tokens y 524.288 tokens servidos en este contenedor. Incorpora ademas componentes hibridos poco habituales: atencion lineal GDN, una tabla PLE de n-gramas (producto de lookup embedding) y cabezas de decodificacion especulativa (DFlash2 y MTP nativo).

La relevancia de esta publicacion es doble: por un lado demuestra un flujo de cuantizacion mixta int8/fp8 con rotacion Hadamard y escalas calibradas por absmax exacto que conserva una fidelidad muy alta frente al BF16 de referencia (KLD medio de 0,018 y 96,46 % de acuerdo top-1); por otro, es un ejemplo de despliegue afinado para hardware AMD consumer/prosumer, un nicho historicamente menos cubierto que el ecosistema NVIDIA. El repositorio no aloja los pesos BF16 originales, sino los contenedores `.rad` listos para ejecutar junto con la receta de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal GDN, tabla PLE de n-gramas y cabezas especulativas DFlash2/MTP |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens entrenados; 524.288 tokens servidos en este contenedor |
| Tipos de cuantizacion | IQ8R-HQ mixta: int8 simetrico con rotacion Hadamard (grupo 128, escalas BF16), fp8_e4m3 con escalas BF16/f32, bf16 para torre de vision y normas, u2/f16+u8 para draft head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (RAD2, little-endian); BF16 safetensors disponible en el repositorio upstream AtomicChat (33 shards, 113,65 GB) |
| Tamano del contenedor | 54,23 GiB (variante DFlash2) / 54,55 GiB (variante MTP) |
| Tensores | 21.685 |
| Hardware objetivo | 2x AMD Radeon AI PRO R9700 (gfx1201, 64 GiB VRAM total) + host dual Xeon AVX-512 sobre PCIe 3.0 x16 |

## Arquitectura y entrenamiento

La arquitectura combina un tronco transformer de mezcla de expertos con 256 expertos enrutados mas expertos compartidos, atencion estandar (proyecciones q/k/v/o) y capas de atencion lineal GDN (`ssm_inz`/`ssm_out`). Un elemento distintivo es la tabla PLE de n-gramas (`blk.1.ple_ngram.weight`), un unico tensor de 19,07 GiB en fp8_e4m3 que se mantiene en RAM del host (nodo NUMA 0, paginas de 2 MiB) en lugar de en VRAM. El modelo incluye una torre de vision completa en bf16 (333 tensores), lo que habilita entrada image-text-to-text, y una cabeza MTP nativa en `blk.40` ademas de un drafter DFlash2 de difusion por bloques.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo Qwen4-35B-A3B original. Lo que si documenta la model card es el post-procesado: el checkpoint sin censura se obtuvo fusionando un adaptador de eliminacion de rechazos a escala 1.8 sobre los pesos base, y la cuantizacion IQ8R-HQ se calibro midiendo el absmax global real de los 128 shards PLE (2,296875), fijando una escala E4M3 de 0,005126953125 (BF16 `0x3ba8`) en lugar de la escala por defecto, lo que preserva mayor resolucion sin aumentar el espacio ocupado. Las innovaciones de inferencia incluyen decodificacion especulativa con DFlash2 (+13,9 % en `c4` y +5,7 % en `c1` frente a MTP con profundidad optima d=3), cableado P2P bit-exacto (`--tp-wire wht6`) y una recuperacion rapida del coste de paso especulativo.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventanas de contexto de hasta 524.288 tokens servidos.
- Razonamiento matematico y demostracion formal (dominio `math_proof` evaluado con 98,57 % de acuerdo top-1 frente a BF16).
- Generacion y comprension de codigo, incluido C++ (dominio `code_cpp` presente en la evaluacion por dominios).
- Vision: pipeline image-text-to-text con torre de vision completa en bf16, lo que permite describir imagenes, responder preguntas sobre ellas y extraer informacion visual.
- Decodificacion especulativa integrada mediante drafter DFlash2 o cabeza MTP nativa, con rerank exacto top-8 (`op_drerank`).
- Modo sin censura: los rechazos del modelo base han sido atenuados mediante fusion de adaptador, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con vision: el modelo puede procesar capturas de pantalla, diagramas o PDFs rasterizados junto a texto largo gracias a la combinacion de torre de vision y 524.288 tokens de contexto, util para auditoria documental o extraccion de datos de informes.
- Investigacion sobre alineacion y censura: al ser un checkpoint abliterated, sirve para estudiar como la eliminacion de rechazos afecta a la distribucion de respuestas, comparando con el modelo base censurado en tareas controladas de evaluacion.
- Despliegue en infraestructura AMD: es uno de los pocos paquetes con optimizaciones explicitas para gfx1201 (RDNA4), lo que permite montar un nodo de inferencia de 35B MoE con dos Radeon AI PRO R9700 en lugar de GPUs NVIDIA, reduciendo coste por GiB de VRAM.
- Razonamiento matematico asistido: con 98,57 % de acuerdo top-1 en `math_proof` frente a BF16, es adecuado para verificar demostraciones o resolver problemas paso a paso donde la fidelidad numerica importa.
- Generacion de codigo en pipelines internos: el dominio `code_cpp` esta cubierto en la evaluacion de calidad, por lo que puede integrarse en revision de parches o generacion de tests dentro de entornos con hardware AMD.
- Serving de alta concurrencia con cache KV int8: los 10,73 GiB por tarjeta permiten 1.936.388 tokens KV, equivalentes a 3,7 sesiones completas de 524.288 tokens, lo que habilita atender varias conversaciones largas simultaneas sin recompilar contexto.
- Prototipado de decodificacion especulativa: los dos contenedores (DFlash2 y MTP) permiten comparar estrategias de spec decoding sobre el mismo tronco y medir impacto en latencia real.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Si aporta una evaluacion de fidelidad de cuantizacion frente al BF16 de referencia sobre 1.157 posiciones en 6 dominios:

| Configuracion | KLD medio | KLD mediana | KLD p99 | Acuerdo top-1 | PPL (ref. BF16 3,7463) |
|---|---:|---:|---:|---:|---:|
| IQ8R-HQ + KV i8 (wire exacto) | 0,018040 | 0,002405 | 0,16489 | 96,46 % | 3,7042 (0,9888x) |
| IQ8R-HQ + KV bf16 (wire exacto) | 0,018831 | 0,002496 | no disponible | 96,02 % | no disponible |
| IQ8R-HQ + KV i8 (wire wht6) | 0,025505 | 0,002522 | no disponible | 94,04 % | no disponible |

Desglose por dominio (IQ8R-HQ + KV i8, wire exacto):

| Dominio | Posiciones | KLD medio | KLD mediana | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| `math_proof` | 280 | 0,00900 | 0,001063 | 98,57 % |
| `code_cpp` | no disponible (truncado) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 17,98 GiB por tarjeta para tronco y expertos enrutados, mas 10,73 GiB por tarjeta de cache KV en int8. Total aproximado de 28,7 GiB por GPU en la configuracion de referencia.
- RAM del host: 19,07 GiB para la tabla PLE de n-gramas, colocada en el nodo NUMA 0 con paginas de 2 MiB (variable `RADIANCE_PLE_NUMA_THP=1`).
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (gfx1201, 32 GiB cada una). No se documenta soporte para otras GPU en la informacion disponible.
- GPU consumer: no cabe en una unica GPU consumer de 24 GiB; requiere al menos dos tarjetas de 32 GiB o una solucion con offload parcial no descrita.
- Host: dual Xeon con AVX-512, interconexion PCIe 3.0 x16.
- Opciones de despliegue: motor Radiance (fork `drwolfen/qwen4-35b-a3b-r9700-radiance`, release `r9700-v1.2.0`, basado en `StillDeadcode/radiance` v2.6.0) o imagen Docker precompilada `ghcr.io/drwolfen/qwen4-35b-a3b-r9700-radiance:v1.2.0`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes: `RADIANCE_KFD_PREFLIGHT=1`, `RADIANCE_HOST_WAIT_SPIN_US=150`, `RADIANCE_SPEC_RECOVERY_V2=1`, `RADIANCE_QSA_SCORE_NT=0`, `RADIANCE_DF2_SHORT_BLOCK=1`.
- Latencia y throughput: no disponible; solo se documenta la mejora relativa de DFlash2 frente a MTP (+13,9 % en `c4`, +5,7 % en `c1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ | 35B totales / 3B activos | 524.288 servidos (1.048.576 entrenados) | IQ8R-HQ mixta (int8/fp8/bf16) | Apache 2.0 | 2x AMD R9700 (gfx1201) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | GGUF y BF16 safetensors | Apache 2.0 | Generico (llama.cpp y similares) |
| Qwen/Qwen4-35B-A3B (base censurado) | 35B totales / 3B activos | no disponible | BF16 y formatos estandar | Apache 2.0 | Generico |

Las diferencias principales frente al checkpoint AtomicChat son el formato de contenedor (`.rad` frente a GGUF), la calibracion exacta de la escala PLE y las optimizaciones de motor para RDNA4. Frente al modelo base Qwen, la unica diferencia documentada es la fusion del adaptador de eliminacion de rechazos a escala 1.8. No se dispone de datos de rendimiento de capacidad para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina los rechazos del modelo base, por lo que puede generar contenido sensible, ofensivo o ilegal segun el contexto. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el proceso de cuantizacion introduce una divergencia media de KLD de 0,018 frente a BF16, lo que puede alterar respuestas en casos limite.
- Idiomas soportados no documentados: no hay garantia de cobertura multilingue ni de calidad fuera del ingles.
- Soporte de tool calling y agentes no confirmado: no debe asumirse en produccion sin validacion previa.
- Hardware muy especifico: el motor Radiance y las optimizaciones estan afinadas para gfx1201 (RDNA4) sobre PCIe 3.0; el rendimiento en otras GPU o en NVIDIA no esta documentado y podria degradarse.
- Dependencia de un fork no oficial del motor (drwolfen/radiance) y de una imagen Docker concreta; la sostenibilidad y el mantenimiento a largo plazo no estan garantizados.
- La tabla PLE requiere 19,07 GiB de RAM del host en un nodo NUMA concreto; configuraciones sin NUMA o con menos RAM pueden no arrancar.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede infringir politicas de plataforma o normativa local; la responsabilidad recae en el desplegador.
- Los pesos BF16 originales (113,65 GB) no se alojan en este repositorio, solo el contenedor cuantizado; reproducir la conversion requiere descargar los 33 shards upstream.
- Fecha de creacion del repositorio (2026-12-08) y ausencia de descargas o likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Muoniolalusta/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ
- Modelo base (AtomicChat, GGUF y BF16): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Shards BF16 upstream: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fork del motor Radiance en GitHub: https://github.com/drwolfen/qwen4-35b-a3b-r9700-radiance
- Motor Radiance original (Codeberg): https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: `ghcr.io/drwolfen/qwen4-35b-a3b-r9700-radiance:v1.2.0`
