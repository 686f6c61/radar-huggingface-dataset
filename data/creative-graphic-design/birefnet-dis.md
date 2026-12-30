# creative-graphic-design/birefnet-dis

## Resumen

BiRefNet (Bilateral Reference for High-Resolution Dichotomous Image Segmentation) es un modelo de segmentación de imagen que recibe una imagen RGB y predice una máscara de probabilidad de primer plano por píxel, separando el objeto principal del fondo. Lo desarrollan Zheng Peng y colaboradores (publicado en CAAI AIR 2024), y esta variante la distribuye la organización `creative-graphic-design` como réplica de pesos publicados en el Hub de Hugging Face.

Es relevante porque unifica localización del objeto y refinamiento de bordes de alta resolución mediante referencias bilaterales entre imagen y máscara, con checkpoints que cubren desde 512×512 hasta 2048×2048 y 1440×2560 en las variantes lite-2K. La tarea concreta es *dichotomous image segmentation* (DIS), atención al recorte de producto y segmentación de objetos salientes.

El repositorio agrupa 16 checkpoints convertidos (mayoría con backbone Swin-L y variantes lite con Swin-T), con un tamaño total de 12,0 GB en formato safetensors y carga vía `transformers`. La licencia de esta réplica aparece como `other` con la etiqueta `upstream-license-review-needed`, por lo que el uso comercial exige revisar los términos de los pesos originales y de los datasets de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiRefNet con backbones Swin-L (mayoría de checkpoints) y Swin-T (variantes lite); segmentación densa con módulos de referencia bilateral |
| Parámetros totales | no disponible (16 checkpoints; no se publica el número de parámetros en la información proporcionada) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen de 512×512, 1024×1024, 2048×2048 o 1440×2560 según checkpoint) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas en el repo) |
| Idiomas soportados | no aplica (modelo de visión; la información declara `en` a nivel de metadatos de librería) |
| Licencia | `other` / `upstream-license-review-needed`; según la model card, los pesos originales de los autores declaran MIT en 15 de 16 checkpoints y ninguno en `BiRefNet-DIS5K-TR_TEs` |
| Formato de pesos | safetensors (repositorio de 12,0 GB con 16 subcarpetas en `checkpoints/<nombre>/`) |

## Arquitectura y entrenamiento

BiRefNet es un modelo de segmentación densa específico para DIS: localiza primero el objeto de primer plano y después refina el borde de la máscara consultando los detalles de la imagen de entrada. El mecanismo central son las referencias bilaterales, que propagan información en ambas direcciones entre las características de la imagen y las de la máscara. La salida es una probabilidad de primer plano por píxel que el procesador de imagen reescala al tamaño solicitado. Cada checkpoint lleva asociado su backbone (Swin-L o Swin-T) y su resolución de entrada: 512×512, 1024×1024, 2048×2048 o 1440×2560.

La información disponible no detalla el número de tokens, la composición exacta de los datasets ni si se emplearon etapas de RLHF o DPO (no aplicables en segmentación). Sí se indica que cada checkpoint se entrenó con una mezcla distinta de datasets, que los datos heredan sus propios términos (incluidos los de PPM-100, usado para `BiRefNet-matting`) y que esta réplica no ha revisado dichos términos. No se declara paridad verificada con el repositorio original: la model card etiqueta los resultados como `parity-not-verified`.

## Capacidades

- Segmentación de primer plano versus fondo en imágenes RGB, con una máscara de probabilidad por píxel.
- Generación de máscaras utilizable como canal alfa para recortes y composición en diseño gráfico.
- Variantes de alta resolución (`BiRefNet_HR` y `BiRefNet_HR-matting` a 2048×2048; `BiRefNet_lite-2K` a 1440×2560).
- Variantes de matting (`BiRefNet-matting`, `BiRefNet_HR-matting`, `BiRefNet_dynamic-matting`, `BiRefNet_lite-matting`) orientadas a bordes finos.
- Variantes especializadas por dominio: retrato (`BiRefNet-portrait`), objetos camuflados (`BiRefNet-COD`), saliencia de alta resolución (`BiRefNet-HRSOD`) y DIS5K (`BiRefNet-DIS5K`, `BiRefNet-DIS5K-TR_TEs`).
- Salida en máscara de primer plano; no etiqueta nombres de objetos ni separa instancias individuales.
- Sin capacidades de texto, tool calling, multimodalidad generativa ni agentes.

## Casos de uso

- Recorte de producto en comercio electrónico: aplicar `BiRefNet` o `BiRefNet_HR` a fotografías de catálogo y usar la máscara como alfa para sustituir fundos; `BiRefNet_HR` ayuda cuando el producto tiene texturas finas o bordes complejos.
- Retoque y composición fotográfica con cabello y bordes suaves: `BiRefNet-matting` o `BiRefNet_HR-matting` producen máscaras más precisas en pelo, tejidos y estructuras delicadas según la recomendación de la model card.
- Diseño gráfico automatizado y generación de capas: integrar la máscara en pipelines de herramientas de diseño (el repositorio de referencia, `laygen`, se distribuye junto al código de inferencia) para colocar el primer plano en nuevas composiciones.
- Procesamiento por lotes en backend creativo: `BiRefNet_lite` (Swin-T, 1024×1024) reduce el coste de cómputo para volúmenes altos donde no se requiere máxima calidad de borde.
- Segmentación de objetos camuflados en imágenes de campo: `BiRefNet-COD` está entrenado para objetos poco contrastados con el fondo.
- Saliencia para recortes de alta resolución en prensa y publicidad: `BiRefNet-HRSOD` o `BiRefNet_HR` a 2048×2048 para imágenes grandes que necesitan bordes limpios.
- Retrato y fondos virtuales en aplicaciones de videollamada o edición: `BiRefNet-portrait` está especializado en figuras delante de fondos reales, útil como paso previo a reemplazo de fondo.

## Benchmarks y rendimiento

La model card incluye un bloque `model-index` con una entrada para BiRefNet sobre la tarea "Foreground-mask segmentation" evaluada con "Three fixed 1024x1024 RGB images" (split `parity-not-verified`) y una métrica de coincidencia con el proveedor (vendor parity) marcada como `not-verified` y `verified: false`.

| Modelo | Tarea | Conjunto de evaluación | Métrica | Valor | Verificado |
|---|---|---|---|---|---|
| BiRefNet | Foreground-mask segmentation | Tres imágenes RGB fijas de 1024×1024 | Vendor parity | no verificado | No |

No se han publicado resultados numéricos de benchmarks (DIS5K, HRSOD, COD, matting, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; orientativamente, los checkpoints Swin-L a 1024×1024 y especialmente a 2048×2048 (`BiRefNet_HR`, `BiRefNet_HR-matting`) requieren bastante memoria para activaciones, mientras que las variantes Swin-T (`BiRefNet_lite`, `BiRefNet_lite-2K`, `BiRefNet_lite-matting`) son sensiblemente más ligeras.
- GPU recomendadas: `BiRefNet_HR` y `BiRefNet_HR-matting` (2048×2048) se benefician de GPUs de centro de datos como A100 o H100; los checkpoints Swin-L a 1024×1024 son manejables en GPUs de consumo de gama alta (RTX 4090). Las variantes lite con Swin-T están pensadas para GPUs más modestas.
- En consumer GPU: las variantes lite (Swin-T, 1024×1024 y 1440×2560) son las opciones realistas; los checkpoints Swin-L a 2048×2048 exigen casi con seguridad más de 24 GB o procesamiento por parches.
- Opciones de despliegue: al cargarse vía `transformers`, se puede integrar en servidores de inferencia estándar; el repositorio incluye un paquete `birefnet` instalable desde `creative-graphic-design/design-generators`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son servidores de LLM y no aplican a este modelo de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos comparativos en la información disponible. Como referencia de categoría (segmentación de objetos salientes y matting de alta resolución), se pueden citar modelos como U2-Net, IS-Net y los propios checkpoints originales de BiRefNet en el repositorio de ZhengPeng7; sin embargo, esta ficha no incluye cifras de comparación verificables.

| Modelo | Tarea | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet (esta réplica) | DIS / matting | no disponible | 512 a 2048×2048 según checkpoint | `other`, revisión pendiente | Hugging Face, `transformers` |
| Checkpoints originales `ZhengPeng7/BiRefNet` | DIS / matting | no disponible | 1024×1024, 2048×2048, 1440×2560 | MIT en 15 de 16 (según la model card) | Hugging Face |
| U2-Net | Saliencia / segmentación | no disponible | variable | no disponible | Repositorio académico |
| IS-Net | DIS | no disponible | variable | no disponible | Repositorio académico |

## Limitaciones y advertencias

- Sesgos y errores dependientes del checkpoint: cada uno se entrenó con una mezcla distinta de datasets, por lo que el rendimiento varía según la elección.
- Riesgo de imprecisiones en bordes: pelo, estructuras finas y bordes complejos pueden requerir revisión manual antes de publicar, según recomienda la propia model card.
- Alcance limitado: solo separa primer plano de fondo; no nombra objetos ni distingue varios objetos entre sí.
- Uso fuera de alcance: no está pensado para imágenes médicas ni para verificación de identidad.
- Licencia: los términos de los pesos y de los datasets no han sido revisados por esta réplica; la licencia declarada es `other`/`upstream-license-review-needed`, y `BiRefNet-DIS5K-TR_TEs` no declara licencia en la página original. Antes de uso comercial hay que revisar los términos del repositorio original y de los datasets (incluido PPM-100 para `BiRefNet-matting`).
- Paridad no verificada: el `model-index` marca la coincidencia con el proveedor como `not-verified` y el split como `parity-not-verified`; no hay confirmación de equivalencia numérica frente a los pesos originales.
- Metadatos lingüísticos: la ficha declara `en` pero el modelo no procesa texto; no aplica soporte multilingüe.
- Rendimiento no cuantificado: no se publican métricas de mIoU, F-measure ni IoU en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/birefnet-dis
- Repositorio de los autores: https://github.com/ZhengPeng7/BiRefNet
- Paper (arXiv:2401.03407): https://arxiv.org/abs/2401.03407
- Paquete de utilidades (laygen, birefnet): https://github.com/creative-graphic-design/design-generators
- Documentación de `transformers`: https://huggingface.co/docs/transformers/index
- Perfil de los autores en el Hub: https://huggingface.co/ZhengPeng7
