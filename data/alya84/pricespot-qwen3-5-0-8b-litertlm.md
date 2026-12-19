# alya84/pricespot-qwen3.5-0.8b-litertlm

## Resumen

PriceSpot Qwen3.5-0.8B LiteRT-LM es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (763 millones de parametros) desarrollado por el usuario alya84, exportado al formato LiteRT-LM de Google AI Edge para su ejecucion en dispositivos moviles. El modelo esta especializado en dos tareas concretas dentro de la aplicacion PriceSpot (Personal Shopper): la extraccion de JSON estricto a partir de bloques OCR ruidosos de etiquetas de estanteria y tickets de supermercado malasios, y la actuacion como asistente conversacional bilingue (ingles y bahasa melayu) con citas RAG fundamentadas.

La relevancia de este modelo radica en su enfoque de despliegue en el borde (edge AI): con 763 millones de parametros cuantizados a INT8 y un contexto de 4096 tokens, esta disenado para funcionar sin conexion en dispositivos moviles con entre 4 GB y 16 GB de RAM. Incorpora innovaciones practicas como la resolucion de conflictos temporales en precios, el manejo de precios de fidelizacion malasios (HARGA AHLI, ofertas 2 FOR RM10) y la tolerancia al ruido tipico de OCR de ML Kit o Vision OCR.

El ajuste se realizo mediante LoRA (r=16, alpha=32, 10,8 millones de parametros entrenables, un 1,42% del total) fusionado de vuelta a fp16, y se distribuye bajo licencia Apache 2.0 con un unico archivo de 791 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, modelo base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 763 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (prefill_lengths=[128, 1024]) |
| Tipos de cuantizacion | dynamic_wi8_afp32 (pesos INT8, activaciones FP32) |
| Idiomas soportados | Ingles (en), bahasa melayu (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), archivo unico de 790.626.304 bytes (~754 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 763 millones de parametros, y se ha ajustado mediante LoRA con rango 16 y alpha 32, lo que supone 10,8 millones de parametros entrenables (1,42% del total), fusionados posteriormente a fp16 antes de la exportacion a LiteRT-LM. La cuantizacion aplicada es dynamic_wi8_afp32, con pesos en INT8 y activaciones en FP32, orientada a la ejecucion en CPU y GPU de dispositivos moviles mediante el runtime litertlm-android:0.20.1 con backend cpu_gpu.

El entrenamiento utilizo 4.876 ejemplos de entrenamiento y 424 de evaluacion retenidos, aunque la ejecucion v1 empleo 1.600 muestras equilibradas de entrenamiento. Los datos proceden de cuatro fuentes: tickets malasios reales del dataset ICDAR2019-SROIE mapeados desde cajas delimitadoras de palabras a lineas con coordenadas [y=.. x=..] y JSON estructurado; tickets del sudeste asiatico del dataset CORD-v2 con cantidades, precios unitarios, subtotales, impuestos y totales; etiquetas de estanteria y tickets sinteticos generados a partir del catalogo de comestibles malasio de PriceSpot (Milo, Maggi, Dutch Lady, Gardenia, Jasmine, Buruh, entre otros) y cadenas minoristas (Lotus's, Econsave, 99 Speedmart, Giant, Mydin, AEON, Jaya Grocer), con ruido OCR realista de ML Kit (confusiones O/0, B/8, RM/8M, decimales con coma, anclas divididas); y datos de RAG conversacional en ingles y bahasa melayu con bloques de contexto numerados [1], [2] y resolucion de conflictos temporales por fecha (YYYY-MM-DD). Las metricas finales de entrenamiento fueron train_loss=0,5699, eval_loss=0,3471 y eval_mean_token_accuracy=90,60%.

## Capacidades

- Extraccion de JSON estricto a partir de bloques OCR ruidosos de etiquetas de estanteria y tickets de supermercado.
- Procesamiento de entradas OCR con coordenadas espaciales en formato [y=.. x=.. c=..] y reconstruccion de estructura semantica.
- Manejo de ruido OCR tipico: confusiones de caracteres (O/0, B/8), decimales con coma y prefijos monetarios corruptos (RM convertido en 8M).
- Reconocimiento de precios de fidelizacion malasios (HARGA AHLI) y promociones por lotes (2 FOR RM10).
- Asistente conversacional bilingue ingles/bahasa melayu con citas RAG fundamentadas en formato [N].
- Aislamiento estricto de modo de citas: no genera citas [1] inventadas cuando no hay contexto fundamentado.
- Resolucion de conflictos temporales de precios mediante fechas YYYY-MM-DD.
- Sugerencias de ahorro no fundamentadas (non-grounded general savings guidance) para consultas generales.
- Recomendaciones de sustitucion por marca blanca (private-label swaps).
- Soporte de decodificacion greedy (temperature=0,0, top_k=1) y modo thinking desactivable (enable_thinking=false) para evitar el crecimiento de tokens de razonamiento en dispositivos de 4 GB.

## Casos de uso

- Digitalizacion de tickets de supermercado en el movil: el modelo convierte la salida OCR de ML Kit o Vision OCR en JSON estructurado con articulos, cantidades, precios unitarios, subtotales, impuestos y total, permitiendo al usuario registrar sus compras sin conexion y sin introducir datos manualmente.
- Lectura de etiquetas de estanteria en tienda: a partir de la captura OCR de una etiqueta (por ejemplo, "MILO ACTIV-GO 1KG HARGA AHLI RM 17.90"), el modelo extrae producto, precio y tipo de precio en JSON valido, lo que habilita comparaciones de precio en tiempo real dentro de la aplicacion.
- Asistente de compras bilingue sin conexion: el modelo mantiene conversaciones en ingles y bahasa melayu con citas [N] a los precios recuperados por el sistema RAG, de modo que el usuario puede preguntar por alternativas mas baratas o por el historial de precios de un producto.
- Resolucion de conflictos de precios: cuando el contexto RAG contiene dos precios del mismo producto con fechas distintas, el modelo selecciona el mas reciente segun la fecha YYYY-MM-DD, evitando recomendaciones basadas en precios obsoletos.
- Recomendacion de marcas blancas: el modelo sugiere sustituciones por marcas propias del supermercado (private-label swaps) cuando el usuario busca ahorrar, usando el catalogo malasio presente en los datos de entrenamiento.
- Integracion en pipelines de extraccion documental en el borde: al ejecutarse con LiteRT-LM en Android, el modelo puede incrustarse en aplicaciones nativas que procesan documentos de forma privada, sin enviar imagenes ni texto a servidores externos.
- Auditoria de tickets para gasto personal: el JSON estructurado generado puede alimentar bases de datos locales o exportarse a hojas de calculo para analizar patrones de gasto en comestibles.

## Benchmarks y rendimiento

| Tarea | Metrica | Base Qwen/Qwen3.5-0.8B | Fine-tuned PriceSpot |
|---|---|---|---|
| Etiquetas de estanteria | JSON valido / Precio exacto | 70,0% / 33,3% (6 probados) | 100,0% / 100,0% (9 probados) |
| Tickets SROIE (Malasia) | JSON valido / Total exacto | 70,0% / 28,6% (7 probados) | 100,0% / 90,0% (10 probados) |
| Tickets CORD (SEA) | JSON valido / Total exacto | 70,0% / 28,6% (7 probados) | 90,0% / 88,9% (9 probados) |
| Tickets sinteticos (Malasia) | JSON valido / Total exacto | 50,0% / 100,0% (5 probados) | 100,0% / 100,0% (10 probados) |
| Concierge RAG (EN/BM) | Aislamiento de modo de citas | 70,0% | 100,0% |
| Concierge general | Aislamiento de modo de citas | 100,0% | 100,0% |

Los datos provienen de una evaluacion retenida (eval.jsonl) con 10 muestras por tarea. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 4 GB y 16 GB de RAM en dispositivos moviles, segun indica el autor; el archivo cuantizado ocupa 791 MB.
- GPU recomendadas: no aplica para GPU de servidor; el runtime objetivo es cpu_gpu en Android con el delegado GPU y respaldo en CPU.
- Cabe en GPU de consumo: no disponible (el modelo esta orientado a moviles, no a GPUs de escritorio).
- Opciones de despliegue: LiteRT-LM (Google AI Edge, litertlm-android:0.20.1) con backend cpu_gpu; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| PriceSpot Qwen3.5-0.8B LiteRT-LM | 763 M | 4096 tokens | LiteRT-LM (INT8/FP32) | Apache 2.0 | OCR de tickets y etiquetas malasias + asistente bilingue en el borde |
| Qwen/Qwen3.5-0.8B (base) | 763 M | No disponible | Safetensors (fp16) | No disponible | Modelo generalista multilingue |
| Modelos OCR especializados (p. ej. Donut, LayoutLM) | Variable | Variable | Safetensors / ONNX | Variable | Extraccion documental sin capacidad conversacional |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoria en la informacion proporcionada. El modelo base Qwen/Qwen3.5-0.8B aparece en la tabla de benchmarks como referencia, con un rendimiento notablemente inferior en las tareas especificas de extraccion JSON (70% de JSON valido frente al 100% del ajuste).

## Limitaciones y advertencias

- El modelo esta especializado en un dominio muy concreto (comestibles y tickets malasios); su rendimiento fuera de ese ambito no esta evaluado y previsiblemente sera inferior al del modelo base.
- Solo soporta ingles y bahasa melayu; no hay datos sobre otros idiomas.
- El contexto maximo es de 4096 tokens, lo que limita la longitud de los documentos OCR y de los bloques RAG que puede procesar en una sola pasada.
- El modo thinking debe desactivarse (enable_thinking=false) en dispositivos de 4 GB para evitar el crecimiento de tokens de razonamiento; en otros entornos su comportamiento no esta documentado.
- El modelo puede alucinar citas [1] si no se respeta el formato de contexto numerado; el aislamiento de modo de citas se evaluo al 100% en la muestra retenida, pero no hay garantia fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-19; se trata de un artefacto muy reciente sin validacion externa.
- No se proporcionan datos de latencia, throughput ni consumo energetico en dispositivos reales.
- El modelo depende del runtime LiteRT-LM de Google AI Edge; su portabilidad a otros runtimes no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/alya84/pricespot-qwen3.5-0.8b-litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset ICDAR2019-SROIE: https://huggingface.co/datasets/jsdnrs/ICDAR2019-SROIE
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
