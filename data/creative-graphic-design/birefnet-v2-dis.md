# creative-graphic-design/birefnet-v2-dis

## Resumen

BiRefNet-V2 es una familia de modelos de segmentación de imagen que, dada una fotografía RGB, predice una máscara de alta resolución que separa el primer plano del fondo, incluyendo formas finas y detalladas. El modelo lo desarrollan Zheng Peng y colaboradores, y el paquete de pesos lo publica la organización creative-graphic-design en Hugging Face. La versión descrita aquí (`birefnet-v2-dis`) es el checkpoint `dis5k_l`, entrenado sobre el conjunto DIS5K para tareas de "dichotomous image segmentation" (objetos con detalle fino).

La arquitectura combina un backbone DINOv3-L (vision transformer preentrenado por Meta) con un módulo de refinado de detalles locales: el backbone localiza el objeto y el refinador ajusta los bordes. La imagen se redimensiona a 1024x1024 en la entrada y la salida es una probabilidad de primer plano por píxel, reescalable al tamaño solicitado. El repositorio incluye nueve checkpoints con backbones desde DINOv3-S+ hasta DINOv3-7B, cubriendo DIS, objetos camuflados (COD) y objetos destacados en alta resolución (HRSOD).

Es relevante porque los pesos se distribuyen en formato `safetensors` compatible con `transformers`, lo que facilita integrarlos en pipelines de edición de imagen y diseño gráfico sin depender de código de terceros. El repo ocupa 37,1 GB porque agrupa los nueve checkpoints, y se ha verificado la paridad numérica del checkpoint frente a la implementación del autor mediante una prueba de tolerancia con tres imágenes fijas de 1024x1024 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer DINOv3 (backbone) + refinador de detalles locales, orientada a segmentación |
| Parametros totales | No disponibles de forma explícita; el checkpoint `dis5k_7b` pesa 27 GB en 32 bits, el resto de tamaños no se detalla |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; resolución de entrada fija de 1024x1024 px |
| Tipos de cuantizacion | No disponible; los pesos se publican en `safetensors` (se menciona precisión de 32 bits para el checkpoint de 7B) |
| Idiomas soportados | No aplica (modelo de imagen); la model card figura con `en` |
| Licencia | `dinov3-license` (código del autor bajo MIT; pesos derivados de DINOv3 con la DINOv3 License) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

BiRefNet-V2 utiliza un backbone DINOv3 para localizar el objeto de interés y una rama de refinado de detalles locales que corrige los bordes de la máscara. El processor redimensiona la imagen a 1024x1024 antes de pasar por el modelo, y la salida es un mapa de probabilidad de primer plano por píxel que se reescala al tamaño original o al solicitado. El checkpoint `dis5k_l` emplea el backbone DINOv3-L; el repositorio incluye variantes con DINOv3-S+, DINOv3-B, DINOv3-H+ y DINOv3-7B.

Cada checkpoint se entrena para una tarea concreta: los `dis5k_*` usan el conjunto DIS5K (segmentación de objetos con detalle fino); `cod_l` usa COD10K-TR y CAMO-TR (objetos camuflados); y los `hrsod_*` usan DUTS-TR, HRSOD-TR y UHRSD-TR (objeto más destacado en imágenes de alta resolución). La model card no detalla el número de tokens, el esquema de aumento de datos, el proceso de optimización ni si hubo fases de ajuste fino con RLHF o DPO, que no tienen sentido directo en una tarea de segmentación supervisada.

La innovación destacable es la separación explícita entre localización (backbone DINOv3, preentrenado con métodos auto-supervisados de última generación) y refinado de bordes, junto con la distribución de los pesos en un formato estándar de `transformers`. La model card declara que la paridad numérica con la implementación del autor se ha verificado con una tolerancia sobre tres imágenes fijas.

## Capacidades

- Segmentación binaria de primer plano y fondo sobre imágenes RGB.
- Resolución de salida configurable: el modelo produce una máscara por píxel y se reescala al tamaño pedido.
- Manejo de formas finas y detalladas, pensado específicamente para objetos con contornos complejos (tarea DIS).
- Variantes especializadas: objetos camuflados (`cod_l`), objetos destacados en alta resolución (`hrsod_*`), y cinco tamaños de backbone para elegir coste/calidad.
- Uso de la máscara como canal alfa para sustituir el fondo en diseño gráfico o composición.
- Compatible con `transformers` y con los `pipeline` de Hugging Face (`endpoints_compatible` en los tags).
- No hace clasificación de objetos, etiquetado semántico por instancia ni separación de varios objetos del primer plano.
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento; es un modelo puramente visual.

## Casos de uso

- Eliminación de fondo en flujos de diseño gráfico: el modelo separa el sujeto principal con bordes finos y devuelve una máscara que se usa como alfa en la composición; es adecuado porque el refinador de bordes está diseñado para preservar detalles finos.
- Recorte automático en catálogos de e-commerce: procesar lotes de fotografías de producto, generar máscaras y sustituir el fondo por blanco o por escenas de marca; se usa `dis5k_l` por defecto o `dis5k_s_plus` si la GPU es limitada.
- Preparación de assets para edición y motion graphics: generar alfas sobre objetos con pelo, redes o tejidos, donde los modelos clásicos de segmentación suelen degradar los bordes.
- Segmentación de objetos camuflados: usar `cod_l` en aplicaciones de análisis visual o juegos en los que el objeto comparte color y textura con el fondo.
- Extracción del sujeto principal en fotografías de alta resolución: usar los checkpoints `hrsod_*` para fotografías publicitarias o de paisaje en las que hay un único objeto destacado y se necesita un recorte limpio.
- Investigación académica en segmentación dicotómica: emplear los checkpoints como línea base reproducible en DIS5K, COD10K y HRSOD en experimentos comparativos, aprovechando la verificación de paridad con la implementación del autor.
- Pipeline de composición automática a partir de imágenes de usuario: integrando el modelo como paso de preprocesado dentro de un generador de layouts; el repositorio de referencia expone un paquete `laygen` que agrupa la dependencia `birefnet`.

## Benchmarks y rendimiento

Los resultados declarados en el `model-index` de la model card son escasos y no incluyen métricas de precisión sobre DIS5K, COD10K ni HRSOD.

| Benchmark | Conjunto / protocolo | Metrica | Valor |
|---|---|---|---|
| BiRefNet-V2 DIS5K DINOv3-L | Tres imágenes RGB fijas de 1024x1024 (CPU High-RAM parity fixture) | Vendor parity | tolerance-verified (verified: false) |

No se han publicado en la informacion disponible resultados numericos de MMLU, HumanEval, GSM8K ni equivalentes; tampoco de métricas habituales de segmentación como mIoU, S-measure, F-measure o E-measure sobre DIS5K, aunque la model card remite a la lista de modelos del repositorio del autor para consultar la precisión de cada checkpoint.

## Requisitos de hardware

- No hay una tabla de VRAM por checkpoint en la model card. El único dato directo es que `dis5k_7b` pesa 27 GB en 32 bits, lo que implica que necesita al menos una GPU con esa capacidad o cuantización adicional; el resto de checkpoints no publica tamaño.
- Backbones disponibles: DINOv3-S+, DINOv3-B, DINOv3-L, DINOv3-H+ y DINOv3-7B. Cuanto mayor el backbone, más VRAM y menor probabilidad de caber en GPUs de consumo. Se recomienda empezar por `dis5k_s_plus` o `dis5k_b` en equipos modestos.
- El checkpoint `dis5k_l` es el recomendado por los autores para extracción de objetos con detalle fino; su huella de VRAM no se reporta, pero un backbone L suele requerir GPUs profesionales (A100, H100, L40S) o una RTX 4090 en la práctica si se cuantiza.
- Para `dis5k_7b` se recomienda como mínimo una GPU con 40-80 GB (A100 80GB o H100) en precisión de 32 bits; no se documentan recetas de cuantización (int8, fp16, bf16) en la model card.
- El autor ha verificado la ejecución en CPU con configuración "High-RAM" sobre tres imágenes de 1024x1024, así que es posible la inferencia en CPU a costa de latencia.
- Opciones de despliegue: `transformers` (los pesos están en `safetensors` y los tags incluyen `endpoints_compatible`). No se menciona soporte de vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de segmentación de imagen.
- El paquete de referencia del autor (`laygen` + `birefnet`) se instala desde GitHub; la model card no publica latencia ni throughput.

## Comparativa con modelos similares

La model card no incluye una tabla comparativa con otros modelos de segmentación. A continuacion se comparan los checkpoints de la propia familia, que son las alternativas directas disponibles en el repositorio:

| Checkpoint | Backbone | Entrenamiento | Uso previsto | Paridad verificada |
|---|---|---|---|---|
| `dis5k_s_plus` | DINOv3-S+ | DIS5K | Mayor ligereza, calidad menor | No indicado |
| `dis5k_b` | DINOv3-B | DIS5K | Compromiso tamaño/calidad | No indicado |
| `dis5k_l` | DINOv3-L | DIS5K | Opción por defecto del autor para DIS | Sí (fixture de paridad, no verificado) |
| `dis5k_h_plus` | DINOv3-H+ | DIS5K | Mayor capacidad, más coste | No indicado |
| `dis5k_7b` | DINOv3-7B | DIS5K | Máxima capacidad, 27 GB en 32 bits | No indicado |
| `cod_l` | DINOv3-L | COD10K-TR, CAMO-TR | Objetos camuflados | No indicado |
| `hrsod_duts_l` | DINOv3-L | DUTS-TR | Objeto destacado en alta resolución | No indicado |
| `hrsod_hu_l` | DINOv3-L | HRSOD-TR, UHRSD-TR | Fotografía publicitaria o editorial | No indicado |
| `hrsod_dhu_l` | DINOv3-L | DUTS-TR + HRSOD-TR + UHRSD-TR | Variante combinada | No indicado |

Frente a otros modelos de segmentación publicados (por ejemplo, los propios BiRefNet originales o modelos basados en SAM), la model card no proporciona comparación cuantitativa; por tanto, no disponible.

## Limitaciones y advertencias

- `dis5k_7b` ocupa 27 GB en precisión de 32 bits; su descarga e inferencia requieren hardware muy superior al de consumo habitual.
- Cada checkpoint está entrenado para una tarea concreta. Aplicar `cod_l` a fotografías generales, o `hrsod_*` a objetos camuflados, degrada el resultado de forma previsible.
- El modelo solo separa primer plano de fondo: no etiqueta objetos ni distingue varios objetos del primer plano, así que no es válido para tareas de segmentación semántica o por instancia.
- La licencia de los pesos es la DINOv3 License, no MIT: el código del autor sí es MIT, pero la redistribución de pesos obliga por la sección 1(b)(i) a mantener los mismos términos e incluir una copia de la licencia.
- La model card advierte de que los términos de los conjuntos de datos de entrenamiento (DIS5K, COD10K, CAMO, DUTS, HRSOD, UHRSD) no han sido revisados por el proyecto; hace falta verificarlos antes de uso comercial.
- No se documentan sesgos demográficos ni de otro tipo, pero la segmentación se nutre de los datasets citados y puede heredar su sesgo hacia ciertos tipos de escena y objeto.
- La paridad declarada con la implementación del autor está marcada como `verified: false` en el `model-index`, y se prueba solo con tres imágenes fijas; no cubre entradas reales arbitrarias.
- El modelo consume imágenes de 1024x1024, por lo que perderá detalle en fotografías muy grandes que no se remuestreen previamente.
- Los datos de benchmark son insuficientes: no hay métricas numéricas de segmentación publicadas en esta ficha, por lo que no se puede evaluar el rendimiento real frente a versiones anteriores sin consultar el repositorio del autor.
- El repositorio ocupa 37,1 GB en total; descargarlo completo no es necesario si solo se va a usar un checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/creative-graphic-design/birefnet-v2-dis
- Checkpoints originales del autor: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Repositorio de código: https://github.com/ZhengPeng7/BiRefNet-V2/tree/48156c6d3e6966f61755604aa681a423e2e68d49
- Lista de modelos y precisiones del autor: https://github.com/ZhengPeng7/BiRefNet-V2/blob/48156c6d3e6966f61755604aa681a423e2e68d49/README.md#L170-L206
- Paper: https://arxiv.org/abs/2611.11272
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Licencia MIT del código del autor: https://github.com/ZhengPeng7/BiRefNet-V2/blob/48156c6d3e6966f61755604aa681a423e2e68d49/LICENSE
- Paquete `laygen` del autor: https://github.com/creative-graphic-design/design-generators
- Documentacion de `transformers`: https://huggingface.co/docs/transformers/index
