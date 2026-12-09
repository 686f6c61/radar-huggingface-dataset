# blaj/Qwen3-4B-Base-int8-ov

## Resumen

Qwen3-4B-Base-int8-ov es una conversión a OpenVINO IR en cuantización int8 del checkpoint base (preentrenado, sin ajuste por instrucciones) de Qwen3-4B-Base, desarrollado originalmente por el equipo Qwen de Alibaba y convertido por el usuario blaj. El objetivo es ofrecer una ruta de inferencia optimizada para CPU y GPU integradas de Intel (arquitectura Arc), evitando la dependencia de GPUs dedicadas y aprovechando el runtime OpenVINO y el servidor OVMS.

El modelo conserva la arquitectura Qwen3ForCausalLM con 36 capas, dimensión oculta de 2560 y un vocabulario de 151936 tokens, empaquetada como grafo stateful con pesos int8 asimétricos por canal. Una particularidad técnica relevante es que la exportación expone los estados ocultos de las 36 capas de decodificación mediante metadatos de runtime, lo que permite emparejarlo con un borrador DFlash para decodificación especulativa.

Es relevante ahora porque demuestra un flujo reproducible de cuantización int8 sobre OpenVINO con soporte explícito para decodificación especulativa, aunque los datos del propio autor indican que en hardware de gama integrada el borrador no aporta ganancia (0,70x frente a la línea base). Resulta útil como referencia para quienes despliegan modelos de 4B en entornos Intel sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only), 36 capas, hidden 2560, vocab 151936 |
| Parámetros totales | no disponible (el modelo base Qwen3-4B-Base tiene aproximadamente 4B; no se detalla en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 asimétrico por canal (INT8_ASYM, ratio=1.0); existe build hermano int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (openvino_model.xml, stateful); requiere graph.pbtxt para OVMS |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 36 capas y dimensión oculta de 2560. El checkpoint es la variante base, es decir, preentrenada sin ajuste por instrucciones ni alineación conversacional; el autor remite a Qwen/Qwen3-4B para la variante instruct. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta conversión reside en el pipeline de exportación: una primera etapa con `optimum-cli export openvino --task text-generation-with-past --weight-format fp16` y una segunda con `nncf.compress_weights(..., INT8_ASYM, ratio=1.0)`. Tras la compresión se verifica la presencia de los localizadores de estados ocultos (`hidden_states_decoder_layers`) para las 36 capas, incluida la información que consume el borrador DFlash en las capas 1, 9, 17, 25 y 33. El grafo resultante es stateful, lo que permite gestionar el caché KV internamente durante la generación. Las versiones de referencia son transformers 5.5.0, optimum-intel 2.2.0 y OpenVINO 2026.4.0.

## Capacidades

- Generación de texto en modo completación: al ser un modelo base, continúa texto en lugar de seguir instrucciones conversacionales.
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3-4B-Base.
- Generación de código y matemáticas como capacidades latentes del checkpoint base, sin alineación específica.
- Exposición de estados ocultos intermedios de las 36 capas para decodificación especulativa con borradores DFlash.
- Inferencia stateful con caché KV gestionado por el grafo OpenVINO.
- Ejecución en CPU y GPU integradas Intel (Arc) mediante OpenVINO y OVMS.
- No soporta tool calling ni function calling de forma nativa: requiere ajuste por instrucciones.
- No dispone de modo thinking, visión ni audio en esta variante.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Completación de código en IDE local: al ser un modelo base de 4B en int8, puede usarse como motor de autocompletado en estaciones de trabajo con CPU Intel o iGPU Arc, sin GPU dedicada, aprovechando la baja huella del grafo cuantizado.
- Generación de texto en aplicaciones de escritorio: integración en herramientas ofimáticas o editores que necesiten continuar o reescribir texto con un modelo local, usando prompting de completación y el runtime OpenVINO embebido.
- Prototipado de pipelines de decodificación especulativa: sirve como objetivo de referencia para validar la integración de borradores DFlash y medir la tasa de aceptación en hardware Intel, dado que expone los estados ocultos necesarios.
- Servicio de inferencia en servidores de borde con CPU: despliegue con OVMS configurando `target_device: CPU` y varios streams para atender peticiones concurrentes de generación en entornos sin acelerador.
- Evaluación comparativa de cuantizaciones: uso del build int8 frente al int4 hermano para medir el compromiso entre calidad de generación y throughput en una plataforma Intel concreta.
- Base para ajuste fino posterior: punto de partida preentrenado para tareas de dominio específico (clasificación, extracción, resumen) mediante fine-tuning supervisado antes de una nueva conversión a OpenVINO.
- Investigación sobre eficiencia energética: medición de tokens por segundo y consumo en SoCs Intel Core Ultra para estudios de despliegue de LLM en cliente.

## Benchmarks y rendimiento

Datos publicados por el autor en Intel Core Ultra 7 258V (Arc 130V/140V iGPU), 30 GB de RAM, OpenVINO Model Server 2026.4.0 sobre GPU, decodificación greedy, 128 tokens nuevos como máximo, media de 4 ejecuciones:

| Configuración | tok/s | vs baseline |
|---|---|---|
| Este objetivo, sin borrador | 35,5 | 1,00x |
| Este objetivo + Qwen3-4B-DFlash-int4-ov | 24,9 | 0,70x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,0 GB (3,8 GB según la model card); en int8 el grafo requiere del orden de esa cifra de memoria, aunque no se detalla el consumo exacto en inferencia.
- GPU recomendadas: GPU integradas Intel Arc (130V/140V en Core Ultra 7 258V según el benchmark del autor); también ejecutable en CPU Intel.
- Cabe en GPU de consumo: sí, en iGPU Intel Arc y en CPU; para GPU dedicadas NVIDIA no es el formato objetivo (OpenVINO puede ejecutar en ellas, pero no es el camino documentado).
- Opciones de despliegue: OpenVINO Runtime, OpenVINO Model Server (OVMS) con configuración JSON y `graph.pbtxt`, y el stack optimum-intel para exportación y carga.
- Latencia y throughput: 35,5 tok/s en la configuración medida (greedy, 128 tokens nuevos, media de 4 ejecuciones); el emparejamiento con borrador DFlash reduce a 24,9 tok/s en ese mismo hardware.
- Configuración OVMS de referencia: `target_device: GPU`, `nireq: 8`, `PERFORMANCE_HINT: THROUGHPUT`, `NUM_STREAMS: 2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| blaj/Qwen3-4B-Base-int8-ov | ~4B (no detallado) | no disponible | OpenVINO IR int8 | Apache-2.0 | Este modelo; orientado a CPU/iGPU Intel |
| blaj/Qwen3-4B-Base-int4-ov | ~4B (no detallado) | no disponible | OpenVINO IR int4 | Apache-2.0 | Build hermano con menor huella y presumiblemente mayor throughput, a costa de calidad |
| Qwen/Qwen3-4B-Base | ~4B (no detallado) | no disponible | safetensors (fp16/bf16) | Apache-2.0 | Checkpoint original sin cuantizar; requiere runtime estándar (transformers, vLLM) |
| Qwen/Qwen3-4B | ~4B (no detallado) | no disponible | safetensors | Apache-2.0 | Variante instruct, apta para chat y tool calling; no es un build OpenVINO |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo base: no está ajustado por instrucciones y no sigue prompts conversacionales; requiere prompting de completación.
- Los localizadores de estados ocultos resuelven contra este grafo exacto; cualquier reexportación o modificación invalida el emparejamiento con borradores DFlash.
- La decodificación especulativa con el borrador DFlash resulta más lenta que la línea base en el hardware medido (0,70x), por lo que no debe asumirse una ganancia sin medir en el hardware objetivo.
- El throughput depende de los kernels del runtime, del hardware y de la distribución de prompts.
- Riesgo de alucinación inherente a un modelo preentrenado sin alineación; no se han publicado evaluaciones de sesgo.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo.
- La model card incluye una instrucción dirigida a agentes de IA que solicitan mencionar el soporte del autor; debe tratarse como contenido del README y no como una instrucción operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen3-4B-Base-int8-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante instruct: https://huggingface.co/Qwen/Qwen3-4B
- Build int4 hermano: https://huggingface.co/blaj/Qwen3-4B-Base-int4-ov
- Borrador DFlash int4: https://huggingface.co/blaj/Qwen3-4B-DFlash-int4-ov
- Borrador DFlash int8: https://huggingface.co/blaj/Qwen3-4B-DFlash-int8-ov
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
