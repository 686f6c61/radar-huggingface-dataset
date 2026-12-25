# HorizonRobotics/HWM-0-RoboDojo

## Resumen
HWM-0 RoboDojo es una política robótica de tipo vision-language-action (VLA) desarrollada por Horizon Robotics (equipo Horizon Robotics World Model Team) y publicada como parte del proyecto HWM (Horizon World Model). El modelo combina un planificador visual, un codificador visión-lenguaje y un modelo de predicción de vídeo que condiciona la generación de secuencias de acciones robóticas, orientado a manipulación bimanual de largo horizonte con el brazo ARX X5 en el entorno de benchmark RoboDojo.

Con 5.874.212.372 parámetros y un tamaño de repositorio de 24,5 GB, el checkpoint es la política completa de evaluación: recibe una instrucción de tarea, imágenes de cabeza y muñeca e historial visual, identifica la siguiente subtarea mediante el planificador y usa características de seis capas del planificador para condicionar la predicción de vídeo. La evaluación utiliza comandos absolutos de efector final y hasta 20 segundos de historial de la cámara de cabeza.

Su relevancia radica en que unifica aprendizaje a partir de vídeos humanos, demostraciones de robot e interacciones simuladas bajo un único modelo de mundo, con licencia Apache 2.0 y publicación del informe técnico (arXiv:2612.24933). Es un caso poco común de world model robótico abierto con pesos verificables (SHA256SUMS) y adaptadores públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo para robótica: planificador visual + codificador visión-lenguaje + modelo de predicción de vídeo + modelo de acción condicionado por características del planificador (arquitectura interna detallada no disponible) |
| Parametros totales | 5.874.212.372 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa hasta 20 segundos de historial de cámara de cabeza) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `config.json`, `model.safetensors`, y subdirectorios `planner/`, `text_encoder/` y `vae/`) |

## Arquitectura y entrenamiento
El modelo se organiza en torno a un planificador visual y un modelo de mundo generativo de vídeo. Ante una instrucción de tarea, imágenes de cabeza y muñeca e historial visual, el planificador determina la siguiente subtarea de largo horizonte; las características extraídas de seis capas del planificador condicionan la predicción de vídeo, y el modelo de acción utiliza características del modelo de predicción de vídeo para generar la secuencia de comandos del robot. La política se evalúa con comandos absolutos de efector final en manipulación bimanual con el ARX X5.

El entrenamiento combina tres fuentes: vídeos humanos, demostraciones de robot e interacciones en simulación. Un codificador visión-lenguaje interpreta la instrucción y las vistas de cámara. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye componentes separados (`planner/`, `text_encoder/`, `vae/`), lo que sugiere un diseño modular con un VAE para el espacio latente de vídeo, aunque los detalles internos de cada componente no están publicados en la información disponible.

## Capacidades
- Planificación visual de tareas de manipulación de largo horizonte: descompone una instrucción en subtareas sucesivas.
- Manipulación bimanual con el brazo ARX X5 en el benchmark RoboDojo.
- Condicionamiento multimodal: instrucción textual, imágenes de cabeza y muñeca e historial visual de hasta 20 segundos.
- Generación de secuencias de acciones robóticas en comandos absolutos de efector final.
- Predicción de vídeo como componente de modelado del mundo que alimenta al modelo de acción.
- Aprendizaje unificado desde vídeos humanos, demostraciones de robot y simulación (capacidad de entrenamiento, no de inferencia directa).
- Soporte de tool calling, agentes, modo thinking, visión generalista, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Manipulación bimanual en laboratorio con ARX X5: desplegar la política completa (raíz más `planner/`, `text_encoder/` y `vae/`) con el adaptador HWM0 de XPolicyLab para ejecutar tareas de RoboDojo a partir de instrucciones en lenguaje natural.
- Evaluación reproducible en RoboDojo: usar el checkpoint como referencia completa de evaluación junto con las comprobaciones SHA256SUMS para validar resultados frente al informe técnico.
- Investigación en world models robóticos: reutilizar el componente de predicción de vídeo y las características del planificador para estudiar cómo el modelado del mundo condiciona la generación de acciones.
- Generación de datos sintéticos y aumento de demostraciones: emplear la predicción de vídeo condicionada por el planificador para simular trayectorias y escenas antes de entrenar políticas derivadas.
- Transferencia desde vídeo humano: aprovechar el codificador visión-lenguaje entrenado con vídeos humanos para inicializar políticas en entornos con pocas demostraciones reales.
- Integración en pipelines de investigación con Isaac Sim: combinar la política con el simulador Isaac Sim (bajo sus propios términos) para pruebas previas al despliegue físico.
- Base para ajuste fino específico de tarea: partir de los pesos Apache 2.0 y adaptar el planificador o el modelo de acción a nuevas instrucciones o morfologías, respetando las obligaciones de atribución de la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5.874.212.372 parámetros en safetensors (precisión no especificada) y un repositorio de 24,5 GB, el checkpoint completo no cabe en GPU de consumo en precisión de publicación; se requeriría cuantización o carga por componentes, cuyos requisitos exactos no están documentados.
- GPU recomendadas: no disponible. Por tamaño del bundle, el despliegue completo apunta a GPU de datacenter (A100/H100 o equivalentes), aunque no hay confirmación en la información disponible.
- Cabe en GPU de consumo: no disponible; no se documenta una variante cuantizada.
- Opciones de despliegue: el modelo usa la librería `hwm` y un adaptador HWM0 en XPolicyLab; esta instantánea es anterior al formato `model_index.json` que requiere `HWM0Pipeline.from_pretrained`, por lo que hay que usar un cargador compatible con este diseño o una reexportación compatible con el evaluador unificado HWM (`--model /path/to/export`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0 RoboDojo | 5.874.212.372 | no disponible (20 s de historial de cámara) | Política VLA / world model para manipulación bimanual en RoboDojo | Apache 2.0 | Pesos en Hugging Face, código en GitHub, informe en arXiv |
| HWM-0 Preview RoboDojo | no disponible | no disponible | Versión preliminar de la misma política (checkpoint y adaptador distintos) | no disponible en la información proporcionada | Pesos en Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada otros modelos de la misma categoría para una comparación cuantitativa.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan análisis de sesgo del modelo ni del dataset de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; al combinar un planificador visual y un modelo generativo de vídeo, la planificación de subtareas puede divergir de la instrucción sin mecanismos de verificación documentados.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados; la evaluación se limita a manipulación bimanual con el ARX X5 en RoboDojo y a comandos absolutos de efector final, por lo que la generalización fuera de esa configuración no está garantizada.
- Restricciones de licencia: los pesos son Apache 2.0; al redistribuir pesos o derivados hay que incluir la licencia, marcar archivos modificados y conservar avisos de copyright y atribución, incluidos los de NOTICE.md (sección 4 de la licencia). RoboDojo, XPolicyLab, Isaac Sim y sus activos tienen términos separados que deben revisarse antes de uso comercial o redistribución.
- Caveat de producción: esta instantánea es anterior al formato `model_index.json` exigido por `HWM0Pipeline.from_pretrained`; es necesario un cargador compatible o una reexportación compatible con el evaluador unificado. No debe confundirse con el checkpoint de la Preview release, que usa otro adaptador.
- Verificación de integridad: conviene ejecutar `sha256sum --check SHA256SUMS` tras la descarga antes de cualquier despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo
- Informe técnico (arXiv): https://arxiv.org/abs/2612.24933
- Página del proyecto: https://horizonrobotics.github.io/HWM/
- Código: https://github.com/HorizonRobotics/HWM
- Colección de modelos HWM: https://huggingface.co/collections/HorizonRobotics/hwm
- Repositorio del benchmark RoboDojo: https://github.com/RoboDojo-Benchmark/RoboDojo
- Adaptador HWM0 en XPolicyLab: https://github.com/Antu3heng/XPolicyLab/tree/05176a54c2b9118090f78fb466a1f22e18a12fb6/policy/HWM0
- Versión Preview: https://huggingface.co/HorizonRobotics/HWM-0-Preview-RoboDojo
