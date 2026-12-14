# gizai/DeepSeek-V4.1-Flash-1214-GizStack

## Resumen
DeepSeek-V4.1-Flash-1214-GizStack es una conversion cuantizada y solo de texto del checkpoint DeepSeek-V4.1-Flash-1214 (publicado el 14 de diciembre), empaquetada por el usuario gizai en el formato propietario GizStack. El modelo base es un mixture-of-experts de DeepSeek; esta version conserva los 384 expertos enrutados por capa con pesos de experto en 2 bits, selecciona otros pesos en FP4 y mantiene la cabeza de salida en FP8. El paquete incluye tokenizer, plantilla de chat y pesos de draft opcionales, y omite la torre de vision.

La relevancia practica es que permite ejecutar un modelo MoE de gran tamano en una unica GPU de consumo (RTX 5090 de 32 GB) apoyandose en memoria de sistema: el autor reporta 46,5 tokens/s en chat con 249 GiB de RAM de host, y 84,0 tokens/s agregados con 32 peticiones concurrentes de codigo. El repositorio ocupa 356,9 GB.

La advertencia principal es de compatibilidad: Giz CLI e inference engine 0.3.0 no pueden servir este checkpoint (error de parseo de plantilla de chat tras cargar los pesos), y los loaders estandar de Transformers, vLLM y llama.cpp no leen el formato GizStack. Se requiere el motor GizStack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (deepseek_v41), 384 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo (`--context 16384`); maxima no disponible |
| Tipos de cuantizacion | Expertos en 2 bits, otros pesos seleccionados en FP4, cabeza de salida en FP8; tag 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GizStack (propietario; safetensors en el repo, no cargable por loaders estandar) |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura transformer con mezcla de expertos: 384 expertos enrutados por capa. Esta conversion no reentrena el modelo; es una cuantizacion post-entrenamiento en la que los expertos se almacenan a 2 bits, una parte seleccionada de los demas pesos en FP4 y la cabeza de salida en FP8. El paquete es solo de texto: se elimina la torre de vision del checkpoint original, por lo que no hay capacidades multimodales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas del base (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. El paquete incluye pesos de draft opcionales, pero en las mediciones del autor la decodificacion especulativa con hasta cuatro tokens redujo el throughput (de 46,5 a 32,5 tokens/s en chat), por lo que se recomienda `--drafts 0`.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Generacion de codigo: el autor mide cargas de trabajo de codigo con 53,5 tokens/s en decodificacion.
- Salida estructurada en JSON: carga medida con 60,8 tokens/s, la mas rapida de las cuatro.
- Generacion de prosa y chat multi-turno con contexto configurable de 16.384 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision: no. La torre de vision se omite en esta conversion; el flag de ejemplo es `--no-vision`.
- Etiquetas think / modo de razonamiento explicito: no disponible.
- Endpoint compatible con OpenAI expuesto por el motor GizStack.

## Casos de uso
- Asistente de chat local en una sola GPU de consumo: con `--context 16384 --slots 1` el modelo atiende conversaciones interactivas a 46,5 tokens/s de decodificacion y 753 ms hasta el primer token, adecuado para uso individual en una RTX 5090 con 249 GiB de RAM de host.
- Generacion de codigo en lote: en la configuracion `--slots 32 --rows 2048` el autor mide 84,0 tokens/s agregados con 32 peticiones simultaneas de programacion y 2.146 ms de TTFT p50, util para procesar colas de tareas de codigo en paralelo.
- Generacion de JSON estructurado: es la carga con mayor throughput medido (60,8 tokens/s), adecuada para extraccion de datos, rellenado de formularios o respuestas de API con esquema fijo.
- Redaccion de prosa y documentacion: 51,1 tokens/s en decodificacion y 596 ms de TTFT en la carga de prosa, viable para generacion de textos largos de forma interactiva.
- Procesamiento de prompts largos: el prefill alcanza 594 tokens/s (2.407 tokens nuevos en 4,05 s hasta el primer token), por lo que es util para tareas de resumen o analisis de documentos de varios miles de tokens con el contexto de 16.384.
- Servicio local compatible con OpenAI: el motor expone un endpoint OpenAI-compatible, lo que permite conectar clientes y frameworks existentes sin adaptar el codigo de aplicacion, siempre que se use el motor GizStack.
- Evaluacion e investigacion de cuantizacion extrema en MoE: el paquete permite reproducir el comportamiento de expertos a 2 bits y FP4 sobre un MoE de 384 expertos por capa en hardware de consumo.

## Benchmarks y rendimiento
Mediciones del autor con GizBench en una RTX 5090 de 32 GB (limite 400 W), Ryzen 9 9950X, Ubuntu 22.04, Linux 6.8, CUDA, driver NVIDIA 615.71.09, 249 GiB de RAM de host y enlace PCIe 5.0 x16.

Peticiones individuales:

| Carga | Tokens de entrada | Tokens de salida | TTFT | Decodificacion (tokens/s) | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Chat | 53 | 392 | 753 ms | 46,5 | 9,16 s |
| Prosa | 47 | 512 | 596 ms | 51,1 | 10,60 s |
| Codigo | 42 | 512 | 686 ms | 53,5 | 10,23 s |
| JSON | 57 | 512 | 948 ms | 60,8 | 9,36 s |
| Prefill | 2.407 | - | 4,05 s | 594 tokens de entrada/s | - |

Con decodificacion especulativa (hasta cuatro tokens de draft), el throughput baja a 32,5 (chat), 36,8 (prosa), 44,3 (codigo) y 50,5 (JSON) tokens/s, y el prefill a 493 tokens de entrada/s.

Peticiones concurrentes de codigo (limite de 256 tokens de salida por peticion):

| Peticiones | Tokens de salida | Tiempo total | TTFT p50 | Agregado (tokens/s) | Por peticion (tokens/s) |
|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 11,60 s | 938 ms | 44,1 | 22,1 |
| 4 | 1.024 | 17,41 s | 989 ms | 58,8 | 14,7 |
| 8 | 2.048 | 31,45 s | 1.314 ms | 65,1 | 8,1 |
| 32 | 8.064 | 96,00 s | 2.146 ms | 84,0 | 2,6 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Descarga y almacenamiento: 356,9 GB para el checkpoint, mas espacio libre para ficheros temporales; se recomienda SSD local rapido.
- Memoria de sistema: el autor uso 249 GiB de RAM de host utilizables; el modelo necesita memoria de sistema ademas de la memoria de GPU. No se ha medido el minimo de RAM.
- VRAM: no disponible de forma explicita; el entorno probado es una RTX 5090 de 32 GB con enlace PCIe 5.0 x16.
- GPU recomendadas: RTX 5090 (unica GPU probada). Otras GPU y sistemas operativos no estan testeados para este paquete.
- Cabe en GPU de consumo: si, en una RTX 5090 de 32 GB, con el apoyo de la RAM de host.
- Opciones de despliegue: exclusivamente el motor GizStack mediante Giz CLI (`npm install -g @gizai/cli`). Transformers, vLLM y llama.cpp no pueden cargar estos ficheros directamente.
- Configuracion de ejemplo: `giz serve gizai/DeepSeek-V4.1-Flash-1214-GizStack --context 16384 --slots 1 --rows 1024 --kv 8 --no-vision --drafts 0`. Para concurrencia: `--slots 32 --rows 2048`.
- Latencia y throughput: 753 ms de TTFT y 46,5 tokens/s en chat con un slot; 2.146 ms de TTFT p50 y 84,0 tokens/s agregados con 32 slots. El autor recomienda `--rows 1024` frente a `--rows 512` (prefill de 493 frente a 350 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GizStack (esta ficha) | no disponible (MoE, 384 expertos/capa) | 16.384 configurado | 46,5 tokens/s chat en RTX 5090; 84,0 agregados con 32 peticiones | MIT | HF, solo motor GizStack |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | HF, revision 8108c1f477ea07125394e8be834696f6f9b13cfe |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Incompatibilidad confirmada: Giz CLI e inference engine 0.3.0 no pueden servir este checkpoint; se reproduce un error de parseo de la plantilla de chat tras cargar los pesos. Los benchmarks se obtuvieron con un motor actualizado compilado desde fuentes.
- Formato propietario: los ficheros GizStack no son cargables por Transformers, vLLM ni llama.cpp. El despliegue queda ligado al motor GizStack.
- Sin vision: la torre de vision se omite; el modelo es solo de texto.
- Requisitos de memoria elevados: 356,9 GB de descarga y necesidad de RAM de host ademas de VRAM; el minimo de RAM no esta medido.
- Rendimiento dependiente de la configuracion: la decodificacion especulativa empeora el throughput en este host; el autor recomienda desactivarla (`--drafts 0`).
- Variabilidad entre sesiones: el autor documenta diferencias entre ejecuciones (por ejemplo, 40,7 frente a 46,5 tokens/s en chat) atribuidas a I/O de fondo, eleccion de prompt y memoria caliente.
- Hardware no validado: solo RTX 5090, Ryzen 9 9950X, Ubuntu 22.04, Linux 6.8 y driver 615.71.09. Otras GPU y sistemas operativos no estan probados.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion agresiva (expertos a 2 bits), la degradacion de calidad frente al modelo base no esta cuantificada.
- Licencia MIT: permite uso comercial, pero la disponibilidad practica depende del motor propietario GizStack.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack
- Rama `fp4` (mismo paquete mixto): https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack/tree/fp4
- Modelo base (revision citada): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Descarga de Giz CLI: https://gizstack.com/download
- Documentacion del formato GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- GizBench del modelo: https://bench.gizstack.com/models/deepseek-v4.1-flash-1214
- Ejecucion chat: https://bench.gizstack.com/runs/run-01a275195e36d61c80fd
- Ejecucion prosa: https://bench.gizstack.com/runs/run-01a275195e38d84024cc
- Ejecucion codigo: https://bench.gizstack.com/runs/run-01a275195e39cc66738a
- Ejecucion JSON: https://bench.gizstack.com/runs/run-01a275195e3a4ffee220
- Ejecucion prefill: https://bench.gizstack.com/runs/run-01a275195e3be0e7758d
- Ejecuciones con draft especulativo: https://bench.gizstack.com/runs/run-01a275149e1faba9788d, https://bench.gizstack.com/runs/run-01a275149e205eaaac29, https://bench.gizstack.com/runs/run-01a275149e21912152f5, https://bench.gizstack.com/runs/run-01a275149e223df3dd90, https://bench.gizstack.com/runs/run-01a275149e238a577e50
- Ejecuciones concurrentes: https://bench.gizstack.com/runs/run-01a27526086f8489816d, https://bench.gizstack.com/runs/run-01a2752608700fa0459f, https://bench.gizstack.com/runs/run-01a275260872a0ca98d9, https://bench.gizstack.com/runs/run-01a2751f351339d91317
