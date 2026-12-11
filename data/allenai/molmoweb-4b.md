# allenai/MolmoWeb-4B

## Resumen

MolmoWeb-4B es un agente web multimodal completamente abierto desarrollado por el Allen Institute for AI (Ai2). Se trata de un modelo de imagen-texto-a-texto diseñado específicamente para navegar por la web de forma autónoma: recibe capturas de pantalla de páginas web junto con un objetivo en lenguaje natural y genera secuencias de acciones (clics, escritura, scroll, navegación) para completar tareas. Forma parte de la familia MolmoWeb, que incluye también una variante de 8B.

El modelo se construye sobre la arquitectura Molmo2, combinando el modelo de lenguaje Qwen3-8B como backbone textual con el codificador visual SigLIP 2 (so400m-patch14-384). A pesar de su nombre comercial "4B", el checkpoint contiene 4.850.869.200 parámetros totales según los pesos en safetensors. Está entrenado con un conjunto de datos propio liberado por Ai2 (MolmoWeb-SyntheticTraj, HumanTrajs, HumanSkills, SyntheticSkills, SyntheticQA y SyntheticGround), lo que lo convierte en uno de los pocos agentes web con datos de entrenamiento y código completamente abiertos.

Su relevancia actual radica en que demuestra que modelos de peso abierto de escala media pueden superar a agentes basados en modelos fronterizos cerrados (como GPT-4o con set-of-marks) en benchmarks de navegación web como WebVoyager y Online-Mind2Web, y que el test-time scaling mediante rollouts paralelos con selección best-of-N aporta ganancias sustanciales de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Molmo2 (transformer multimodal: Qwen3-8B + SigLIP 2 so400m-patch14-384) |
| Parametros totales | 4.850.869.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card recomienda float32 por defecto) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

MolmoWeb-4B sigue la arquitectura Molmo2, un transformer multimodal que acopla un codificador visual SigLIP 2 (so400m-patch14-384) con un modelo de lenguaje Qwen3-8B. El modelo procesa capturas de pantalla de páginas web junto con un prompt estructurado que describe el objetivo, los pasos previos y la página activa, y genera un "thought" seguido de una acción. La model card indica que se entrena con atención causal únicamente (no bidireccional sobre tokens de imagen), y que en la inferencia con transformers debe eliminarse el `token_type_ids` para evitar que HF active atención bidireccional en los tokens visuales.

El entrenamiento se apoya en seis datasets propios publicados por Ai2: MolmoWeb-SyntheticTraj, MolmoWeb-HumanTrajs, MolmoWeb-HumanSkills, MolmoWeb-SyntheticSkills, MolmoWeb-SyntheticQA y MolmoWeb-SyntheticGround. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card menciona que Ai2 liberará el código de entrenamiento, las evaluaciones y los checkpoints intermedios, en línea con su compromiso de reproducibilidad. Una innovación destacable es el uso de test-time scaling mediante rollouts paralelos con selección best-of-N, que eleva el pass@4 hasta el 94,7% en WebVoyager y el 60,5% en Online-Mind2Web.

## Capacidades

- Generación de acciones de navegación web a partir de capturas de pantalla: clics, escritura de texto, scroll y navegación entre páginas.
- Razonamiento multi-paso con "thoughts" intermedios: el modelo genera un pensamiento antes de cada acción, siguiendo el formato del template `molmo_web_think`.
- Comprensión de imágenes de páginas web (image-text-to-text) mediante el codificador SigLIP 2.
- Ejecución de tareas guiadas por objetivos en lenguaje natural (por ejemplo, "busca información sobre los proyectos recientes del equipo PIROR de Ai2").
- Soporte de trayectorias multi-turno: el prompt incluye pasos previos con sus pensamientos y acciones para mantener el contexto de la tarea.
- Capacidad de grounding visual sobre elementos de la interfaz (dataset SyntheticGround).
- No se menciona soporte explícito de tool calling, function calling, audio ni otros modos más allá de imagen y texto.

## Casos de uso

- Automatización de tareas de navegación web repetitivas: el modelo puede rellenar formularios, buscar productos o extraer información de portales internos recibiendo capturas de pantalla y un objetivo, lo que lo hace adecuado para RPA moderno basado en visión.
- Testing de interfaces web: se puede usar como agente sintético que recorre flujos de usuario (login, checkout, búsqueda) y detecta puntos de fricción, aprovechando su capacidad de grounding sobre elementos visuales.
- Investigación académica en agentes web: al ser completamente abierto (pesos, datos y código), permite reproducir experimentos, hacer fine-tuning y analizar trayectorias, algo imposible con agentes cerrados.
- Asistencia a personas con dificultades de accesibilidad: un agente que interpreta la pantalla y ejecuta acciones guiadas por instrucciones en lenguaje natural puede servir como capa de automatización para tareas web complejas.
- Extracción de datos de portales sin API: el modelo puede navegar por páginas dinámicas renderizadas en el navegador y localizar información concreta mediante clics y scroll, útil para pipelines de scraping donde el HTML no es suficiente.
- Evaluación comparativa de agentes: sirve como baseline abierto y reproducible para medir el rendimiento de nuevos agentes web en WebVoyager y Online-Mind2Web, con la ventaja de disponer de los datos de entrenamiento originales.
- Automatización de tareas de back-office en entornos controlados: con rollouts paralelos y best-of-N se puede aumentar la fiabilidad en flujos críticos donde el coste de un fallo es alto.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados cualitativos y cuantitativos:

| Benchmark | MolmoWeb (pass@1) | MolmoWeb (pass@4, best-of-N) |
|---|---|---|
| WebVoyager | 78,2% | 94,7% |
| Online-Mind2Web | 35,3% | 60,5% |

Según la model card, los agentes MolmoWeb superan a modelos de peso abierto de escala similar como Fara-7B, UI-Tars-1.5-7B y Holo1-7B, y MolmoWeb-8B supera a agentes set-of-marks construidos sobre modelos fronterizos cerrados como GPT-4o. No se proporcionan en la información disponible las cifras desglosadas por modelo (4B vs 8B) ni resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 19,4 GB solo para los pesos (4.850.869.200 parámetros × 4 bytes), más overhead de activaciones y del codificador visual; se recomienda una GPU con 24 GB o más para FP32.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP32; para cuantización a 8 bits o 4 bits se podría reducir el requisito, aunque la model card no documenta cuantizaciones oficiales.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP32 ajustado, y en GPUs de 16 GB solo con cuantización no documentada oficialmente.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True` (soporte oficial); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en agentes web | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb-4B | 4,85B | no disponible | pass@1 78,2% (WebVoyager), 35,3% (Online-Mind2Web) | Apache 2.0 | Pesos abiertos en HF |
| Fara-7B | 7B (aprox.) | no disponible | Inferior a MolmoWeb según model card | no disponible | no disponible |
| UI-Tars-1.5-7B | 7B (aprox.) | no disponible | Inferior a MolmoWeb según model card | no disponible | no disponible |
| Holo1-7B | 7B (aprox.) | no disponible | Inferior a MolmoWeb según model card | no disponible | no disponible |

Los datos de los modelos comparables provienen únicamente de la afirmación cualitativa de la model card ("outperforming similar scale open-weight-only models such as Fara-7B, UI-Tars-1.5-7B, and Holo1-7B"); no se dispone de sus cifras exactas en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés según la model card; el rendimiento en páginas en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como agente web, puede generar acciones plausibles pero incorrectas (clic en elementos equivocados, URLs inventadas), especialmente en páginas no vistas durante el entrenamiento.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al entrenarse con trayectorias humanas y sintéticas, puede heredar sesgos de comportamiento de los anotadores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card indica que está destinado a investigación y uso educativo conforme a las Responsible Use Guidelines de Ai2, lo que introduce una recomendación de uso que conviene revisar antes de producción.
- Dependencia de `trust_remote_code=True`: requiere ejecutar código remoto del repositorio, lo que implica un riesgo de seguridad en entornos de producción.
- Precisión float32 recomendada por el autor: encarece el despliegue y limita el uso en GPUs de consumo sin cuantización oficial documentada.
- Necesidad de eliminar `token_type_ids` en la inferencia: un error en este paso puede degradar gravemente los resultados, ya que el modelo fue entrenado con atención causal únicamente.
- Checkpoint actualizado el 29 de marzo de 2026: descargas anteriores a esa fecha deben rehacerse para obtener resultados exactos.
- Contexto: no se especifica la longitud máxima de contexto, lo que dificulta planificar tareas con historiales de pasos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/MolmoWeb-4B
- Colección de modelos MolmoWeb: https://huggingface.co/collections/allenai/molmoweb
- Colección de datos MolmoWeb: https://huggingface.co/collections/allenai/molmoweb-data
- Colección MolmoWeb 2: https://huggingface.co/collections/allenai/molmoweb2
- Demo: https://molmoweb.allen.ai/
- Blog de anuncio: https://allenai.org/blog/molmoweb
- Blog de MolmoWeb 2: https://allenai.org/blog/molmoweb2
- Tech report / paper: https://allenai.org/papers/molmoweb
- arXiv del paper: https://arxiv.org/abs/2604.08516
- arXiv de la arquitectura Molmo2: https://arxiv.org/abs/2601.10611
- Repositorio de evaluaciones: https://github.com/allenai/molmoweb
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base SigLIP 2: https://huggingface.co/google/siglip-so400m-patch14-384
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
