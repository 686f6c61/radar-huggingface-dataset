# maxexcloo/flashvsr-plus-radiance

## Resumen

FlashVSR+ (BF16) for Radiance es una conversión del modelo de superresolución de vídeo FlashVSR_plus, desarrollado por ruchangyao, a un contenedor `.rad` compatible con el runtime Radiance. El modelo original es un upscaler de vídeo basado en difusión (DiT) que restaura detalle en secuencias de baja calidad, y esta variante empaqueta los pesos en precisión BF16 para su uso directo en los endpoints `/v1/videos` y `/v1/images/edits` de Radiance.

La relevancia de esta ficha es limitada: se trata de una conversión de formato, no de un modelo nuevo. El autor del repo (maxexcloo) no aporta model card técnica propia, benchmarks ni detalles de entrenamiento; toda la información sustantiva procede del modelo base `ruchangyao/FlashVSR_plus`. El repo ocupa 3,5 GB y contiene un único archivo de pesos (`flashvsr-plus-bf16.rad`) con SHA-256 publicado.

El modelo está orientado a un caso de uso muy concreto —superresolución de vídeo e imágenes dentro del ecosistema Radiance— y no es un LLM ni un modelo multimodal de propósito general, por lo que no aplican métricas como MMLU o HumanEval.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión basada en transformer (DiT) para superresolución de vídeo; pesos derivados de `turbo/dit.safetensors`, `turbo/lq_proj_in.safetensors` y `TCDecoder.ckpt` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | BF16 (única variante publicada en este repo) |
| Idiomas soportados | no disponible (modelo de imagen/vídeo, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance); el modelo base publica safetensors y checkpoint |
| Tamaño del repo | 3,5 GB |
| SHA-256 del archivo | `f1ca0e1800938f61336b5dcb1496436b2e66a660e755c1be4fdc91fb6670c265` |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura ni el entrenamiento; solo documenta el proceso de conversión. Según la información disponible, los pesos provienen de tres componentes del release de `ruchangyao/FlashVSR_plus`: el transformer de difusión (`turbo/dit.safetensors`), la proyección de entrada de baja calidad (`turbo/lq_proj_in.safetensors`) y el decodificador (`TCDecoder.ckpt`), junto con `prompt_tensor/posi_prompt.pth`. La nomenclatura (DiT, `lq_proj_in`, decodificador temporal) es coherente con un pipeline de superresolución de vídeo basado en difusión con acondicionamiento por prompt posicional, pero no se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo etapas de ajuste fino o RLHF.

La innovación técnica destacable de esta ficha es el propio proceso de conversión: se realizó con la herramienta `rad-convert` y la receta `data/recipes/flashvsr-plus-bf16.recipe`, y el autor verificó reproducibilidad ejecutando dos conversiones adicionales con Radiance 2.10.0 que coincidieron byte a byte salvo por la fecha de compilación en la cabecera. Esto aporta garantías de integridad del artefacto, no del modelo.

## Capacidades

- Superresolución de vídeo: restauración de detalle en secuencias de baja calidad mediante un pipeline de difusión.
- Superresolución de imágenes: el modelo se expone también a través del endpoint `/v1/images/edits` de Radiance.
- Acondicionamiento por prompt posicional (`posi_prompt.pth`), presumiblemente para controlar la escala o el nivel de detalle de la reconstrucción.
- Integración nativa con el runtime Radiance mediante el contenedor `.rad`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe: no es un modelo de lenguaje.

## Casos de uso

- Restauración de archivo audiovisual: upscaling de grabaciones antiguas o de baja resolución a resoluciones superiores dentro de un pipeline Radiance, aprovechando el endpoint `/v1/videos` para procesar lotes de clips.
- Postproducción de vídeo: mejora de material rodado con cámaras de gama baja o con compresión agresiva antes de la edición final, reduciendo artefactos de compresión y recuperando texturas.
- Mejora de miniaturas y fotogramas: uso del endpoint `/v1/images/edits` para escalar fotogramas clave o imágenes fijas extraídas de vídeo que se emplearán como portadas o material promocional.
- Pipeline de streaming o VOD: integración en un servicio que recibe vídeo de baja calidad de usuarios y devuelve una versión mejorada, siempre que la latencia del pipeline de difusión sea aceptable para el caso de uso.
- Investigación en restauración de vídeo: reproducción de resultados del modelo base FlashVSR_plus en un entorno Radiance con pesos verificados por SHA-256, útil para comparativas reproducibles.
- Evaluación de formatos de contenedor: uso del artefacto como caso de prueba para validar la conversión `.rad` y la compatibilidad de Radiance 2.10.0 con modelos de difusión de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas de PSNR, SSIM, LPIPS ni comparativas con otros upscalers, y tampoco se han proporcionado datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El archivo de pesos BF16 ocupa 3,5 GB, por lo que el peso en memoria es de al menos esa cifra; a ello hay que sumar las activaciones del pipeline de difusión de vídeo, que dependen de la resolución y del número de fotogramas y no están documentadas.
- GPU recomendadas: no disponible. Por el tamaño de pesos, cabría en GPUs consumer con 8-12 GB o más, pero la memoria de activaciones para vídeo puede elevar el requisito por encima de eso.
- Compatibilidad con GPU consumer: probable en términos de pesos, no confirmada para el pipeline completo.
- Opciones de despliegue: runtime Radiance (endpoints `/v1/videos` y `/v1/images/edits`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxexcloo/flashvsr-plus-radiance | Conversión `.rad` de FlashVSR_plus (BF16) | no disponible | no aplica | Apache 2.0 | Hugging Face, 3,5 GB |
| ruchangyao/FlashVSR_plus | Modelo base de superresolución de vídeo | no disponible | no aplica | Apache 2.0 | Hugging Face (safetensors y checkpoint) |
| Otros upscalers de vídeo (p. ej. Real-ESRGAN, BasicVSR++) | Superresolución de vídeo | no disponible en la información proporcionada | no aplica | variable según modelo | Hugging Face / GitHub |

La única comparativa fiable que permite la información disponible es entre esta conversión y su modelo base: mismos pesos, misma licencia, distinto formato de empaquetado y distinto runtime de destino. No se dispone de datos de rendimiento para comparar con alternativas de la categoría.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: cualquier limitación del modelo base FlashVSR_plus se hereda íntegramente.
- No hay model card técnica del modelo base en la información proporcionada, por lo que se desconocen sesgos, dominios de entrenamiento y comportamiento fuera de distribución.
- Riesgo de artefactos propios de la superresolución con difusión: alucinación de texturas y detalle inexistente en la fuente, especialmente en caras y texto.
- La licencia Apache 2.0 del modelo base se mantiene; la conversión no otorga derechos adicionales. Es apta para uso comercial, pero conviene verificar la licencia del modelo base y de los componentes incluidos (`TCDecoder.ckpt`, `posi_prompt.pth`).
- Dependencia estricta del runtime Radiance: el contenedor `.rad` no es portable a otros frameworks sin reconversión.
- Repo con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- No se documentan requisitos de memoria para vídeo de alta resolución ni límites de número de fotogramas.
- La fecha de creación del repo (2026-12-17) y la ausencia de pipeline declarado en Hugging Face limitan la validación automática del artefacto.

## Enlaces

- Repo de la conversión: https://huggingface.co/maxexcloo/flashvsr-plus-radiance
- Modelo base: https://huggingface.co/ruchangyao/FlashVSR_plus
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
