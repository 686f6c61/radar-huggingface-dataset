# Jason37437/RiSE

## Resumen

RiSE (Residual Subspace Expert) es un modelo de segmentación de imágenes especializado en la localización de falsificaciones en imágenes con contenido textual, es decir, la detección a nivel de píxel de manipulaciones en documentos, capturas y material escaneado. Lo desarrolla el autor Jason37437 y se publica bajo licencia MIT, con el artículo asociado "RiSE: Residual Subspace Expert for Generalizable Text-Centric Image Forgery Localization" (arXiv 2610.24480). Es relevante porque aborda un nicho poco cubierto por los modelos de visión generalistas: la forensia documental, donde las manipulaciones suelen ser locales, de bajo contraste y sobre regiones con texto.

El modelo se construye sobre el backbone DINOv3 ViT-L/16 (`facebook/dinov3-vitl16-pretrain-lvd1689m`), un transformer de visión de tipo ViT con parches de 16x16 y aproximadamente 300 millones de parámetros en la variante L. Sobre esa base se añaden módulos expertos y, en la variante RiSE-9-DCT, un proyector DCT de 1024 canales fusionado en el bloque 10. Se distribuye como un conjunto de cuatro checkpoints (RiSE-1, RiSE-3, RiSE-9 y RiSE-9-DCT) en formato PyTorch `.pth`, con un repositorio de 5,6 GB.

La tarea es de segmentación binaria de máscaras de falsificación: dado un recorte de 512x512 píxeles, el modelo devuelve la región manipulada. Está entrenado sobre el dataset DocTamper y evaluado en siete conjuntos de prueba, lo que lo orienta a pipelines de verificación documental, peritaje forense y control de integridad de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-L/16) con módulos expertos de subespacio residual; variante DCT con proyector de 1024 canales |
| Parametros totales | no disponible (backbone ViT-L/16, aproximadamente 300 M; total del sistema no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 512x512 píxeles |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión original) |
| Idiomas soportados | en (inglés; el dominio es texto en imágenes, no generación lingüística) |
| Licencia | MIT (con términos separados para el backbone preentrenado) |
| Formato de pesos | PyTorch `.pth` (checkpoints con hashes SHA-256 en `checksums.json`) |

## Arquitectura y entrenamiento

RiSE parte de un backbone DINOv3 ViT-L/16 preentrenado y le añade un diseño de "expertos de subespacio residual" orientado a separar la señal de manipulación del contenido semántico de la imagen. La variante RiSE-9-DCT incorpora además un proyector DCT de 1024 canales cuya fusión se realiza en el bloque 10 (índice base cero), lo que introduce información de dominio frecuencial útil para detectar artefactos de compresión y remuestreo típicos de las falsificaciones documentales. La salida es una máscara de segmentación a resolución de entrada de 512x512.

El entrenamiento se realiza sobre DocTamper y la evaluación cubre siete conjuntos: los in-domain FCD, SCD y Test, y los cross-domain T-SROIE, OSTF, TPIC-13 y RTM. Las imágenes in-domain se comprimen exactamente una vez usando el registro oficial de factor de calidad final (`record[-1]`), mientras que las de dominio cruzado son parches JPEG RGB originales sin redimensionado ni compresión adicional. No se detalla en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o preferencias (no aplicables a una tarea de segmentación). La inferencia DCT requiere entrada en JPEG.

## Capacidades

- Localización de falsificaciones a nivel de píxel en imágenes con contenido textual (documentos, capturas, escaneos).
- Segmentación binaria de máscaras de manipulación sobre recortes de 512x512.
- Generalización cross-domain a conjuntos no vistos (T-SROIE, OSTF, TPIC-13, RTM).
- Análisis de artefactos de compresión JPEG mediante la variante DCT (RiSE-9-DCT).
- Cuatro configuraciones de distinto coste/rendimiento (RiSE-1, RiSE-3, RiSE-9, RiSE-9-DCT).
- No soporta tool calling, function calling, agentes ni razonamiento multi-turno: es un modelo puramente visual de segmentación.
- No genera texto ni mantiene conversación; no es un modelo de lenguaje.

## Casos de uso

- Verificación de integridad documental: procesar escaneos y capturas de documentos para localizar regiones alteradas (importes, fechas, firmas) antes de aceptarlos en un flujo administrativo, usando la máscara de salida como evidencia visual.
- Peritaje forense digital: incorporar RiSE-9 como paso de localización en un informe pericial, apoyándose en la variante DCT para detectar dobles compresiones JPEG típicas de recortes pegados.
- KYC y onboarding remoto: analizar imágenes de documentos de identidad enviadas por usuarios para detectar manipulaciones locales antes de la validación automática.
- Antifraude en seguros y banca: revisar fotografías de facturas, recibos y justificantes adjuntos a siniestros o solicitudes de reembolso, donde las alteraciones suelen ser pequeñas y sobre texto.
- Moderación de contenido en plataformas: detectar capturas de pantalla falsificadas o mensajes manipulados que circulan en redes, usando la máscara para señalar la zona adulterada.
- Investigación en forensia visual: servir como baseline reproducible (checkpoints con hashes y configuración pública) para comparar nuevos métodos de localización de falsificaciones centrados en texto.
- Auditoría de pipelines de compresión: emplear RiSE-9-DCT para estudiar cómo afectan distintos factores de calidad JPEG a la detectabilidad de manipulaciones en documentos.

## Benchmarks y rendimiento

La model card referencia una tabla de resultados (Table 2: Doc Protocol F1 benchmark) en formato SVG, pero los valores numéricos no están incluidos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con backbone ViT-L/16 y entrada 512x512, se estima del orden de 4-8 GB en FP16, aunque es una estimación y no un dato del autor.
- GPU recomendadas: no especificadas por el autor; por tamaño del backbone, una GPU con al menos 16 GB (RTX 4090, A100, H100) es holgada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB (RTX 3070/4080/4090), sujeto a verificación empírica.
- Opciones de despliegue: el repositorio oficial proporciona `infer.py` y `evaluate.py` con PyTorch 2.4.0 y torchvision 0.19.0 (CUDA 12.1). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados en la información proporcionada para establecer una comparativa cuantitativa fiable con otros modelos de localización de falsificaciones documentales. A modo de referencia estructural:

| Modelo | Base | Tarea | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiSE (este modelo) | DINOv3 ViT-L/16 | Localización de falsificaciones en texto | 512x512 | MIT | Hugging Face, 4 checkpoints |
| Detectores genéricos de imagen (p. ej. basados en ViT/CNN) | variable | Detección/manipulación de imagen natural | variable | variable | variable |
| Herramientas de forensia JPEG (ELA, análisis DCT) | no neuronal | Señalización de artefactos | imagen completa | variable | amplia |

La comparación numérica con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Entrada fija de 512x512: imágenes mayores requieren recorte o reescalado, lo que puede degradar la localización de manipulaciones pequeñas.
- La variante DCT (RiSE-9-DCT) exige entrada en JPEG; no funciona con otros formatos en esa configuración.
- Entrenado principalmente en dominio documental (DocTamper); el rendimiento en imágenes naturales o artísticas no está caracterizado.
- Riesgo de falsos positivos y negativos en regiones de bajo contraste o con texto muy comprimido; no se documentan métricas de calibración.
- Sesgos no documentados: no hay información sobre la distribución demográfica, lingüística o de fuentes de los datos de entrenamiento.
- Licencia MIT para los checkpoints, pero los términos del backbone preentrenado DINOv3 se aplican por separado; conviene revisarlos antes de uso comercial.
- No es un modelo generativo ni conversacional: no debe esperarse razonamiento, explicaciones ni salida textual.
- Los checkpoints son binarios PyTorch `.pth`; el autor recomienda cargarlos con el loader estricto del repositorio y verificar los hashes SHA-256 de `checksums.json`.
- Uso forense: la salida debe tratarse como indicio, no como prueba concluyente; requiere revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jason37437/RiSE
- Artículo (arXiv): https://huggingface.co/papers/2610.24480
- Código y uso: https://github.com/KahimWong/RiSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Jason37437/Doc-Protocol-Data
- Backbone base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
