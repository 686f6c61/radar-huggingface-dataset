# KINOQ/gemma-4-26B-A4B-it-XeFP4

## Resumen

gemma-4-26B-A4B-it-XeFP4 es una cuantización de 4 bits del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario KINOQ. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Google, con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token (de ahí el sufijo A4B), capaz de procesar entradas de imagen y texto y generar respuestas conversacionales. Esta versión concreta no es un modelo nuevo, sino una conversión de pesos a XeFP4, un formato abierto de 4 bits diseñado específicamente para GPUs Intel Arc mediante el runtime XeQ, basado en OpenCL.

La relevancia de esta ficha radica en que el artefacto no es utilizable con las herramientas habituales del ecosistema: los ficheros no cargan en transformers, llama.cpp ni vLLM, y requieren el motor propietario XeQ Runtime. A cambio, el modelo completo cabe en 16 GB de VRAM en una GPU de consumo como la Arc A770, con velocidades de decodificación que superan ampliamente a las de una cuantización GGUF IQ4_XS ejecutada con SYCL en el mismo hardware. Es, por tanto, una opción orientada a usuarios con hardware Intel Arc que quieran ejecutar localmente un MoE multimodal de 26B.

La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial. El repositorio ocupa 29,1 GB e incluye dos configuraciones de pesos (Quality y Speed), un codificador visual INT8 opcional y un modelo asistente para decodificación especulativa MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con codificador visual; 128 expertos según la model card |
| Parámetros totales | 26B (modelo base) |
| Parámetros activos | 4B (modelo base, sufijo A4B) |
| Longitud de contexto | Hasta 32768 tokens en la configuración recomendada (32K usa 15,53 GiB en Arc A770); contexto menor (16384, 8448) en otros perfiles |
| Tipos de cuantización | XeFP4-8 (E2M1, bloque 32, factor de bloque de 3 bits, escala de fila FP16) para expertos; INT8 con escala por fila para atención, MLP densa y embeddings; FP32 para router, norms y escalares de capa; codificador visual INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Ficheros `.bin` propietarios XeFP4 con cabecera `.json`; el asistente MTP en safetensors; tokenizer en JSON y plantilla de chat Jinja |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos y 26B de parámetros totales, de los cuales unos 4B se activan por token. Incorpora un codificador visual que permite entrada image-text-to-text, y Google distribuye además un modelo asistente para decodificación especulativa multi-token (MTP). La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo original de Google, no incluida en la información disponible.

La innovación técnica de esta publicación es el formato XeFP4 y su motor de ejecución. XeFP4-8 almacena los pesos de los expertos en valores E2M1 con bloques de 32 elementos, un factor de bloque de 3 bits y una escala de fila en FP16, mientras que atención, MLP densa y embeddings se guardan en INT8 con escala por fila. El cuantizador es determinista y no requiere datos de calibración. El motor XeQ Runtime, escrito sobre OpenCL, implementa además decodificación especulativa MTP usando el modelo asistente original sin modificar (BF16, 0,84 GB), con retroceso automático a decodificación plana cuando las predicciones del asistente son pobres, de modo que la salida es idéntica a la obtenida sin MTP.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento con modo de pensamiento (thinking), según los perfiles de uso y benchmarks de decodificación incluidos.
- Generación de código, con un perfil de rendimiento específico medido en la model card.
- Procesamiento de imágenes y descripción visual mediante el codificador INT8 opcional (pipeline image-text-to-text).
- Resumen y análisis de documentos largos, con contexto de hasta 32K tokens.
- Decodificación especulativa MTP opcional para acelerar la generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU Intel Arc: con la configuración Quality y MTP a 32K de contexto, el modelo cabe en 15,53 GiB de una Arc A770 y ofrece unos 150 tok/s en tareas de razonamiento, suficiente para interacción fluida sin conexión a la nube.
- Descripción y análisis de imágenes en local: usando la configuración Speed con `--image` y el codificador visual INT8 de 0,60 GB, se pueden procesar fotografías y responder preguntas sobre ellas en hardware de consumo.
- Resumen de documentos largos: con 32K de contexto y decodificación de 57 a 64 tok/s en resúmenes de 30K según la model card, es adecuado para condensar informes o artículos extensos en una sola pasada.
- Asistencia a la programación en estación de trabajo: el perfil de código alcanza unos 118 tok/s con MTP en la configuración Quality, lo que permite integrarlo en editores o scripts de generación de código con latencia baja.
- Servicio HTTP local para prototipos: el comando `python -m xeq serve` expone el modelo en un puerto con contexto configurable, útil para conectar aplicaciones internas a un endpoint compatible con el runtime XeQ.
- Evaluación de cuantizaciones en hardware Intel: al incluir dos configuraciones con perplejidad medida (6,731 frente a 6,981 sobre BF16 de 6,670), sirve para estudiar el compromiso calidad-velocidad de XeFP4 frente a GGUF IQ4_XS (6,827) en el mismo equipo.
- Despliegue en iGPU Intel Core Ultra: en una Arc 140T con memoria compartida el modelo rinde entre 16 y 23 tok/s en decodificación, viable para asistentes de baja concurrencia en portátiles.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar como MMLU, HumanEval o GSM8K. Sí aporta métricas de perplejidad y de rendimiento del motor:

| Métrica | Quality | Speed | Referencia |
|---|---|---|---|
| Perplejidad (FineWeb, 16 docs × 512 tokens) | 6,731 (+0,9 %) | 6,981 (+4,7 %) | BF16 base: 6,670; GGUF IQ4_XS: 6,827 (+2,4 %) |
| Perplejidad con activaciones INT8 en prefill | 6,741 | 6,994 | — |
| Tamaño | 14,2 GB | 13,4 GB | IQ4_XS: 13,9 GB |
| Decodificación a posición 0 (A770, MTP off) | 72,1 tok/s | 92,1 tok/s | llama.cpp SYCL IQ4_XS: 32,4 tok/s |
| Decodificación a 16K | 62,2 tok/s | 76,6 tok/s | llama.cpp SYCL IQ4_XS: 19,3 tok/s |
| Decodificación a 32K | — | 68,8 tok/s | — |
| Prefill 512 tokens | 1.648 tok/s (0,31 s) | 1.662 tok/s (0,31 s) | llama.cpp IQ4_XS: 694 tok/s |
| Prefill 16K | 1.526 tok/s (10,7 s) | 1.532 tok/s (10,7 s) | llama.cpp IQ4_XS: 630 tok/s |
| Decodificación con MTP, thinking | ~150 tok/s | ~140 tok/s | 73 y 94 tok/s sin MTP |
| Decodificación con MTP, código | ~118 tok/s | ~107 tok/s | 73 y 94 tok/s sin MTP |
| Decodificación con MTP, prosa | ~100 tok/s | ~92 tok/s | 73 y 94 tok/s sin MTP |
| Decodificación con MTP, resumen a 30K | 60–64 tok/s | 65 tok/s | 57 y 64 tok/s sin MTP |
| Arc 140T (iGPU), posición 0 | 18,6 tok/s | 23,6 tok/s | — |
| Arc 140T (iGPU), 4K | 16,3 tok/s | no disponible en el extracto | — |

## Requisitos de hardware

- VRAM: 14,2 GB (Quality) o 13,4 GB (Speed) para los pesos; con caché KV FP16, 32K de contexto usa 15,53 GiB (Quality + MTP) y 14,29 GiB (Speed). El codificador visual añade 0,60 GB y el asistente MTP 0,84 GB.
- GPU recomendadas: Intel Arc A770 16 GB (driver 32.0.101.9150 en las pruebas) e iGPU Arc 140T de Core Ultra (driver 32.0.101.9033). No se mencionan otras GPU compatibles.
- GPU de consumo: sí, cabe en una Arc A770 de 16 GB; con 16K de contexto queda margen si la GPU también alimenta la pantalla. No hay soporte indicado para GPU NVIDIA o AMD.
- Despliegue: exclusivamente mediante XeQ Runtime (`python -m xeq chat`, `run`, `serve`, `selftest`). Los ficheros no cargan en transformers, llama.cpp ni vLLM.
- Latencia y throughput: prefill de 0,31 s para 512 tokens y 10,7 s para 16K; decodificación de 72,1 a 92,1 tok/s a contexto corto en A770, con hasta ~150 tok/s en thinking con MTP. La opción `--kv fp32` es un 2 % más rápida en posición 0 pero entre un 2 y un 9 % más lenta desde 1K y consume 0,6–0,9 GiB más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (misma prueba) | Decodificación (A770) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-XeFP4 (Quality) | 26B totales / 4B activos | 32K | 6,731 | 72,1 tok/s | Apache 2.0 | XeQ Runtime (OpenCL) |
| gemma-4-26B-A4B-it-XeFP4 (Speed) | 26B totales / 4B activos | 32K | 6,981 | 92,1 tok/s | Apache 2.0 | XeQ Runtime (OpenCL) |
| GGUF IQ4_XS del mismo modelo base | 26B totales / 4B activos | no disponible | 6,827 | 32,4 tok/s | Apache 2.0 | llama.cpp SYCL |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales / 4B activos | no disponible | 6,670 | no disponible | Apache 2.0 / Gemma 4 | transformers y ecosistema estándar |

La comparación con modelos de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los pesos solo funcionan con XeQ Runtime sobre OpenCL; no son portables a transformers, llama.cpp, vLLM, TGI ni Ollama, lo que limita su integración en pilas estándar.
- El soporte de hardware se limita a GPU Intel Arc según las pruebas publicadas; no hay datos de funcionamiento en NVIDIA, AMD ni CPU.
- La cuantización introduce pérdida de calidad: +0,9 % de perplejidad en Quality y +4,7 % en Speed frente a BF16, con mayor degradación en la configuración rápida.
- La licencia se declara Apache 2.0 pero enlaza a los términos de Gemma 4 de Google; conviene revisar las restricciones de uso comercial del modelo base antes de desplegarlo en producción.
- No se especifican idiomas soportados ni evaluación multilingüe; el rendimiento en castellano no está documentado.
- No hay información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.
- El modelo asistente MTP y el codificador visual son opcionales, pero sin ellos se pierde la aceleración especulativa y la entrada de imágenes respectivamente.
- El contexto máximo práctico está acotado por la VRAM: 32K consume casi toda la memoria de una A770 de 16 GB, dejando poco margen para otras aplicaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KINOQ/gemma-4-26B-A4B-it-XeFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Runtime XeQ / XeFP4: https://github.com/kinoqdev/XeFP4
- Especificación del formato XeFP4: https://github.com/kinoqdev/XeFP4/blob/main/spec/XEFP4_SPEC.md
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
