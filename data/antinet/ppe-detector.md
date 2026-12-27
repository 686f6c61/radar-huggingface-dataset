# Antinet/ppe-detector

## Resumen
Antinet/ppe-detector es un detector de objetos basado en RT-DETRv2-R18 (backbone ResNet-18) afinado por Antinet sobre 647 fotografías reales para localizar personas, cascos y chalecos de alta visibilidad. Resuelve una tarea acotada de visión por computador orientada a seguridad industrial: devolver cajas delimitadoras en píxeles con etiquetas y puntuaciones de confianza.

El modelo es un fine-tune ligero (20.110.848 parámetros, repositorio de unos 0,1 GB) del checkpoint preentrenado PekingU/rtdetr_v2_r18vd, distribuido en safetensors y compatible con Transformers mediante `RTDetrV2ForObjectDetection`. Su relevancia es práctica: ofrece un pipeline de detección en tiempo real (77 ms por imagen medida en un Apple M4) ejecutable en hardware modesto y sin necesidad de GPU de datacenter.

El autor lo etiqueta explícitamente como experimental: se validó sobre 54 fotografías que no se usaron ni en entrenamiento ni en selección de checkpoint, y no se ha probado en una obra real. Es una ayuda auxiliar para supervisión de seguridad, no un control único.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de detección en tiempo real DETR (RT-DETRv2) con backbone ResNet-18 |
| Parametros totales | 20.110.848 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto salvo consulta opcional) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura RT-DETRv2, un detector tipo DETR con codificador híbrido, predicción directa de conjuntos de cajas sin NMS y backbone ResNet-18 de variante detallada `r18vd`. Parte del checkpoint preentrenado PekingU/rtdetr_v2_r18vd y se afina en tres clases: persona, casco y chaleco de alta visibilidad. La salida son cajas en coordenadas de píxel (izquierda, arriba, derecha, abajo) con etiqueta y puntuación, configurable con un umbral de confianza (el ejemplo de la model card usa 0,5).

El conjunto de entrenamiento consta de 647 fotografías de entrenamiento y 87 de validación extraídas de Open Images, seleccionadas entre imágenes que personas habían confirmado que mostraban casco de obra, ropa de alta visibilidad o trabajador de la construcción (los identificadores están en `open_images_ids.json`). Las cajas propuestas se generaron con Grounding DINO tiny sobre vistas ampliadas de cada persona y después se filtraron y corrigieron mediante reglas y un asistente de IA (Claude); el propio autor advierte de que persisten errores en las anotaciones de entrenamiento. Open Images declara las imágenes como CC BY 2.0, pero Google no lo garantiza y el autor no ha verificado la página individual de cada fotografía. No hay datos publicados sobre número total de tokens, composición detallada de clases ni sobre el uso de RLHF o DPO; en detección de objetos esos conceptos no aplican del mismo modo.

## Capacidades
- Detección de objetos en imagen RGB con tres clases: persona, casco y chaleco de alta visibilidad.
- Predicción directa de conjuntos de cajas con puntuaciones de confianza y umbral configurable en el posprocesado.
- Definición taxonómica restrictiva: «helmet» incluye cascos rígidos de obra, escalada, bicicleta y bomberos, y excluye gorras, gorros, viseras policiales y sombreros; «vest» incluye chalecos de alta visibilidad y chaquetas reflectantes, y excluye chaquetones de bombero, chalecos salvavidas, camisetas lisas brillantes y impermeables sin bandas reflectantes.
- Inferencia rápida sobre CPU y Apple Silicon (77 ms por foto en un Apple M4 según el autor).
- Integración con el pipeline `object-detection` de Transformers y compatibilidad con endpoints.
- No incluye capacidades de texto, razonamiento, tool calling, agentes multilingües, visión generativa ni audio. No decide quién lleva o deja de llevar casco: solo informa de lo que detecta.

## Casos de uso
- Auditoría de fotografías de obra en backoffice: subir lotes de imágenes tomadas por supervisores y obtener recuentos de personas, cascos y chalecos para informes de cumplimiento. Adecuado por su coste bajo de cómputo y su salida estructurada de cajas y etiquetas.
- Revisión previa de imágenes de cámaras fijas antes de habilitar alertas en tiempo real: ejecutar el modelo en un subconjunto de fotos de las propias cámaras para evaluar falsos positivos y falsos negativos en condiciones reales (noche, polvo, humo, ángulos escarpados), tal como recomienda el autor.
- Asistencia a un operario de seguridad en planta: integrar el detector en un panel que marque personas detectadas sin casco ni chaleco para revisión humana posterior, nunca como control único.
- Filtrado y triaje documental: etiquetar automáticamente repositorios de imágenes industriales para separar las que muestran protección individual de las que no, antes de un análisis más costoso.
- Prototipos de análisis de imágenes de dominio público extraídas de Open Images o repositorios similares con licencia abierta, aprovechando que el modelo se entrenó con esa distribución.
- Validación académica de técnicas de anotación asistida: el propio autor documenta el uso de Grounding DINO tiny y de un asistente de IA para las etiquetas, lo que hace al modelo útil como referencia en estudios sobre calidad de etiquetado automático.

## Benchmarks y rendimiento
Evaluación del autor sobre 54 fotografías no usadas en entrenamiento ni en selección de checkpoint, con umbral de confianza 0,5 y solapamiento mínimo de mitad de la caja:

| Clase | Detectadas | Perdidas | Incorrectas | AP50 |
|---|---:|---:|---:|---:|
| Cascos | 93 de 101 | 8 | 14 | 0,908 |
| Chalecos | 67 de 76 | 9 | 11 | 0,899 |
| Personas | 193 de 203 | 10 | 13 | 0,981 |

El autor advierte de que estas cifras provienen de su propio código de evaluación, con un redimensionado ligeramente distinto que, en el ejemplo de Transformers de la model card, produce 13 en lugar de 14 cascos incorrectos con los mismos aciertos. Sobre las anotaciones previas a una corrección de errores claros del conjunto de test, el AP50 es de 0,890 para cascos y 0,899 para chalecos. Una versión anterior entrenada con 238 fotografías detectaba 52 de 76 chalecos con el mismo número de cascos encontrados y 20 incorrectos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 20,1 millones de parámetros en punto flotante de 32 bits, los pesos ocupan aproximadamente 80 MB, más los activaciones y el buffer de imagen.
- GPU recomendadas: no disponibles en la documentación del autor. Por tamaño, la inferencia cabe holgadamente en cualquier GPU consumidora de los últimos años (por ejemplo, RTX 3060, RTX 4090) e incluso en GPU integrada; el autor solo reporta tiempos en Apple M4.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no hay mediciones publicadas por modelo de GPU.
- Opciones de despliegue: `transformers` con `RTDetrV2ForObjectDetection` y `AutoImageProcessor` (código de ejemplo en la model card); el checkpoint es compatible con endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI, que además son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: 77 ms por fotografía en un Apple M4 según el autor; no se publican cifras de throughput ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrenamiento | Licencia | Observaciones |
|---|---|---|---|---|---|
| Antinet/ppe-detector | RT-DETRv2-R18 afinado | 20,1 M | 647 fotos de Open Images, 3 clases | Apache 2.0 | Experimental, no probado en obra real |
| PekingU/rtdetr_v2_r18vd | RT-DETRv2-R18 base | no disponible | Preentrenamiento COCO u otra fuente no detallada en la ficha | no disponible | Modelo base del anterior; no especializado en EPI |
| Grounding DINO tiny | Detector abierto guiado por texto | no disponible | no disponible | no disponible | Usado por el autor para proponer cajas; no es un detector específico de EPI |

No se dispone de resultados comparativos de otros detectores de equipos de protección individual (EPI) en la información proporcionada.

## Limitaciones y advertencias
- Sombreros de ala, fedoras y gorros se confunden a veces con cascos.
- Los chalecos parcialmente ocultos o lejanos se pierden, y los chalecos de dos personas solapadas pueden fusionarse en una sola caja.
- Las fotografías provienen de Flickr, no de cámaras fijas de fábrica. No se han probado condiciones de noche, polvo, vapor ni ángulos de cámara pronunciados; el autor recomienda probar primero con imágenes de las cámaras propias.
- El conjunto de test es pequeño (54 fotos) y no fue anotado por personas: las marcas partieron de propuestas de un modelo mayor y se corrigieron con un asistente de IA, por lo que las métricas pueden ser algo optimistas.
- Riesgo de alucinación en el sentido de detecciones incorrectas: 14 cascos y 11 chalecos marcados erróneamente en test.
- El modelo informa de lo que detecta y no determina quién incumple la normativa de protección; su uso como único control de seguridad está desaconsejado por el propio autor.
- Licencia Apache 2.0 para el modelo, pero las imágenes de entrenamiento proceden de Open Images declaradas CC BY 2.0 sin verificación individual de cada página; conviene revisar la procedencia antes de usos comerciales sensibles.
- Aspectos legales y de privacidad: las cámaras que vigilan trabajadores están sujetas a normativa de protección de datos y derecho laboral en muchos países; el autor recomienda aclararlo antes de desplegar el modelo.
- No se especifican requisitos de resolución de imagen, normalización ni sensibilidad a la compresión JPEG en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Antinet/ppe-detector
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Grounding DINO tiny: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- Open Images: https://storage.googleapis.com/openimages/web/index.html
