# davidleitw/fdem-9b

## Resumen

fdem-9b es un modelo de extracción estructurada de información desarrollado por davidleitw, obtenido mediante fine-tuning supervisado de Qwen/Qwen3.5-9B. Su tarea es concreta: dado un documento (texto, imagen de página o una página de PDF) y una lista de campos con tipos declarados, devuelve un valor tipado por campo, o `null` con una razón explícita cuando el documento no declara ese dato. Está pensado para escenarios donde una respuesta vacía es preferible a una inventada, como facturas, recibos, formularios y contratos.

El modelo tiene 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) en pesos bf16, con un repositorio de 19,3 GB. Es multimodal de entrada (image-text-to-text), de modo que acepta tanto texto como imágenes de página. Se distribuye con licencia Apache 2.0 y está disponible en varios formatos: bf16 original, FP8 para vLLM, GGUF para llama.cpp/Ollama/LM Studio y MLX 4-bit para Apple Silicon.

Su relevancia actual radica en que aborda un problema clásico de la extracción con LLM: la tendencia a rellenar campos ausentes con valores plausibles. El modelo se entrenó explícitamente para devolver `null` con una razón (`null_reasons`) y para acompañar cada respuesta con spans y una puntuación de confianza. El uso previsto pasa por el paquete Python `fdem-extract`, que construye el prompt exacto con el que se entrenó el modelo y valida y convierte sus respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tune de Qwen/Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra de ventana; límite por petición de 16.384 tokens y 200.000 caracteres de texto |
| Tipos de cuantizacion | bf16 (original), FP8 (vLLM), GGUF (llama.cpp, Ollama, LM Studio), MLX 4-bit (Apple Silicon) |
| Idiomas soportados | en, zh (mayoritariamente tradicional), ja; otros idiomas sin probar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); variantes FP8, GGUF y MLX |

## Arquitectura y entrenamiento

fdem-9b es un fine-tune de Qwen/Qwen3.5-9B, un modelo multimodal que procesa texto e imágenes de página. Los pesos se han fusionado en bf16 (19,3 GB). La versión de prompt con la que se entrenó es `general-v7-en` (primero el documento, después los campos), declarada en el fichero `fdem.json` del repositorio y leída por el paquete `fdem`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; el autor describe el modelo como un fine-tune del base.

La innovación principal no es arquitectónica sino de comportamiento: el modelo está entrenado para no rellenar campos que el documento no declara, devolviendo `null` junto con una razón tipificada (por ejemplo, `not_stated`). Además, cada respuesta incluye spans, una puntuación de `confidence` derivada de las probabilidades de los tokens y comprobaciones (`checks`), lo que permite ordenar las respuestas para revisión humana. El modelo está pensado para ejecutarse con vLLM 0.33.0 y también admite inferencia con Transformers.

## Capacidades

- Extracción de campos tipados: nombres, números, fechas, horas, duraciones, listas y tablas a partir de texto, imagen de página o una página de PDF.
- Detección de campos ausentes: devuelve `null` con una razón (`null_reasons`) en lugar de inventar un valor.
- Trazabilidad: cada respuesta incluye spans sobre el documento de origen y una puntuación de confianza por campo.
- Entrada multimodal: procesa texto e imágenes de página.
- Soporte multilingüe medido en inglés, chino (mayoritariamente tradicional) y japonés (recibos como texto).
- Integración con tooling: paquete Python `fdem-extract`, servidor vLLM con API HTTP (`/v1/extract`) y compatibilidad con endpoints.
- No se documentan capacidades de tool calling genérico, razonamiento multi-paso ni modo thinking; el modelo está especializado en extracción de un solo documento por petición.

## Casos de uso

- Procesamiento de facturas: extraer número de factura, fecha, importe total y fecha de vencimiento de cada factura, dejando en `null` los campos que el documento no declare (por ejemplo, una fecha de vencimiento ausente) y señalando la razón.
- Digitalización de recibos: convertir recibos en texto o imagen en registros estructurados (comercio, fecha, total, impuestos) con spans que permiten verificar cada valor contra el original.
- Extracción de formularios y declaraciones: rellenar listas de campos con tipos declarados a partir de formularios escaneados, con revisión priorizada por la puntuación de confianza.
- Procesamiento de contratos y pólizas: obtener partes, fechas, importes y cláusulas numéricas de documentos legales, donde un campo vacío es preferible a una interpretación errónea.
- Enriquecimiento de datos en pipelines ETL: integrar el modelo mediante vLLM y la API `/v1/extract` para extraer campos de lotes de documentos con un throughput medido de 5,6 documentos por segundo con 32 peticiones en vuelo en una RTX 5090.
- Extracción desde páginas web y avisos: capturar datos estructurados de páginas y notificaciones con el mismo esquema de campos y tipos.
- Despliegue en local o en Apple Silicon: usar las variantes GGUF (llama.cpp, Ollama, LM Studio) o MLX 4-bit para ejecutar la extracción en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados en el fdem benchmark (recuento de campos que el documento declara; "Filled empty fields" cuenta campos vacíos que el modelo rellenó indebidamente):

| Conjunto | Right | Wrong | Blank | Filled empty fields | Documentos totalmente correctos |
|---|---|---|---|---|---|
| Held-back, inglés (343 documentos) | 2.900 | 19 | 38 | 8 / 218 | 302 / 343 |
| Held-back, chino DRCD (270 pasajes) | 915 | 23 | 10 | - | 240 / 270 |
| Held-back, japonés JaWildText (320 recibos) | 1.026 | 49 | 2 | 6 / 156 | 267 / 320 |
| Uso real (198 documentos) | 1.604 | 114 | 39 | 21 / 389 | 102 / 198 |

Comparación con modelos de clase 9B o inferior en documentos held-back en inglés: 0,85 respuestas erróneas más rellenos de campos vacíos por cada 100 campos, frente a 1,54 de NuExtract3 y 1,67 de Qwen3.5-9B sin entrenar. En el conjunto de uso real: 6,29 por 100 campos, frente a 7,78 de Qwen3.5-9B sin entrenar, y rellena 21 de 389 campos vacíos frente a 67.

Rendimiento: en una RTX 5090 con vLLM 0.33.0, sobre 200 documentos del benchmark enviados como texto, mediana de 0,557 s por documento con una petición a la vez y 5,6 documentos por segundo con 32 peticiones en vuelo.

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan 19,3 GB, por lo que se necesitan al menos unos 20-24 GB de VRAM para inferencia en bf16; la variante FP8 reduce el requisito aproximadamente a la mitad (en torno a 10-12 GB) y la GGUF/MLX 4-bit a unos 5-6 GB.
- GPU recomendadas: RTX 5090 (medición oficial del autor), A100, H100 y GPUs consumer con 24 GB o más para bf16; RTX 4090 válida para FP8.
- Cabe en GPU consumer: sí, en modelos con 24 GB para bf16 y en GPUs con 12-16 GB usando FP8 o cuantizaciones GGUF/MLX.
- Opciones de despliegue: vLLM 0.33.0 (recomendado, con script `serve_vllm.sh` y API en el puerto 8000), Transformers (`Extractor.transformers`), llama.cpp, Ollama y LM Studio (GGUF), MLX en Apple Silicon.
- Latencia y throughput: mediana de 0,557 s por documento a una petición y 5,6 documentos/s con 32 peticiones en vuelo en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / límites | Licencia | Notas |
|---|---|---|---|---|
| fdem-9b | 9,65 B | 16.384 tokens y 200.000 caracteres por petición; 20 campos | Apache 2.0 | 0,85 errores + rellenos por 100 campos en inglés held-back |
| Qwen3.5-9B (base sin entrenar) | ~9 B | no disponible | Apache 2.0 (según el base) | 1,67 errores + rellenos por 100 campos en inglés held-back |
| NuExtract3 | no disponible | no disponible | no disponible | 1,54 errores + rellenos por 100 campos en inglés held-back |
| fdem-4b (misma familia) | ~4 B | no disponible | Apache 2.0 | Variante de menor tamaño del mismo autor |

## Limitaciones y advertencias

- Una página por petición; máximo 20 campos, 200.000 caracteres de texto y 16.384 tokens por petición.
- Los nombres de campo deben estar en inglés.
- Medido en inglés, chino (mayoritariamente tradicional) y japonés (recibos como texto); otros idiomas no están probados.
- La puntuación `confidence` proviene de probabilidades de tokens: sirve para ordenar respuestas para revisión, no como probabilidad real de acierto.
- Fuera de alcance: decisiones sobre personas sin revisión humana (crédito, contratación, prestaciones), identificación de personas en documentos y razonamiento multi-página sobre un PDF completo.
- Riesgo de alucinación mitigado pero no eliminado: en uso real rellenó 21 de 389 campos vacíos y produjo 114 respuestas erróneas sobre 1.604 correctas.
- Requiere usar el prompt y el paquete `fdem` para obtener el comportamiento medido; otros prompts pueden degradar los resultados.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial, aunque conviene revisar las condiciones del modelo base Qwen3.5-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidleitw/fdem-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub: https://github.com/davidleitw/fdem
- Paquete PyPI: https://pypi.org/project/fdem-extract/
- Benchmark: https://huggingface.co/datasets/davidleitw/fdem-benchmark
- Documentación de la API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetas: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados completos y velocidad: https://github.com/davidleitw/fdem/blob/master/docs/results.md
- Variante FP8: https://huggingface.co/davidleitw/fdem-9b-FP8
- Variante GGUF: https://huggingface.co/davidleitw/fdem-9b-GGUF
- Variante MLX 4-bit: https://huggingface.co/davidleitw/fdem-9b-MLX-4bit
- Variante de 4B: https://huggingface.co/davidleitw/fdem-4b
