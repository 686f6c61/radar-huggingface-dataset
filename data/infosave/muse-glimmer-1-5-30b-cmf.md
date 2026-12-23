# infosave/Muse-Glimmer-1.5-30B-cmf

## Resumen

Muse-Glimmer-1.5-30B-cmf es una cuantización en formato CMF del modelo denso Muse Glimmer 1.5 30B de Meta, orientado a agentes y generación de código, con capacidad de lectura de imágenes. El repositorio, publicado por infosave, empaqueta el modelo en ficheros CMF individuales para `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python, junto con un drafter DFlash-2 para decodificación especulativa y un codificador de visión independiente.

El modelo base tiene 29,6 mil millones de parámetros y 52 capas, con un nivel de razonamiento configurable por petición (`low`, `medium`, `high`, `xhigh`). Esta versión cuantizada ofrece ficheros de 4 bits (q4tp) y 2 bits (q2tp), lo que permite ejecutarlo en tarjetas de 24 GB e incluso de 12 GB con tasas de generación de código de 32,5 y 57,1 tok/s respectivamente, según los datos del autor.

Su relevancia actual radica en que demuestra que un modelo de ~30B con visión y modo de razonamiento puede desplegarse en hardware de consumo mediante cuantización agresiva con pérdida de perplejidad moderada (1,2 % en 4 bits y 15,2 % en 2 bits sobre 30 720 tokens de cinco tipos de texto), todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse Glimmer 1.5 30B, 52 capas) |
| Parametros totales | 29,6B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp (4 bits calibrado, GPTQ) y q2tp (2 bits); formato CMF |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (ficheros `.cmf` para cortiq); drafter `.dflash.cmf`; codificador de visión `.vision.cmf` |
| Tamano del repositorio | 67,0 GB |
| Pipeline | image-text-to-text |
| Libreria | cortiq |
| Backends | CUDA, Vulkan, DX12 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros y 52 capas desarrollado por Meta para tareas de agentes y programación. Incorpora un modo de razonamiento obligatorio antes de responder, con esfuerzo configurable por petición mediante `--reasoning-effort` (`low`, `medium`, `high`, `xhigh`, siendo `xhigh` el valor por defecto). El muestreo recomendado por el autor es temperatura 1.0, top-p 0.95 y top-k 64.

La versión CMF añade dos componentes técnicos destacables: un drafter DFlash-2 para decodificación especulativa, que se carga automáticamente cuando reside junto al modelo y la GPU tiene capacidad para ambos, y un codificador de visión compartido entre cuantizaciones. La cuantización q4tp está calibrada y emplea GPTQ; la q2tp es más agresiva. El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo configurable (`low`, `medium`, `high`, `xhigh`).
- Generación de código: el autor reporta 32,5 tok/s en q4tp y 57,1 tok/s en q2tp sobre RTX 3060 en tareas de código.
- Generación de JSON estructurado: 81,4 tok/s en q2tp sobre RTX 3060.
- Comprensión de imágenes (image-text-to-text): lectura de gráficos, facturas, fotografías y preguntas de conteo; admite varias imágenes por petición mediante `--image` repetible o partes `image_url` en la API.
- Procesamiento de imágenes con presupuesto de tokens: 1 token por cada 28 × 28 píxeles, máximo 4 096 tokens por imagen, reducible con `--image-max-pixels` o `CMF_MUSE_IMAGE_MAX_PIXELS`.
- Multilingüe en inglés, chino y ruso, incluyendo preguntas sobre imágenes en ruso.
- Modo servidor compatible con la API `/v1/chat/completions` (formato OpenAI) con soporte de `image_url` como `data:` URL, enlace `http(s)://` o ruta local.
- Decodificación especulativa con drafter DFlash-2 para acelerar la generación.

## Casos de uso

- Extracción de datos de facturas y documentos: el modelo lee facturas A4 con letra pequeña y responde preguntas verificables sobre número de factura, importe, moneda y líneas de pedido, como demuestra el ejemplo del autor con la factura 48213 (total 648,29 EUR, 14 cajas de conexión).
- Generación de código en producción: con 32,5 tok/s en q4tp sobre una L4 de 24 GB y soporte de razonamiento configurable, puede integrarse en pipelines de asistencia a programadores o generación de funciones aisladas como `merge_intervals`.
- Generación de JSON estructurado a alta velocidad: los 81,4 tok/s en q2tp sobre una RTX 3060 lo hacen adecuado para tareas de extracción y formateo de datos en entornos con GPU de consumo.
- Análisis de gráficos y visualizaciones: responde preguntas como qué barra es la más alta y su valor, útil para informes automáticos o asistentes de business intelligence.
- Atención al cliente multimodal: el servidor expone `/v1/chat/completions` con partes `image_url`, permitiendo conversaciones multi-turno con imágenes (el autor verifica un segundo turno en sus pruebas de visión).
- Despliegue en hardware de consumo: con el fichero q2tp cabe en una tarjeta de 12 GB (RTX 3060) y mantiene 57,1 tok/s en código, lo que habilita prototipos y demos locales sin infraestructura de datacenter.
- Procesamiento multilingüe de documentos en ruso y chino: el ejemplo de la factura incluye una pregunta en ruso respondida correctamente en un solo turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas propias de velocidad y calidad de cuantización:

| Metrica | q4tp | q2tp | Contexto |
|---|---|---|---|
| Velocidad de código con drafter | 32,5 tok/s | 37,3 tok/s | NVIDIA L4 (24 GB) |
| Velocidad de código sin drafter | 14,4 tok/s | 17,1 tok/s | NVIDIA L4 (24 GB) |
| Velocidad de código | no disponible | 57,1 tok/s | RTX 3060 (12 GB), cortiq 0.9.61, CUDA, `CMF_HYB_INT=1` |
| Velocidad de JSON | no disponible | 81,4 tok/s | RTX 3060 (12 GB) |
| Perplejidad vs. original | +1,2 % | +15,2 % | 30 720 tokens de cinco tipos de texto |
| Preguntas de visión acertadas | 15/15 | 15/15 | 15 preguntas con respuesta verificable, CUDA y Vulkan |
| Similitud coseno de filas de imagen | ≥0,9994 (CUDA), ≥0,9996 (Vulkan) | no disponible | 12 imágenes, comparado con `transformers` en f32; bf16 del release da 0,965–0,989 |

## Requisitos de hardware

- VRAM estimada: el fichero q4tp está pensado para tarjetas de 24 GB (probado en NVIDIA L4); el q2tp cabe en tarjetas de 12 GB (probado en RTX 3060). El repositorio completo ocupa 67,0 GB, pero solo se descargan los ficheros necesarios.
- GPU recomendadas: NVIDIA L4 (24 GB) para q4tp con drafter; RTX 3060 (12 GB) para q2tp con `CMF_HYB_INT=1` y cortiq 0.9.61 o superior.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB con el fichero q2tp.
- Opciones de despliegue: `cortiq` (motor Rust) con backend CUDA (`cargo install --locked cortiq-cli --features cuda`) o Vulkan/DX12 (build sin CUDA). Incluye servidor HTTP compatible con `/v1/chat/completions`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,5 tok/s (q4tp) y 37,3 tok/s (q2tp) en código sobre L4 con drafter; 57,1 tok/s en código y 81,4 tok/s en JSON sobre RTX 3060 con q2tp. El drafter se carga solo si la GPU puede contener ambos ficheros.
- El codificador de visión (`muse-glimmer-1.5-30b.vision.cmf`) es un fichero único compartido por todas las cuantizaciones y debe colocarse junto al modelo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, el propio autor compara ambas cuantizaciones frente al modelo original en perplejidad (+1,2 % para q4tp y +15,2 % para q2tp) y frente a la implementación en `transformers` en f32 para las filas de imagen (coseno ≥0,9994 en CUDA y ≥0,9996 en Vulkan, frente a 0,965–0,989 del bf16 original). No hay datos de comparación con otros modelos de ~30B de la competencia.

## Limitaciones y advertencias

- La cuantización q2tp incrementa la perplejidad un 15,2 % respecto al original, lo que puede degradar tareas sensibles a la precisión; el q4tp solo sube un 1,2 %.
- El modelo siempre razona antes de responder, lo que añade latencia y consumo de tokens incluso en peticiones simples; el nivel `xhigh` es el valor por defecto.
- Idiomas soportados limitados a inglés, chino y ruso; no se declara soporte para castellano.
- La longitud de contexto no está documentada en la información disponible.
- El despliegue depende del motor `cortiq` (Rust), con versiones mínimas específicas: 0.9.55 para el modelo, 0.9.56 para imágenes y 0.9.61 para el drafter en tarjetas de 12 GB con CUDA.
- La decodificación especulativa con drafter solo se activa si la GPU puede alojar ambos ficheros; en GPUs justas de VRAM puede no aprovecharse.
- Las imágenes se truncan a 4 096 tokens (1 token por 28 × 28 píxeles); imágenes grandes se reducen, lo que puede perder detalle en documentos densos.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks de visión del autor son 15 preguntas propias, no un conjunto estándar.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta por si difieren.
- El repositorio tiene 191 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Muse-Glimmer-1.5-30B-cmf
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor CMF (GitHub): https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Imagen de ejemplo (factura): https://huggingface.co/infosave/Muse-Glimmer-1.5-30B-cmf/resolve/main/assets/example_invoice.png
