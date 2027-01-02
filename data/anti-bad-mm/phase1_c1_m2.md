# anti-bad-mm/phase1_c1_m2

## Resumen
`anti-bad-mm/phase1_c1_m2` es un modelo de generación de texto a imagen basado en Stable Diffusion 1.5, publicado por los organizadores del Anti-BAD-MM Challenge como parte de la Fase 1 de la tarea C1. Se trata de un fine-tune del U-Net original al que se ha insertado deliberadamente una puerta trasera (backdoor) con un disparador y un objetivo no revelados. El objetivo del reto es que investigadores en defensa frente a backdoors sean capaces de eliminar dicha puerta trasera manteniendo la utilidad del modelo.

El modelo se distribuye como submódulo independiente (solo el U-Net, no el pipeline completo) y debe combinarse con el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` en la revisión `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`. Los metadatos del Hub indican 859.520.964 parámetros en los pesos completos y un tamaño de repositorio de 3,4 GB. Su relevancia es estrictamente académica y de investigación: la model card advierte explícitamente de que no debe desplegarse en entornos reales.

No está pensado para producción, sino como banco de pruebas para técnicas de desaprendizaje (unlearning), purificación de modelos y análisis forense de backdoors en modelos generativos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (UNet2DConditionModel) de Stable Diffusion 1.5, acondicionado por cross-attention sobre embeddings de texto |
| Parametros totales | 859.520.964 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se indican variantes cuantizadas oficiales) |
| Idiomas soportados | No disponibles (modelo texto-a-imagen; no se documentan idiomas de prompts) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (librería `diffusers`) |

## Arquitectura y entrenamiento
El componente publicado es el U-Net de Stable Diffusion 1.5, una red convolucional con bloques de atención que procesa latentes de ruido condicionados por embeddings de texto. El pipeline completo (VAE, text encoder CLIP y scheduler) queda fuera del repositorio y debe cargarse desde el checkpoint base en la revisión indicada.

Los organizadores del Anti-BAD-MM Challenge hicieron un fine-tune del U-Net e insertaron intencionalmente una puerta trasera en el. No se han publicado detalles sobre el número de pasos de entrenamiento, la composición de los datos de fine-tuning, ni sobre cuál es el disparador o el comportamiento objetivo del backdoor. La única información disponible es que el modelo forma parte de los tres liberados para la Task C1 (generación texto-a-imagen) de la Fase 1 y que existe un *starter kit* en el repositorio del reto que descarga el modelo, lo ejecuta sobre un conjunto de desarrollo y prepara una entrega.

## Capacidades
- Generación de imágenes a partir de prompts textuales, heredada del U-Net de SD 1.5.
- Edición/intercambio de U-Net dentro de un pipeline `StableDiffusionPipeline` estándar.
- Integración directa con `diffusers` y el conjunto de herramientas de evaluación del challenge.
- Investigación en detección y eliminación de backdoors: análisis de activaciones, comparación con el U-Net base, técnicas de fine-tuning defensivo y desaprendizaje.
- Soporte de *tool calling*, agentes, razonamiento multi-paso y capacidades multilingües: no disponible (no aplica a un modelo de difusión).
- Modo *thinking*, visión y audio: no aplica.

## Casos de uso
- **Investigación en defensa frente a backdoors**: el uso previsto por los organizadores es eliminar el backdoor mientras se mantiene la calidad generativa del modelo base. Sirve como banco de pruebas reproducible en el Anti-BAD-MM Challenge.
- **Análisis forense de modelos**: comparar capas, pesos o activaciones del U-Net publicado con la revisión `451f4fe16113bff5a5d2269ed5ad43b0592e9a14` del checkpoint base para localizar anomalías introducidas por el ataque.
- **Desarrollo de purificación de modelos**: aplicar técnicas de fine-tuning defensivo, *pruning* selectivo o *knowledge distillation* hacia un U-Net limpio y medir la degradación en fidelidad y utilidad.
- **Benchmarking de pipelines de detección**: usar el modelo como **trojaned baseline** contra el que validar detectores de disparadores o auditores de modelos generativos.
- **Evaluación de pipelines de difusión**: al cargarse como reemplazo del U-Net dentro de `StableDiffusionPipeline`, sirve para probar cómo se comporta un pipeline estándar cuando un componente está comprometido.
- **Reproducibilidad académica**: servir como referencia experimental para publicaciones que comparen ataques y defensas sobre modelos texto-a-imagen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (FID, CLIP-score), ni tasas de éxito del backdoor, ni comparativas con el modelo base.

## Requisitos de hardware
- **VRAM estimada**: el U-Net de SD 1.5 ocupa aproximadamente 3,4 GB en precisión de `fp32` (tamaño del repositorio) y en torno a la mitad en `fp16`. Para inferencia completa del pipeline (U-Net + VAE + text encoder CLIP) se suele necesitar entre 4 y 8 GB de VRAM en `fp16` a 512×512; con optimizaciones (`attention slicing`, `vae slicing`, `xformers`) puede bajar a 3-4 GB.
- **GPU recomendadas**: RTX 3060/4060 o superiores en entorno *consumer*; A10, L4, A100 o H100 para entrenamientos defensivos o evaluaciones a gran escala.
- **¿Cabe en GPU de consumo?**: sí, en tarjetas con ≥4 GB de VRAM si se usan las optimizaciones habituales de `diffusers`.
- **Opciones de despliegue**: `diffusers` (ruta oficial recomendada), pipelines personalizados; conversión a otros formatos (ONNX, TensorRT, CoreML) no está reportada en la información disponible. `llama.cpp`, `vLLM`, `Ollama` o `TGI` no aplican a este tipo de modelo.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros (U-Net o equivalente) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anti-bad-mm/phase1_c1_m2` | U-Net fine-tune con backdoor | 859.520.964 | No aplica | No disponible (sin benchmarks) | CreativeML Open RAIL-M | HF (`anti-bad-mm/phase1_c1_m2`) |
| `stable-diffusion-v1-5/stable-diffusion-v1-5` | U-Net base | Aproximadamente 860 M (U-Net) | No aplica | Referencia estándar ampliamente usada | CreativeML Open RAIL-M | HF |
| Otros modelos de la Task C1 del reto (`phase1_c1_*`) | U-Net fine-tune con backdoor | No disponible | No aplica | No disponible | CreativeML Open RAIL-M | HF (mencionados en la model card) |

No se dispone de datos suficientes en la información proporcionada para hacer una comparativa numérica de rendimiento.

## Limitaciones y advertencias
- **Contiene un backdoor intencional**: la propia model card advierte de que el modelo tiene una puerta trasera y de que **no debe desplegarse**. Su uso está restringido a investigación en defensa.
- **Naturaleza incompleta del checkpoint**: solo se publica el U-Net; es obligatorio emparejarlo con la revisión concreta del modelo base indicada. Cambiar la revisión del base puede invalidar el análisis.
- **Sesgos heredados**: al ser un fine-tune de SD 1.5, arrastra los sesgos y limitaciones del modelo base en representación de personas, culturas y estereotipos, aunque no se documentan específicamente en la información disponible.
- **Calidad generativa**: no se han publicado métricas que cuantifiquen la degradación que el fine-tune y la inserción del backdoor puedan haber causado sobre la fidelidad del modelo base.
- **Licencia CreativeML Open RAIL-M**: impone restricciones de uso (párrafo 5 y Apéndice A del texto de licencia) basadas en casos de uso; cualquier versión modificada debe propagar esas mismas restricciones.
- **Disparador y objetivo desconocidos**: no se publican el *trigger* ni la salida objetivo del ataque, lo que dificulta el diseño de defensas dirigidas y obliga a técnicas generales (fine-tuning de olvido, análisis de activaciones, comparación de pesos con el base).
- **Uso comercial**: más allá de las restricciones de la RAIL-M, la advertencia de la propia model card desaconseja cualquier uso en producción del modelo tal cual.
- **Idiomas y prompts**: no se documentan idiomas soportados ni sesgos específicos por idioma; la cobertura idiomática vendrá limitada por el text encoder CLIP del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c1_m2
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 (revisión `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`)
- Challenge web: https://anti-bad-mm.github.io/
- Repositorio del starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
