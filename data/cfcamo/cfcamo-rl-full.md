# cfcamo/cfcamo-rl-full

## Resumen

CFCamo-4B es un modelo vision-lenguaje especializado en deteccion de objetos camuflados (camouflaged object detection, COD) con capacidad explicita de abstenerse cuando no hay objeto camuflado en la imagen. Lo desarrolla el autor cfcamo (Suhang Li, Osamu Yoshie y Yuya Ieiri, segun la citacion del paper) y se construye como un fine-tuning completo de Qwen/Qwen3-VL-4B-Instruct mediante Counterfactual Sequence Policy Optimization (CSPO) con una recompensa contrafactual pareada (CPR). El resultado es un checkpoint de aproximadamente 4.830 millones de parametros (4,83 B) publicado en safetensors bajo licencia Apache 2.0.

El problema que aborda es doble: por un lado, localizar objetos que se mimetizan con el fondo (animales, personas o artefactos con texturas similares al entorno); por otro, evitar el falso positivo sistematico que sufren los detectores tradicionales cuando el objeto no esta presente. Para ello el modelo genera una cadena de razonamiento breve en etiquetas think y despues emite una caja delimitadora normalizada en el rango [0, 1000] o la etiqueta de absteccion `<no_camouflage/>`.

Es relevante ahora porque combina un backbone VLM moderno (Qwen3-VL) con un esquema de RL disenado especificamente para el par detectar/abstenerse, y porque publica junto al modelo el benchmark CF-COD y la receta de entrenamiento. La ventana de contexto del modelo base no se detalla en la informacion disponible; el autor no la especifica en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL, familia qwen3_vl) |
| Parametros totales | 4.826.771.968 (4,83 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal que procesa imagen y texto conjuntamente y que en este checkpoint se ha sometido a un fine-tuning completo (no LoRA ni adaptadores). El pipeline declarado es image-text-to-text y la libreria de referencia es transformers, con la clase `AutoModelForImageTextToText` y `AutoProcessor`. La salida se estructura en dos fases: un bloque de razonamiento en etiquetas think y una respuesta final restringida a tres formatos (caja unica, lista de cajas o absteccion).

El entrenamiento tiene dos etapas segun la model card. Primero un cold-start SFT con 1000 filas pareadas (500 de deteccion y 500 de absteccion) a learning rate 2e-5. Despues, RL con CSPO y la recompensa contrafactual CPR sobre un conjunto de 4040 imagenes pareadas, usando 4 GPU A800 en fine-tuning completo y guardando el checkpoint en el paso 126 con epsilon=0,5. La innovacion central es el esquema contrafactual: el modelo se optimiza no solo para acertar la caja cuando el objeto existe, sino para reconocer la version contrafactual de la misma escena en la que el objeto ha sido eliminado y abstenerse. El paper asociado es "CFCamo: A Counterfactual Detect-or-Abstain Framework for Camouflaged Object Detection", publicado en IEEE Transactions on Multimedia (2026).

## Capacidades

- Deteccion de objetos camuflados en imagenes naturales, con salida de cajas delimitadoras normalizadas en el espacio [0, 1000].
- Deteccion multi-objeto: puede devolver una lista de cajas dentro de una sola etiqueta bbox.
- Absteccion explicita: emite `<no_camouflage/>` cuando no hay objeto camuflado, comportamiento entrenado de forma contrafactual.
- Razonamiento visual breve en etiquetas think antes de la respuesta (texturas de escena, anomalias visuales, integracion del objeto con el fondo).
- Comprension imagen-texto heredada del backbone Qwen3-VL-4B-Instruct (descripcion de escenas, respuesta a preguntas visuales), aunque el fine-tuning esta orientado a COD.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo language de la model card.

## Casos de uso

- Busqueda y rescate: localizar personas camufladas en vegetacion densa o escombros; el modelo razona sobre texturas y anomalias y devuelve coordenadas normalizadas faciles de mapear a la imagen original.
- Vigilancia de fauna y conservacion: deteccion de animales mimetizados en fotografias de campo, con la ventaja de que la absteccion reduce falsos positivos en imagenes sin ejemplares.
- Inspeccion industrial y control de calidad: encontrar defectos o piezas que se confunden con el fondo de la imagen; la salida estructurada permite integrarla en un pipeline automatizado.
- Analisis de imagenes medicas o microscopicas: localizacion de estructuras poco contrastadas (siempre que se valide fuera de dominio, ya que el entrenamiento es sobre imagenes naturales).
- Automatizacion de anotacion de datasets COD: el modelo puede pre-etiquetar cajas y marcar imagenes negativas, acelerando el etiquetado humano con la garantia de absteccion entrenada.
- Sistemas de alerta con moderacion de falsos positivos: en escenarios donde una deteccion erronea tiene coste alto, la capacidad de decir "no hay objeto" es tan valiosa como la deteccion.
- Evaluacion comparativa de detectores: sirve como referencia en el benchmark CF-COD publicado junto al modelo, con script de evaluacion reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (IEEE TMM 2026, DOI 10.1109/TMM.2026.3761066; arXiv 2606.11231) y al repositorio de codigo para reproducir las cifras sobre el benchmark CF-COD, pero no incluye tablas de resultados en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 9,7 GB solo para pesos, mas overhead de activaciones y cache; en la practica se recomienda 16-24 GB para inferencia comoda con imagenes de resolucion alta.
- En cuantizacion de 8 bits cabria en GPUs de 12-16 GB; en 4 bits, en torno a 6-8 GB (no hay variantes GGUF publicadas por el autor, habria que generarlas).
- GPUs recomendadas: A100 40/80 GB o A800 para entrenamiento (el autor uso 4x A800); para inferencia, RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB) o L4 (24 GB) son suficientes en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB con margen ajustado) y modelos con 16 GB o mas en bf16; en 12 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (ruta oficial documentada), y por compatibilidad con el formato safetensors y el tag endpoints_compatible, tambien vLLM o TGI si la version soporta qwen3_vl; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CFCamo-4B (este) | 4,83 B | no disponible | COD con absteccion contrafactual | Apache 2.0 | Hugging Face (26 descargas) |
| Qwen/Qwen3-VL-4B-Instruct | ~4 B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Detectores COD clasicos (p. ej. SINet, PFNet) | no disponible | no aplica | Segmentacion COD sin absteccion | variable | repos academicos |
| VLMs generalistas de 4-8 B (p. ej. LLaVA, InternVL) | 4-8 B | no disponible | Vision-lenguaje general | variable | Hugging Face |

La comparacion cuantitativa de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada; el autor remite al benchmark CF-COD y al paper para las cifras.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre imagenes naturales con objetos camuflados; el rendimiento fuera de ese dominio (medico, satelital, industrial) no esta validado.
- Idioma: la model card declara solo ingles; el razonamiento y las respuestas en otros idiomas pueden degradarse.
- Riesgo de alucinacion de cajas: a pesar del entrenamiento de absteccion, puede inventar coordenadas o detectar objetos inexistentes en escenas ambiguas.
- Sensibilidad al formato: el modelo espera estrictamente el system prompt y el esquema de etiquetas documentado; variaciones pueden romper el parseo de la salida.
- Coordenadas normalizadas a [0, 1000]: hay que reescalar a las dimensiones reales de la imagen antes de usar las cajas.
- Comunidad muy pequena (26 descargas, 0 likes en el momento de la consulta): poca validacion independiente y riesgo de que el checkpoint no se mantenga.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL y del dataset CF-COD por separado.
- No hay variantes cuantizadas oficiales ni benchmarks publicados en la model card, lo que dificulta estimar el rendimiento en produccion sin reproducir la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfcamo/cfcamo-rl-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper (DOI IEEE TMM): https://doi.org/10.1109/TMM.2026.3761066
- Paper (arXiv): https://arxiv.org/abs/2606.11231
- Codigo y receta de entrenamiento: https://github.com/suhang2000/CFCamo
- Dataset y benchmark CF-COD: https://huggingface.co/datasets/cfcamo/CF-COD
