# Lorex-Labs/AutoSQA-1k-Qwen2.5-Omni-3B-LoRA

## Resumen

AutoSQA-1k-Qwen2.5-Omni-3B-LoRA es un adaptador LoRA desarrollado por Lorex-Labs sobre el modelo multimodal Qwen2.5-Omni-3B de Alibaba Cloud. Su proposito es la evaluacion descriptiva de la calidad del habla (descriptive speech quality assessment, SQA): dado un fragmento de audio y una pregunta, el modelo devuelve una valoracion numerica de calidad, los eventos de degradacion detectados con sus intervalos temporales, o una descripcion en lenguaje natural del clip. Es el adaptador final de etapa 2 del sistema entrenado con AutoSQA-1k descrito en un articulo enviado a publicacion.

El adaptador congela el codificador de audio y el alineador del modelo base, y aplica LoRA de rango 16 sobre todas las capas lineales del LLM. El entrenamiento se realizo en dos etapas sobre el dataset AutoSQA-1k v1.0: una primera con diez tareas de evaluacion y una segunda con descripciones mas un replay de las tareas de la etapa 1. El checkpoint publicado corresponde al paso final 4.237 de la etapa 2.

Su relevancia radica en que unifica en un solo modelo tareas que tradicionalmente requieren pipelines separados (prediccion MOS, deteccion de eventos de ruido, localizacion temporal de distorsiones, inteligibilidad STOI y descripcion cualitativa). Al estar construido sobre un modelo de 3B parametros, el coste de inferencia es contenido en comparacion con alternativas de mayor tamano, aunque su licencia restringe el uso a investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-Omni-3B (transformer multimodal audio-texto) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen2.5-Omni-3B tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible (las preguntas de entrenamiento estan en ingles) |
| Licencia | qwen-research (uso solo para investigacion o evaluacion); etiquetas de entrenamiento bajo CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere descargar el modelo base por separado |
| Rango LoRA / alpha / dropout | 16 / 64 / 0.05 sobre todas las capas lineales del LLM |
| Revision del modelo base | f75b40e3da2003cdd6e1829b1f420ca70797c34e |
| SHA-256 de los pesos | c9dc12ccf3428d6b1dc8fc8e208c04cb7a8a7183e5be11619e95e0684a2c97ce |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Omni-3B, un modelo multimodal que procesa audio y texto. Durante el entrenamiento se congelan el codificador de audio y el alineador del modelo base, de modo que el LoRA solo modifica las capas lineales del LLM. La configuracion es rango 16, alpha 64 y dropout 0.05.

El entrenamiento consta de dos etapas. La etapa 1 cubre las diez tareas del split de entrenamiento de AutoSQA-1k durante una epoca con tasa de aprendizaje 2e-4. La etapa 2 parte del adaptador de la etapa 1 y entrena descripciones mas un replay de las tareas de la etapa 1 (271.139 filas) durante una epoca con tasa de aprendizaje 5e-5. Se uso el optimizador AdamW (beta 0.9/0.95, weight decay 0.1), schedule coseno sin warm-up, batch efectivo de 64, precision bf16 y semilla 42. El checkpoint publicado es el paso 4.237 de la etapa 2, el ultimo. El dataset de entrenamiento es Lorex-Labs/AutoSQA-1k v1.0, cuyos ficheros de entrenamiento referencian clips de audio renombrados.

La innovacion principal no esta en la arquitectura sino en la formulacion de la tarea: el modelo aprende a responder con formatos estrictos y distintos segun la pregunta (una nota decimal, un intervalo temporal con etiqueta de clase, o un parrafo de unas 100 palabras). Las etiquetas de ruido provienen de 208 clases de AudioSet y las de distorsion de ocho familias: pitch shift, reverberacion, muffling, clipping, packet loss, artefactos de vocoder, prosodia monotona y timbre mecanico/electrico.

## Capacidades

- Evaluacion de calidad global del audio con escala de 1 a 5 y respuesta decimal (por ejemplo, `4.3`).
- Puntuacion de dimensiones especificas: ruido, discontinuidad, coloracion, sonoridad y naturalidad, cada una con su propia escala descriptiva.
- Prediccion de inteligibilidad en forma de STOI entre 0.00 y 1.00.
- Identificacion del genero de la voz del hablante (`Female voice.` o `Male voice.`).
- Deteccion de eventos de ruido con intervalo temporal, clase AudioSet e intensidad (por ejemplo, `Noise (1.3s–2.3s): Giggle (Human sounds), high intensity`).
- Deteccion de distorsiones con intervalo temporal y familia de distorsion (por ejemplo, `Distortion (1.1s–4.4s): Muffled`).
- Generacion de una descripcion cualitativa en lenguaje natural de unas 100 palabras con impresion global y motivos.
- Entrada multimodal audio-texto: el clip de audio se acompaña de la pregunta textual en el mismo turno de usuario.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Control de calidad en pipelines de produccion de audio: el modelo puede puntuar automaticamente clips de voz grabados o sintetizados y generar alertas cuando la nota global o la de ruido caen por debajo de un umbral, integrandose en un paso de validacion previo a la publicacion.
- Monitorizacion de calidad en telefonia y VoIP: la prediccion de STOI y la deteccion de eventos de packet loss o clipping permiten diagnosticar degradaciones por tramos temporales concretos, ya que el modelo devuelve intervalos con marcas de tiempo.
- Evaluacion de sistemas TTS: las dimensiones de naturalidad, coloracion y prosodia monotona (una de las ocho familias de distorsion) permiten comparar vocoders y detectar artefactos caracteristicos de forma automatizada.
- Auditoria de datasets de audio: dado que responde a preguntas fijas y devuelve etiquetas estructuradas, puede ejecutarse en lote sobre un corpus para generar metadatos de calidad, eventos de ruido y descripciones que acompañen a cada clip.
- Investigacion en percepcion auditiva: la salida en lenguaje natural de unas 100 palabras permite estudiar que dimensiones correlacionan con la impresion global de calidad, mas alla de una unica nota MOS.
- Triaje de grabaciones de campo: la deteccion de ruido con clase AudioSet (208 posibles) e intensidad ayuda a separar clips utilizables de los que requieren regrabacion o limpieza, con localizacion temporal del problema.
- Generacion de informes de calidad en lenguaje natural: la descripcion cualitativa puede incorporarse directamente a informes tecnicos o interfaces de usuario sin postprocesado adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (MOS, correlacion, STOI, precision de deteccion) ni comparaciones numericas con otros sistemas.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0.1 GB; el modelo base Qwen2.5-Omni-3B debe descargarse por separado y es el que determina los requisitos reales.
- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base de 3B parametros en bf16 se situa en el entorno de 6-8 GB, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no especificadas. La configuracion de referencia usa `--infer_backend transformers` con `--attn_impl sdpa` y `--max_batch_size 64`, lo que sugiere GPUs con memoria suficiente para lotes grandes.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ms-swift 4.1.2 es el framework documentado (`swift infer` con `--adapters`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que la decodificacion greedy en lotes sobre GPU no es exactamente determinista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoSQA-1k-Qwen2.5-Omni-3B-LoRA | LoRA sobre base de 3B | no disponible | SQA descriptivo multimodal | qwen-research (solo investigacion) | Hugging Face, 0 descargas |
| Qwen2.5-Omni-3B (base) | 3B | no disponible | Multimodal audio-texto general | qwen-research | Hugging Face |
| Alternativas especificas de SQA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada; la comparativa se limita al modelo base del que deriva el adaptador.

## Limitaciones y advertencias

- Licencia qwen-research: el adaptador es derivado de Qwen2.5-Omni-3B y solo puede usarse para investigacion o evaluacion; el uso comercial esta restringido.
- Las etiquetas de entrenamiento estan bajo CC BY-NC-SA 4.0, lo que anade otra restriccion de no uso comercial.
- El modelo fue entrenado con formulaciones de pregunta exactas; otras redacciones pueden funcionar de forma menos fiable. Es necesario usar las preguntas documentadas literalmente.
- El formato de entrada requiere un unico turno de usuario con el audio seguido del texto, sin mensaje de sistema explicito; se aplica el system prompt por defecto de la plantilla de chat de ms-swift.
- La decodificacion greedy en lotes sobre GPU no es exactamente determinista, lo que puede afectar a la reproducibilidad de las puntuaciones.
- Riesgo de alucinacion en las etiquetas de eventos de ruido y distorsion, especialmente con clases AudioSet poco representadas o audio fuera de dominio; no se documentan metricas de error.
- No se documentan sesgos conocidos ni cobertura multilingue; las preguntas de entrenamiento estan en ingles.
- No se especifican la longitud de contexto ni los tipos de cuantizacion soportados, lo que limita la planificacion de despliegues en produccion.
- El repositorio no incluye los pesos del modelo base; es imprescindible descargarlo por separado y verificar la revision f75b40e3da2003cdd6e1829b1f420ca70797c34e para reproducir los resultados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lorex-Labs/AutoSQA-1k-Qwen2.5-Omni-3B-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/Lorex-Labs/AutoSQA-1k
- Modelo base Qwen2.5-Omni-3B: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Snapshot del modelo base en la revision de entrenamiento: https://huggingface.co/Qwen/Qwen2.5-Omni-3B/tree/f75b40e3da2003cdd6e1829b1f420ca70797c34e
- Repositorio AutoSQA-pipeline (herramientas de evaluacion `autosqa eval`): no disponible como enlace directo en la informacion proporcionada
- Articulo asociado: no disponible como enlace en la informacion proporcionada
