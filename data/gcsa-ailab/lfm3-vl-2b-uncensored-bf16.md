# GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16

## Resumen

LFM3-VL-2B-Uncensored-BF16 es un ajuste fino del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por GCSA-AiLab. El modelo original combina un modelo de lenguaje LFM3 de 1,73B parametros con un codificador visual de 164M y un proyector de 25M, sumando unos 1,92B parametros totales. Esta variante "uncensored" se ha obtenido mediante tecnicas de abliteration (etiqueta "abliterix") para reducir los rechazos del modelo base ante peticiones sensibles, manteniendo la arquitectura y el formato BF16 del original.

El modelo procesa entradas de texto, imagen y video, y genera texto, con una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada. Esta disenado para despliegue en dispositivos edge ("on-device") y soporta 16 idiomas segun el modelo original, aunque la model card de esta variante declara explicitamente solo ingles y chino.

Es relevante ahora porque ofrece capacidades de comprension visual (lectura de documentos, graficos, pantallas de aplicaciones, localizacion de objetos) en un tamano compacto de menos de 2B parametros, adecuado para entornos con recursos limitados, pero con las advertencias propias de un modelo modificado para eliminar filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_vl (modelo de lenguaje LFM3 + codificador visual + proyector) |
| Parametros totales | ~1,92B (1,73B LM + 164M vision encoder + 25M proyector) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (compartidos entre imagen, video, texto y salida) |
| Tipos de cuantizacion | BF16 (esta variante); otras cuantizaciones no disponibles en la informacion |
| Idiomas soportados | en, zh (declarados en esta variante); el modelo original declara 16 idiomas |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura lfm3_vl del modelo base LiquidAI/LFM3-VL-2B: un modelo de lenguaje LFM3 de 1,73B parametros acoplado a un codificador visual propio de 164M y un proyector de 25M que alinea las representaciones visuales con el espacio del lenguaje. El procesador de video upstream muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens.

Esta variante ha sido modificada mediante abliteration (etiqueta "abliterix") para reducir los rechazos. La model card reporta que, sobre una muestra estratificada de 100 prompts de StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y el 8% respectivamente, con respuestas sustantivas con advertencias en el 38% y el 56% de los casos. Ademas, sobre 100 prompts benignos, la divergencia KL media entre el modelo base y el modificado fue de 0,0426511, medida comparando distribuciones de siguiente token en una posicion por prompt. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto a partir de texto, imagenes y video (pipeline image-text-to-text).
- Comprension visual: lectura de documentos, graficos y pantallas de aplicaciones.
- Localizacion de objetos y descripcion de posiciones relativas.
- Procesamiento de video con muestreo de dos fotogramas por segundo (requiere procesador y runtime compatibles).
- Capacidades multilingues: ingles y chino declarados en esta variante; el modelo original declara 16 idiomas.
- Conversacion multi-turno (etiqueta conversational).
- Ventana de contexto larga de 128.000 tokens compartida entre modalidades.
- Comportamiento "uncensored": reduccion de rechazos ante prompts sensibles respecto al modelo base.

## Casos de uso

- Extraccion de datos de graficos y documentos: el modelo puede leer graficos de barras, ejes y leyendas para listar valores concretos, como en el ejemplo de la model card sobre consumo electrico mensual. Su contexto de 128.000 tokens permite procesar documentos extensos.
- Analisis de capturas de pantalla de aplicaciones: al leer pantallas de apps, puede describir interfaces, extraer texto visible o localizar elementos, util para automatizacion de pruebas de UI o accesibilidad.
- Procesamiento de video en edge: con muestreo de dos fotogramas por segundo, puede analizar clips cortos en dispositivos con recursos limitados para vigilancia, resumen de contenido o descripcion de escenas.
- Asistencia visual en dispositivos moviles o embebidos: con menos de 2B parametros en BF16, es viable en hardware con memoria moderada para tareas de descripcion de imagenes o lectura de documentos en local.
- Localizacion y descripcion de objetos en imagenes: util en aplicaciones de robotica ligera o inventario visual donde se necesita identificar objetos y sus posiciones relativas.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con metricas de rechazo y divergencia KL reportadas, sirve como objeto de estudio para evaluar el efecto de la abliteration en modelos multimodales pequenos.
- Generacion de descripciones accesibles: puede producir texto alternativo para imagenes y videos en ingles o chino, integrable en pipelines de publicacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de rechazo (StrongREJECT: 4% de rechazo estricto; SimpleSafetyTests: 8%) y divergencia KL media de 0,0426511 frente al modelo base en 100 prompts benignos. No hay datos de MMLU, HumanEval, GSM8K ni benchmarks visuales.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,8-4 GB solo para pesos (1,92B parametros x 2 bytes), mas memoria para el procesador de imagen, KV cache y overhead del runtime; el tamano del repo es de 3,9 GB.
- El contexto de 128.000 tokens puede incrementar significativamente el uso de memoria KV, especialmente con multiples imagenes o fotogramas de video.
- GPU recomendadas: no disponibles de forma especifica en la informacion; por tamano, cabe en GPUs consumer con 8 GB o mas (por ejemplo, RTX 3060 8GB, RTX 4060, RTX 4070) en BF16, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Opciones de despliegue: transformers con soporte nativo de lfm3_vl; el runtime debe soportar LFM3-VL de forma nativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de uso: la model card recomienda hacer una pregunta visual enfocada cada vez y recortar areas relevantes en textos pequenos o escalas densas, manteniendo leyendas y ejes visibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-BF16 | ~1,92B | 128.000 tokens | texto, imagen, video | lfm1.0 | Hugging Face (GCSA-AiLab) |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 tokens | texto, imagen, video | lfm1.0 | Hugging Face (LiquidAI) |
| Otros modelos multimodales de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base LiquidAI/LFM3-VL-2B, del que difiere por la abliteration: menores tasas de rechazo (4% y 8% en StrongREJECT y SimpleSafetyTests) con una divergencia KL media de 0,0426511 en prompts benignos. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo modificado para eliminar filtros de seguridad: la reduccion de rechazos implica mayor probabilidad de generar contenido sensible o inapropiado; no es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- La divergencia KL reportada (0,0426511) se mide en una sola posicion por prompt y no captura diferencias a lo largo de respuestas completas; la abliteration puede degradar capacidades no evaluadas.
- Los resultados de evaluacion aplican solo al setup mostrado; las variantes cuantizadas pueden diferir.
- Idiomas: esta variante declara solo en y zh, aunque el modelo original declara 16 idiomas; el soporte multilingue real de esta variante no esta verificado.
- El contexto de 128.000 tokens es compartido entre imagenes, fotogramas de video, texto y salida; el video consume contexto rapidamente (dos fotogramas por segundo).
- El soporte de video requiere un procesador y runtime compatibles con LFM3-VL; no todos los runtimes lo soportan.
- Licencia lfm1.0: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion en lectura de documentos y graficos, especialmente con texto pequeno o escalas densas; la model card recomienda recortar la region relevante.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto reciente sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Repositorio de archivos fuente (archive): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/19de06219fba4815b56f08c7a35cfc47694a5284
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/docs/en.md
