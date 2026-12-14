# MedMLX/sam3-interactive

## Resumen

MedMLX/sam3-interactive es un repositorio de pesos en formato MLX (Apple Silicon) que contiene unicamente la cabeza interactiva de segmentacion por prompts de SAM 3, el modelo de segmentacion de imagenes desarrollado por el equipo Segment Anything de Meta AI. No se trata de un modelo nuevo ni reentrenado: es una conversion de los tensores del prompt encoder, el mask decoder y el `no_mem_embed` del tracker de `sam3.pt` original, renombrados segun la convencion de `inst_interactive_predictor.model.*` y adaptados al layout channels-last de las convoluciones en MLX.

El objetivo del repositorio es habilitar la segmentacion interactiva estilo SAM 1 (prompts de punto, caja y mascara) sobre Apple Silicon, complementando los pesos de imagen de `mlx-community/sam3-image`, que no incluyen esta cabeza. El autor, MedMLX, esta orientado a imagen medica en dispositivo, y la model card muestra ejemplos de mascaras de higado y rinon sobre TC abdominal.

Los pesos son float32 nativos y suman 4.221.841 parametros, correspondientes solo a la cabeza interactiva, no al modelo completo de SAM 3. La licencia es la SAM License, derivada de los SAM Materials de Meta, y el uso declarado es exclusivamente de investigacion y educacion, con revision humana obligatoria de las salidas. La validacion publicada es una comprobacion de conversion, no una validacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza interactiva de SAM 3 (prompt encoder, mask decoder y `no_mem_embed` del tracker) convertida a MLX |
| Parametros totales | 4.221.841 (solo la cabeza interactiva; el modelo completo SAM 3 no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | float32 nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de segmentacion de imagen, sin interfaz de lenguaje) |
| Licencia | SAM License (license_name: sam-license, license: other) |
| Formato de pesos | safetensors en MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: convierte los tensores de la cabeza interactiva de SAM 3 desde el checkpoint `sam3.pt` de `facebook/sam3` (commit `3c879f39826c281e95690f02c7821c4de09afae7`). La conversion renombra los tensores a `inst_interactive_predictor.model.*`, igual que hace el builder de imagen de upstream, y reordena los kernels de convolucion al layout channels-last de MLX. Los pesos se mantienen en float32 y no han sido reentrenados.

La arquitectura subyacente corresponde a SAM 3, un modelo de segmentacion promptable de Meta AI que combina un codificador de imagen con un prompt encoder y un mask decoder para producir mascaras a partir de puntos, cajas o mascaras de entrada. Este repositorio solo cubre la parte interactiva; el codificador de imagen se obtiene de `mlx-community/sam3-image`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que no se aportan datos del entrenamiento original.

## Capacidades

- Segmentacion interactiva de imagenes con prompts de punto, caja y mascara, al estilo SAM 1.
- Prediccion de mascaras junto con puntuaciones de IoU estimado.
- Combinacion de prompts de punto y caja en una misma inferencia.
- Ejecucion nativa en Apple Silicon mediante MLX, con pesos float32.
- Integracion con la libreria `sam3-mlx` (version >= 0.4.2) mediante `build_sam3_image_model(enable_inst_interactivity=True)`.
- Uso previsto en imagen medica (la model card muestra higado y rinon en TC abdominal), aunque sin validacion clinica.
- Soporte de tool calling, agentes, razonamiento multi-paso, texto, codigo, matematicas, vision general, audio o modo thinking: no disponible (es una cabeza de segmentacion, no un modelo de lenguaje).

## Casos de uso

- Anotacion asistida de imagenes medicas: un radiologo coloca un punto o una caja sobre una estructura (por ejemplo, higado o rinon en TC) y el modelo devuelve una mascara candidata que el especialista revisa y corrige, acelerando el etiquetado de datasets.
- Prototipado de herramientas de segmentacion en local sobre Mac: investigadores pueden construir demos interactivas con MLX sin depender de GPU NVIDIA ni de servicios en la nube, usando `sam3-mlx` y los pesos de `mlx-community/sam3-image` junto con esta cabeza.
- Preprocesado en pipelines de investigacion de imagen medica: generar mascaras iniciales de organos o lesiones para posteriores analisis cuantitativos, siempre con revision humana dado que la precision en imagen medica no esta establecida.
- Educacion y docencia: ilustrar el funcionamiento de la segmentacion promptable y comparar la implementacion MLX con la de PyTorch sobre las mismas caracteristicas de imagen.
- Evaluacion de portabilidad MLX: verificar la equivalencia numerica entre la implementacion MLX y la de referencia en PyTorch (la model card reporta logits de baja resolucion dentro de 3e-4 y mascaras con diferencia maxima de un pixel).
- Segmentacion interactiva en flujos de edicion de imagen no medica: seleccionar objetos con clics o cajas para tareas de recorte y edicion, aprovechando la naturaleza generica de SAM 3.
- Investigacion sobre prompts combinados: estudiar el comportamiento de la cabeza con prompts de punto y caja simultaneos en distintos dominios de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es una comprobacion de conversion: en tres imagenes medicas con prompts de punto, caja y combinados, la cabeza MLX y el SAM 3 de PyTorch upstream (commit `2814fa6`), con las mismas caracteristicas de imagen, produjeron las mismas puntuaciones de IoU predichas, logits de baja resolucion dentro de 3e-4 y mascaras con una diferencia maxima de un pixel. El autor indica explicitamente que esto no constituye una validacion clinica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la cabeza interactiva tiene 4.221.841 parametros en float32 (aproximadamente 17 MB), pero el codificador de imagen de SAM 3, necesario para la inferencia completa, se obtiene por separado y su huella no se detalla en la informacion.
- GPU recomendadas: el modelo esta disenado para Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en el sentido de que esta pensado para Mac con Apple Silicon; no se especifican modelos concretos de chip ni memoria unificada requerida.
- Opciones de despliegue: libreria `sam3-mlx` (>= 0.4.2) instalada con `uv`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/sam3-interactive | 4.221.841 (solo cabeza interactiva) | no aplica | Segmentacion interactiva por prompts (MLX) | SAM License | Hugging Face, MLX |
| facebook/sam3 | no disponible | no aplica | Segmentacion promptable completa (PyTorch) | SAM License | Hugging Face, GitHub |
| mlx-community/sam3-image | no disponible | no aplica | Pesos de imagen SAM 3 en MLX, sin cabeza interactiva | no disponible | Hugging Face, MLX |

La comparativa se limita a las variantes de SAM 3 citadas en la model card; no se aportan datos de rendimiento que permitan comparar con otros modelos de segmentacion.

## Limitaciones y advertencias

- No es un modelo completo: solo contiene la cabeza interactiva; requiere los pesos de imagen de `mlx-community/sam3-image` para funcionar.
- La precision de SAM 3 en imagenes medicas no esta establecida; el autor declara uso exclusivamente de investigacion y educacion, con revision humana obligatoria.
- La validacion publicada es una comprobacion de conversion numerica, no una evaluacion de calidad clinica ni de segmentacion.
- Licencia SAM License: publicaciones que usen los pesos deben reconocer SAM; conviene revisar el texto de `LICENSE` para condiciones de uso comercial, que no se detallan en la informacion disponible.
- Riesgo de alucinacion o mascaras incorrectas: no se documentan tasas de error; las salidas deben revisarse.
- Sin soporte de texto, codigo, tool calling ni agentes; no es un modelo de lenguaje.
- Dependencia de Apple Silicon y MLX; no hay pesos para CUDA ni otras plataformas en este repositorio.
- El repositorio no esta afiliado a Meta y no ha sido reentrenado; cualquier mejora o sesgo proviene del SAM 3 original.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/sam3-interactive
- Repositorio GitHub de sam3-mlx: https://github.com/MedMLX/sam3-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/sam3-mlx/
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- DOI del paper: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original de SAM 3: https://github.com/facebookresearch/sam3
- Pesos originales de SAM 3: https://huggingface.co/facebook/sam3/tree/3c879f39826c281e95690f02c7821c4de09afae7
- Pesos de imagen SAM 3 en MLX: https://huggingface.co/mlx-community/sam3-image
- Ficheros del repositorio: https://huggingface.co/MedMLX/sam3-interactive/tree/main
