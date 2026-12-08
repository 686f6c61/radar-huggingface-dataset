# ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS

## Resumen

Qwen4-35B-A3B-Ciru-MASTERCLASS es una cuantización de la familia Qwen4, concretamente del checkpoint Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ciruai. Se trata de una release orientada a inferencia local sobre hardware AMD Strix Halo (GPU integrada Radeon 8060S, arquitectura gfx1151), empaquetada en formato GGUF y servida mediante el motor HRX / Loom 0.3.0. El modelo es multimodal (image-text-to-text) y mantiene el proyector de visión en BF16.

La release se distribuye como un conjunto de cuatro ficheros: el núcleo cuantizado en Wave32 G4/G3 con H256 y LDLQ (17,59 GiB), un shard PLE en Q8_0 exacto (20,27 GiB), un draft MTP (0,95 GiB) y el proyector de visión BF16 (0,84 GiB). El núcleo más el draft MTP suman 18,53 GiB, lo que permite ejecutar el modelo completo en un sistema con 128 GB de memoria unificada. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que documenta una optimización de inferencia específica para una plataforma concreta (Strix Halo), con datos medidos de throughput, latencia y fidelidad frente a BF16. No obstante, la información disponible es limitada en cuanto a arquitectura interna del modelo base, datos de entrenamiento y benchmarks estándar (MMLU, GSM8K, etc.), que no se han publicado en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del base no disponibles |
| Parametros totales | 35B (según denominación del modelo base Qwen4-35B-A3B); parámetros activos no disponibles |
| Parametros activos | no disponible (la nomenclatura A3B sugiere arquitectura MoE con ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | Hasta 1.048.576 tokens por petición con el preset `vision-mtp-1m-c8`; barrido medido hasta 262.145 tokens de entrada |
| Tipos de cuantizacion | Wave32 G4/G3 (núcleo), Q8_0 exacto (shard PLE), G4 (draft MTP), BF16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (múltiples ficheros: core, PLE, MTP draft, mmproj) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B (número de capas, tipo de atención, composición del dataset de entrenamiento, uso de RLHF/DPO, etc.). Lo que sí se documenta es la estrategia de cuantización y despliegue: un núcleo cuantizado en Wave32 G4/G3 con H256 y LDLQ, un shard de embedding por capa (PLE) en Q8_0 exacto para preservar fidelidad, un draft MTP (multi-token prediction) de 0,95 GiB para decodificación especulativa y un proyector de visión en BF16. El conjunto núcleo + draft ocupa 18,53 GiB.

La innovación técnica destacable es la integración de decodificación especulativa mediante el draft MTP con profundidad 3 (MTP-3), junto con presets de serving optimizados para AMD gfx1151 (`vision-mtp-1m-c8` y `he-fast-c32`). El motor HRX / Loom 0.3.0 gestiona el pool de memoria elástico y la configuración de filas/KV slots. No se dispone de información sobre el proceso de entrenamiento del modelo base ni sobre posibles fases de alineación.

## Capacidades

- Generación de texto y razonamiento general (el modelo base es un LLM de propósito general).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de visión BF16.
- Generación de código: el benchmark HumanEvalSweep reporta Pass@1 de 155/164 (94,51%) con thinking desactivado.
- Soporte de contexto largo: hasta 1.048.576 tokens por petición según preset, con barrido medido hasta 262.145 tokens.
- Decodificación especulativa vía MTP draft (profundidad 3) para acelerar generación.
- Serving multi-stream: configuración de 8 streams y 32 filas documentada.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: la benchmark se ejecutó con thinking desactivado, lo que implica que el modelo base soporta algún modo de razonamiento, pero no se detalla.

## Casos de uso

- Generación de código en local sobre hardware AMD Strix Halo: el modelo alcanza 135,59 tok/s en un prompt de código a un solo stream y 94,51% de Pass@1 en HumanEval, lo que lo hace adecuado para asistentes de programación en estación de trabajo sin GPU dedicada.
- Serving multi-usuario en un único equipo: con el preset `he-fast-c32` (32 filas, 65.536 tokens) y 320,35 tok/s agregados en ocho streams, puede atender a varios desarrolladores simultáneamente desde un Ryzen AI Max+ 395.
- Análisis de documentos largos con imagen: el contexto de hasta 1M tokens y el proyector de visión permiten procesar informes, capturas o PDFs extensos en una sola petición.
- Procesamiento por lotes de tareas de código (evaluación, generación de tests, refactorización): el throughput de prefill de ~3.900 tok/s y decode de ~110 tok/s permiten barrer suites tipo HumanEval en torno a 2 minutos.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens y el serving con múltiples filas facilitan mantener historiales extensos de conversación o trazas de herramientas.
- Inferencia privada en estación de trabajo: al ejecutarse sobre memoria unificada de 128 GB y no requerir GPU dedicada, encaja en entornos con requisitos de confidencialidad de datos.
- Evaluación de fidelidad de cuantizaciones: el modelo publica métricas de acuerdo top-1 con BF16 (94,01%) y KL media (0,049433), útil como referencia para estudiar el impacto de G4/G3 frente a BF16.

## Benchmarks y rendimiento

Los datos publicados corresponden a benchmarks propios del autor sobre un Ryzen AI Max+ 395 con Radeon 8060S, 128 GB de memoria unificada y TDP de 120 W.

HumanEvalSweep (164 tareas oficiales, thinking desactivado, mediana de tres pasadas):

| Metrica | MASTERCLASS v5.2 | Halogen 0.22.0 HT4 |
|---|---:|---:|
| Tiempo de pared de la suite | 120,89 s | 151,00 s |
| Throughput agregado | 493,7 tok/s | 353,7 tok/s |
| Pass@1 | 155/164 (94,51%) | 153/164 (93,29%) |
| Errores servidor/petición | 0/492 | 0/492 |
| Configuración de carga | 32 clientes, 32 filas, MTP-3 | 96 clientes, 64 KV slots |

Serving y fidelidad BF16 frente a Fast102 (Loom 0.3.0, MTP-3):

| Medicion | MASTERCLASS v5.2 | Fast102 |
|---|---:|---:|
| Prefill a 11.664 tokens de entrada | 3.887,25 tok/s | 3.541,6 tok/s |
| Generación single-stream (runs intercaladas) | 109,93 tok/s | 87,24 tok/s |
| Generación single-stream con prompt de código | 135,59 tok/s | 111,13 tok/s |
| Generación agregada en ocho streams | 320,35 tok/s | 285,34 tok/s |
| Núcleo + draft MTP | 18,53 GiB | 21,14 GiB |
| Acuerdo top-1 con BF16 | 94,01% | 93,75% |
| Divergencia KL media a BF16 (menor es mejor) | 0,049433 | 0,067321 |
| Perplejidad en corpus de fidelidad (BF16: 7,079055) | 7,13324 | 6,9624 |

Barrido de prefill y decode sin caché (preset `vision-mtp-1m-c8`, MTP-3, 256 tokens de salida):

| Tokens de entrada | TTFT (s) | Prefill (tok/s) | Decode (tok/s) |
|---:|---:|---:|---:|
| 2.046 | 0,55 | 3.751,1 | 121,18 |
| 4.096 | 1,05 | 3.889,9 | 112,41 |
| 8.191 | 2,08 | 3.929,6 | 116,16 |
| 16.385 | 4,11 | 3.989,5 | 111,61 |
| 32.768 | 8,32 | 3.937,6 | 111,30 |
| 65.534 | 16,93 | 3.871,1 | 108,24 |
| 131.071 | 34,46 | 3.803,5 | 107,06 |
| 262.145 | 70,71 | 3.707,2 | 101,61 |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el sistema medido usa 128 GB de memoria unificada; el núcleo más el draft MTP ocupan 18,53 GiB, y el conjunto completo de ficheros (incluido PLE de 20,27 GiB y proyector de visión) suma aproximadamente 39,65 GiB en disco. El servidor reserva 110.000.000.000 bytes (unos 102,4 GiB) de pool con `--pool_backing=elastic`.
- GPU soportadas: AMD gfx1151 (Radeon 8060S integrada en Ryzen AI Max+ 395). No se documenta soporte para GPUs NVIDIA ni Apple Silicon.
- ¿Cabe en GPU de consumo? No en GPUs discretas de consumo convencionales según la información disponible; está diseñado para memoria unificada de Strix Halo.
- Sistema operativo: Linux x86-64 con glibc 2.39 o superior, Python 3.12 o superior (Ubuntu 24.04 LTS cumple el baseline).
- Motor de despliegue: HRX / Loom 0.3.0 (`hrx-loom[hf]==0.3.0`), con presets `vision-mtp-1m-c8` y `he-fast-c32`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de ~3.700-3.990 tok/s, decode single-stream de ~101-121 tok/s, agregado de ocho streams de 320,35 tok/s y agregado de la suite HumanEval de 493,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ciru-MASTERCLASS | 35B (activos no disponibles) | hasta 1.048.576 tokens por preset | Pass@1 94,51%; 109,93 tok/s single-stream | Apache 2.0 | Hugging Face (ciruai) |
| Qwen4-35B-A3B-CiruHalo-Fast102 | 35B (activos no disponibles) | no disponible | Pass@1 no disponible; 87,24 tok/s single-stream; perplejidad 6,9624 | Apache 2.0 (según base) | Hugging Face (ciruai) |
| Halogen 0.22.0 HT4 | no disponible | no disponible | Pass@1 93,29%; 353,7 tok/s agregado | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (base) | 35B (activos no disponibles) | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a las alternativas mencionadas en la documentación del autor. No se dispone de datos para comparar con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- La información sobre la arquitectura interna, datos de entrenamiento e idiomas del modelo base es escasa; no se puede verificar el comportamiento fuera de los benchmarks publicados.
- Los benchmarks son propios del autor, sobre un único sistema (Ryzen AI Max+ 395, 128 GB, 120 W) y con configuraciones de serving concretas; no son directamente extrapolables a otro hardware.
- La cuantización G4/G3 introduce degradación frente a BF16: 94,01% de acuerdo top-1 y perplejidad de 7,13324 frente a 7,079055 en BF16. En tareas sensibles a precisión numérica conviene validar.
- El modelo está empaquetado para HRX / Loom 0.3.0 y AMD gfx1151; no se documenta compatibilidad con otros motores (llama.cpp, vLLM, Ollama) ni con GPUs NVIDIA, lo que limita su portabilidad.
- Requiere Linux x86-64 con glibc 2.39+ y Python 3.12+; no se menciona soporte para Windows ni macOS.
- Riesgo de alucinación inherente a los LLM; no se publican tasas de alucinación ni evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE.md para créditos y licencias de componentes de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se dispone de información sobre tool calling, capacidades de agente multi-paso ni modo thinking más allá de la mención de que se desactivó en los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Comparativa HumanEvalSweep vs. Halogen: https://llm.ciru.ai/research/ciru-masterclass-vs-halogen/
- Resultados legibles por máquina (HumanEvalSweep): benchmarks/humaneval-sweep.json (en el repositorio)
- Comparativa Fast102 y métodos de fidelidad: https://llm.ciru.ai/research/ciru-masterclass/
- Release Fast102: https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHalo-Fast102
- Resultados de Fast102 y barrido de contexto: benchmarks/fast102-and-context.json (en el repositorio)
- Curvas de contexto completas: https://llm.ciru.ai/research/ciru-masterclass/#context
- HRX / Loom 0.3.0 en PyPI: https://pypi.org/project/hrx-loom/0.3.0/
- Créditos y licencias: NOTICE.md (en el repositorio)
