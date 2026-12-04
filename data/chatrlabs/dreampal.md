# chatrlabs/Dreampal

## Resumen

Dreampal es un modelo de generación de imágenes texto-a-imagen desarrollado por Chatr Labs, publicado en Hugging Face bajo el identificador `chatrlabs/Dreampal`. Se trata de un checkpoint de la familia SDXL/Pony, derivado de los modelos ChatrXL Uncensored del mismo autor, orientado a generación local sin filtros de prompt ni verificadores de seguridad en la salida. La model card lo presenta como una familia de dos builds completos: uno de calidad a 20 pasos y otro acelerado con DMD2 a 8 pasos.

El modelo se distribuye como checkpoints FP16 autónomos de 6,94 GB cada uno, con VAE y ambos text encoders incluidos, por lo que no requiere descargar el modelo base. Está pensado para integrarse directamente en ComfyUI (probado con la versión 0.43.0 y nodos nativos) o en Diffusers mediante `StableDiffusionXLPipeline`, y emplea el prefijo de puntuación característico de la familia Pony (`score_9, score_8_up, score_7_up`).

Su relevancia actual radica en la combinación de dos modos de inferencia en un mismo release: un build de calidad con 20 pasos, CFG 5.0 y sampler `euler_a`, y un build DMD2 con 8 pasos, CFG 1.1 y sampler LCM, pensado para previsualizaciones e iteración rápida. El repositorio ocupa 13,9 GB e incluye embeddings requeridos y flujos de trabajo listos para usar. La licencia es propietaria (`chatrlabs-model-license-1.0`), lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente basada en SDXL (familia Pony); builds con destilación DMD2 y LCM |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); resolución nativa 1024 × 1024, 768 × 1152 y 832 × 1216 |
| Tipos de cuantización | FP16 (checkpoints publicados); no se documentan otras variantes |
| Idiomas soportados | no disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | chatrlabs-model-license-1.0 (propietaria, etiquetada como `other`) |
| Formato de pesos | safetensors (checkpoint único con VAE y text encoders incluidos); embeddings en safetensors |

## Arquitectura y entrenamiento

Dreampal es un modelo de difusión latente de la familia SDXL, con linaje declarado Pony y derivado de los checkpoints ChatrXL Uncensored del mismo autor. La model card describe dos builds: el build de calidad pertenece a la línea v3.3 y se muestrea a 20 pasos con CFG 5.0 y `euler_a`; el build rápido es una destilación DMD2 basada en el checkpoint v3.2, con 8 pasos, CFG 1.1 y sampler LCM. El autor advierte explícitamente de que el build DMD2 no es una destilación del build de calidad v3.3, por lo que pueden aparecer diferencias de composición entre ambos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (poco habituales en modelos de difusión). Cada checkpoint incluye el VAE y los dos text encoders de SDXL, lo que lo convierte en un archivo autónomo que no necesita el modelo base. Se incluyen dos embeddings propietarios: `ChatrXL_General_Positives_V1_PRO` (positivo) y `ChatrXL_Anatomy_Negatives_V1_PRO` (negativo), y se documenta compatibilidad opcional con IP-Adapter a escala 0.1.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución nativa de 1024 × 1024, 768 × 1152 y 832 × 1216.
- Dos modos de inferencia: calidad (20 pasos, CFG 5.0, `euler_a`) y rápido (8 pasos, CFG 1.1, LCM).
- Prompting estilo Pony con prefijo de puntuación `score_9, score_8_up, score_7_up` y embeddings positivos y negativos dedicados.
- Generación sin filtro de prompt ni verificador de seguridad de salida incorporado en el release.
- Control de estilo mediante CFG: valores cercanos a 4 producen resultados más suaves y fotográficos; cercanos a 6, mayor contraste y saturación.
- Integración opcional con IP-Adapter (escala 0.1) para condicionamiento por imagen.
- Compatibilidad con ComfyUI (flujos incluidos, probados con la versión 0.43.0) y con Diffusers mediante `StableDiffusionXLPipeline`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento: es exclusivamente un modelo de generación de imágenes.

## Casos de uso

- Iteración rápida de conceptos: el build DMD2 a 8 pasos permite generar borradores y previsualizaciones en una fracción del tiempo del build de calidad, útil para explorar composiciones antes de renderizar la versión final a 20 pasos.
- Producción de ilustración y arte digital: el build de calidad con 20 pasos y CFG 5.0 está pensado para resultados finales con textura de piel natural y fotografía de 35 mm, según los ejemplos de prompt de la model card.
- Generación local en estación de trabajo: al ser checkpoints autónomos de 6,94 GB con VAE y text encoders incluidos, se puede desplegar sin dependencias del modelo base ni servicios en la nube.
- Integración en pipelines de ComfyUI: los flujos `chatrxl-quality.json` y `chatrxl-dmd2.json`, junto con sus copias en formato API, permiten automatizar la generación mediante la API de ComfyUI en flujos por lotes.
- Prototipado en Python con Diffusers: el uso con `StableDiffusionXLPipeline` y los schedulers `EulerAncestralDiscreteScheduler` y `LCMScheduler` facilita incorporar el modelo a scripts de investigación y experimentación.
- Creación de contenido sin restricciones de filtrado: el release no incorpora filtro de prompt ni verificador de salida, lo que lo hace adecuado para entornos controlados donde el operador asume la responsabilidad del contenido generado.
- Condicionamiento por imagen de referencia: con IP-Adapter a escala 0.1 se puede guiar el estilo o la composición a partir de una imagen de entrada en flujos de trabajo de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint FP16 pesa 6,94 GB, por lo que se necesita al menos esa cantidad de VRAM más el overhead de los text encoders y el VAE durante la carga.
- GPU recomendadas: no especificadas en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; el tamaño FP16 del checkpoint sugiere que encaja en GPUs de consumo con 12 GB o más de VRAM, aunque este dato no está documentado por el autor.
- Opciones de despliegue: ComfyUI (versión probada 0.43.0, solo nodos nativos) y Diffusers con PyTorch, transformers, accelerate, safetensors y pillow.
- Latencia y throughput: no disponibles; únicamente se documenta la diferencia de pasos entre builds (20 frente a 8), sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Familia | Pasos documentados | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dreampal (ChatrXL Uncensored) | SDXL/Pony | 20 (calidad) y 8 (DMD2) | 1024 × 1024, 768 × 1152, 832 × 1216 | chatrlabs-model-license-1.0 (propietaria) | Hugging Face, checkpoints FP16 de 6,94 GB |
| ChatrXL Uncensored | SDXL/Pony | 20 y 8 (DMD2) | no disponible en la información | chatrlabs-model-license-1.0 | Hugging Face, mismo autor |
| SDXL base | SDXL | no disponible en la información | 1024 × 1024 | licencia abierta de Stability AI (no verificada aquí) | Hugging Face |
| Modelos Pony derivados | Pony/SDXL | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contenido sin filtro: el release no incluye filtro de prompt ni verificador de seguridad de salida, y está etiquetado como `not-for-all-audiences` y `uncensored`; el operador asume toda la responsabilidad sobre el contenido generado.
- Licencia propietaria: `chatrlabs-model-license-1.0` con etiqueta `other`; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no están detalladas en la información disponible.
- Diferencias entre builds: el build DMD2 no es una destilación del build de calidad v3.3, por lo que la composición puede variar entre ambos y no deben tratarse como equivalentes.
- Dependencia de embeddings: el prompting requiere los embeddings `ChatrXL_General_Positives_V1_PRO` y `ChatrXL_Anatomy_Negatives_V1_PRO` y el prefijo de puntuación Pony; omitirlos puede degradar la calidad de forma notable.
- Idiomas: no se documentan idiomas soportados; los ejemplos de la model card están en inglés y no hay evidencia de buen rendimiento con prompts en castellano.
- Riesgo de sesgos y alucinación visual: no se documentan evaluaciones de sesgo ni de fidelidad al prompt; como todo modelo de difusión, puede generar anatomía incorrecta o contenido no solicitado, de ahí el embedding negativo de anatomía incluido.
- Sin benchmarks: no hay métricas publicadas (FID, CLIP score u otras) que permitan una evaluación objetiva frente a alternativas.
- Fecha de publicación: el repositorio figura creado el 25 de noviembre de 2026 y actualizado el 26 de noviembre de 2026, fechas que conviene verificar en el propio repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chatrlabs/Dreampal
- Checkpoint de calidad (20 pasos): https://huggingface.co/chatrlabs/ChatrXL-Uncensored/resolve/main/chatrxl-uncensored-fp16.safetensors?download=true
- Checkpoint DMD2 (8 pasos): https://huggingface.co/chatrlabs/ChatrXL-Uncensored/resolve/main/chatrxl-uncensored-dmd2-fp16.safetensors?download=true
- Playground: https://thechatr.ai/playground
- Repositorio GitHub con código y flujos de trabajo: https://github.com/chatrlabs/ChatrXL-Uncensored
- Modelo relacionado ChatrXL Uncensored: https://huggingface.co/chatrlabs/ChatrXL-Uncensored
