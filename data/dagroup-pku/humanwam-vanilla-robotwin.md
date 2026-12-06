# DAGroup-PKU/HumanWAM-Vanilla-RoboTwin

## Resumen

HumanWAM-Vanilla-RoboTwin es un modelo de política robótica (world-action model) desarrollado por DAGroup-PKU, un grupo de investigación de la Universidad de Pekín. Se trata de un checkpoint ajustado (post-training) sobre HumanWAM-Vanilla-Base, que a su vez se preentrenó con 50.000 horas de datos y pasó por una fase de mid-training denominada EgoPro W0. El modelo resuelve el problema de control robótico de manipulación: dado un estado visual y una instrucción, predice secuencias de acciones (action chunks) para ejecutar tareas de manipulación en el simulador RoboTwin 2.0.

La relevancia del modelo radica en su enfoque de world-action model: combina un modelo generativo de vídeo (Wan) con un cabezal de acciones, empleando un proceso de denoising en dos fases (10 pasos de vídeo y 10 de acciones). Se ha ajustado con 50 demostraciones limpias por tarea en 50 tareas (2.500 demostraciones), lo que lo convierte en un caso de estudio de eficiencia en post-training con datos limitados. El checkpoint seleccionado corresponde al paso 21.000 de un schedule de 24.000 pasos.

El modelo se distribuye como un checkpoint PyTorch (`model.pt`) de 12 GB, con licencia no especificada, y está orientado exclusivamente a investigación en robótica. Su pipeline es `robotics` y su idioma declarado es inglés, aunque las instrucciones de tarea en RoboTwin suelen ser plantillas cortas en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World-action model basado en modelo generativo de vídeo (Wan) con cabezal de acciones; no se detalla la arquitectura interna |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publica checkpoint PyTorch `model.pt` en fp32/bf16 sin cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), 12.041.906.297 bytes |
| Chunk de acción | 32 pasos predichos, 24 ejecutados por consulta |
| Pasos de denoising | 10 de vídeo + 10 de acciones |
| Checkpoint | Paso 21.000 de 24.000 (A2 augmentation) |
| Inicialización | HumanWAM-Vanilla-Base (preentrenamiento 50.000 h, paso 40.000) + EgoPro W0 mid-training (paso 10.000) |
| Dataset de post-training | RoboTwin 2.0, 50 tareas × 50 demos = 2.500 demostraciones |
| Repo size | 12,0 GB |

## Arquitectura y entrenamiento

HumanWAM-Vanilla-RoboTwin es un world-action model que combina un modelo generativo de vídeo (la familia Wan) con un cabezal de predicción de acciones. La inferencia se realiza en dos fases de denoising: primero 10 pasos para generar la representación de vídeo y después 10 pasos para las acciones, lo que da un total de 20 pasos por consulta. El modelo predice un chunk de 32 acciones y ejecuta 24 antes de volver a observar el entorno, un esquema típico de control por chunks que reduce la frecuencia de inferencia.

El entrenamiento parte de HumanWAM-Vanilla-Base, preentrenado con 50.000 horas de datos (checkpoint en el paso 40.000), seguido de un mid-training denominado EgoPro W0 (paso 10.000). El post-training se realizó sobre RoboTwin 2.0 con 50 demostraciones limpias por tarea en 50 tareas (2.500 demostraciones totales) y un schedule de 24.000 pasos con A2 augmentation; el checkpoint publicado es el paso 21.000. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. La convención de acciones es de poses absolutas en el marco de cámara, con orientación de muñeca nativa de RoboTwin sin alineamiento adicional (unalign).

## Capacidades

- Control robótico de manipulación: predice chunks de 32 acciones a partir de observaciones visuales e instrucciones de tarea.
- Ejecución de tareas en el simulador RoboTwin 2.0: 50 tareas evaluadas con instrucciones no vistas.
- Generalización a condiciones aleatorizadas: éxito del 68,88 % en Randomized frente al 92,08 % en Clean.
- World-action modeling: generación conjunta de representación de vídeo y acciones mediante denoising en dos fases.
- Control por chunks con reobservación cada 24 pasos.
- Instrucciones en inglés (único idioma declarado).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni modo thinking.
- No se documentan capacidades de visión general, audio ni matemáticas; la visión se usa como entrada de estado, no como tarea de percepción general.

## Casos de uso

- Investigación en manipulación robótica simulada: el modelo sirve como política de referencia en RoboTwin 2.0 para comparar algoritmos de imitation learning con 50 demos por tarea, gracias a su protocolo de evaluación archivado de 5.000 episodios.
- Post-training eficiente con datos limitados: útil para estudiar cómo un world-action model preentrenado con 50.000 horas se adapta a nuevas tareas con solo 50 demostraciones, reduciendo el coste de recolección de datos reales.
- Evaluación de robustez ante aleatorización: el gap Clean (92,08 %) vs Randomized (68,88 %) permite analizar la sensibilidad a variaciones de iluminación, texturas y posiciones en entornos simulados.
- Base para fine-tuning en nuevos simuladores o robots: al ser un checkpoint de post-training sobre una base preentrenada, se puede reajustar para otras plataformas (existe una variante RoboDojo) usando la misma convención de acciones.
- Estudio de world models en robótica: la separación entre denoising de vídeo y de acciones permite investigar el papel de la representación visual generativa en el control.
- Generación de trayectorias de referencia para data augmentation: los chunks de 32 acciones pueden usarse como políticas profesor en pipelines de destilación o generación de datos sintéticos en simulación.
- Benchmarking reproducible: el repo incluye `evaluation.json`, `config.yaml`, `dataset_stats.json` y `manifest.json`, lo que facilita reproducir la evaluación archivada con el adaptador W0 de tres vistas.

## Benchmarks y rendimiento

Resultados archivados reportados en la model card (50 tareas × 50 episodios por condición, instrucciones no vistas en ambas condiciones, 5.000 episodios totales, mismo checkpoint):

| Condición | Éxito (%) | Éxitos / total |
|---|---:|---:|
| Clean | 92,08 | 2.302 / 2.500 |
| Randomized | 68,88 | 1.722 / 2.500 |
| Media | 80,48 | — |

Nota del autor: los resultados son archivados, no una nueva evaluación de esta release. El manuscrito revisado describe 100 episodios por tarea, mientras que el registro archivado contiene 50; la reconciliación con los logs originales del simulador está pendiente. El protocolo difiere del usado en HumanWAM-Goal-RoboTwin (100 episodios por tarea, Clean-seen / Randomized-unseen).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint `model.pt` ocupa 12,04 GB; en fp32/bf16 se necesita al menos ~13-16 GB de VRAM para cargar pesos, más memoria para activaciones del modelo de vídeo (no cuantificado). No se dispone de estimaciones oficiales.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 24 GB (RTX 4090, A10G, L4) podría ser el mínimo práctico; A100/H100 para evaluación a escala de 5.000 episodios.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16, aunque no está verificado por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un LLM). El despliegue requiere el código local del adaptador W0 de tres vistas, que aún no tiene release público fijado (pendiente según `manifest.json`).
- Latencia y throughput: no disponibles. Cada consulta implica 20 pasos de denoising (10 vídeo + 10 acciones) y ejecuta 24 acciones antes de reobservar.
- Recursos adicionales: se requieren los recursos comunes de Wan y el adaptador W0 de tres vistas; no se necesita el checkpoint de preentrenamiento ni el corpus de entrenamiento para inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumanWAM-Vanilla-RoboTwin | no disponible | no disponible | 92,08 % Clean / 68,88 % Randomized (archivado) | no disponible | Hugging Face, checkpoint PyTorch |
| HumanWAM-Goal-RoboTwin | no disponible | no disponible | Protocolo distinto (100 episodios/tarea, Clean-seen / Randomized-unseen) | no disponible | Hugging Face |
| HumanWAM-Vanilla-RoboDojo | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| HumanWAM-Vanilla-Base | no disponible | no disponible | no disponible (modelo base) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con políticas robóticas externas (p. ej. RT-2, OpenVLA, π0) en la información proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; tratar como restringido a investigación hasta que el autor publique términos.
- Resultados archivados con posible discrepancia de protocolo: el manuscrito describe 100 episodios por tarea frente a los 50 del registro archivado; la reconciliación está pendiente.
- Solo una demostración Clean completada con los archivos de release descargados anónimamente; no constituye una nueva evaluación de benchmark.
- El adaptador W0 de tres vistas validado depende de código local sin release público fijado, lo que limita la reproducibilidad externa.
- Convención de acciones específica: poses absolutas en marco de cámara con orientación de muñeca nativa (unalign); no son intercambiables las transformaciones ni estadísticas de normalización de los experimentos alineados head-only.
- Evaluación limitada al simulador RoboTwin 2.0; no hay evidencia de transferencia a robots reales.
- Idioma único (inglés) y sin capacidades de lenguaje general, tool calling ni agentes.
- Riesgo de sobreajuste a las 50 tareas y a las condiciones del simulador; el gap Clean/Randomized (23,2 puntos) indica sensibilidad a la aleatorización.
- Sin cuantizaciones publicadas ni soporte documentado en frameworks de inferencia estándar.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo de control robótico el riesgo relevante es de seguridad física si se traslada a hardware real sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-RoboTwin
- Modelo base: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-Base
- Variante RoboDojo: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-RoboDojo
- Variante Goal-RoboTwin: https://huggingface.co/DAGroup-PKU/HumanWAM-Goal-RoboTwin
- Dataset Open-HumanScale-50K: https://huggingface.co/datasets/DAGroup-PKU/Open-HumanScale-50K
- Colección Open-HumanScale: https://huggingface.co/collections/DAGroup-PKU/open-humanscale
- Paper (arXiv 2611.06817): https://arxiv.org/abs/2611.06817
- Código y documentación: https://github.com/DAGroup-PKU/HumanNet/tree/Open-HumanWAM/humanwam_vanilla
- Repositorio OpenHumanScale: https://github.com/ucasmjc/OpenHumanScale
- Página del proyecto: https://dagroup-pku.github.io/open-humanscale/
