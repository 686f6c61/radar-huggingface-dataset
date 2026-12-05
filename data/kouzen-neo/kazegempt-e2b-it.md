# kouzen-neo/KazeGemPT-E2B-it

## Resumen

KazeGemPT-E2B-it es un ajuste fino (fine-tuning) del modelo google/gemma-4-E2B-it desarrollado por el usuario kouzen-neo. El modelo esta especializado en la traduccion de texto OCR de manga desde japones o ingles hacia indonesio o ingles, y esta disenado especificamente para el modo OCR del traductor de manga KZRS (Kazeru). El modelo responde en un formato JSON exacto que KZRS solicita, manteniendo honorificos japoneses y aplicando reglas de omision (SKIP) para efectos de sonido y creditos.

El modelo parte de la arquitectura Gemma 4 con 5.104.297.539 parametros totales (2B parametros efectivos segun la nomenclatura del autor) y se distribuye bajo licencia Apache-2.0. Con 228 descargas y un tamano de repositorio de 10.2 GB, es un modelo pequeno y especializado, pensado para integrarse en un pipeline concreto de traduccion de manga mas que para uso general.

Su relevancia radica en la especializacion: frente al modelo base, mejora la precision en la tarea de traduccion JA→ID (chrF 63.6 frente a 59.9) y, sobre todo, acierta el 100% de las etiquetas SKIP (15/15) frente al 0/15 del modelo base, lo que lo hace mucho mas fiable en el contexto de un pipeline automatizado de traduccion de manga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino LoRA fusionado en pesos bf16 |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible (el autor indica 2B efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repositorio separado; pesos originales en bf16 |
| Idiomas soportados | japones (ja), ingles (en), indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF Q4_K_M en repositorio aparte |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E2B-it, un transformer de la familia Gemma 4. El ajuste fino se realizo mediante LoRA con rango r=64 durante 2 epocas en una sola GPU, y posteriormente los adaptadores se fusionaron en los pesos bf16. El modelo resultante conserva la arquitectura del modelo base pero esta especializado en una tarea concreta: traduccion de texto OCR de manga con salida en formato JSON.

El entrenamiento uso destilacion (distillation) desde un modelo profesor, Qwen3.8-27B-FP8 (licencia Apache-2.0), que tradujo los textos fuente al formato KZRS. Las salidas fueron filtradas por validez del JSON, correccion de las etiquetas SKIP y conservacion de honorificos. Los datos de entrenamiento consistieron en aproximadamente 5.9k ejemplos en formato KZRS mas unos 2.9k ejemplos de traduccion plana. Las fuentes textuales fueron frases en japones de Tatoeba (CC-BY 2.0 FR) y escenas originales estilo manga escritas por el modelo profesor; no se usaron paginas ni escaneos de manga reales.

## Capacidades

- Traduccion de texto de manga desde japones o ingles hacia indonesio o ingles.
- Generacion de salida en formato JSON estructurado con las mismas claves que la entrada.
- Conservacion de honorificos japoneses (-san, -kun, Senpai, etc.).
- Aplicacion de reglas SKIP para efectos de sonido, etiquetas de nombre de personaje y creditos.
- Generacion opcional de una clave `_names` con entradas de glosario de nombres.
- Funcionamiento exclusivo sobre texto (no requiere entrada de imagen).
- Capacidad multilingue limitada a ja, en e id.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Traduccion automatizada de manga en el pipeline KZRS: el modelo esta disenado para consumir el prompt OCR de Kazeru (build_ocr_prompt) y devolver el JSON que el sistema espera, por lo que se integra directamente sin adaptadores adicionales.
- Traduccion JA→ID de dialogos y narracion: con chrF 63.6 en el conjunto de prueba, es adecuado para una primera pasada de traduccion que luego revise un humano.
- Traduccion JA→EN de dialogos: con chrF 68.1, util para generar borradores que un editor refine.
- Filtrado automatico de elementos no traducibles: el modelo acierta 15/15 en las etiquetas SKIP, por lo que puede usarse para separar efectos de sonido y creditos del texto que si debe traducirse.
- Conservacion de honorificos en localizacion: mantiene -san, -kun, Senpai, etc., lo que es critico para preservar el tono del manga original.
- Generacion de glosarios de nombres: la clave `_names` permite construir de forma automatica un glosario de personajes a partir del texto OCR.
- Preprocesado de texto OCR ruidoso: aunque no elimina todo el ruido, el modelo puede servir como paso intermedio para normalizar y traducir texto OCR antes de una revision editorial.

## Benchmarks y rendimiento

Resultados sobre un conjunto de prueba sintetico pequeno (67 elementos, todos con texto fuente en japones):

| Modelo | chrF JA→ID | chrF JA→EN | SKIP correcto (JA→ID / JA→EN) |
|---|---|---|---|
| Gemma 4 E2B-it (base) | 59.9 | 70.5 | 0/15 / 0/15 |
| KazeGemPT v1 | 63.6 | 68.1 | 15/15 / 15/15 |
| Qwen3.8-27B-FP8 (profesor) | 63.1 | 74.6 | 11/15 / 8/15 |

El autor advierte que el chrF en ingles es inferior al del modelo base en parte porque chrF compara contra una unica referencia y muchas diferencias son parafrasis validas. El conjunto de prueba es pequeno, por lo que diferencias de pocos puntos no son fiables. En cinco paginas reales de manga procesadas con KZRS, la salida fue natural y respeto las reglas SKIP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.104.297.539 parametros, en bf16 se necesitan aproximadamente 10.2 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion GGUF Q4_K_M (repositorio KazeGemPT-E2B-it-GGUF) el modelo cabe en GPUs de consumo con 8 GB o mas de VRAM, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponible. Por tamano, una RTX 4090 (24 GB) o una A100/H100 permiten ejecutar el modelo en bf16 con holgura.
- Cabe en GPU de consumo: probablemente si en cuantizacion Q4_K_M; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada); llama.cpp u Ollama mediante el GGUF Q4_K_M; vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KazeGemPT-E2B-it | 5.104.297.539 | no disponible | Apache-2.0 | Hugging Face | Especializado en traduccion de manga JA/EN→ID/EN con formato KZRS |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo generalista; peor en SKIP (0/15) y en chrF JA→ID (59.9) |
| Qwen3.8-27B-FP8 (profesor) | 27B (aproximado, segun nombre) | no disponible | Apache-2.0 | Hugging Face | Mayor chrF JA→EN (74.6) pero peor en SKIP (11/15 y 8/15) y mucho mayor coste de inferencia |

No se dispone de informacion sobre otros modelos especializados en traduccion de manga para una comparativa mas amplia.

## Limitaciones y advertencias

- El texto fuente en ingles (EN→ID) no forma parte de los datos de entrenamiento y no se probo en el conjunto de prueba; solo funciono en dos paginas reales en ingles.
- El texto compuesto unicamente por puntuacion (como un "..." o "?") puede devolverse como SKIP.
- Los terminos sueltos 先生 y 先輩 fueron filtrados de los datos de entrenamiento, por lo que el modelo puede traducirlos como "Guru" o "Kak" en lugar de mantener Sensei/Senpai.
- El OCR ruidoso puede dejar pequenos restos en la traduccion; siempre hay que revisar la salida.
- Modelo pequeno (2B parametros efectivos): se esperan errores con jerga, frases largas y vocabulario poco comun.
- Solo se ha probado con el prompt OCR de KZRS (build_ocr_prompt); otros prompts no estan testados.
- El conjunto de prueba es sintetico y pequeno (67 elementos), por lo que las metricas no son concluyentes.
- Licencia Apache-2.0 permite uso comercial, pero la atribucion a Tatoeba (CC-BY 2.0 FR) debe mantenerse.
- Riesgo de alucinacion en traducciones de vocabulario raro o frases largas, derivado del tamano reducido del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it
- Version GGUF Q4_K_M: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Traductor KZRS (Kazeru): https://kazeru.kouzen.my.id
- Tatoeba: https://tatoeba.org
