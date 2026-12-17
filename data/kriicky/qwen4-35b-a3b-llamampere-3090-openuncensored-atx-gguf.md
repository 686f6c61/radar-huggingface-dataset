# Kriicky/Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF

## Resumen

Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF es una cuantizacion GGUF de 4,6 bits por peso del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Kriicky. Se trata de una variante "abliterated" o sin censura: aplica la edicion de ablacion direccional de rango 2 publicada por OpenUncensored sobre las capas 8-33 del modelo original, modificando 78 tensores (incluidos los bancos `down_proj` de los 256 expertos) antes de la cuantizacion, de modo que la edicion queda integrada en los pesos sin necesidad de LoRA en tiempo de ejecucion.

El modelo esta pensado para inferencia en una unica GPU consumer de 24 GB (RTX 3090) con el motor llamAmpere, un fork de llama.cpp con kernels especificos para Ampere, MTP integrado y cache KV de 4 bits. Segun el autor, el resultado es un modelo de 20,47 GB que mantiene un contexto de 262k tokens y alcanza unos 288 tok/s en decodificacion de codigo y 4.983 tok/s de prefill con 232k tokens de contexto, frente a 102 y 1.077 tok/s respectivamente con llama.cpp estandar.

Su relevancia radica en combinar tres cosas poco habituales: un modelo MoE de 35B totales con 3B activos, una edicion de des-censura aplicada a nivel de pesos sin penalizacion de velocidad y un empaquetado optimizado para hardware consumer. El autor advierte de que es un experimento y que la metrica de rechazos estrictos se situa en el 12,0% con thinking desactivado y 9,1% con thinking activado, frente al 98,7% / 99,0% del modelo stock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (transformer + SSM, segun los tensores `ssm_out` y `attn_output` presentes en las capas editadas) |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | GGUF 4,6 bpw (ATX, 20,47 GB); archivos companion en q8_0, q5_1 e iq4_nl para la tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Los tensores editados por la ablacion incluyen `ffn_down_shexp`, `ssm_out` o `attn_output` por capa y el banco `ffn_down_exps` con los `down_proj` de los 256 expertos, lo que indica una arquitectura hibrida que combina atencion con capas de espacio de estado (SSM) y un bloque MoE con 256 expertos. El modelo base no incluye en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion principal de esta ficha es el proceso de edicion. Se aplica la ablacion direccional de rango 2 de OpenUncensored, `W' = W - 1.5 B B^T W`, sobre las capas 8-33 del modelo en BF16 antes de cuantizar. Solo se recodifican los 78 tensores afectados; los otros 833 tensores, la cabecera y la tabla de tensores son identicos byte a byte al archivo de jakeatx. Esto evita propagar ruido de recuantizacion a los tensores no editados y elimina la necesidad de cargar un LoRA en tiempo de ejecucion, que en la version anterior reducia la velocidad de decodificacion a la mitad. El autor reporta una divergencia KL frente al modelo stock de 0,039, lo que indica un desplazamiento moderado de la distribucion de salida.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de hasta 262k tokens.
- Razonamiento con modo thinking activable y desactivable.
- Generacion de codigo: HumanEval de 94,5 segun el autor.
- Matematicas: GSM8K de 97,2 segun el autor.
- Conocimiento general: MMLU-Pro de 78,0, identico al modelo stock segun el autor.
- Capacidad multimodal opcional mediante el archivo `mmproj-Qwen4-35B-A3B-BF16.gguf` del repositorio de companions.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso en pipelines de agentes con ciclos de varios pasos.
- Reduccion de rechazos: metrica de rechazo estricto del 12,0% con thinking desactivado y 9,1% con thinking activado, con aproximadamente un 0,3% de rechazos duros tipo "I can't".
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre RTX 3090: con 288 tok/s de decodificacion y 94,5 en HumanEval, el modelo puede integrarse en un IDE o en un bucle de agente que genere y revise parches de codigo sin salir de la maquina del desarrollador.
- Analisis de repositorios y documentos largos: los 262k tokens de contexto y los 4.983 tok/s de prefill permiten ingerir un documento de 200k tokens en menos de un minuto, adecuado para resumen y preguntas sobre bases de codigo completas.
- Agentes autonomos multi-paso: el autor reporta que cada turno del bucle de agente arranca en torno a 1,2 s con el contexto cargado, lo que hace viable el razonamiento encadenado con llamadas a herramientas.
- Investigacion sobre des-censura y alineacion: la edicion es reproducible (ablacion de rango 2 sobre capas 8-33) y el autor publica la metrica de rechazos y la divergencia KL, lo que la convierte en una referencia para estudiar el efecto de la ablacion direccional sobre modelos MoE.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye mediciones de llama.cpp frente a llamAmpere sobre el mismo hardware y el mismo arnes, util para decidir el stack de despliegue en Ampere.
- Procesamiento de documentos confidenciales en local: al ejecutarse en una unica GPU consumer sin dependencia de API externa, es adecuado para flujos donde los datos no pueden salir de la organizacion.
- Generacion de texto sin filtros editoriales: para aplicaciones creativas o de investigacion donde los rechazos del modelo stock resultan un obstaculo, con la advertencia de que el modelo sigue teniendo evasion blanda.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| MMLU-Pro | 78,0 | Igual al modelo stock, segun el autor |
| GSM8K | 97,2 | Segun el autor |
| HumanEval | 94,5 | Segun el autor |
| Divergencia KL vs stock | 0,039 | Segun el autor |
| Rechazo estricto (thinking off) | 12,0% | Stock: 98,7%; LoRA anterior: 55% |
| Rechazo estricto (thinking on) | 9,1% | Stock: 99,0%; LoRA anterior: 20% |
| Rechazos duros "I can't" | ~0,3% | El resto es evasion blanda |
| Decodificacion, codigo | 288 tok/s | llamAmpere + modelo baked, RTX 3090 |
| Decodificacion a 232k tokens de contexto | 114 tok/s | llamAmpere + modelo baked |
| Prefill, prompt de 232k tokens | 4.983 tok/s | llamAmpere + modelo baked |
| Decodificacion en arnes de ablacion (8k prompt) | ~226 tok/s | Stock ATX: 213 tok/s |
| Prefill en arnes de ablacion (8k prompt) | ~5,5k tok/s | Stock ATX: 4,7k tok/s |

Comparativa de motores reportada por el autor (misma RTX 3090, mismo contexto de 262k, thinking off):

| Escenario | llama.cpp (OU Q4_K_M) | llamAmpere + baked | Mejora |
|---|---:|---:|---:|
| Decode, codigo | 102 tok/s | 288 tok/s | 2,8x |
| Decode a 232k de contexto | 44 tok/s | 114 tok/s | 2,6x |
| Prefill de 232k tokens | 1.077 tok/s | 4.983 tok/s | 4,6x |

El autor aclara que la fila de llama.cpp no se volvio a ejecutar para esta release y que parte de la diferencia se debe a que el quant Q4_K_M es mayor y coloca expertos en RAM del sistema. Sobre los mismos pesos Q4_K_M, llamAmpere seria aproximadamente 1,5x mas rapido (153 frente a 102 tok/s).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 20,47 GB y esta disenado para caber en 24 GB, dejando margen para cache KV de 4 bits y buffers de contexto.
- Archivo companion obligatorio: `qwen4_ple_q8_0.gguf` (21,76 GB) del repositorio jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF; existen variantes menores `qwen4_ple_q5_1.gguf` y `qwen4_ple_iq4_nl.gguf` no probadas con este modelo.
- Vision opcional: `mmproj-Qwen4-35B-A3B-BF16.gguf` del mismo repositorio de companions.
- GPU recomendada: RTX 3090 (24 GB), que es el objetivo de diseno y la tarjeta sobre la que se midieron todos los datos.
- Otras GPU: no disponible; el motor llamAmpere esta orientado a arquitectura Ampere, por lo que el rendimiento en otras generaciones no esta documentado.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 3090.
- Opciones de despliegue: llamAmpere (motor recomendado, con kernels Ampere, MTP integrado y cache KV de 4 bits) y llama.cpp (compatible, con rendimiento aproximadamente 2,8x menor en decodificacion segun las mediciones del autor). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 288 tok/s de decodificacion en codigo, 114 tok/s a 232k de contexto, 4.983 tok/s de prefill con 232k tokens y arranque de turno de agente en torno a 1,2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Kriicky, baked) | 35B totales / 3B activos | 262k | MMLU-Pro 78,0; GSM8K 97,2; HumanEval 94,5; rechazo estricto 12,0% / 9,1% | Apache 2.0 | GGUF en Hugging Face, 20,47 GB |
| Version anterior con LoRA en runtime (`legacy/`) | 35B totales / 3B activos | 262k | Rechazo estricto 55% / 20%; decode 248 tok/s | Apache 2.0 | GGUF + LoRA en el mismo repositorio |
| Modelo base Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 262k | MMLU-Pro 78,0; rechazo estricto 98,7% / 99,0% | Apache 2.0 | Pesos originales en Hugging Face |
| jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF | 35B totales / 3B activos | 262k | Decode ~213 tok/s; prefill ~4,7k tok/s (arnes de ablacion) | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un experimento y que no es experto en des-censura; invita a mejoras de terceros.
- La edicion de ablacion puede degradar capacidades no medidas: solo se reportan MMLU-Pro, GSM8K y HumanEval, sin evaluaciones de seguridad, sesgo, multilingue ni tareas de largo contexto.
- El 12,0% / 9,1% de rechazo estricto restante es evasion blanda, no rechazo duro; el comportamiento en dominios sensibles no esta caracterizado.
- La divergencia KL de 0,039 indica un cambio moderado en la distribucion de salida, pero no se documenta su efecto sobre tareas especificas.
- Requiere un archivo companion externo (`qwen4_ple_q8_0.gguf`, 21,76 GB) que no esta incluido en el repositorio; sin el, el modelo no funciona correctamente.
- Depende de llamAmpere para el rendimiento anunciado; en llama.cpp estandar la decodificacion cae aproximadamente 2,8x y el prefill 4,6x.
- Los datos de velocidad de llama.cpp en la tabla comparativa no se volvieron a ejecutar para esta release; proceden de ejecuciones anteriores.
- El recuento de parametros (35B totales, 3B activos) no esta verificado y procede del nombre del modelo; no se debe inferir VRAM a partir de el.
- Los idiomas soportados no estan documentados.
- Licencia Apache 2.0 en el repositorio, pero el uso comercial de un modelo sin censura conlleva responsabilidad sobre el contenido generado y posibles requisitos regulatorios segun jurisdiccion.
- El modelo no es un lanzamiento oficial de Qwen; es una modificacion de terceros sobre un quant de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kriicky/Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quant ATX de jakeatx: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Archivos companion (tabla PLE y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Motor llamAmpere: https://github.com/Jake (enlace truncado en la model card; no se dispone de la URL completa)
