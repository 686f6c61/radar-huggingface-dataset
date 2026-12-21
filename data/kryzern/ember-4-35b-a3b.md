# Kryzern/Ember-4-35B-A3B

## Resumen

Ember-4-35B-A3B es una cuantización EXL3 de 3 bits (con mezcla de 2,5 / 3,0 / 4,0 bpw) del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Kryzern. Su objetivo es ejecutar el modelo base en una GPU de 16 GB de VRAM manteniendo 128K de contexto, mediante una asignación de bits por proyección (layer × expert × gate/up/down) basada en sensibilidad empírica, una cabeza especulativa MTP de 6 bits y una tabla n-gram PLE de 6 bits residente en CPU.

El checkpoint ocupa 33,0 GB en el repositorio y declara 8.287.559.296 parámetros en los metadatos del Hub, aunque el modelo base se denomina 35B-A3B (35B totales, 3B activos según la nomenclatura). La carga en GPU con Ember Engine se reporta en 12,997 GiB, lo que permite 128K de contexto en una RTX 5070 Ti de 16 GB en Windows sin spill de WDDM.

Es relevante ahora porque demuestra que una cuantización agresiva pero no uniforme (sin expertos a 2,0 bpw) puede acercarse a recetas de mayor precisión: el autor reporta un KL global de 0,02332 frente a 0,02345 de una receta de 3,05 bpw que consume 0,91 GiB más de VRAM. Hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), cuantización EXL3 con mezcla half-bit por proyección |
| Parametros totales | 8.287.559.296 según metadatos del Hub (modelo base etiquetado como 35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 128K (soportado por Ember Engine con KV Q4: 64K en VRAM + 64K en archivo mapeado en RAM) |
| Tipos de cuantizacion | EXL3 2,5 / 3,0 / 4,0 bpw en expertos enrutados; 6,0 bpw en atención densa y expertos compartidos; 5,0 bpw en lm_head; INT8 en hyper-connections; MTP de 6 bits; tabla n-gram PLE de 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (EXL3), más mtp6.safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer MoE multimodal. No se ha entrenado desde cero: los pesos proceden del modelo base y se han recompuesto con una asignación de bits por proyección (30.720 proyecciones: layer × expert × {gate, up, down}) elegida mediante un problema de knapsack sobre sensibilidad empírica, con niveles de 2,5, 3,0 y 4,0 bpw. El autor indica que no hay ningún experto a 2,0 bpw, lo que evita el "acantilado de precisión" habitual en cuantizaciones de 2 bits. Las capas densas de atención y los expertos compartidos se mantienen a 6,0 bpw, el lm_head a 5,0 bpw y las hyper-connections en INT8.

Como innovaciones de despliegue, el checkpoint se acompaña de una cabeza especulativa MTP (multi-token prediction) de 6 bits, `mtp6.safetensors`, y de una tabla n-gram PLE de 6 bits que reside en CPU (14,60 GiB). La decodificación especulativa con MTP eleva el throughput de 117,7 tok/s en decodificación plana a 269–322 tok/s según contexto. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking (etiquetas think) y parámetros de muestreo recomendados por Qwen (temp=1,0 / top_p=0,95 / top_k=20).
- Generación y edición de código, matemáticas y razonamiento, evaluados por el autor en los dominios chat, code, code_edit, math, reasoning y tools.
- Visión nativa (pipeline image-text-to-text), con carga diferida de visión sin consumo de VRAM según el autor.
- Tool calling / function calling nativo.
- Capacidades de agente y razonamiento multi-paso.
- Decodificación especulativa mediante cabeza MTP de 6 bits (hasta 2,67 tokens aceptados de media con M_VER=3).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo puede generar y editar código con tool calling y un contexto de 128K, integrándose en un servidor compatible con OpenAI (`http://127.0.0.1:19124/v1`) para autocompletado y revisión de parches en un flujo de CI/CD sin salida a la nube.
- Atención al cliente automatizada: con 128K de contexto y modo thinking puede gestionar conversaciones multi-turno largas y consultar herramientas internas (pedidos, tickets) mediante function calling.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o PDFs escaneados en un pipeline local con carga de visión sin VRAM adicional.
- Agentes autónomos de investigación: el soporte de razonamiento multi-paso y tool calling permite encadenar búsquedas, lectura de ficheros y síntesis en una estación de trabajo con una sola GPU de 16 GB.
- Evaluación de modelos y benchmarking de cuantizaciones: útil como referencia de cuantización EXL3 de 3 bits para comparar KL, PPL y throughput frente a recetas uniformes o de mayor bpw.
- Despliegue en estaciones de trabajo con RTX 5070 Ti / 4090: con 12,997 GiB de VRAM y 269–322 tok/s de decodificación, es viable para prototipado interactivo y demos locales de un MoE multimodal de 35B.
- Generación de código en producción con latencia controlada: el prefill de ~1.880 tok/s y la decodificación especulativa permiten servir peticiones interactivas en una única GPU consumer.

## Benchmarks y rendimiento

Evaluación de calidad del autor sobre 24.675 tokens held-out en 6 dominios, frente a un profesor de referencia de 6,05 bpw (PPL = 1,9840):

| Modelo | VRAM Ember | KL global ↓ | Top-1 ↑ | PPL ↓ | KL code | KL math | KL reasoning | KL tools |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ember-4-35B-A3B (este repo) | 13,00 GiB | 0,02332 | 96,24% | 1,9894 | 0,0126 | 0,0420 | 0,0189 | 0,0294 |
| ProCreations 3,05bpw + NG8 | 13,91 GiB | 0,02345 | 96,28% | 1,9852 | 0,0112 | 0,0509 | 0,0192 | 0,0264 |
| turboderp 3,17bpw_h4_ng8 | 13,28 GiB | 0,03133 | 95,32% | 1,9910 | 0,0162 | 0,0595 | 0,0263 | 0,0384 |
| Uniforme (2,5, 2,5, 3,0) + spine 6b | 11,92 GiB | 0,04003 | 94,96% | 2,0077 | 0,0216 | 0,0757 | 0,0294 | 0,0490 |
| turboderp 2,65bpw_h4_ng8 | 11,24 GiB | 0,04659 | 94,37% | 2,0154 | 0,0265 | 0,0843 | 0,0351 | 0,0592 |
| Mia-AiLab 16GB (40×(2,2,4)) | 11,79 GiB | 0,05578 | 93,64% | 2,0226 | 0,0340 | 0,0921 | 0,0419 | 0,0710 |

El autor reporta un KL un 58,2% menor que la receta 40×(2,2,4) de 16 GB y un 25,6% menor que turboderp 3,17bpw_h4_ng8. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Telemetría de velocidad en RTX 5070 Ti 16 GB, Windows, contexto 128K, con Ember Engine v2.0.0:

| Contexto | Prefill | Decode (MTP) | Tokens aceptados medios (M_VER=3) |
|---|---:|---:|---:|
| Corto (~1K) | — | 321,7 tok/s | 2,60 |
| 16K | 1.867 tok/s | 281,4 tok/s | 2,67 |
| 48K (0 PCIe) | 1.898 tok/s | 269,1 tok/s | 2,59 |
| 96K | 1.884 tok/s | 209,6 tok/s | 2,27 |
| Decode plano (sin MTP) | — | 117,7 tok/s | 1,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,997 GiB cargados en GPU con Ember Engine (128K de contexto, ~0,5–0,8 GiB libres en una GPU de 16 GB).
- GPU recomendadas: RTX 5070 Ti 16 GB (probada y ajustada por el autor); cubins nativos sm_80 / sm_86 / sm_89 / sm_120a en `qwen4_worker.exe`, por lo que también cubre RTX 30/40 series y A100.
- Cabe en GPU consumer: sí, en RTX 5070 Ti de 16 GB; otras GPU de 16 GB no están validadas en la información disponible.
- RAM del sistema: 32 GB+ recomendados (14,60 GiB para la tabla n-gram PLE de 6 bits precargada, más ~1,7 GiB para embeddings fijados y archivo KV de 128K).
- Opciones de despliegue: Ember Engine v2.0.0+ (`qwen4_worker.exe` + `ember_qwen4_serve.py` + `ember_qwen4.bat`), que expone un servidor compatible con OpenAI. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el autor advierte que la mezcla half-bit EXL3 por proyección requiere Ember Engine.
- Latencia y throughput: prefill ~1.867–1.898 tok/s; decode 321,7 tok/s a ~1K, 281,4 tok/s a 16K, 269,1 tok/s a 48K, 209,6 tok/s a 96K con MTP; 117,7 tok/s sin MTP.
- Requisitos de software: driver CUDA 13; Windows (el flujo de arranque documentado es `ember_qwen4.bat`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KL global / Top-1) | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| Ember-4-35B-A3B | 8,29B en metadatos Hub (base 35B-A3B) | 128K | 0,02332 / 96,24% | 13,00 GiB | Apache 2.0 | Hugging Face (232 descargas) |
| ProCreations 3,05bpw + NG8 | mismo base | no disponible | 0,02345 / 96,28% | 13,91 GiB | no disponible | cuantización EXL3 del mismo base |
| turboderp 3,17bpw_h4_ng8 | mismo base | no disponible | 0,03133 / 95,32% | 13,28 GiB | no disponible | cuantización EXL3 del mismo base |
| Uniforme (2,5, 2,5, 3,0) + spine 6b | mismo base | no disponible | 0,04003 / 94,96% | 11,92 GiB | no disponible | cuantización EXL3 del mismo base |

Todas las alternativas comparadas son cuantizaciones del mismo Qwen/Qwen4-35B-A3B, no modelos distintos; la comparativa mide la eficiencia de la asignación de bits. No se dispone de comparación con modelos de otros autores o familias en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: la mezcla half-bit EXL3 por (layer, expert, projection) exige Ember Engine v2.0.0+; no se documenta soporte en vLLM, llama.cpp, Ollama, TGI ni otros runtimes EXL3 estándar.
- Dependencia de Windows y de un binario propietario del autor (`qwen4_worker.exe`); no se documenta despliegue en Linux en la información disponible.
- Requiere 32 GB+ de RAM del sistema por la tabla n-gram PLE de 14,60 GiB y el archivo KV; no es apto para máquinas con menos memoria.
- La cuantización a 2,5–4,0 bpw introduce degradación respecto al modelo base: el KL de 0,02332 y la PPL de 1,9894 frente a 1,9840 del profesor de 6,05 bpw indican una pérdida medible, especialmente en matemáticas (KL 0,0420).
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación; el modelo base es un MoE multimodal con modo thinking, por lo que conviene validar salidas en producción.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe más allá de lo que declare el modelo base.
- Sesgos conocidos: no disponibles; no hay evaluación de sesgos en la documentación.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero el software de inferencia (Ember Engine) tiene su propia licencia no detallada en la información disponible.
- Los benchmarks presentados son de calidad de cuantización (KL, PPL, Top-1), no de tareas downstream estándar; no sustituyen a evaluaciones como MMLU o HumanEval.
- El repositorio tiene 232 descargas y 6 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-10) con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ember Engine (GitHub): https://github.com/Kryzern/ember-engine
- Ember Engine (releases): https://github.com/Kryzern/ember-engine/releases/latest
- Ember Engine (Hugging Face): https://huggingface.co/Kryzern/ember-engine
