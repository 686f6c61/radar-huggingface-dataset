# mradermacher/Pesan-Qwen3.5-2B-GGUF

## Resumen

Pesan-Qwen3.5-2B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Pesan-Qwen3.5-2B, publicada por el usuario mradermacher. Se trata de una conversion estatica (static quants) del modelo base alojado en el repositorio muhddahlan/Pesan-Qwen3.5-2B, lo que permite ejecutar el modelo en entornos con recursos limitados mediante motores compatibles con GGUF como llama.cpp u Ollama.

El modelo base parece derivar de la familia Qwen3.5 con aproximadamente 2.000 millones de parametros, segun se desprende del nombre del repositorio, aunque el autor de la cuantizacion no proporciona informacion verificada sobre arquitectura, datos de entrenamiento ni licencia. El repositorio ocupa 1,0 GB e incluye doce variantes de cuantizacion: x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K e IQ4_XS.

Su relevancia es limitada pero practica: ofrece una via sencilla de desplegar un modelo de ~2B en hardware de consumo, con opciones que van desde cuantizaciones de alta fidelidad (x-f16, Q8_0) hasta otras muy agresivas (Q2_K, IQ4_XS) para entornos con poca memoria. No se han publicado metricas, licencia ni detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer derivado de Qwen3.5, segun el nombre) |
| Parametros totales | no disponible (el nombre sugiere ~2B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en la documentacion disponible. El nombre del repositorio (Pesan-Qwen3.5-2B) sugiere que se trata de un modelo de la familia Qwen3.5 con aproximadamente 2.000 millones de parametros, pero no hay confirmacion en la model card. Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica disponible corresponde al proceso de cuantizacion: se trata de cuantizaciones estaticas generadas con quantize_version 2, con tensores de salida cuantizados (output_tensor_quantised: 1) y conversion desde un checkpoint en formato Hugging Face (convert_type: hf). El autor de la cuantizacion no indica si se omitio el proyector multimodal (skip_mmproj no especificado).

## Capacidades

- Generacion de texto: capacidad basica esperable en un modelo de ~2B de la familia Qwen, aunque no confirmada en la documentacion.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede cargarse con llama.cpp u Ollama en un portatil con GPU de consumo usando cuantizaciones Q4_K_M o Q3_K_M, lo que permite iterar sobre prompts y flujos conversacionales sin depender de APIs externas.
- Clasificacion y etiquetado de texto en lote: con cuantizaciones Q8_0 o Q6_K se puede ejecutar inferencia sobre grandes volumenes de documentos en una unica GPU de 8-12 GB, aprovechando el bajo coste por token de un modelo de ~2B.
- Generacion de resumenes y extraccion de informacion: util para resumir articulos, correos o informes en pipelines de procesamiento documental donde no se requiere razonamiento complejo y prima el coste.
- Educacion y experimentacion: sirve como modelo de referencia para estudiar el efecto de distintas cuantizaciones (de Q2_K a x-f16) sobre la calidad de las respuestas en un mismo modelo base.
- Despliegue en entornos con CPU: las cuantizaciones Q4_K_S o Q3_K_S permiten ejecutar el modelo en CPU con llama.cpp para aplicaciones de baja concurrencia, como un asistente personal o un chatbot interno.
- Evaluacion comparativa de cuantizaciones: el repositorio agrupa doce variantes del mismo modelo, lo que facilita medir el compromiso entre tamano en disco, velocidad de inferencia y calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no confirmada por el autor. Como referencia orientativa para un modelo de ~2B, las cuantizaciones Q4_K_M suelen ocupar del orden de 1,2-1,5 GB en disco y las Q8_0 en torno a 2-2,5 GB, pero estos valores no estan verificados en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente si en tarjetas con 4-8 GB de VRAM para cuantizaciones Q4_K_M o inferiores, aunque no hay confirmacion.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; no se mencionan vLLM ni TGI en la documentacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Pesan-Qwen3.5-2B-GGUF | no disponible (~2B segun nombre) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct (referencia) | ~1,5B | 32K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B Instruct (referencia) | ~1,2B | 128K (segun documentacion publica) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face / Meta |

No se dispone de datos suficientes para comparar rendimiento ni calidad con estos modelos de referencia; la comparativa se limita a parametros, contexto y licencia conocidos publicamente para los alternativas, mientras que los datos del modelo de la ficha no estan disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no haber model card detallada, no se puede evaluar el sesgo del modelo base.
- Riesgo de alucinacion: no disponible; los modelos de ~2B suelen presentar mayor tasa de alucinacion que modelos de mayor tamano, pero no hay datos especificos.
- Limitaciones de contexto o idioma: no disponible; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en el repositorio, por lo que no se puede asumir uso comercial sin verificar la licencia del modelo base (muhddahlan/Pesan-Qwen3.5-2B).
- Caveat importante para produccion: el repositorio tiene 0 descargas y 0 likes, y el autor no ha publicado informacion sobre la procedencia, el entrenamiento ni la licencia del modelo base. No se recomienda su uso en produccion sin auditar primero el modelo original.
- El recuento de parametros no esta verificado; el tamano de ~2B se infiere unicamente del nombre del repositorio.
- No se indica si el proceso de cuantizacion omitio el proyector multimodal; si el modelo base tuviera vision, podria no estar disponible en estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Pesan-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/muhddahlan/Pesan-Qwen3.5-2B
