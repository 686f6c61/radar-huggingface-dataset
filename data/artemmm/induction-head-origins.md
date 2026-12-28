# artemmm/induction-head-origins

## Resumen

`artemmm/induction-head-origins` es un repositorio de artefactos de investigación publicado por el usuario artemmm junto al artículo "Induction Head Origins of SLAM-ASR Speech Recognition Models" (arXiv 2611.24721v1). No es un modelo completo listo para inferencia, sino un conjunto de nueve checkpoints de proyector de voz (tres inicializaciones aleatorias por cada uno de tres decodificadores) entrenados en el marco SLAM-ASR de reconocimiento automático del habla.

La arquitectura combina un codificador de voz congelado (Whisper large-v3-turbo) y un decodificador de lenguaje congelado (Llama-3.2-3B-Instruct, Gemma-2-2b-it o Ministral-3-3B-Instruct en su variante de decodificador de texto convertida a `LlamaForCausalLM`), unidos mediante un proyector de voz entrenable. Solo se entrena ese proyector, lo que permite analizar cómo la atención inductiva (induction heads) que emerge en el decodificador se alinea con la representación acústica recibida.

El interés actual del repositorio es fundamentalmente de interpretabilidad y reproducibilidad: permite replicar el experimento con semillas y pasos de entrenamiento documentados, verificar la integridad de los pesos mediante hashes SHA-256 y estudiar por qué decodificadores preentrenados distintos desarrollan arquitecturas de atención inductiva diferentes al adaptarse a tareas ASR con el mismo cuello de botella de proyección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SLAM-ASR: codificador de voz congelado (Whisper large-v3-turbo) + proyector de voz entrenable + decodificador de lenguaje congelado |
| Parametros totales | No disponible (el repo de 0,9 GB contiene únicamente los pesos del proyector de las 9 ejecuciones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del decodificador subyacente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (diccionario `{"projector": state_dict}` de PyTorch) |

Componentes congelados por variante:

| Variable | Fuente |
|---|---|
| Codificador de voz | Whisper large-v3-turbo (`openai-whisper`, modelo `turbo`) |
| Decodificador | `meta-llama/Llama-3.2-3B-Instruct` (gated) |
| Decodificador | `google/gemma-2-2b-it` (gated) |
| Decodificador | `mistralai/Ministral-3-3B-Instruct-2512-BF16`, solo decodificador de texto, convertido a `LlamaForCausalLM` |

## Arquitectura y entrenamiento

El sistema sigue el diseño SLAM-ASR: las características acústicas se extraen con Whisper large-v3-turbo, se proyectan mediante un módulo entrenable que adapta su dimensión a la del espacio de embeddings textuales, y se pasan al decodificador de lenguaje congelado, que produce la transcripción. En el estudio se emplean nueve proyectores, uno por cada combinación de decodificador (Llama-3.2-3B, Gemma-2-2B, Ministral-3-3B) y semilla (1, 2 y 3). Para cada ejecución se usa el checkpoint con mejor puntuación de validación; los pasos finales varían entre 1500 y 2500 según la semilla y el decodificador (detalle en la model card).

El entrenamiento se realiza sobre `train-clean-100` de LibriSpeech, con inicialización y orden de datos documentados por semilla (pares 42/0, 43/1, 44/2). La innovación técnica del trabajo es analizar el surgimiento de cabezas de inducción en el decodificador (sin actualizarse sus pesos) como consecuencia de la adaptación exclusiva del proyector, estableciendo vínculos entre este mecanismo de atención y el rendimiento en ASR. No se describe el uso de RLHF, DPO ni técnicas de decodificación especulativa en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, heredado del dominio de LibriSpeech y del codificador Whisper.
- Adaptación de modalidad voz a texto mediante proyección sobre decodificadores de propósito general.
- Generación de transcripciones con decodificadores congelados de 2B y 3B parámetros (Llama-3.2-3B, Gemma-2-2B, Ministral-3-3B).
- Artefactos orientados a reproducibilidad e interpretabilidad: semillas, pasos, inicialización y hashes SHA-256 publicados.
- Uso como material de investigación sobre cabezas de inducción en modelos de lenguaje acoplados a entradas acústicas.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación de interpretabilidad en ASR: usar los nueve proyectores publicados para reproducir el análisis de cabezas de inducción y comparar su formación entre decodificadores y semillas, con configuración exacta y hashes verificables.
- Evaluación del acoplamiento acústico-arquitectónico: comparar el comportamiento de Llama-3.2, Gemma-2 y Ministral con el mismo codificador Whisper y el mismo conjunto de entrenamiento para aislar el efecto del decodificador.
- Replicación de experimentos académicos: emplear los checkpoints de la mejor validación en pipelines que reproduzcan el protocolo del artículo (train-clean-100, tres semillas por decodificador).
- Auditoría de integridad de pesos: descargar los `projector.pt` y validar su SHA-256 frente a los valores publicados antes de ejecutar experimentos.
- Análisis de robustez entre semillas: estudiar la varianza de resultados con inicialización distinta (42/0, 43/1, 44/2) manteniendo el resto del pipeline constante.
- Base para adaptaciones con decodificadores "llama-like": recargar los proyectores en `LlamaForCausalLM` y experimentar con esquemas de proyección similares en investigación de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: el repositorio ocupa aproximadamente 0,9 GB, correspondiente a los nueve proyectores.
- VRAM para inferencia: no disponible de forma explícita; depende del codificador Whisper large-v3-turbo y del decodificador subyacente (2B-3B) congelados, que deben cargarse aparte.
- GPU recomendadas: no disponibles; el artículo no detalla configuración de despliegue en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; dependerá del decodificador empleado.
- Opciones de despliegue: carga de los pesos con `torch.load(..., weights_only=True)` e integración en pipelines de PyTorch; compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| artemmm/induction-head-origins | Proyectores de voz para análisis de cabezas de inducción (SLAM-ASR) | MIT | Público en HF | Nueve proyectores `.pt`, decodificadores congelados gated |
| Otros experimentos SLAM-ASR | Proyectores ASR | No disponible | No disponible | No documentado en la información |
| Decodificadores base (Llama-3.2-3B, Gemma-2-2B, Ministral-3-3B) | Modelos de lenguaje | Gated (propietarios parciales) | Público en HF | Componentes congelados requeridos por el repo |

## Limitaciones y advertencias

- No es un modelo listo para producción: contiene solo proyectores entrenables y exige obtener aparte Whisper large-v3-turbo y los decodificadores congelados, varios de ellos con acceso controlado (gated).
- Los checkpoints están entrenados únicamente en `train-clean-100` de LibriSpeech (inglés), por lo que el rendimiento fuera de ese dominio o idioma es no documentado.
- Los idiomas soportados no están especificados; solo cabe esperar inglés según el corpus de entrenamiento.
- La licencia MIT cubre el repositorio de artefactos; el uso de los decodificadores gated está sujeto a sus propias licencias.
- No hay pipeline ni formato de cuantización declarados; el despliegue está orientado a carga directa con PyTorch (`weights_only=True`).
- Es un artefacto de investigación con finalidad reproducibilidad e interpretabilidad, sin pruebas publicadas de robustez, sesgos o alucinación en escenarios de despliegue real.
- No se especifican longitudes de contexto ni configuraciones de inferencia: cualquier valor debe deducirse del decodificador base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/artemmm/induction-head-origins
- Artículo: https://arxiv.org/abs/2611.24721v1
- Código: https://github.com/fdorch/induction-head-origins
- Decodificador Llama-3.2-3B-Instruct (gated): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Decodificador Gemma-2-2b-it (gated): https://huggingface.co/google/gemma-2-2b-it
- Decodificador Ministral-3-3B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
