# aonuzhdin/FUSED

## Resumen

FUSED (Forensic-Semantic Mixture-of-Experts for AI Inpainting Detection and Localization) es un modelo de visión por computador desarrollado por Anton Nuzhdin (usuario `aonuzhdin` en Hugging Face) para la detección y localización de regiones editadas mediante inpainting generativo. El modelo combina dos ramas de distinta naturaleza —una rama forense basada en SparseViT y una rama semántica basada en CLIP-ConvNeXt-XXL congelado— que se fusionan mediante una capa de mezcla de expertos (MoE) dispersa y alimentan una cabeza conjunta de detección (clasificación imagen a nivel global) y localización (segmentación a nivel de píxel).

La relevancia actual del modelo radica en el auge de las herramientas de edición de imagen por difusión: detectar si una imagen ha sido manipulada y señalar exactamente qué región ha sido rellenada se ha convertido en un problema de seguridad y verificación de contenido. FUSED aborda esta tarea de forma conjunta en lugar de tratar detección y localización como problemas separados, aprovechando el sesgo forense de la rama SparseViT y la semántica robusta de ConvNeXt-XXL.

El repositorio publica tres checkpoints de entrenamiento (dos modelos completos de ~306 MB y un inicializador forense de ~193 MB) bajo licencia MIT. La información disponible no detalla el número de parámetros totales, la longitud de contexto ni los idiomas, ya que se trata de un modelo de imagen y no de un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SparseViT forense + CLIP-ConvNeXt-XXL congelado, fusionados mediante MoE disperso con cabeza dual de detección y localización |
| Parámetros totales | No disponible (los checkpoints pesan ~306 MB; ConvNeXt-XXL se carga aparte desde `timm`) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantización | No disponible (solo checkpoints `.pth` en precisión nativa) |
| Idiomas soportados | No disponible (modelo de visión, sin soporte de texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

FUSED es una arquitectura híbrida compuesta por tres piezas: una rama forense SparseViT que captura artefactos de bajo nivel típicos del inpainting generativo, una rama semántica basada en ConvNeXt-XXL preentrenada con CLIP (identificador `convnext_xxlarge.clip_laion2b_soup` de `timm`) que permanece congelada, y una capa MoE dispersa que fusiona las representaciones de ambas ramas antes de pasar por una cabeza doble que emite simultáneamente una predicción de detección y un mapa de segmentación para localización. El repositorio no almacena los pesos de ConvNeXt-XXL: `load_fused(..., strict=True)` los descarga desde `timm`, lo que explica que el repo pese ~0.8 GB y los checkpoints individuales ~306 MB.

Se publican dos variantes entrenadas: `fused_opensdi.pth`, entrenada sobre OpenSDID (inpainting con Stable Diffusion 1.5), y `fused_sofake.pth`, entrenada sobre So-Fake con balanceo por raíz cuadrada (`sqrt-balanced`). Además se ofrece `sparsevit_pretrained.pth` (~193 MB) como inicialización forense para reentrenamiento. No se detallan en la información disponible el número de tokens, la composición exacta del dataset, el número de pasos de entrenamiento ni si hubo etapas de RLHF/DPO (no aplicables en un modelo de visión de esta naturaleza). La innovación principal es el uso de un MoE disperso para combinar rasgos forenses de baja señal con semántica de alto nivel, y la cabeza conjunta que unifica detección y localización en una sola pasada.

## Capacidades

- Detección de imágenes manipuladas mediante inpainting generativo (predicción binaria a nivel de imagen).
- Localización a nivel de píxel de las regiones editadas (salida de segmentación).
- Fusión de evidencia forense (artefactos de compresión, ruido y textura) con evidencia semántica (objetos y escenas plausibles).
- Funcionamiento sobre dos dominios de entrenamiento: inpainting con SD1.5 (OpenSDID) y edición general tipo So-Fake.
- Compatible con el pipeline `image-segmentation` de Hugging Face.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Verificación de contenido periodístico: comprobar si fotografías recibidas por una redacción han sido manipuladas y señalar la zona alterada, usando `fused_opensdi.pth` para imágenes editadas con difusión.
- Moderación en plataformas sociales: añadir un paso de detección de inpainting antes de publicar contenido, marcando imágenes con probabilidad alta y mapa de localización para revisión humana.
- Peritaje forense digital: aportar un mapa de calor de la región editada como evidencia auxiliar en investigaciones sobre fraude documental o de imágenes.
- Detección de fraude en seguros o e-commerce: identificar fotografías de daños o productos manipuladas para reclamaciones o devoluciones fraudulentas.
- Auditoría de datasets de entrenamiento: filtrar imágenes sintéticamente editadas en corpus destinados a entrenar modelos de visión para reducir sesgos y fugas de datos.
- Sistemas de autenticación de imagen en cadena de custodia: integrar el modelo en pipelines de recepción de imágenes donde se requiere marcar y almacenar el mapa de localización adjunto a la imagen original.
- Investigación académica en forense de imagen: usar `sparsevit_pretrained.pth` como inicialización forense para experimentos de detección de ediciones con otros generadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo combina ConvNeXt-XXL (~846 M parámetros en la rama semántica) más SparseViT y el MoE; se estima en torno a 4-6 GB en FP32 y 2-3 GB en FP16/BF16 para inferencia por imagen, aunque el autor no publica cifras oficiales.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). En consumer GPU cabe con holgura en RTX 3060 12 GB o superiores.
- Despliegue: el flujo oficial es `load_fused` + `build_model` en PyTorch, con scripts `scripts/download_weight.py` e `inference.py`; el repo no incluye integración con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo por imagen, el coste escala linealmente con el número de imágenes a procesar.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con sus parámetros, contexto, rendimiento o licencia; no se dispone de datos de benchmarks del propio modelo para establecer comparación cuantitativa.

## Limitaciones y advertencias

- Alucinación / falsos positivos: como todo detector forense, puede marcar como editadas imágenes legítimas con compresión agresiva, reescalado o retoque clásico; no se han publicado tasas de error.
- Generalización limitada: los checkpoints están entrenados sobre dominios específicos (SD1.5 / So-Fake); el rendimiento frente a otros generadores (Flux, SDXL, Midjourney) no está documentado.
- Sesgos: no se detalla la composición del dataset de entrenamiento, por lo que no se puede evaluar el sesgo respecto a escenas, personas o estilos.
- Licencia MIT permite uso comercial sin restricciones adicionales, pero el modelo ConvNeXt-XXL se descarga desde `timm` y su licencia debe verificarse por separado (`convnext_xxlarge.clip_laion2b_soup`, entrenado con LAION-2B).
- En producción: se recomienda fijar la versión del checkpoint (`fused_opensdi.pth` o `fused_sofake.pth`) y validar con un conjunto propio del dominio objetivo, ya que no se publican resultados de benchmarks en la información disponible.
- No soporta entrada de texto ni tareas de razonamiento lingüístico; cualquier aplicación con prompts o texto debe combinarlo con un modelo de lenguaje externo.

## Enlaces

- Hugging Face: https://huggingface.co/aonuzhdin/FUSED
- Paper: https://huggingface.co/papers/2608.28302
- Repositorio GitHub: https://github.com/AntonNuzhdin/FUSED
