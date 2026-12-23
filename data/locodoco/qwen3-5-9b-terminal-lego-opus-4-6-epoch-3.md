# locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-3

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-3` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario locodoco, orientado a tareas de terminal basadas en texto. El entrenamiento utiliza el subconjunto `opus` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por el profesor Claude Opus 4.6. El resultado es un modelo de 9.000 millones de parámetros (según el nombre del checkpoint, no verificado) especializado en generar comandos y resolver tareas de terminal.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors y compatible con la librería transformers. El repositorio ocupa 19,3 GB e incluye pesos de inferencia y el tokenizador, pero no el estado del optimizador ni los registros de entrenamiento. Su relevancia radica en ser un ejemplo de destilación de trayectorias de un modelo propietario (Claude Opus 4.6) a un modelo abierto de 9B para tareas de agente en terminal, un caso de uso creciente en automatización de DevOps e ingeniería de software.

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; varios datos técnicos (contexto nativo, cuantizaciones, idiomas) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | 9B (según nombre del checkpoint; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (secuencia máxima de entrenamiento: 16.384 tokens) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica un ajuste fino supervisado sobre el subconjunto `opus` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k. El profesor utilizado para generar las trayectorias es Claude Opus 4.6. El entrenamiento actualizó todos los parámetros de texto del modelo y la cabeza de salida; los pesos de visión y de predicción multi-token permanecieron sin cambios. Solo los tokens de contenido del asistente y de fin de turno contribuyeron a la pérdida.

Los detalles de entrenamiento son: 5.296 tareas por época, 3 épocas completadas, 1.986 pasos de optimizador, 61.367.670 tokens de entrada y 19.745.940 tokens supervisados acumulados en todas las épocas. La secuencia máxima de entrenamiento fue de 16.384 tokens, con un batch global de 8 trayectorias. Se usó el optimizador AdamW (β = (0.9, 0.95), sin weight decay) con 34 pasos de calentamiento hasta 1e-5 y decaimiento coseno en cada época. Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento, con el estado del optimizador arrastrado entre ellos.

## Capacidades

- Generación de texto orientada a tareas de terminal y línea de comandos.
- Resolución de tareas de agente multi-paso en entornos de terminal (trayectorias de terminal).
- Soporte de plantilla de chat de Qwen3.5; el autor recomienda usar `enable_thinking=False` para coincidir con el entrenamiento.
- Capacidad de imagen-texto a texto declarada en los tags (`image-text-to-text`), aunque los pesos de visión no se actualizaron durante el SFT.
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible de forma explícita en la información.

## Casos de uso

- Automatización de tareas de terminal en pipelines de CI/CD: el modelo puede generar secuencias de comandos para resolver tareas de shell, ya que fue entrenado específicamente con trayectorias de terminal de un profesor avanzado.
- Agentes de DevOps para diagnóstico y reparación: puede encadenar comandos multi-paso para inspeccionar logs, ejecutar pruebas y aplicar correcciones, gracias al entrenamiento en trayectorias de agente.
- Asistente de línea de comandos integrado en herramientas de desarrollo: se puede desplegar localmente con transformers y la plantilla de chat de Qwen3.5 para sugerir comandos en un entorno de desarrollo.
- Generación de scripts de administración de sistemas: el modelo puede producir comandos de shell para tareas repetitivas, con la advertencia del autor de revisar los comandos antes de ejecutarlos en un entorno aislado.
- Evaluación de técnicas de destilación de trayectorias: sirve como referencia para investigar cómo se transfieren capacidades de un profesor propietario (Claude Opus 4.6) a un modelo abierto de 9B.
- Experimentación con checkpoints intermedios: al compartir ejecución con las épocas 1 y 7, permite comparar el efecto del número de épocas en el rendimiento sobre tareas de terminal.
- Base para ajustes finos posteriores en dominios específicos de terminal: al estar bajo Apache 2.0 y en formato safetensors, es reutilizable como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa no verificada, un modelo de 9B en safetensors en precisión completa (fp16/bf16) requeriría del orden de 18 GB de VRAM, pero este dato no está confirmado en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-3 | 9B (no verificado) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible en esta ficha | Apache 2.0 (según el modelo derivado) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de revisar los comandos generados antes de ejecutarlos en un entorno aislado; el modelo puede producir comandos peligrosos o incorrectos.
- Riesgo de alucinación en comandos y rutas de archivos no verificables; no hay benchmarks que cuantifiquen este riesgo.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; la secuencia máxima de entrenamiento fue de 16.384 tokens, pero el contexto nativo del modelo base no se indica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos han sido modificados mediante SFT sobre un dataset derivado de trayectorias de Claude Opus 4.6; el autor no detalla implicaciones adicionales de procedencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El recuento de parámetros no está verificado según los metadatos de Hugging Face; el tamaño de 9B proviene del nombre del checkpoint.
- El estado del optimizador y los registros de entrenamiento no se incluyen en el paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/opus
- Dataset de trayectorias original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
