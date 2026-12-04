# mradermacher/SleepVLM-3B-GGUF

## Resumen

SleepVLM-3B es un modelo de visión-lenguaje (VLM) de 3.085.938.688 parámetros (~3,09 mil millones) especializado en el análisis de polisomnografía (PSG) y la estadificación del sueño según los criterios AASM. El modelo original fue desarrollado por Feng613 y publicado en Hugging Face bajo el identificador `Feng613/SleepVLM-3B`; esta ficha describe la versión cuantizada en formato GGUF producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo aborda un problema clínico concreto: la clasificación automática de las fases del sueño (sleep staging) a partir de señales de PSG, incluyendo electroencefalograma (EEG), y la generación de explicaciones en lenguaje natural sobre las decisiones tomadas (explainable AI). Se entrenó sobre el dataset `Feng613/MASS-EX`, derivado del corpus MASS, y está orientado a un uso de investigación en el ámbito del sueño y la neurología computacional.

La relevancia de esta ficha radica en que la versión GGUF facilita el despliegue local del modelo con cuantizaciones que van desde Q2_K (1,4 GB) hasta f16 (6,3 GB), además de un proyector multimodal (`mmproj`) separado necesario para procesar las entradas visuales o de señal. El modelo está etiquetado únicamente para inglés y su licencia es `qwen-research`, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en transformer; arquitectura interna exacta no disponible en la información proporcionada |
| Parámetros totales | 3.085.938.688 (~3,09 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyector multimodal en mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen-research (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base original en safetensors |
| Tamaño del repositorio | 30,1 GB |
| Modelo base | Feng613/SleepVLM-3B |
| Dataset de entrenamiento | Feng613/MASS-EX |
| Fecha de creación | 2026-12-04 |

## Arquitectura y entrenamiento

La información disponible confirma que SleepVLM-3B es un modelo de visión-lenguaje (vision-language-model) orientado a la interpretación de señales de polisomnografía y a la generación de explicaciones. La arquitectura interna concreta (tipo de encoder visual, mecanismo de fusión multimodal, número de capas) no está detallada en la model card proporcionada, por lo que se indica como no disponible.

El entrenamiento se realizó sobre el dataset `Feng613/MASS-EX`, una extensión del corpus MASS de señales de sueño. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas del modelo incluyen `sleep-staging`, `polysomnography`, `PSG`, `AASM`, `explainable-AI`, `medical` y `EEG`, lo que confirma su orientación a la clasificación de fases del sueño con explicabilidad. Esta versión GGUF es una cuantización estática del modelo original, sin cuantizaciones ponderadas por imatrix disponibles según el autor de la cuantización.

## Capacidades

- Análisis de polisomnografía (PSG): interpretación de señales de sueño para la estadificación de fases según los criterios AASM.
- Procesamiento de señales de EEG y datos multimodales de PSG.
- Generación de texto explicativo sobre las decisiones de clasificación (explainable AI).
- Clasificación de fases del sueño (sleep staging).
- Procesamiento multimodal mediante el proyector `mmproj` (necesario para las entradas no textuales).
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, modo thinking, visión general, audio o matemáticas avanzadas.

## Casos de uso

- Estadificación automática del sueño en investigación clínica: el modelo puede procesar registros de PSG y asignar fases del sueño (N1, N2, N3, REM, vigilia) conforme a los criterios AASM, sirviendo como herramienta de apoyo en estudios de sueño.
- Generación de informes explicativos: dado que está etiquetado como explainable-AI, puede producir texto en lenguaje natural que justifique la clasificación de cada época de sueño, útil para revisión por parte de especialistas.
- Análisis de EEG en pipelines de investigación: integrable en flujos de procesamiento de señales electroencefalográficas para tareas de clasificación y descripción.
- Despliegue local en entornos con recursos limitados: gracias a las cuantizaciones Q2_K (1,4 GB) y Q4_K_M (2,0 GB), puede ejecutarse en estaciones de trabajo sin GPU de datacenter, facilitando la reproducibilidad de estudios.
- Prototipado de herramientas de apoyo al diagnóstico del sueño: uso como componente de sistemas de triaje o preanálisis que reduzcan la carga de revisión manual de registros PSG.
- Docencia y formación en polisomnografía: el modelo puede generar descripciones de ejemplos de PSG para ilustrar patrones de las distintas fases del sueño.
- Evaluación comparativa de métodos de estadificación: al ser un modelo abierto con cuantizaciones múltiples, permite reproducir experimentos y comparar con otros enfoques de sleep staging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~1,4 GB; Q3_K_S ~1,6 GB; Q3_K_M ~1,7 GB; Q3_K_L ~1,8 GB; IQ4_XS ~1,9 GB; Q4_K_S ~1,9 GB; Q4_K_M ~2,0 GB; Q5_K_S ~2,3 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB. Añadir el proyector multimodal: mmproj-Q8_0 ~0,9 GB o mmproj-f16 ~1,4 GB.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU consumer con al menos 4 GB de VRAM puede alojar las cuantizaciones Q4, y 8 GB permiten Q8_0 con margen.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas (por ejemplo, gama RTX xx60 y superiores) con cuantizaciones Q4 a Q8.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, entre otras); el modelo base usa la librería `transformers`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de estadificación del sueño en la documentación proporcionada. La model card no incluye comparativas con alternativas. Se indica como no disponible.

## Limitaciones y advertencias

- Modelo de uso en investigación: la licencia `qwen-research` restringe el uso comercial; es imprescindible revisar el archivo LICENSE del modelo base antes de cualquier despliegue productivo.
- Idioma: únicamente inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Dominio muy especializado: su rendimiento fuera del análisis de PSG y EEG no está documentado y probablemente sea limitado.
- Riesgo de alucinación: como todo modelo generativo, puede producir explicaciones plausibles pero incorrectas sobre las señales analizadas; no debe usarse como sustituto del juicio clínico.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento sobre un dataset concreto (MASS-EX) puede limitar la generalización a otras poblaciones o equipos de registro.
- Datos incompletos: no se especifican la longitud de contexto, los detalles de arquitectura ni los resultados de benchmarks, lo que dificulta una evaluación rigurosa previa al despliegue.
- Cuantizaciones estáticas: el autor indica que no hay cuantizaciones ponderadas por imatrix; las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar la calidad de forma notable en una tarea sensible como la clasificación de fases del sueño.
- Requiere el proyector multimodal (`mmproj`) para procesar entradas no textuales; sin él, el modelo no puede analizar las señales de PSG.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SleepVLM-3B-GGUF
- Modelo base: https://huggingface.co/Feng613/SleepVLM-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Feng613/MASS-EX
- Página de descargas del autor de la cuantización: https://hf.tst.eu/model#SleepVLM-3B-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia: https://huggingface.co/mradermacher/SleepVLM-3B-GGUF/blob/main/LICENSE
