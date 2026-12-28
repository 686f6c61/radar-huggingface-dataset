# GuoruiSong/posedllm-inference

## Resumen

PoseDLLM es un modelo de lenguaje de difusión (diffusion language model) orientado a tareas de pose humana 3D condicionada por texto e imagen, publicado por GuoruiSong. A diferencia de los LLM autorregresivos convencionales, genera las 72 componentes del vector de pose SMPL (ángulos axis-angle en radianes) mediante un proceso de difusión, lo que le permite refinar geométricamente la pose tras una primera aproximación semántica.

El repositorio `GuoruiSong/posedllm-inference` es la release de inferencia: incluye `combined.safetensors` con los pesos, configuración, tokenizador, configuración del codificador de imagen y el código `infer.py` que expone nueve tareas (generación texto-pose, edición de pose por texto, edición por partes, estimación desde imagen, edición imagen+texto, descripción de pose y diferencia entre poses). El tamaño del repositorio es de 17,3 GB, lo que indica un modelo de varios miles de millones de parámetros con pesos en precisión alta, aunque la model card no explicita el recuento.

Su relevancia radica en unir razonamiento semántico (comprensión del texto o la imagen) con refinamiento geométrico (salida estructurada SMPL) dentro de un mismo modelo de difusión, y en ofrecer edición parcial y condicionada por imagen en una única release de inferencia con licencia Apache 2.0, según la cita asociada a ICLR 2027.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion language model con codificador de imagen; detalles internos (backbone, número de capas) no disponibles |
| Parámetros totales | no disponible (repo de 17,3 GB con `combined.safetensors`) |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `combined.safetensors`; el autor no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el texto de entrada está en inglés en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`combined.safetensors`) |

Requisitos declarados por el autor: Python 3.12, PyTorch 2.6 o superior con CUDA y GPU NVIDIA con al menos 40 GB de memoria.

## Arquitectura y entrenamiento

PoseDLLM se plantea como un *diffusion language model* multimodal: procesa texto e imagen y genera secuencias discretas correspondientes a la pose SMPL (72 valores axis-angle). El repositorio incluye además la configuración de un codificador de imagen, lo que confirma el soporte de entradas visuales para las tareas `estimate`, `fix-image`, `human-image` y `part-image`. El título de la cita (`Bridging Semantic Reasoning and Geometric Refinement with Diffusion Language Models for Multimodal 3D Human Pose`) sugiere que el modelo separa o combina dos fases: razonamiento semántico sobre la instrucción y refinamiento geométrico de la pose resultante.

La inferencia expone un parámetro `--mode` con dos valores, `fast` y `remask`, coherente con esquemas de decodificación de modelos de difusión de lenguaje en los que se remascara parcialmente la salida para iterar sobre posiciones dudosas. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni detalles de las capas del backbone; la model card no los documenta.

## Capacidades

- Generación de pose 3D desde texto (`generate`): produce 72 valores SMPL axis-angle en radianes.
- Edición de pose guiada por texto (`fix-smpl`): modifica una pose de entrada según una instrucción.
- Edición parcial de partes del cuerpo (`part-smpl`): permite reescribir solo regiones seleccionadas de la pose.
- Estimación de pose desde imagen (`estimate`): reconstruye la pose a partir de una imagen local.
- Edición condicionada por imagen y texto (`fix-image`).
- Instrucciones sobre una persona en una imagen (`human-image`).
- Edición de partes del cuerpo usando una imagen (`part-image`).
- Descripción textual de una pose (`caption`).
- Descripción de la diferencia entre dos poses (`difference`).
- Dos modos de decodificación de difusión: `fast` y `remask`.
- Soporte de tool calling, agentes o modo de razonamiento explícito: no documentado; no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de poses para animación y previsualización: a partir de una descripción textual ("una persona de pie con ambos brazos extendidos horizontalmente") el modelo produce directamente el vector SMPL de 72 valores, listo para alimentar un motor de renderizado o un pipeline de rigging.
- Retargeting y corrección de capturas de movimiento: usando `fix-smpl` sobre una pose capturada por sensores o vídeo, se aplican correcciones semánticas (por ejemplo, "brazos relajados") sin rehacer la captura completa.
- Edición selectiva por partes del cuerpo: con `part-smpl` o `part-image` se modifica únicamente una extremidad o el torso, lo que resulta útil en herramientas de diseño de poses donde el resto del cuerpo debe permanecer fijo.
- Estimación de pose 3D desde imagen única: el modo `estimate` convierte una fotografía en una pose SMPL, aplicable a reconstrucción de personajes o análisis biomecánico básico.
- Generación automática de descripciones de pose para anotación de datasets: `caption` y `difference` permiten etiquetar poses existentes o comparar pares de poses en lenguaje natural, acelerando la curación de conjuntos de datos de movimiento.
- Asistente conversacional de edición de pose dentro de una herramienta 3D: `human-image` y `fix-image` habilitan flujos en los que el usuario aporta una imagen de referencia y una instrucción textual, y el sistema devuelve la pose corregida.
- Evaluación de coherencia semántica en pipelines de generación de movimiento: usando `difference` y `caption` como verificadores automáticos de que una pose generada cumple la instrucción original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de pose (MPJPE, PA-MPJPE u otras).

## Requisitos de hardware

- VRAM: el autor indica un mínimo de 40 GB en GPU NVIDIA, lo que corresponde a cargar `combined.safetensors` (repo de 17,3 GB) junto con el codificador de imagen y los buffers de inferencia.
- GPU recomendadas: A100 40 GB o 80 GB, H100, o GPUs profesionales con 40 GB o más (A6000, L40S).
- GPU de consumo: no cabe en RTX 4090 (24 GB) con los requisitos declarados; no se documentan cuantizaciones que permitan reducir el consumo.
- Opciones de despliegue: el autor proporciona `infer.py` con PyTorch 2.6+ y CUDA; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors más la naturaleza de difusión dificultan su uso directo en esos motores sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| PoseDLLM (este) | Diffusion language model multimodal (texto+imagen) | 72 valores SMPL axis-angle | Apache 2.0 | Hugging Face (GuoruiSong/posedllm-inference) |
| Alternativas de estimación de pose 3D desde imagen (p. ej. HMR/HMR2) | Regresión directa desde imagen | Parámetros SMPL | Varía (habitualmente research-only) | Código y pesos públicos |
| Alternativas texto-a-pose (p. ej. MDM, MotionDiffuse) | Difusión sobre parámetros de movimiento | Secuencias de pose | Varía | Repositorios de investigación |

Nota: la información proporcionada no incluye datos cuantitativos ni referencias verificadas de estos modelos comparables; los nombres se citan únicamente como categorías de referencia y cualquier comparación numérica requeriría consultar sus respectivas publicaciones. No disponible a nivel de parámetros, contexto y rendimiento comparado.

## Limitaciones y advertencias

- El alcance es exclusivamente pose humana 3D en formato SMPL; el modelo no es un LLM de propósito general y no debe evaluarse como tal pese a la etiqueta `text-generation`.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre el rendimiento con instrucciones en idiomas distintos del inglés.
- Riesgo de alucinación semántica y geométrica: la salida es un vector continuo de 72 valores; poses físicamente imposibles o inconsistentes con la instrucción son posibles y no se documentan mecanismos de validación.
- Los requisitos de 40 GB de VRAM limitan el uso a infraestructura profesional; no hay cuantizaciones publicadas.
- Aunque la licencia es Apache 2.0, no se documentan restricciones adicionales sobre los datos de entrenamiento ni sobre el uso comercial de las poses generadas.
- El repositorio es una release de inferencia con 92 descargas y 0 likes; no hay evidencia pública de validación en producción ni de mantenimiento continuado.
- La cita asociada referencia ICLR 2027, por lo que el trabajo puede encontrarse en fase de revisión o prepublicación; los resultados de benchmarks aún no están publicados.
- El parámetro `--mode` (`fast`/`remask`) no viene acompañado de documentación sobre su impacto en calidad frente a latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GuoruiSong/posedllm-inference
- Repositorio de código: no disponible (no se enlaza un repositorio independiente en la información proporcionada)
- Paper: no disponible (se cita "Bridging Semantic Reasoning and Geometric Refinement with Diffusion Language Models for Multimodal 3D Human Pose", ICLR 2027, sin enlace)
- Demo: no disponible
