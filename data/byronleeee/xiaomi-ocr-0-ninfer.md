# ByronLeeee/Xiaomi-OCR-0-Ninfer

## Resumen

Xiaomi-OCR-0 · NInfer es una conversión al motor NInfer Extended del modelo Xiaomi-OCR-0, un modelo de visión-lenguaje especializado en OCR, análisis de documentos, extracción de tablas y reconocimiento de fórmulas. El modelo original lo desarrolla xiaomi-research (con un espejo en SeerRay-Lab), y esta variante la publica ByronLeeee. Está construido sobre Qwen3.5-0.8B-Base, lo que lo sitúa en la gama de modelos pequeños, aptos para inferencia en GPU de consumo.

La aportación principal de esta versión es el empaquetado en BF16 con kernels nativos de C++/CUDA para codificación visual, prefill y decode, además de soporte de decodificación especulativa mediante MTP (multi-token prediction). Según la model card, MTP1 multiplica por 4,3-4,4 la velocidad de decode frente a Transformers en una RTX 5070 Ti (717 tok/s frente a 166 tok/s) y reduce la latencia de petición completa a 326-576 ms.

Es relevante ahora porque demuestra que un modelo OCR de menos de mil millones de parámetros puede alcanzar cientos de tokens por segundo en hardware consumer sin pérdida de precisión: la model card reporta 0% de CER en su conjunto de prueba y 100% de coincidencia exacta entre decodificación ordinaria y MTP en 11 páginas completas. El repositorio ocupa 3,8 GB e incluye pesos de lenguaje, visión y MTP, tokenizador y configuración de procesamiento de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) basado en Qwen3.5-0.8B-Base, con cabezas MTP |
| Parametros totales | no disponible (modelo base de 0,8B; el total con visión y MTP no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los benchmarks usan contexto de 4K) |
| Tipos de cuantizacion | BF16 (pesos y KV en BF16; no se documentan otras cuantizaciones) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (empaquetado propio para NInfer; el repo pesa 3,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer multimodal con un codificador visual y un decodificador de lenguaje derivado de Qwen3.5-0.8B-Base. La innovación técnica central es la incorporación de cabezas MTP (multi-token prediction), que permiten decodificación especulativa: el modelo propone varios tokens por paso y los valida, acelerando el decode. La model card recomienda MTP1, aunque el mismo fichero admite decodificación ordinaria y MTP3.

La inferencia se ejecuta con NInfer Extended, que implementa kernels nativos de C++/CUDA para la codificación visual, el prefill y el decode. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo base es SeerRay-Lab/Xiaomi-OCR-0, según los metadatos del repositorio.

## Capacidades

- OCR de texto en imágenes, con soporte para documentos en chino e inglés.
- Análisis de documentos (document parsing) y extracción estructurada de contenido.
- Extracción de tablas.
- Reconocimiento de fórmulas matemáticas.
- Procesamiento image-text-to-text (entrada de imagen, salida de texto).
- Decodificación especulativa mediante MTP1 y MTP3.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a chino e inglés según los tags del repositorio.

## Casos de uso

- Digitalización masiva de documentos: el modelo procesa páginas completas y, con MTP1 en una RTX 5070 Ti, completa una petición en unos 333 ms para un documento chino, lo que permite pipelines de escaneo de alto volumen.
- Extracción de datos de contratos: con 326 ms por contrato en inglés en la RTX 5070 Ti y 212 ms en la RTX 6000D, encaja en flujos de back office que necesitan convertir PDFs en campos estructurados.
- Procesamiento de facturas y formularios: la extracción de tablas permite recuperar líneas de detalle y totales de documentos administrativos.
- Reconocimiento de fórmulas en entornos educativos o de investigación: el modelo genera 256 tokens para muestras de fórmulas con 0% de CER en el conjunto de prueba reportado.
- Indexación y búsqueda documental: al convertir imágenes de páginas en texto con alta fidelidad (100% de coincidencia exacta en 11 páginas), se puede alimentar un motor de búsqueda o un sistema RAG sobre archivos escaneados.
- Despliegue en estaciones de trabajo con GPU consumer: el modelo cabe en una RTX 5070 Ti con pesos BF16 y alcanza 676-952 tok/s agregados con cuatro peticiones concurrentes, adecuado para equipos de digitalización locales sin infraestructura de centro de datos.
- Servicio OCR de baja latencia en producción: la latencia completa de 212-389 ms en la RTX 6000D permite responder en tiempo casi interactivo a peticiones individuales.

## Benchmarks y rendimiento

Rendimiento de inferencia (medianas en caliente, BF16, una petición, contexto 4K, decodificación greedy):

| GPU | Entrada | Prefill Transformers (tok/s) | Prefill NInfer MTP1 (tok/s) | Decode Transformers (tok/s) | Decode NInfer MTP1 (tok/s) | Aceleración decode |
|---|---|---:|---:|---:|---:|---:|
| RTX 5070 Ti | Documento chino | 21.764 | 24.168 | 166,4 | 717,1 | 4,31x |
| RTX 5070 Ti | Contrato inglés | 22.066 | 23.383 | 163,3 | 718,6 | 4,40x |
| RTX 5070 Ti | Fórmulas (256 tokens) | 21.353 | 22.204 | 162,3 | 717,6 | 4,42x |
| RTX 6000D | Documento chino | 36.383 | 40.038 | 232,8 | 904,4 | 3,88x |
| RTX 6000D | Contrato inglés | 36.337 | 40.141 | 231,9 | 916,9 | 3,95x |
| RTX 6000D | Fórmulas (256 tokens) | 36.254 | 36.284 | 235,4 | 910,8 | 3,87x |

Latencia completa de petición (incluye procesamiento de imagen, inferencia y HTTP local):

| GPU | Entrada | Transformers (ms) | NInfer MTP1 (ms) | Aceleración |
|---|---|---:|---:|---:|
| RTX 5070 Ti | Documento chino | 879,0 | 333,5 | 2,64x |
| RTX 5070 Ti | Contrato inglés | 890,3 | 326,1 | 2,73x |
| RTX 5070 Ti | Fórmulas (256 tokens) | 1.818,2 | 575,7 | 3,16x |
| RTX 6000D | Documento chino | 577,2 | 214,3 | 2,69x |
| RTX 6000D | Contrato inglés | 584,2 | 212,4 | 2,75x |
| RTX 6000D | Fórmulas (256 tokens) | 1.202,7 | 388,8 | 3,09x |

NInfer BF16 sin MTP frente a MTP1 (misma build, contexto 4K):

| GPU | Entrada | Decode BF16 (tok/s) | Decode MTP1 (tok/s) | Ganancia |
|---|---|---:|---:|---:|
| RTX 5070 Ti | Documento chino | 435,1 | 682,8 | +56,9% |
| RTX 5070 Ti | Contrato inglés | 434,2 | 688,1 | +58,5% |
| RTX 5070 Ti | Fórmulas | 425,1 | 678,0 | +59,5% |
| RTX 6000D | Documento chino | 586,3 | 909,1 | +55,0% |
| RTX 6000D | Contrato inglés | 586,1 | 914,8 | +56,1% |
| RTX 6000D | Fórmulas | 580,8 | 913,8 | +57,3% |

Throughput con cuatro peticiones concurrentes (tokens de salida totales entre tiempo completo de petición):

| GPU | Entrada | NInfer BF16 (tok/s) | NInfer MTP1 (tok/s) | Ganancia |
|---|---|---:|---:|---:|
| RTX 5070 Ti | Documento chino | 590,6 | 676,8 | +14,6% |
| RTX 5070 Ti | Contrato inglés | 610,7 | 678,8 | +11,2% |
| RTX 5070 Ti | Fórmulas | 818,9 | 952,3 | +16,3% |
| RTX 6000D | Documento chino | 995,8 | 1.164,3 | +16,9% |
| RTX 6000D | Contrato inglés | 1.002,8 | 1.181,0 | +17,8% |
| RTX 6000D | Fórmulas | 1.226,4 | 1.509,1 | +23,1% |

Precisión:

| Prueba | BF16 ordinario | MTP1 | MTP3 |
|---|---:|---:|---:|
| 6 imágenes de texto etiquetadas, 1.117 caracteres: CER | 0% | 0% | 0% |
| 11 páginas completas: coincidencia exacta de salida | Referencia | 100% (11/11) | 100% (11/11) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,8 GB en BF16, por lo que la inferencia en BF16 requiere al menos esa cantidad más el espacio de KV y activaciones.
- GPU probadas en la model card: RTX 5070 Ti y RTX 6000D.
- Cabe en GPU consumer: sí, la RTX 5070 Ti se usa como referencia de rendimiento.
- Opciones de despliegue: NInfer Extended (kernels C++/CUDA, servidor HTTP local); también se documenta una referencia con Transformers (PyTorch compilado con CUDA Graph para decode).
- Latencia y throughput: 326-576 ms por petición completa en RTX 5070 Ti y 212-389 ms en RTX 6000D; decode de 717 tok/s (RTX 5070 Ti) y 904-917 tok/s (RTX 6000D) con MTP1; throughput agregado de 677-952 tok/s y 1.164-1.509 tok/s con cuatro peticiones concurrentes, respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 · NInfer (este) | base 0,8B | no disponible | OCR y parsing de documentos con MTP | Apache 2.0 | Hugging Face y ModelScope |
| Xiaomi-OCR-0 (original, SeerRay-Lab) | base 0,8B | no disponible | OCR y parsing de documentos | no disponible en la información | Hugging Face |
| Transformers + MTP1 (referencia de la propia model card) | mismo modelo | 4K en benchmarks | Decodificación especulativa en PyTorch | no aplica | Implementación de referencia |

No se dispone de datos de benchmarks estándar ni de especificaciones de modelos competidores en la información proporcionada, por lo que no es posible una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés según los tags; no se documenta soporte de otros idiomas.
- No se han publicado datos sobre sesgos del modelo.
- Riesgo de alucinación inherente a los modelos generativos; la model card solo reporta 0% de CER en un conjunto de 6 imágenes y 1.117 caracteres, una muestra pequeña que no garantiza el comportamiento en dominios diversos.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base original (SeerRay-Lab/Xiaomi-OCR-0) y de Qwen3.5-0.8B-Base.
- El despliegue óptimo depende de NInfer Extended, un motor con kernels propios; la ruta con Transformers es considerablemente más lenta (hasta 4,4 veces menos en decode).
- No se documentan cuantizaciones distintas de BF16, lo que limita el despliegue en GPUs con poca VRAM.
- El contexto evaluado en los benchmarks es de 4K; no se especifica la longitud máxima soportada.
- La información sobre el entrenamiento (datos, tokens, alineación) no está disponible, lo que dificulta evaluar la robustez fuera de los casos reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ByronLeeee/Xiaomi-OCR-0-Ninfer
- Modelo en ModelScope: https://modelscope.cn/models/ByronLeeee/Xiaomi-OCR-0-Ninfer
- Modelo base (SeerRay-Lab): https://huggingface.co/SeerRay-Lab/Xiaomi-OCR-0
- Repositorio NInfer Extended: https://github.com/ByronLeeeee/ninfer-extended
- Guía de comparación MTP con Transformers: https://github.com/ByronLeeeee/ninfer-extended/blob/main/docs/xiaomi-ocr-transformers-mtp.md
