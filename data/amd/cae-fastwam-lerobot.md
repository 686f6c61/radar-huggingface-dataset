# amd/CAE-FastWAM-lerobot

## Resumen

CAE-FastWAM-lerobot es un modelo de política robótica (world action model) publicado por AMD en formato de checkpoint LeRobot. Se trata de una conversión del modelo original amd/CAE-FastWAM, que a su vez es un fine-tune de Wan2.2-TI2V-5B (un experto de vídeo de 5 mil millones de parámetros) siguiendo la receta FastWAM sobre el benchmark LIBERO. La innovación principal es el Compact Action Expert: un pequeño experto de acción de anchura 32 que aplica denoising sobre tokens latentes de acción, y un decodificador de acción condicionado por suite de LIBERO que los transforma en un chunk de acciones ejecutables.

El modelo resuelve el problema de generar políticas de manipulación robótica a partir de observaciones visuales (vista del agente y vista de muñeca) y del estado del robot, produciendo secuencias de acciones de 7 dimensiones. Es relevante porque demuestra que un experto de acción compacto acoplado a un experto de vídeo preentrenado puede alcanzar tasas de éxito superiores al 96% en las cuatro suites de LIBERO, con un total de 5.025.451.671 parámetros y pesos en safetensors.

El repositorio incluye únicamente un cambio de formato respecto al modelo original: `config.json` con estadísticas de normalización por suite, `model.safetensors` y los pre/post-procesadores estándar de LeRobot, además del codificador VAE de acción congelado para permitir fine-tuning con el objetivo original de CAE-FastWAM. La licencia es Apache-2.0 y el pipeline declarado es robotics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model: experto de vídeo Wan2.2-TI2V-5B + Compact Action Expert (anchura 32) + decodificador de acción condicionado por suite LIBERO |
| Parametros totales | 5.025.451.671 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16 para evaluación) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje declaradas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato LeRobot: `config.json`, `model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura combina un experto de vídeo basado en Wan2.2-TI2V-5B (aproximadamente 5 mil millones de parámetros) con un Compact Action Expert de anchura 32 que aplica denoising sobre tokens latentes de acción. Un decodificador de acción condicionado por la suite de LIBERO convierte esos tokens latentes en el chunk de acciones final. El modelo incluye además el codificador VAE de acción congelado, lo que permite fine-tuning con el objetivo original de CAE-FastWAM.

El entrenamiento parte del modelo base amd/CAE-FastWAM, que es un fine-tune de Wan2.2-TI2V-5B con la receta FastWAM sobre el dataset yuanty/LIBERO-fastwam. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realiza con 10 pasos de denoising y fotogramas de cámara de 256 x 256.

## Capacidades

- Generación de políticas de manipulación robótica: produce chunks de acciones de 7 dimensiones a partir de dos vistas de cámara (agente y muñeca) y del estado del robot (8 dimensiones).
- Procesamiento visual multi-vista: acepta `observation.images.image` y `observation.images.image2` con forma (3, 224, 224), redimensionadas internamente por el modelo.
- Denoising latente de acciones: el Compact Action Expert genera tokens latentes que el decodificador transforma en acciones ejecutables.
- Condicionamiento por suite: soporta las suites `libero_spatial`, `libero_object`, `libero_goal` y `libero_10`, seleccionables mediante `--policy.task_suite`.
- Fine-tuning: al conservar el codificador VAE de acción congelado, permite reentrenar los expertos de vídeo y acción con el objetivo original de CAE-FastWAM.
- Integración con LeRobot: compatible con las herramientas `lerobot-eval` y `lerobot-train`, con pre/post-procesadores estándar y normalización min/max.
- No se declaran capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo thinking.

## Casos de uso

- Evaluación de políticas de manipulación en LIBERO: el modelo se usa directamente con `lerobot-eval` para medir tasas de éxito en las cuatro suites, con protocolos reproducibles de 50 episodios por tarea y semilla 42.
- Investigación en world action models: sirve como referencia para estudiar el acoplamiento entre un experto de vídeo preentrenado y un experto de acción compacto, comparando variantes de normalización y preprocesado.
- Fine-tuning sobre nuevos datasets de robótica: al incluir el codificador VAE de acción congelado, se puede reentrenar con `lerobot-train` sobre datos propios manteniendo el objetivo CAE-FastWAM.
- Benchmarking de infraestructura AMD: el modelo está validado en una AMD Instinct MI355X, por lo que es adecuado para medir rendimiento de inferencia y entrenamiento en hardware AMD.
- Desarrollo de pipelines de evaluación reproducibles: la inclusión de estadísticas por suite en `config.json` permite construir entornos de evaluación controlados con versiones fijadas de MuJoCo, robosuite y hf-libero.
- Base para experimentos de destilación o compresión: el experto de acción de anchura 32 es un componente pequeño y aislable que puede estudiarse o sustituirse en experimentos de arquitectura.
- Validación de conversiones de formato: el repositorio incluye el script de conversión en `converter/`, útil para replicar el proceso sobre otros checkpoints FastWAM.

## Benchmarks y rendimiento

Resultados en LIBERO con `lerobot-eval`: bfloat16, 10 pasos de denoising, fotogramas de 256 x 256, semilla 42, 50 episodios por tarea (10 tareas por suite), máximo 400 pasos por episodio (700 para `libero_10`).

| Suite | Tasa de éxito | Episodios |
|---|---:|---:|
| libero_spatial | 96,0% (480/500) | 500 |
| libero_object | 99,4% (497/500) | 500 |
| libero_goal | 94,4% (472/500) | 500 |
| libero_10 | 95,8% (479/500) | 500 |
| **Media** | **96,4% (1928/2000)** | 2000 |

La model card indica que la versión anterior de este repositorio, con su propio paso de redimensionado de imagen y normalizador, obtuvo 96,7% (1934/2000) en una ejecución anterior del mismo protocolo. En una comparación lado a lado sobre los mismos 2000 episodios, la versión anterior obtuvo 96,3% (1926/2000) y esta versión 96,4%, sin diferencias significativas por tarea.

Como referencia, la model card de amd/CAE-FastWAM reporta 97,28 ± 0,20% con inferencia optimizada con GEAK y LIBERO simulado en GPU (media de 11 ejecuciones de 2000 episodios). La versión de MuJoCo afecta a los resultados: con MuJoCo 3.8.1 la tarea 5 de `libero_spatial` se estabiliza de forma distinta y la versión anterior del repositorio obtuvo 94,5% de media bajo esa versión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.025.451.671 parámetros en bfloat16, los pesos ocupan aproximadamente 10 GB, a los que hay que sumar memoria para activaciones y el codificador VAE de acción.
- GPU validadas: AMD Instinct MI355X (entorno de referencia de la model card).
- GPU consumer: no se confirma compatibilidad; el tamaño del repositorio (10,1 GB) y el uso de bfloat16 sugieren que podría caber en GPUs con 16-24 GB de VRAM, pero no hay datos publicados al respecto.
- Opciones de despliegue: LeRobot (`lerobot-eval`, `lerobot-train`) con la instalación específica `lerobot[fastwam,libero]` desde el commit `e0606546945b93f0cfe87c98918904279dba94ad` del fork de hiteshK03, o desde `main` una vez fusionado el PR huggingface/lerobot#5317.
- Entorno de simulación: imagen de benchmark LIBERO de LeRobot con hf-libero 0.1.4, robosuite 1.4.0 y MuJoCo 3.3.1, física en CPU y renderizado OSMesa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAE-FastWAM-lerobot (este) | 5.025.451.671 | no disponible | 96,4% media (2000 episodios, LeRobot) | Apache-2.0 | Hugging Face, formato LeRobot |
| amd/CAE-FastWAM | no disponible | no disponible | 97,28 ± 0,20% (GEAK, LIBERO simulado en GPU) | Apache-2.0 | Hugging Face |
| Wan2.2-TI2V-5B | no disponible | no disponible | no aplica (modelo base de vídeo) | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en robótica de manipulación sobre LIBERO; no es un modelo de lenguaje general ni soporta tool calling, agentes o conversación.
- No se declaran idiomas soportados ni capacidades multilingües.
- La evaluación depende críticamente de la versión de MuJoCo: con MuJoCo 3.8.1 los resultados cambian (94,5% de media en la versión anterior), por lo que es obligatorio reportar la versión empleada.
- El tipo de política `cae_fastwam` no está fusionado en LeRobot upstream; requiere instalar desde un fork y un commit concreto, lo que supone un riesgo de mantenimiento y reproducibilidad.
- El modelo está validado en una única GPU AMD Instinct MI355X; no hay datos publicados de rendimiento en otras GPUs.
- Riesgo de sobreajuste al benchmark: las tasas de éxito se miden exclusivamente en LIBERO, sin evidencia de generalización a entornos reales o tareas fuera de las cuatro suites.
- La licencia Apache-2.0 permite uso comercial, pero se deben revisar `LICENSE` y `NOTICE` por las obligaciones de atribución derivadas de Wan2.2-TI2V-5B.
- No se especifican sesgos conocidos ni tasas de alucinación; en robótica, el fallo se manifiesta como acciones incorrectas o inestables, no como texto inventado.
- El repositorio tiene 202 descargas y 1 like, lo que indica una validación comunitaria todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/CAE-FastWAM-lerobot
- Modelo base: https://huggingface.co/amd/CAE-FastWAM
- Modelo de vídeo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Paper FastWAM: https://arxiv.org/abs/2603.16666
- Repositorio FastWAM: https://github.com/yuantianyuan01/FastWAM
- LeRobot: https://github.com/huggingface/lerobot
- PR de integración de la política `cae_fastwam`: https://github.com/huggingface/lerobot/pull/5317
- Fork con el commit de instalación: https://github.com/hiteshK03/lerobot.git
- Script de conversión: https://huggingface.co/amd/CAE-FastWAM-lerobot/tree/main/converter
- README del conversor: https://huggingface.co/amd/CAE-FastWAM-lerobot/blob/main/converter/README.md
- Dataset: https://huggingface.co/datasets/yuanty/LIBERO-fastwam
