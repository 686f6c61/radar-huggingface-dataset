# haiping/SAM3.1-velox

## Resumen

SAM3.1-velox es una conversión del modelo de segmentación Segment Anything Model 3.1 (SAM 3.1) de Meta, publicada por el usuario haiping para su uso con el motor de inferencia velox-inferer. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de los pesos de facebook/sam3.1 adaptados al formato de artefacto `.vi` que consume velox-inferer. Concretamente, el paquete contiene únicamente la ruta de prompt por punto del modelo: el codificador de imagen ViT, el cuello interactivo y el decodificador de máscaras, sin codificador de texto ni memoria de vídeo.

El modelo resuelve la tarea de segmentación guiada por un único punto de primer plano: dada una imagen y una coordenada, devuelve candidatos de máscara del objeto y su IoU predicha. Se distribuye en dos variantes de precisión, BF16 (0,93 GB) y NVFP4 (0,29 GB), lo que lo hace especialmente atractivo para despliegues con requisitos estrictos de memoria, como compartir proceso y contexto CUDA con un modelo de chat.

Su relevancia actual radica en la eficiencia: la variante NVFP4 procesa una petición en unos 85 ms en una RTX 5090 y ocupa aproximadamente 0,7 GB dentro del proceso de un modelo de chat, lo que permite añadir segmentación por punto a un asistente multimodal sin desplegar un servidor independiente. La licencia es la SAM License, que impone restricciones de uso que deben revisarse antes de cualquier explotación comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (codificador de imagen) + cuello interactivo + decodificador de mascaras; solo ruta de prompt por punto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | NVFP4 (capas lineales), BF16 |
| Idiomas soportados | no disponible (modelo de segmentacion de imagenes; sin codificador de texto) |
| Licencia | SAM License (licencia "other", con restricciones de uso en la seccion 1.b) |
| Formato de pesos | artefactos `.vi` de velox-inferer (`sam3.1-nvfp4.vi`, `sam3.1-bf16.vi`); convertidos desde `sam3.1_multiplex_fp16.safetensors` de Meta |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base facebook/sam3.1 de Meta, un transformer de visión para segmentación promptable. Esta conversión conserva tres componentes: el codificador de imagen ViT, el cuello interactivo y el decodificador de máscaras. Se han eliminado el codificador de texto y la memoria de vídeo, por lo que el artefacto solo admite la ruta de prompt por punto (una imagen más una coordenada de primer plano), no prompts de texto ni seguimiento de vídeo.

No se ha realizado entrenamiento adicional: los pesos se obtienen mediante la herramienta `velox import-sam3` a partir del checkpoint nativo de Meta en fp16, y después se convierten a BF16 o a NVFP4. La innovación técnica principal es la cuantización NVFP4 de las capas lineales, que reduce el peso a 0,29 GB manteniendo una fidelidad alta respecto a la referencia fp32 en PyTorch. El autor documenta que mantener capas individuales en BF16 no mejora el resultado, ya que el error de cuantización se distribuye por las 32 capas del ViT. No se dispone de información sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO.

## Capacidades

- Segmentación de imágenes guiada por un único punto de primer plano (coordenada x, y en fracciones de la imagen).
- Generación de tres candidatos de máscara (multimask) con su IoU predicha.
- Selección automática del candidato con mayor IoU entre los que cubren entre el 0,3 % y el 60 % del encuadre.
- Devolución del contorno de la región más grande de la máscara elegida, en fracciones de la imagen.
- Servicio HTTP con el endpoint `POST /segment_measure` y verificación de estado mediante `GET /health` (campo `sam3_point`).
- Ejecución compartiendo proceso y contexto CUDA con un modelo de chat, o como servidor independiente con `velox serve-sam3`.
- No soporta prompts de texto, tool calling, razonamiento multi-paso ni capacidades de audio o vídeo en esta conversión.

## Casos de uso

- Edición fotográfica asistida por clic: el usuario marca un punto sobre un objeto y el modelo devuelve su contorno para recortar, sustituir fondo o aplicar ajustes locales, gracias a la respuesta en unos 85 ms por petición.
- Herramientas de anotación y etiquetado de datasets: integrado en un pipeline de etiquetado, permite generar máscaras iniciales por punto que un humano revisa, reduciendo el coste de crear datasets de segmentación.
- Asistentes multimodales con selección de objetos: al compartir proceso con un modelo de chat, el asistente puede pedir al usuario que señale un punto y responder con información sobre el objeto segmentado o su área relativa.
- Análisis de imágenes médicas o de laboratorio (con validación previa): la segmentación por punto sirve para aislar regiones de interés y medir áreas relativas, usando el campo `area` de la respuesta.
- Automatización de inspección visual: en líneas de control de calidad, un punto fijo por plantilla permite extraer el contorno de la pieza y comparar su área o forma entre imágenes.
- Prototipado rápido de aplicaciones de visión: el despliegue ligero (0,7 GB compartiendo proceso) permite añadir segmentación a demos y MVPs sin infraestructura GPU dedicada.
- Segmentación interactiva en herramientas de diseño: integración en editores gráficos para seleccionar regiones por clic con contornos devueltos en coordenadas normalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de segmentación. El autor sí documenta métricas de fidelidad frente a la referencia fp32 en PyTorch:

| Variante | Metrica | Resultado |
|---|---|---|
| BF16 | Coseno por etapa | ≥ 0,9992 |
| BF16 | Coincidencia de pixeles de mascara | ≥ 99,86 % |
| NVFP4 | Coseno de salida del ViT | 0,964 |
| NVFP4 | Coincidencia de pixeles (tres salidas multimask) | 99,3–99,9 % |
| NVFP4 | IoU mediana de contornos vs. BF16 (60 puntos, 20 fotos de cocina) | 0,97 |
| NVFP4 | Latencia por peticion (RTX 5090) | ~85 ms (ViT 50 ms, cuello 6 ms, decodificador 15 ms, mas pre/postproceso) |

## Requisitos de hardware

- VRAM para pesos: 0,30 GB en NVFP4 y 0,93 GB en BF16.
- Memoria total compartiendo proceso con un modelo de chat: aproximadamente 0,7 GB (pesos, workspace y kernels).
- Memoria total en proceso independiente: aproximadamente 1,4 GB, por el contexto CUDA propio.
- GPU recomendada según las mediciones del autor: RTX 5090 (Blackwell), necesaria para aprovechar NVFP4 de forma nativa.
- Cabe en GPU de consumo con suficiente memoria; la variante BF16 es la opción para hardware sin soporte de NVFP4.
- Despliegue mediante velox-inferer: `velox serve --sam3-artifact` junto a un modelo de chat o `velox serve-sam3` en solitario (puerto 8021 en el ejemplo).
- Latencia estimada: unos 85 ms por petición con NVFP4 en RTX 5090; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM3.1-velox (esta ficha) | Segmentacion por punto, ViT + decodificador | no disponible | Imagen + punto | SAM License | Hugging Face (haiping/SAM3.1-velox) |
| facebook/sam3.1 | Segmentacion promptable completo (texto, punto, video) | no disponible | Imagen/video + prompts | SAM License | Hugging Face (Meta) |
| SAM 2 (Meta) | Segmentacion promptable con memoria de video | no disponible | Imagen/video + prompts | Apache 2.0 / SAM License según version | Hugging Face (Meta) |

La comparativa cuantitativa con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo admite la ruta de prompt por punto: no hay codificador de texto ni memoria de vídeo, por lo que no acepta prompts textuales ni seguimiento temporal.
- La variante NVFP4 presenta diferencias frente a BF16 en puntos de baja confianza (IoU predicha < 0,5), donde puede elegir un candidato distinto; la IoU mediana de contornos es 0,97.
- La selección automática del candidato descarta máscaras que cubren menos del 0,3 % o más del 60 % del encuadre, lo que puede fallar en objetos muy pequeños o muy grandes.
- Riesgo de segmentación incorrecta en imágenes ambiguas o con objetos solapados; no se documentan sesgos específicos.
- La SAM License incluye restricciones de uso en la sección 1.b que deben revisarse antes de cualquier uso comercial o redistribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; conviene validar la reproducibilidad de la conversión en el entorno propio.
- Depende del motor velox-inferer y de su formato `.vi`; no es directamente cargable en vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haiping/SAM3.1-velox
- Modelo base: https://huggingface.co/facebook/sam3.1
- Repositorio de velox-inferer: https://github.com/Oceania2018/velox-inferer
- Licencia SAM incluida en el repositorio: https://huggingface.co/haiping/SAM3.1-velox/blob/main/LICENSE
