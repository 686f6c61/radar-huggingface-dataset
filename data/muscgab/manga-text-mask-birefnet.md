# muscgab/manga-text-mask-birefnet

## Resumen

`manga-text-mask-birefnet` es un modelo de segmentación de texto especializado en manga y cómic japonés, desarrollado por el usuario `muscgab`. No es un modelo generativo ni un detector: recibe un recorte (crop) individual centrado en un bloque de diálogo o en una onomatopeya y devuelve una máscara de píxeles a la resolución original del recorte. Resuelve un problema muy concreto dentro de los pipelines de digitalización y traducción de manga: aislar con precisión la tinta del texto frente al ruido visual del fondo, las líneas del dibujo y los estilos tipográficos decorativos.

Técnicamente combina un backbone DINOv3 ViT-B/16 (`facebook/dinov3-vitb16-pretrain-lvd1689m`) con un decodificador específico para manga reimplementado a partir del paper BiRefNet-V2 (arXiv:2611.11272). Se publica en dos variantes con objetivos de máscara distintos: *Coverage*, que preserva la forma visible completa de la letra incluyendo contornos, keylines y fondos adheridos, y *Glyph*, que se limita a la forma de los glifos y la puntuación.

Su relevancia actual radica en que supera con claridad a alternativas previas como Comic Text Mask en métricas de IoU sobre texto ordinario (86,23 % frente a 32,99 %), y en que está pensado para integrarse como segunda etapa dentro de pipelines de dos fases (detector + segmentador). El repo ocupa 0,8 GB y el modelo está etiquetado únicamente para japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B/16 (backbone) + decodificador BiRefNet-V2 específico para manga |
| Parametros totales | no disponible (backbone ViT-B/16, ~86 M de parámetros solo en el encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada por recorte con presupuesto de área equivalente a 384 px) |
| Tipos de cuantizacion | no disponible (los benchmarks se publican en CPU FP32) |
| Idiomas soportados | ja (japonés; el modelo segmenta texto, no procesa lenguaje natural) |
| Licencia | dinov3-license (license: other) |
| Formato de pesos | no disponible en la información proporcionada; el repo ocupa 0,8 GB e incluye script de inferencia `crop-to-mask` |
| Modelo base | facebook/dinov3-vitb16-pretrain-lvd1689m |
| Pipeline | image-segmentation |
| Variantes | `manga-text-mask-birefnet-coverage` (EMA 128.350), `manga-text-mask-birefnet-glyph` (EMA 37.730) |
| Resolución de entrada | presupuesto de área equivalente a 384 px preservando relación de aspecto |

## Arquitectura y entrenamiento

El modelo es un segmentador binario de imagen a imagen. El backbone es un Vision Transformer DINOv3 en configuración B/16, preentrenado por Meta con el dataset LVD-1689M y reutilizado aquí como extractor de características. Sobre él se monta un decodificador específico para manga reimplementado a partir de BiRefNet-V2, que produce una máscara de primer plano a la resolución del recorte de entrada. La entrada se redimensiona con un presupuesto de área equivalente a 384 px preservando la relación de aspecto, y la predicción se binariza con umbral 0,50.

El entrenamiento se realizó con supervisión a nivel de píxel sobre recortes de texto de manga, con dos objetivos distintos que dan lugar a las dos variantes. *Coverage* se entrenó para reproducir la totalidad de la rotulación visible, incluyendo estilos adheridos como keylines y fondos, y usa una EMA de 128.350 pasos. *Glyph* se entrenó contra una referencia de tinta pura (solo formas de letras y puntuación, excluyendo decoración y fondos) y usa una EMA de 37.730 pasos. Las referencias humanas provienen de las máscaras de tinta de Zenodo y de los subconjuntos de validación de Manga109-s (Manga109 Segmentation v3.0.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de segmentación).

## Capacidades

- Segmentación de texto a nivel de recorte: devuelve una máscara de píxeles del texto contenido en un crop individual.
- Dos modos de máscara: *Coverage* (rotulación visible completa, con contornos y fondos) y *Glyph* (solo formas de letras y puntuación).
- Manejo de estilos tipográficos variados: letra manuscrita, tipografía hueca, contornos, keylines y rotulación estilizada.
- Segmentación de onomatopeyas (sound effects, SFX) con trazos largos y formas grandes.
- Generación de máscaras reutilizables para limpieza (inpainting) o para ajustar bounding boxes más ceñidos.
- Integración en pipelines de dos etapas: un detector propone recortes y el modelo los segmenta; las máscaras se pegan de vuelta en las coordenadas originales de la página.
- No detecta texto por sí mismo ni procesa páginas completas.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: no; el modelo está etiquetado solo para japonés y entrenado sobre manga japonesa.

## Casos de uso

- **Limpieza de texto en digitalización de manga**: dado un recorte de un bocadillo, generar la máscara *Coverage* para eliminar la rotulación original mediante inpainting y sustituirla por una traducción, preservando la integridad de las líneas del dibujo subyacente.
- **Traducción automática de manga (scanlation)**: integrar el modelo como segunda etapa tras un detector de texto; el detector localiza los bocadillos y el segmentador aísla la tinta para limpiar el original antes de componer el texto traducido.
- **Ajuste fino de bounding boxes**: usar la máscara *Glyph* para recalcular cajas ceñidas al glifo real, mejorando la calidad de los datasets de OCR de manga y reduciendo falsos positivos en la detección.
- **Extracción de onomatopeyas para estudios de estilo**: segmentar SFX con la variante *Coverage* para analizar tipografías, trazos y composición visual en corpus de manga (Manga109, COO).
- **Preprocesado para OCR especializado**: generar máscaras de tinta limpia que alimenten modelos de reconocimiento de texto japonés en viñetas, reduciendo el ruido de fondos tramados y líneas de dibujo.
- **Preservación y archivo digital**: producir máscaras de rotulación para catalogar, indexar o restaurar páginas escaneadas, separando capas de texto y de dibujo.
- **Entrenamiento de modelos de segmentación**: usar las máscaras generadas como pseudoetiquetas o como referencia para aumentar datasets de segmentación de texto en cómic.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre recortes individuales, CPU FP32, umbral 0,50:

| Modelo | Ordinary IoU ↑ | Ordinary precision ↑ | Ordinary recall ↑ | SFX IoU ↑ | SFX precision ↑ | SFX recall ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Glyph | **86,23 %** | **92,96 %** | 92,25 % | 69,06 % | **88,02 %** | 76,23 % |
| Coverage | 73,04 % | 78,01 % | 91,98 % | **69,11 %** | 78,91 % | **84,76 %** |
| Comic Text Mask | 32,99 % | 33,14 % | **98,61 %** | 30,40 % | 47,63 % | 45,67 % |

El subconjunto *Ordinary text* incluye 633 cajas de texto emparejadas con las máscaras de tinta de Zenodo, excluyendo recortes que solapan con cajas COO. El subconjunto *Sound effects* incluye los 220 recortes de validación con cajas COO y primer plano de referencia verificado contra Zenodo.

Benchmark de página completa con detector (41 páginas originales de Manga109 Segmentation v3.0.0 con máscaras de Zenodo):

| Pipeline | Cutoff detector | Mask mAP50–95 ↑ | Zenodo page IoU ↑ | v3 page IoU ↑ |
|---|---:|---:|---:|---:|
| AT-X 1280 + Glyph | 0,25 | 53,55 % | 69,33 % | 64,95 % |
| AT-X 1280 + Glyph | 0,01 | **55,19 %** | **73,47 %** | 67,39 % |
| Hayai YOLO26L-seg 1280 + Glyph | 0,25 | 53,72 % | 68,47 % | **72,69 %** |
| Koharu HighRes 1920 | 0,25 | 12,56 % | 56,50 % | 50,69 % |
| Hayai YOLO26L-seg 1280 (máscaras nativas) | 0,25 | 2,82 % | 44,53 % | 42,99 % |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Con un backbone ViT-B/16 (~86 M de parámetros) y un decodificador ligero, la inferencia cabe holgadamente en GPUs de consumo; el repo completo ocupa 0,8 GB.
- **GPU recomendadas**: cualquier GPU con al menos 4–8 GB de VRAM debería ser suficiente para inferencia en FP16/FP32; los benchmarks se publican en CPU FP32, lo que indica que el modelo es viable incluso sin GPU.
- **GPU de consumo**: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU.
- **Opciones de despliegue**: el repo incluye un script `crop-to-mask` y se instala vía `huggingface_hub`; la librería declarada es `birefnet`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- **Latencia y throughput**: no disponibles en la información proporcionada. El hecho de que los benchmarks se ejecuten en CPU FP32 con presupuesto de 384 px sugiere latencias moderadas por recorte, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento (Ordinary IoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| manga-text-mask-birefnet (Glyph) | Segmentador de texto manga | no disponible (~86 M backbone) | Recorte, área equiv. 384 px | 86,23 % | dinov3-license | Hugging Face |
| manga-text-mask-birefnet (Coverage) | Segmentador de texto manga | no disponible (~86 M backbone) | Recorte, área equiv. 384 px | 73,04 % | dinov3-license | Hugging Face |
| Comic Text Mask (`TareHimself/comic-text-mask`) | Segmentador de texto cómic | no disponible | 384 × 384 letterbox | 32,99 % | no disponible | Hugging Face |
| Koharu HighRes 1920 | Detector/segmentador de página completa | no disponible | Página completa, 1920 px | no disponible (mAP 12,56 %) | no disponible | no disponible |

## Limitaciones y advertencias

- **No detecta texto**: requiere un detector previo para procesar páginas completas; no sustituye a un pipeline de detección.
- **Solo japonés**: el modelo está etiquetado exclusivamente para `ja` y entrenado sobre manga japonesa; su comportamiento en otros idiomas o alfabetos no está validado.
- **Riesgo de falsos positivos en fondos tramados**: la variante *Coverage* puede incluir keylines y fondos adheridos, lo que penaliza su IoU frente a referencias de tinta pura y puede generar máscaras más amplias de lo deseado en aplicaciones de limpieza agresiva.
- **Precisión limitada en SFX**: el IoU en onomatopeyas ronda el 69 % en ambas variantes, notablemente inferior al de texto ordinario; los trazos estilizados y las formas grandes son más difíciles de segmentar.
- **Dependencia del detector en pipelines de dos etapas**: el rendimiento de página completa varía mucho según el detector (mAP 53–55 % con AT-X o Hayai YOLO26L, frente a 12,56 % con Koharu HighRes).
- **Licencia `dinov3-license`**: es una licencia "other" con nombre propio; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones de DINOv3 pueden imponer restricciones adicionales.
- **Umbral fijo recomendado**: los benchmarks usan umbral 0,50; desviarse de él puede alterar el equilibrio precisión/recall, especialmente en *Coverage*.
- **Sin datos de cuantización ni latencia**: no se publican cifras de rendimiento en GPU, cuantizaciones soportadas ni throughput, lo que dificulta estimar costes de producción a priori.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de segmentar estructuras del dibujo como si fueran texto en recortes ambiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/manga-text-mask-birefnet
- Modelo base DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Paper BiRefNet-V2: https://arxiv.org/abs/2611.11272
- Dataset Manga109 Segmentation v3.0.0: https://huggingface.co/datasets/mayocream/manga109-segmentation/tree/v3.0.0
- Máscaras de tinta humanas (Zenodo): https://zenodo.org/records/4511796
- Repositorio COO (Comic Onomatopoeia): https://github.com/ku21fan/COO-Comic-Onomatopoeia
- Modelo comparable Comic Text Mask: https://huggingface.co/TareHimself/comic-text-mask
- Metadatos y métricas completas del benchmark: `benchmark.json` (incluido en el repo del modelo)
- Licencia DINOv3: `LICENSE.md` (incluido en el repo del modelo)
