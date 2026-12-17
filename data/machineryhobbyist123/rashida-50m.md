# Machineryhobbyist123/Rashida-50m

## Resumen

Rashida-50m es un modelo de lenguaje de tipo base, de aproximadamente 50 millones de parametros, publicado por el usuario Machineryhobbyist123 en Hugging Face. Se presenta como un experimento de microllm (small language model) orientado a ejecucion en CPU, segun sugieren las etiquetas "celeron" y "cpu" de la model card. La model card disponible es minima: solo incluye metadatos YAML con licencia, idioma y datasets, sin descripcion tecnica ni detalles de entrenamiento.

El modelo se entrena sobre una mezcla de datasets publicos: FineWeb-Edu, SmolLM-Corpus y TinyStories, lo que sugiere un enfasis en texto educativo y narrativas simples de dominio general. Su relevancia es limitada pero clara en el ambito de la experimentacion con modelos pequenos ejecutables en hardware modesto, aunque la ausencia de documentacion, benchmarks y pesos verificables (el repositorio ocupa 0.0 GB) hace que no sea apto para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 50 millones (segun el nombre y las etiquetas; la etiqueta "60m" aparece tambien en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun el campo language de la model card) |
| Licencia | MIT |
| Formato de pesos | no disponible (el tamano del repositorio figura como 0.0 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. La model card no especifica si se trata de un transformer decoder-only estandar, una variante MoE o una arquitectura hibrida, ni detalla el numero de capas, dimensiones de atencion o mecanismos de atencion utilizados.

Respecto al entrenamiento, la model card unicamente lista los datasets empleados: HuggingFaceFW/fineweb-edu, HuggingFaceTB/smollm-corpus y roneneldan/TinyStories. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, la existencia de fases de ajuste fino, RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, presumiblemente a nivel basico dado el tamano del modelo.
- Capacidad de continuacion de texto y generacion de narrativas simples, inferida del uso de TinyStories en el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card solo declara ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Experimentacion educativa en modelos pequenos: el modelo permite estudiar el comportamiento de un LLM de ~50 millones de parametros entrenado sobre FineWeb-Edu y TinyStories, util para investigacion sobre escalado y destilacion en entornos academicos.
- Ejecucion en CPU de bajo consumo: las etiquetas "celeron" y "cpu" sugieren que el modelo se diseno para correr en procesadores modestos sin GPU, lo que lo hace adecuado para pruebas de despliegue en hardware embebido o equipos de escritorio antiguos.
- Generacion de historias cortas y texto simple: el uso de TinyStories en el entrenamiento lo hace potencialmente util para prototipos de generacion de narrativas infantiles o ejercicios de continuacion de texto.
- Pruebas de pipelines de inferencia: al ser un modelo pequeno, puede servir para validar integraciones con llama.cpp, Ollama u otras herramientas de despliegue local antes de escalar a modelos mayores.
- Base para ajuste fino experimental: su licencia MIT y su tamano reducido lo convierten en un punto de partida para experimentos de fine-tuning en tareas especificas con recursos limitados.
- Demostraciones de concepto de microllms: util para comparar el rendimiento de modelos de 50M frente a alternativas como SmolLM-135M en tareas de generacion basica, siempre que se disponga de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~50 millones de parametros en precision FP16 se estimarian aproximadamente 100-200 MB de memoria, y en cuantizacion de 4 bits alrededor de 30-50 MB, aunque estos calculos son estimaciones generales y no datos confirmados por el autor.
- GPU recomendadas: no disponible; el modelo esta etiquetado para CPU ("celeron", "cpu"), por lo que no requiere GPU.
- Cabe en consumer GPU: si, en cualquier GPU moderna e incluso en CPU, segun las etiquetas del autor.
- Opciones de despliegue: no disponibles de forma oficial; por tamano, seria compatible con llama.cpp u Ollama si los pesos estuvieran en formato GGUF, pero el repositorio figura con 0.0 GB y no se confirma la presencia de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rashida-50m | ~50M | no disponible | MIT | Repositorio en Hugging Face sin pesos confirmados (0.0 GB) |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Pesos publicados en Hugging Face |
| TinyLlama-1.1B | 1.1B | 2048 tokens | Apache 2.0 | Pesos publicados en Hugging Face |
| Qwen2.5-0.5B | 0.5B | 32K tokens | Apache 2.0 | Pesos publicados en Hugging Face |

La comparativa se basa en categorias de tamano similares; no se dispone de datos de rendimiento de Rashida-50m para comparar cualitativamente con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre FineWeb-Edu y SmolLM-Corpus, es probable que herede sesgos de esos datasets, pero no hay documentacion al respecto.
- Riesgo de alucinacion: alto, dado el tamano reducido del modelo (~50M) y la ausencia de datos de evaluacion.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion, pero no hay garantias de calidad ni soporte.
- Caveats para produccion: el repositorio figura con 0.0 GB, lo que sugiere que los pesos pueden no estar publicados o ser inaccesibles; la model card es minima y no hay benchmarks, arquitectura ni instrucciones de uso. No se recomienda su uso en produccion sin verificacion previa de los artefactos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Machineryhobbyist123/Rashida-50m
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
