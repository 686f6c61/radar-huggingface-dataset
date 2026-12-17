# histoforge/puma-melanoma-nuclei

## Resumen

PUMA-Melanoma-Nuclei es un modelo de segmentación de instancias de núcleos celulares en imágenes histopatológicas de melanoma humano, desarrollado por el proyecto HistoForge. Se construye sobre el backbone ViT-Large de DINOv3 (`timm/vit_large_patch16_dinov3.lvd1689m`) y utiliza una arquitectura de adaptador específica para Cellpose, lo que permite reutilizar representaciones auto-supervisadas de gran escala y adaptarlas a la tarea de segmentación de núcleos sin necesidad de entrenar un backbone desde cero.

El modelo resuelve un problema clásico en patología computacional: la detección y delineación precisa de núcleos individuales en tejido de melanoma, una tarea crítica para el análisis morfológico, la gradación tumoral y la cuantificación de densidad celular. Al estar basado en DINOv3, aprovecha características visuales robustas aprendidas sobre 1.689 millones de imágenes, lo que suele traducirse en mejor generalización con menos datos anotados que los enfoques entrenados únicamente en dominio histológico.

Es relevante ahora porque DINOv3 se ha consolidado como backbone de referencia en visión médica y porque la combinación de adaptadores ligeros con modelos fundacionales reduce el coste de despliegue en pipelines de patología digital. El acceso está restringido (gated) en Hugging Face, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Large (DINOv3) con adaptador Cellpose para segmentación de instancias |
| Parametros totales | no disponible (backbone ViT-Large patch16, ~300 M; total exacto del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | DINOv3 (etiquetada como `other` / `dinov3` en Hugging Face) |
| Formato de pesos | no disponible (repo de 1,3 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea un Vision Transformer Large con parches de 16×16 (`vit_large_patch16_dinov3.lvd1689m`) como extractor de características. Sobre ese backbone se añade un adaptador de tipo Cellpose, un diseño habitual para segmentación de instancias que predice mapas de flujo y probabilidad de núcleo a partir de las características del ViT. La combinación "DINOv3 + adaptador Cellpose" permite aprovechar representaciones auto-supervisadas de propósito general y especializarlas en morfología nuclear con un coste de entrenamiento reducido.

El backbone DINOv3 fue preentrenado de forma auto-supervisada sobre el dataset LVD-1689M (1.689 millones de imágenes). No se dispone en la información proporcionada de detalles sobre el conjunto de datos de melanoma utilizado para el ajuste fino, el número de imágenes anotadas, el esquema de aumentos, ni si se aplicó algún tipo de optimización posterior (RLHF/DPO no aplica en segmentación). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal, que no son relevantes en este tipo de modelo.

## Capacidades

- Segmentación de instancias de núcleos celulares en imágenes de histopatología de melanoma humano.
- Clasificación de imagen a nivel de parche o región (etiqueta `image-classification` en la model card).
- Segmentación semántica de imagen (etiqueta `image-segmentation`).
- Extracción de características visuales mediante el backbone DINOv3 subyacente.
- Procesamiento de imágenes de patología digital en formato estándar (no se especifica resolución de entrada).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo "thinking", visión generalista fuera de dominio histológico, audio ni otras modalidades.

## Casos de uso

- Cuantificación de densidad nuclear en biopsias de melanoma: el modelo segmenta núcleos individuales para calcular índices de celularidad y apoyar la gradación tumoral en pipelines de patología digital.
- Análisis morfológico automatizado: a partir de las máscaras de instancia se pueden extraer áreas, perímetros y relaciones núcleo-citoplasma para estudios de atipia.
- Preprocesado para modelos de clasificación downstream: las máscaras generadas permiten aislar regiones nucleares y alimentar clasificadores de subtipo tumoral o de mutaciones.
- Control de calidad en escaneos WSI: la segmentación de núcleos sirve para detectar artefactos, zonas desenfocadas o tejido mal procesado antes del análisis principal.
- Investigación traslacional y estudios de cohorte: el modelo puede aplicarse de forma masiva sobre láminas para generar biomarcadores morfológicos reproducibles entre centros.
- Integración en herramientas de anotación asistida: los patólogos pueden revisar y corregir las máscaras propuestas por el modelo, acelerando la generación de ground truth para nuevos datasets.
- Educación y formación: visualización de segmentaciones nucleares en casos de melanoma para ilustrar criterios morfológicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 1,3 GB, lo que sugiere que el modelo en precisión completa (fp32/fp16) requiere del orden de 2-4 GB de VRAM, aunque no está confirmado.
- GPU recomendadas: no especificadas. Por el tamaño del backbone ViT-Large, cabría esperar buen rendimiento en GPU con al menos 8 GB de VRAM (RTX 3060/4060 en adelante), y uso habitual en A100/H100 para procesamiento por lotes de láminas completas.
- Cabe en GPU de consumo: probablemente sí en RTX 3060/4060 o superiores, aunque no hay datos oficiales.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de visión de este tipo). La librería declarada es `histoforge`, por lo que el despliegue se haría a través de ese ecosistema.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| PUMA-Melanoma-Nuclei | ViT-Large DINOv3 + adaptador Cellpose | Segmentación de núcleos en melanoma | DINOv3 (gated) | Hugging Face, acceso restringido |
| Cellpose (generalista) | U-Net propio | Segmentación de núcleos/células en múltiples dominios | BSD-3 (versiones abiertas) | GitHub / pip, acceso abierto |
| StarDist | U-Net con polígonos en estrella | Segmentación de núcleos | BSD-3 | GitHub, acceso abierto |
| Modelos DINOv3 sin adaptar | ViT DINOv3 | Extracción de características | DINOv3 | Hugging Face, acceso restringido |

La ventaja diferencial de PUMA-Melanoma-Nuclei frente a Cellpose o StarDist es el uso de un backbone fundacional DINOv3, que puede mejorar la generalización en dominios histológicos complejos. La desventaja es su acceso restringido y la ausencia de benchmarks públicos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado específicamente en melanoma humano, su comportamiento en otros tejidos o especies no está garantizado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos/negativos en la segmentación de núcleos, especialmente en zonas con solapamiento, artefactos o tinción deficiente.
- Limitaciones de contexto o idioma: no aplica idioma; la resolución de entrada y el rango de magnificaciones soportadas no están documentados.
- Restricciones de licencia: la licencia DINOv3 impone condiciones específicas de uso (habitualmente con cláusulas de uso comercial y redistribución) y el modelo está marcado como gated, por lo que es obligatorio aceptar las condiciones en Hugging Face antes de descargarlo.
- Caveats para producción: no hay benchmarks públicos, ni métricas de rendimiento, ni documentación sobre latencia o robustez entre centros; se recomienda validación local antes de uso clínico. El modelo no está destinado a diagnóstico clínico sin la correspondiente validación regulatoria.

## Enlaces

- Hugging Face: https://huggingface.co/histoforge/puma-melanoma-nuclei
- Paper DINOv3 (referenciado en tags): https://arxiv.org/abs/2508.10104
- Backbone base en timm: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
