# khuhm/Grounder

## Resumen

Grounder es un modelo de segmentación 3D de tomografías computarizadas (TC) condicionado por texto, desarrollado por el usuario khuhm para la tarea ReXGroundingCT. El modelo recibe un volumen de TC preprocesado junto con un embedding de 2.560 dimensiones que representa una descripción textual de hallazgo radiológico (por ejemplo, una lesión o una estructura anatómica concreta) y predice una máscara binaria 3D por cada hallazgo. Se trata, por tanto, de un modelo de *grounding* visual: traduce lenguaje clínico a una localización espacial precisa dentro del volumen.

La arquitectura es un encoder-decoder 3D residual con condicionamiento textual FiLM (Feature-wise Linear Modulation) residual en las etapas del decoder. La generación de candidatos de hallazgos queda fuera del modelo: el texto debe suministrarse externamente y embeberse con `Qwen/Qwen3-Embedding-4B`, lo que convierte a Grounder en el componente de segmentación de un pipeline más amplio.

El repositorio publica un único checkpoint representativo orientado a inferencia (0,6 GB, PyTorch). Es un modelo de nicho, con cero descargas y cero likes en el momento de redactar esta ficha, y sin resultados de benchmarks publicados en la información disponible. Su relevancia radica en abordar la segmentación 3D guiada por lenguaje en imagen médica, un área donde la mayoría de los modelos abiertos se limitan a imágenes 2D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder 3D residual con condicionamiento textual FiLM residual en el decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada = volumen TC + embedding de 2.560 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las descripciones de hallazgos se embeben con Qwen3-Embedding-4B) |
| Licencia | MIT (ficheros y pesos del proyecto; dependencias de terceros con sus propias licencias) |
| Formato de pesos | PyTorch (`.pth`, contiene solo `model_state_dict`); configuracion en `config.json` |

## Arquitectura y entrenamiento

Grounder es un encoder-decoder 3D completamente convolucional de tipo residual. El encoder procesa el volumen de TC preprocesado y el decoder reconstruye la máscara a resolución de parche. El condicionamiento textual se inyecta mediante capas FiLM residuales en las etapas del decoder: el embedding de 2.560 dimensiones de la descripción del hallazgo modula las activaciones de forma afín (escala y desplazamiento), lo que permite que la misma red genere máscaras distintas según el texto de entrada.

El modelo no incluye el módulo de generación de candidatos ni el codificador de texto: ambos son externos. El texto debe embeberse con `Qwen/Qwen3-Embedding-4B` siguiendo el flujo descrito en el repositorio de código. La inferencia a volumen completo con el tamaño de parche publicado está pensada para GPU CUDA de alta memoria; una comprobación en CPU solo valida la compatibilidad del checkpoint, no reproduce el rendimiento. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF/DPO (no aplicables en este dominio, pero no confirmadas).

## Capacidades

- Segmentación 3D de hallazgos en TC guiada por descripción textual: una máscara binaria por hallazgo.
- Condicionamiento por texto mediante embeddings de 2.560 dimensiones (Qwen3-Embedding-4B).
- Procesamiento de volúmenes de TC preprocesados completos mediante inferencia por parches.
- Salida de máscaras binarias 3D alineadas con el volumen de entrada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.
- No procesa audio ni vídeo; su modalidad es imagen médica 3D (TC).
- Capacidades multilingües: no disponibles explícitamente; dependen del codificador de texto externo.

## Casos de uso

- Localización automática de lesiones descritas en informes radiológicos: dado un hallazgo redactado por el radiólogo, el modelo devuelve la máscara 3D de la lesión, lo que permite cuantificar volumen y extensión de forma objetiva.
- Seguimiento longitudinal de nódulos o masas: al segmentar el mismo hallazgo en TC de distintas fechas, se pueden medir cambios de volumen con precisión subvóxel para evaluar respuesta a tratamiento.
- Preetiquetado para anotación radiológica: el modelo genera máscaras candidatas que el especialista revisa y corrige, reduciendo el tiempo de anotación en datasets de imagen médica.
- Planificación quirúrgica y radioterapia: la segmentación guiada por texto de estructuras descritas en el informe facilita la delimitación de volúmenes de interés antes de la intervención.
- Investigación en imagen médica: permite construir cohortes etiquetadas a partir de descripciones textuales existentes en los informes, sin anotación manual exhaustiva.
- Evaluación de pipelines de grounding: sirve como componente de segmentación en sistemas que generan candidatos de hallazgos y necesitan una etapa de localización 3D verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica que la inferencia a volumen completo con el tamaño de parche publicado requiere una GPU CUDA de alta memoria.
- GPU recomendadas: GPU CUDA de alta memoria (el autor no especifica modelos concretos); A100 o H100 son las opciones razonables para volúmenes completos, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: no confirmado; la comprobación en CPU solo valida compatibilidad del checkpoint, no la inferencia completa.
- Opciones de despliegue: PyTorch con el flujo de inferencia del repositorio `khuhm/Grounder` (preprocesado, extracción de embeddings, cargador estricto e inferencia de un solo modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación 3D de TC condicionada por texto.

## Limitaciones y advertencias

- El modelo no genera candidatos de hallazgos: requiere que el texto se suministre externamente y se embeba con `Qwen/Qwen3-Embedding-4B`.
- Solo se publica un checkpoint representativo; no se garantiza que sea el mejor ni el definitivo.
- Sin benchmarks publicados: no se puede evaluar su calidad frente a alternativas.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de uso en producción.
- La inferencia a volumen completo exige GPU de alta memoria; el flujo en CPU no reproduce el rendimiento.
- Riesgo de alucinación de máscaras: al ser un modelo de segmentación, puede producir regiones espurias o falsos negativos en hallazgos ambiguos.
- Sesgos potenciales derivados del dataset de entrenamiento (no documentado en la información disponible): posible infrarrepresentación de patologías raras o de determinadas poblaciones.
- Licencia MIT para ficheros y pesos del proyecto, pero las dependencias de terceros (Qwen, datasets) conservan sus propias licencias y términos, que deben revisarse antes de uso comercial.
- No es un dispositivo médico: no se documenta validación clínica ni regulatoria; no debe usarse para diagnóstico sin supervisión especializada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khuhm/Grounder
- Repositorio de código e instrucciones de inferencia: https://github.com/khuhm/Grounder#checkpoint-download-and-inference
- Codificador de texto externo: https://huggingface.co/Qwen/Qwen3-Embedding-4B
