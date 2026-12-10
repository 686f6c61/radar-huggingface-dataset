# geoign/Stockmark-OCR-GGUF

## Resumen

Stockmark-OCR GGUF es la conversión no oficial al formato GGUF del modelo Stockmark-OCR, un sistema de OCR estructurado de 0,8 mil millones de parámetros desarrollado por Stockmark Inc. y afinado a partir de Qwen3.5-0.8B-Base. Dada una imagen de página, el modelo devuelve todos los bloques de la página en formato JSON, incluyendo clase, caja delimitadora, contenido y orden de lectura. Esta conversión la mantiene el autor geoign para su uso en llama.cpp dentro de la herramienta StrataPDF.

El modelo resuelve el problema del análisis de documentos japoneses complejos (artículos, libros escaneados y documentos con fórmulas), un dominio donde los OCR genéricos suelen fallar por la mezcla de escrituras, la disposición vertical y la presencia de notación matemática. Al estar cuantizado a Q8_0 y empaquetado con un codificador visual en F16, el conjunto completo ocupa aproximadamente 1 GB, lo que permite ejecutarlo en hardware de consumo.

La relevancia de esta ficha radica en que ofrece una vía práctica de despliegue local de un OCR de alta precisión para japonés e inglés sin depender de servicios en la nube, con requisitos de hardware modestos y una licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-0.8B-Base) con codificador visual y proyector; capas con tensores ssm_beta y ssm_alpha |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada para inferencia) |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje; F16 para el codificador visual y proyector |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje Q8_0 y mmproj F16) |

## Arquitectura y entrenamiento

El modelo base es Stockmark-OCR, un OCR estructurado de 0,8B parámetros afinado desde Qwen3.5-0.8B-Base. La arquitectura combina un modelo de lenguaje Qwen3.5 con un codificador visual y un proyector multimodal (mtmd), de modo que la imagen de la página se tokeniza en aproximadamente 3.500 tokens visuales tras el redimensionado recomendado. La conversión a GGUF conserva los tensores separados `ssm_beta` y `ssm_alpha` de las capas Qwen3.5, lo que permite cargar los ficheros en versiones de llama.cpp desde el commit `d812350` (2026-10-05) y en la v1.1.1 (`1579b02`, 2026-12-04).

El entrenamiento del modelo original se describe en el paper arXiv:2612.12515, titulado "Failure-Driven Render-as-Annotation Synthesis with Verifiable Preference and Policy Optimization for Complex Japanese Documents", que indica el uso de síntesis de anotaciones mediante renderizado, optimización de preferencias verificable y optimización de política. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de la composición detallada del dataset. La conversión GGUF no introduce cambios en los pesos más allá de la cuantización Q8_0 del modelo de lenguaje y el almacenamiento en F16 del codificador visual.

## Capacidades

- OCR estructurado de páginas completas: devuelve un JSON con la lista de bloques de la página, cada uno con clase, caja delimitadora en escala 0–1000, contenido y orden de lectura.
- Procesamiento de documentos japoneses e ingleses, incluyendo artículos científicos, libros escaneados y páginas con fórmulas.
- Comprensión de disposición compleja: el orden de lectura se infiere a partir de las cajas y la clase de cada bloque.
- Entrada imagen-texto (pipeline image-text-to-text) mediante el marcador de imagen de llama.cpp mtmd.
- Prompt fijo `STMK OCR` con modo de pensamiento desactivado (etiquetas think vacías) para obtener la salida JSON directamente.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni visión general más allá del OCR de documentos.

## Casos de uso

- Digitalización de archivos japoneses: el modelo procesa páginas escaneadas de libros y artículos y devuelve texto estructurado con orden de lectura, adecuado para pipelines de preservación documental que necesitan metadatos de disposición.
- Extracción de contenido de artículos científicos: gracias a su manejo de páginas con fórmulas y a la salida JSON con cajas delimitadoras, permite separar cuerpo de texto, títulos y ecuaciones para su posterior procesamiento.
- Integración en herramientas de escritorio de OCR: al ocupar aproximadamente 1 GB y ejecutarse en llama.cpp con backend Vulkan, encaja en aplicaciones locales como StrataPDF que necesitan OCR de alta precisión sin conexión.
- Procesamiento por lotes en servidores sin GPU: con unos 60 segundos por página en 12 núcleos de CPU (Ryzen AI 9 HX 370), es viable para digitalizaciones masivas en hardware de servidor convencional.
- Verificación cruzada con otros motores OCR: la salida estructurada permite comparar líneas detectadas con otro motor (por ejemplo, NDLOCR-Lite) y decidir si es necesario releer una página, como hace StrataPDF.
- Análisis de documentos bilingües japonés-inglés: el soporte de ambos idiomas permite procesar publicaciones mixtas sin cambiar de modelo.
- Extracción de tablas y bloques con coordenadas: las cajas en escala 0–1000 facilitan el recorte y la clasificación posterior de regiones de la página.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la conversión incluye únicamente mediciones cualitativas y de velocidad realizadas en StrataPDF sobre 40 páginas (artículos japoneses e ingleses, artículos escaneados y libros):

| Metrica | Resultado |
|---|---|
| Precisión Q8_0 frente a BF16 | Aproximadamente la misma (mejor en algunas páginas, peor en otras); cercana al modelo original en transformers con BF16 |
| Velocidad en RTX 4070 Laptop (Vulkan) | ~7 segundos por página |
| Velocidad en Radeon 890M integrada (Vulkan) | ~23 segundos por página |
| Velocidad en CPU (12 núcleos Ryzen AI 9 HX 370) | ~60 segundos por página |

## Requisitos de hardware

- VRAM estimada: el conjunto de ficheros ocupa aproximadamente 1 GB (833,6 MB el modelo de lenguaje Q8_0 y 205,0 MB el mmproj F16); la VRAM necesaria para inferencia es del orden de 1–2 GB incluyendo buffers y contexto.
- GPU recomendadas: RTX 4070 Laptop (unos 7 s por página con Vulkan), Radeon 890M integrada (unos 23 s por página). No se especifican requisitos para A100 o H100 en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño del conjunto; se ha probado en RTX 4070 Laptop y en gráfica integrada Radeon 890M.
- Opciones de despliegue: llama.cpp con soporte multimodal (mtmd) para Qwen3.5, desde el commit `d812350` o la v1.1.1; en Rust, el crate `llama-cpp-2` 0.1.161 o posterior con la feature `mtmd`.
- Latencia y throughput: aproximadamente 7 s/página en RTX 4070 Laptop, 23 s/página en Radeon 890M y 60 s/página en 12 núcleos de CPU, medidos con backend Vulkan en el caso de las GPU.
- Parámetros de inferencia: decodificación greedy (temperatura 0, sin penalización de repetición), contexto de 16.384 tokens, hasta 8.192 tokens nuevos, límites de tokens de imagen entre 1.024 y 4.096, y redimensionado de la página a 2,5–3,6 megapíxeles con lados múltiplos de 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Stockmark-OCR GGUF (este) | 772.845.888 | 16.384 | ja, en | Apache 2.0 | GGUF (Q8_0 + F16) | Conversión para llama.cpp; salida JSON estructurada con cajas y orden de lectura |
| Stockmark-OCR (original) | 0,8B | no disponible | ja, en | Apache 2.0 | safetensors (BF16) | Modelo base en transformers; referencia de precisión |
| NDLOCR-Lite | no disponible | no disponible | ja | no disponible | no disponible | Motor OCR japonés citado como verificador cruzado en StrataPDF; no se dispone de comparativa cuantitativa |

No se dispone en la información proporcionada de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Stockmark Inc.; para entender el modelo, su entrenamiento y sus métricas debe consultarse la model card original.
- Requiere dos ficheros (modelo de lenguaje y mmproj); cargar solo uno no es suficiente.
- Dependencia de versión de llama.cpp: los ficheros se convirtieron con el conversor de `d812350`; conversores posteriores unen los tensores `ssm_beta` y `ssm_alpha` y rompen la carga en versiones anteriores a ese cambio.
- El límite por defecto de tokens de imagen de llama.cpp para Qwen-VL es de 2.116, insuficiente para páginas completas; es necesario elevarlo manualmente.
- Se han observado omisiones del final de párrafos y repeticiones hasta el límite de tokens, más frecuentes en páginas con muchas fórmulas; releer la página a unos 3,0 megapíxeles recuperó el texto en los tres casos observados.
- Riesgo de alucinación inherente a los modelos generativos: la salida puede contener texto inexistente en la imagen, por lo que se recomienda verificación cruzada con otro motor OCR en producción.
- Idiomas limitados a japonés e inglés; no se documenta soporte para otras lenguas.
- No se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y tenerse en cuenta que la conversión añade cambios (cuantización y formato) respecto al original.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/geoign/Stockmark-OCR-GGUF
- Modelo original: https://huggingface.co/stockmark/Stockmark-OCR
- Paper: https://arxiv.org/abs/2612.12515
- llama.cpp: https://github.com/ggml-org/llama.cpp
- StrataPDF: https://github.com/geoign/StrataPDF
- Crate llama-cpp-2: https://crates.io/crates/llama-cpp-2
- Parámetros de inferencia recomendados: https://huggingface.co/stockmark/Stockmark-OCR#2-recommended-inference-parameters
