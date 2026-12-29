# infosave/Muse-Glimmer-1.5-30B-cmf

## Resumen

Muse-Glimmer-1.5-30B-cmf es una versión cuantizada del modelo denso Muse Glimmer 1.5 30B de Meta, orientado a agentes y programación, con 29,6 mil millones de parámetros y 52 capas. Esta ficha corresponde al repositorio de infosave, que distribuye el modelo en archivos únicos CMF preparados para `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python.

Además de los pesos cuantizados (formatos Q4TP y Q2TP), el repositorio incluye un borrador DFlash-2 para decodificación especulativa y un codificador de visión independiente que permite procesar texto e imágenes. El modelo admite un nivel de razonamiento configurable por petición y está disponible en inglés, chino y ruso.

Su relevancia práctica reside en la eficiencia: con la cuantización de 4 bits en una NVIDIA L4 de 24 GB genera código a 32,5 tok/s (14,4 sin el borrador), y la versión de 2 bits permite ejecutar el modelo en una RTX 3060 de 12 GB a 57,1 tok/s. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas), con codificador de visión |
| Parámetros totales | 29,6B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4TP y Q2TP (CMF); tags de GPTQ |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivos `.cmf`), con `.dflash.cmf` para el borrador y `.vision.cmf` para visión |
| Biblioteca | cortiq |
| Tamaño del repositorio | 67,0 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros y 52 capas, diseñado por Meta para tareas de agentes y programación, con un nivel de razonamiento ajustable por petición (`low`, `medium`, `high`, `xhigh`). Esta distribución cuantizada mantiene dos variantes de precisión reducida: 4 bits (Q4TP) y 2 bits (Q2TP), generadas mediante un proceso de calibración propio del proyecto CMF.

La innovación principal del repositorio es el empaquetado con un borrador DFlash-2 que habilita decodificación especulativa, acelerando la generación entre un 40 % y un 120 % según el caso (por ejemplo, de 14,4 a 32,5 tok/s en una L4 con la cuantización de 4 bits). El codificador de visión se distribuye como archivo separado compartido por todas las cuantizaciones, con tokens de imagen calculados a razón de un token por cada 28 × 28 píxeles y un máximo de 4096 tokens por imagen. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo configurable (`low`, `medium`, `high`, `xhigh`); el modelo razona siempre antes de responder.
- Generación de código en lenguajes como Python, con ejemplos documentados de funciones de algoritmos.
- Comprensión de imágenes: gráficos, facturas, fotografías, conteo y preguntas sobre múltiples imágenes simultáneas.
- Conversaciones multiturno con imágenes (se documenta una prueba con una segunda vuelta).
- Capacidad multilingüe en inglés, chino y ruso, incluidas preguntas sobre imágenes en ruso.
- Salidas estructuradas tipo JSON (se mencionan pruebas con generación de JSON a 81,4 tok/s en una RTX 3060).
- Integración en servidor compatible con la API `/v1/chat/completions` con partes `image_url` (data URL, enlace HTTP o ruta local).
- Decodificación especulativa mediante el borrador DFlash-2 incluido.
- Soporte de aceleración por CUDA y Vulkan/DX12.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multiturno y puede procesar imágenes adjuntas por parte del usuario (documentos, capturas), con niveles de razonamiento ajustables para equilibrar calidad y latencia.
- Análisis de documentación financiera o administrativa: extracción de datos de facturas A4 con letra pequeña (número de factura, importes, cantidades) validada en las pruebas del autor.
- Generación de código en producción: integración en pipelines de CI/CD o entornos de desarrollo para funciones, pruebas unitarias o transformaciones de datos, con soporte de salida JSON estructurada.
- Agentes de automatización: el perfil «de agentes y coding» del modelo base y el razonamiento multi-paso lo hacen adecuado para asistentes que encadenan acciones con tool calling en lenguajes en/zh/ru.
- Extracción de información de gráficos e informes visuales: interpretación de gráficos de barras y tablas mediante el codificador de visión, útil en informes empresariales.
- Despliegue en hardware modesto: el tamaño de 2 bits cabe en tarjetas de 12 GB (RTX 3060) con velocidades de 57,1 tok/s en código y 81,4 tok/s en JSON, lo que permite prototipado local sin infraestructura de centro de datos.
- Procesamiento de documentos en ruso o chino: el modelo admite estos idiomas tanto en texto como en preguntas sobre imágenes.
- Inferencia de longitudes extensas: el autor recomienda su variante Turbo para textos que crecen mucho (39,3 tok/s tras 124 000 tokens en A100 frente a 31,4 tok/s de esta), por lo que este repositorio es más adecuado para contextos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados por el autor son mediciones internas de rendimiento y calidad de cuantización:

| Prueba | Resultado |
|---|---|
| Velocidad, L4 24 GB, q4tp, CUDA | 32,5 tok/s (14,4 sin borrador) |
| Velocidad, L4 24 GB, q2tp, CUDA | 37,3 tok/s (17,1 sin borrador) |
| Perplejidad q4tp frente al original (30 720 tokens, 5 tipos de texto) | +1,2 % |
| Perplejidad q2tp frente al original | +15,2 % |
| Velocidad, RTX 3060 12 GB, q2tp, código (CUDA, `CMF_HYB_INT=1`) | 57,1 tok/s (JSON: 81,4 tok/s) |
| Velocidad, A100, tras 124 000 tokens | 31,4 tok/s (variante Turbo: 39,3 tok/s) |
| Preguntas visuales verificables (15 preguntas) | 15/15 en q4tp y q2tp, en CUDA y Vulkan |
| Similitud coseno de filas de imagen frente a `transformers` en f32 (media, 12 imágenes) | ≥ 0,9994 en CUDA, ≥ 0,9996 en Vulkan |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica ejecución en L4 de 24 GB (q4tp) y RTX 3060 de 12 GB (q2tp).
- GPU recomendadas: NVIDIA L4 24 GB; en el resto de la documentación se cita A100 para textos largos y RTX 3060 12 GB para 2 bits.
- Compatibilidad con tarjetas de consumo: sí, RTX 3060 de 12 GB con q2tp y cortiq 0.9.61 o superior vía CUDA con `CMF_HYB_INT=1`. También hay soporte Vulkan/DX12 mediante compilación sin CUDA.
- Opciones de despliegue: motor `cortiq` (CLI `cortiq-cli` con `--features cuda` o sin CUDA para Vulkan/DX12), servidor HTTP compatible con `/v1/chat/completions`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato CMF.
- Versiones mínimas recomendadas: cortiq 0.9.55+, 0.9.56+ para imágenes y 0.9.61+ para el borrador en 12 GB.
- Latencia y rendimiento: ver la tabla de benchmarks (32,5 a 81,4 tok/s según configuración).
- El borrador DFlash-2 se carga solo si la tarjeta aloja ambos archivos; la imagen se limita a 4096 tokens (configurable con `--image-max-pixels` o `CMF_MUSE_IMAGE_MAX_PIXELS`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-cmf | 29,6B | No disponible | Apache 2.0 | Cuantizado CMF (q4tp/q2tp), cortiq, visión incluida |
| Muse-Glimmer-1.5-30B-Turbo-cmf | No disponible | No disponible | Apache 2.0 | Variante del mismo proyecto con menor degradación en textos largos (39,3 frente a 31,4 tok/s tras 124k tokens en A100) |
| Muse-Glimmer-1.5-30B (base, meta-models) | 29,6B | No disponible | No disponible | Modelo original bf16 en el que se basa |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No hay alternativas detalladas en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo de Meta con entrenamiento en tres idiomas, no hay evaluación de sesgos publicada en esta ficha.
- Alucinación: el modelo razona antes de responder y dispone de nivel de esfuerzo configurable, pero no hay datos de tasas de alucinación; la cuantización de 2 bits incrementa la perplejidad un 15,2 %, lo que puede degradar la fiabilidad en tareas exigentes.
- Idiomas: solo se declaran inglés, chino y ruso; no hay soporte documentado de español, por lo que el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto del modelo no está publicada en la información disponible; el autor recomienda la variante Turbo para textos muy largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta (la información disponible no incluye sanciones o restricciones adicionales).
- Dependencia del ecosistema: los archivos CMF requieren el motor cortiq; no hay conversión documentada a GGUF u otros formatos que permitan usar herramientas estándar como llama.cpp o vLLM.
- Visión: las imágenes se recortan a un máximo de 4096 tokens; las imágenes de resolución elevada se reescalan, lo que puede afectar a texto muy pequeño.
- El repositorio pesa 67 GB, por lo que la descarga y el almacenamiento local son considerables pese a la reducción de precisión.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Muse-Glimmer-1.5-30B-cmf
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante Turbo: https://huggingface.co/infosave/Muse-Glimmer-1.5-30B-Turbo-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Perfil del autor: https://huggingface.co/infosave
- Crate del motor cortiq: https://crates.io/crates/cortiq-core
- Ejemplo de factura usado en las pruebas: https://huggingface.co/infosave/Muse-Glimmer-1.5-30B-cmf/resolve/main/assets/example_invoice.png
