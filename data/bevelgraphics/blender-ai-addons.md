# BevelGraphics/blender-ai-addons

## Resumen

BevelGraphics/blender-ai-addons no es un modelo de IA en sentido estricto, sino un repositorio de assets descargables (8,8 GB) que los complementos de Blender de Bevel Graphics obtienen al pulsar "Set Up AI" o instalar un motor. Reúne conversiones a ONNX de modelos de terceros, copias sin modificar de modelos ya publicados y binarios compilados de un motor de remallado, cada uno con su propia licencia.

El repositorio agrupa cuatro familias: Marigold IID Appearance v1-1 en tres variantes (ONNX estándar, fp16 para GPU e int8 para equipos con 8 GB de RAM), LaMa big-lama en ONNX, Stable Diffusion 1.5 Inpainting en ONNX fp16 y el motor QuadWild-BiMDF compilado para Windows, macOS y Linux. Cada carpeta está fijada por commit y SHA-256 dentro del complemento, de modo que este solo acepta esos archivos exactos.

Su relevancia es práctica: actúa como espejo de distribución para que los complementos de Blender funcionen sin depender de los repositorios originales, con alternativas de cuantización según el hardware disponible. No contiene pesos propios ni modelos entrenados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de assets con varios modelos ONNX (Marigold IID, LaMa, Stable Diffusion 1.5 Inpainting) y binarios de QuadWild-BiMDF |
| Parametros totales | No disponible (depende de cada modelo incluido) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX fp32, ONNX fp16 (UNet a media precision), ONNX int8 (UNet cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | Mixta (mixed): Open RAIL++-M para Marigold, Apache-2.0 para LaMa, CreativeML Open RAIL-M para SD 1.5 Inpainting, GPL-3.0 para QuadWild-BiMDF |
| Formato de pesos | ONNX y binarios compilados (zips por plataforma) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos. Incluye conversiones y copias de modelos preexistentes: Marigold IID Appearance v1-1 (estimación de apariencia/imperfecciones de superficie) convertido a ONNX en tres variantes de precisión; LaMa big-lama (inpainting) como copia sin modificar en ONNX; Stable Diffusion 1.5 Inpainting como copia sin modificar en ONNX fp16; y QuadWild-BiMDF, un motor de remallado cuadrangular compilado para tres sistemas operativos.

Las variantes de Marigold difieren en la precisión del UNet: la estándar, una fp16 orientada a GPU y una int8 pensada para equipos con 8 GB de RAM. Los complementos recurren al repositorio original si este no está accesible.

## Capacidades

- Inpainting de texturas mediante LaMa y Stable Diffusion 1.5 Inpainting (modo de alta calidad).
- Generación de imperfecciones de superficie mediante Marigold IID Appearance v1-1.
- Remallado cuadrangular mediante QuadWild-BiMDF.
- Ejecución en ONNX Runtime, con variantes de precisión para GPU y para equipos con poca RAM.
- Integración directa en Blender a través de los complementos de Bevel Graphics.
- No incluye capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Reparación de texturas en Blender: el complemento descarga LaMa o SD 1.5 Inpainting en ONNX y aplica inpainting sobre UV maps dañados; la variante fp16 de SD 1.5 ofrece un modo de mayor calidad en GPU.
- Generación de imperfecciones de superficie: Marigold IID Appearance v1-1 produce mapas de desgaste, suciedad o variación de material que se aplican como capas en el shader.
- Remallado de mallas escaneadas: QuadWild-BiMDF convierte mallas trianguladas densas en topología cuadrangular limpia para animación o subdivisión.
- Despliegue en estaciones de trabajo sin GPU: la variante int8 de Marigold está pensada para equipos con 8 GB de RAM, permitiendo usar el complemento en portátiles.
- Distribución reproducible de dependencias: al fijar cada carpeta por commit y SHA-256, los complementos garantizan que el usuario descarga exactamente los binarios esperados.
- Uso offline en estudios: al ser un espejo local de los modelos, permite instalar los motores sin depender de la disponibilidad de los repositorios originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de cada modelo. Marigold int8 está diseñado para equipos con 8 GB de RAM; las variantes fp16 y estándar requieren GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: las variantes fp16 están orientadas a GPU; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime dentro de los complementos de Blender; binarios nativos de QuadWild-BiMDF para Windows, macOS y Linux.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | BevelGraphics/blender-ai-addons | prs-eth/marigold-iid-appearance-v1-1 | Carve/LaMa-ONNX |
|---|---|---|---|
| Tipo | Repositorio de assets (espejo) | Modelo original | Modelo original en ONNX |
| Contenido | Marigold (3 variantes), LaMa, SD 1.5 Inpainting, QuadWild | Marigold IID Appearance v1-1 | LaMa big-lama ONNX |
| Licencia | Mixta | Open RAIL++-M | Apache-2.0 |
| Disponibilidad | Espejo con fijado por SHA-256 | Repositorio original | Repositorio original |

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier evaluación de calidad debe remitirse a los modelos originales enlazados.
- La licencia es mixta y cada carpeta tiene su propia licencia; el uso comercial está permitido en Marigold (Open RAIL++-M) y SD 1.5 (CreativeML Open RAIL-M), pero con restricciones de uso recogidas en sus anexos.
- QuadWild-BiMDF se distribuye bajo GPL-3.0, lo que impone obligaciones de licencia copyleft si se integra en productos derivados.
- El repositorio pesa 8,8 GB, lo que puede ser problemático en entornos con ancho de banda o almacenamiento limitados.
- No se dispone de información sobre idiomas, contexto ni benchmarks, al no tratarse de un modelo de lenguaje.
- Los binarios de QuadWild están compilados por plataforma; no se detalla compatibilidad con arquitecturas distintas de las publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BevelGraphics/blender-ai-addons
- Marigold IID Appearance v1-1: https://huggingface.co/prs-eth/marigold-iid-appearance-v1-1
- LaMa ONNX: https://huggingface.co/Carve/LaMa-ONNX
- LaMa (repositorio original): https://github.com/advimman/lama
- Stable Diffusion 1.5 Inpainting ONNX fp16: https://huggingface.co/RanaLLC/stable-diffusion-v1-5-inpainting-onnx-fp16
- Stable Diffusion 1.5 Inpainting: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-inpainting
- QuadWild-BiMDF: https://github.com/cgg-bern/quadwild-bimdf
