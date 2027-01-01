# FrugalSDCPP/Krea-2-Turbo-INT8-INT4

## Resumen

Krea-2-Turbo-INT8-INT4 es un paquete de cuantizaciones no oficiales del modelo de generación de imágenes krea/Krea-2-Turbo, publicado por el usuario FrugalSDCPP el 28 de diciembre de 2026. Su objetivo es hacer viable la inferencia de un modelo de difusión de texto a imagen de gran tamaño (26,28 GB en bf16) en equipos domésticos con poca VRAM o incluso sin GPU dedicada, mediante cuantización a 8 y 4 bits.

Los pesos se han generado directamente desde los ficheros bf16 originales (no desde copias fp8 preexistentes) y se distribuyen en formato safetensors con el layout `comfy_quant` (convrot) de ComfyUI. El repositorio incluye dos variantes: una INT8 de 12,83 GB y una INT4 de 6,42 GB, con 19,3 GB de tamaño total de repo.

El modelo base resuelve generación de imágenes artísticas a partir de texto, funciona con los LoRAs de estilo oficiales de Krea 2 y ocupa la pipeline `text-to-image`. Es relevante porque permite ejecutar un modelo de difusión de última generación en GPUs consumer de 2 a 8 GB o en CPU pura, algo inviable con los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion texto a imagen (arquitectura interna no disponible) |
| Parametros totales | no disponible (tamano de pesos: 26,28 GB en bf16, 12,83 GB en int8, 6,42 GB en int4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; resolucion de salida de 512 a 2048 px) |
| Tipos de cuantizacion | INT8 y INT4 (esquema `comfy_quant` / convrot de ComfyUI) |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Krea-2-Turbo en la documentación proporcionada. Se sabe que es un modelo de difusión texto a imagen, que en su versión original en bf16 pesa 26,28 GB, y que requiere componentes externos para funcionar: un codificador de texto Qwen3-VL 4B (disponible cuantizado en INT8 en el repo FrugalSDCPP/Text-Encoders-INT8-INT4) y un VAE de la familia Qwen Image (`qwen_image_vae.safetensors`, en FrugalSDCPP/VAE).

Las cuantizaciones se han producido desde los pesos bf16 originales usando la herramienta FrugalSDCPP (versión 0.3.0 o superior), que ofrece modos INT8, mixto e INT4. El autor indica que la variante INT8 se acerca más al original y que la INT4 conserva la escena pero puede alterar detalles pequeños. Los checksums SHA-256 de los ficheros están en `SHA256SUMS`. No hay información disponible sobre los datos de entrenamiento, número de tokens o técnicas de ajuste (RLHF/DPO).

## Capacidades

- Generación de imágenes a partir de descripciones textuales en inglés (el ejemplo de la model card usa un prompt en inglés).
- Resoluciones de salida de 512 a 2048 píxeles.
- Compatibilidad con los LoRAs de estilo oficiales de Krea 2.
- Inferencia rápida: 8 pasos de muestreo (mínimo recomendado: 4), CFG 1, sampler euler y scheduler simple.
- Ejecución en GPU consumer de poca memoria (2-6 GB) mediante la variante INT4.
- Ejecución en CPU sin GPU dedicada.
- Soporte de cuantización desde los pesos originales mediante la aplicación FrugalSDCPP.
- No se documentan capacidades de tool calling, agentes ni control por imagen en la información disponible.

## Casos de uso

- Ilustración artística en equipos de gama baja: la variante INT4 de 6,42 GB permite generar imágenes a 512x512 en unos 214 s en una GT 1030 de 2 GB y en unos 241 s en un Core i3-12100 sin GPU, según las mediciones publicadas.
- Prototipado rápido de conceptos visuales: la variante INT8 en una RTX 5060 de 8 GB genera una imagen de 1024x1024 en 13 s (con el modelo ya cargado) a 8 pasos, adecuada para iterar prompts en sesiones de diseño.
- Generación por lotes en equipos de escritorio: 11 s por imagen a 512x512 (incluyendo carga del modelo) en una RTX 5060 con 8 GB permite producir conjuntos de imágenes para pruebas de calidad o carpetas de variantes.
- Aplicaciones embebidas o sin GPU: el rendimiento de 241 s por imagen en un i3-12100 con 16 GB de RAM permite integrar la generación en aplicaciones de escritorio con requisitos mínimos de hardware.
- Estilización con LoRAs de Krea 2: al conservar la compatibilidad con los LoRAs oficiales de estilo, sirve para generar imágenes con estilos concretos en máquinas donde el modelo bf16 no cabe.
- Evaluación de cuantizaciones: los ficheros se pueden usar para comparar fidelidad frente al modelo original bf16, dado que ambos están disponibles y el autor documenta que INT8 es más fiel y INT4 tiende a perder detalle fino.
- Despliegue educativo o de investigación sin GPU: la ejecución en CPU permite reproducir los resultados del modelo en portátiles y estaciones de trabajo sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (FID, CLIP score, MMLU o similares) en la informacion disponible. El autor publica mediciones de tiempo de inferencia por equipo:

| Equipo | Variante y resolución | Pasos | Tiempo |
|---|---|---|---|
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | INT4, 512x512 | 8 | 11 s (carga incluida) |
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | INT4, 1024x1024 | 8 | 18 s (carga incluida) |
| GeForce GT 1030 2 GB, Core i3-12100F | INT4, 512x512 | 8 | 214 s |
| Sin GPU, Core i3-12100, 16 GB RAM | INT4, 512x512 | 8 | 241 s |
| GeForce RTX 5060 8 GB | INT8, 1024x1024 (modelo ya en memoria) | 8 | 13 s |

## Requisitos de hardware

- VRAM estimada: entre 2 y 6 GB con la variante INT4; 32 GB de RAM o más recomendados para INT8 (mejor fidelidad).
- GPU recomendadas: RTX 5060 de 8 GB para un uso cómodo (11-18 s por imagen); GT 1030 de 2 GB funciona en modo lento (214 s).
- Cabe en GPU consumer: sí, incluso en tarjetas de 2 GB (GT 1030) con la variante INT4.
- Ejecución sin GPU: sí, en CPU (Core i3-12100, 16 GB de RAM, 241 s a 512x512).
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux). El layout `comfy_quant` (convrot) es el de ComfyUI, aunque el autor solo verificó los ficheros en FrugalSDCPP.
- Componentes adicionales necesarios: codificador de texto `qwen3vl_4b_fsdcpp_int8.safetensors` y VAE `qwen_image_vae.safetensors`.
- Ajustes recomendados: 8 pasos (mínimo 4), CFG 1, sampler euler, scheduler simple.
- Latencia y throughput: de 11 s a 241 s por imagen según hardware y variante, como se detalla en la tabla de rendimiento.

## Comparativa con modelos similares

| Modelo | Pesos | Cuantizacion | Hardware minimo observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Turbo (original bf16, krea/Krea-2-Turbo) | 26,28 GB | bf16 | no disponible | Krea 2 Community License | HF oficial con login y aceptación de licencia |
| Krea-2-Turbo-INT8-INT4 (este repo) | 12,83 GB (int8) / 6,42 GB (int4) | INT8 / INT4 | GPU 2 GB o CPU | Krea 2 Community License | HF público (repositorio de terceros) |
| Otros modelos texto a imagen cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con otros modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de terceros: no es un lanzamiento oficial de los autores de Krea 2 y no está respaldado por ellos.
- Fidelidad reducida: la variante INT4 conserva la escena pero puede alterar los detalles pequeños respecto al modelo original; incluso INT8 se aleja del bf16.
- Licencia: la Krea 2 Community License exige que quien despliegue el modelo use filtros de contenido, y estos ficheros no incluyen ninguno; incumplir esa obligación tiene implicaciones legales.
- Garantías: los ficheros se ofrecen "tal cual", sin garantía de ningún tipo, con las exclusiones de garantía y límites de responsabilidad de la licencia.
- Compatibilidad verificada solo en FrugalSDCPP; los pesos usan el layout `comfy_quant` (convrot) de ComfyUI, pero su funcionamiento en ComfyUI no está comprobado por el autor.
- Depende de un codificador de texto Qwen3-VL 4B y un VAE específicos; no es un paquete autocontenido.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que implica poca validación de la comunidad.
- Idiomas soportados no disponibles; no se documenta la cobertura lingüística de los prompts.
- Riesgo de alucinación en los prompts largos o ambiguos: no documentado por el autor, pero inherente a los modelos de difusión; no hay datos de evaluación de fidelidad al prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/Krea-2-Turbo-INT8-INT4
- Modelo base oficial: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (PDF): https://huggingface.co/FrugalSDCPP/Krea-2-Turbo-INT8-INT4/blob/main/LICENSE.pdf
- Codificadores de texto cuantizados: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- Ficheros VAE: https://huggingface.co/FrugalSDCPP/VAE
- Aplicación FrugalSDCPP (GitHub): https://github.com/Rogala/FrugalSDCPP
