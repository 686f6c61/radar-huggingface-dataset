# DJack/Qwen3.5-4B-UD-Q4_K_XL-template-fixed

## Resumen

DJack/Qwen3.5-4B-UD-Q4_K_XL-template-fixed es una reproducción no oficial del GGUF cuantizado de dahara1/Qwen3.5-4B-UD-japanese-imatrix, un derivado del modelo Qwen3.5-4B de Alibaba Qwen. La única modificación respecto al repositorio base es la plantilla de chat incrustada en los metadatos del archivo GGUF: los pesos tensoriales son idénticos byte a byte. El autor (DJack) sustituye la plantilla original por la versión corregida que dahara1 publicó como `chat_template.jinja` independiente el 2026-04-09.

El problema que resuelve es concreto y de rendimiento, no de calidad: la plantilla estándar de Qwen3.5 emite un bloque think vacío en turnos históricos del asistente que carecen de contenido de razonamiento. Eso hace que el prompt renderizado difiera del procesado previamente, lo que rompe la reutilización de caché de prefijo (prefix caching) en conversaciones multi-turno o con uso de herramientas, forzando el reprocesamiento completo del contexto. El resultado es mayor latencia y más consumo energético, sin afectar a la corrección de la salida.

El modelo subyacente es un transformer de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), cuantizado en Q4_K_XL con una imatrix específica para japonés, con licencia Apache 2.0 y soporte declarado de japonés e inglés. Está pensado para despliegue en dispositivos móviles y entornos con recursos limitados (llama.cpp, PocketPal), y esta ficha se centra en lo que el repositorio documenta explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, según modelo base; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada por el autor; límite nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q4_K_XL (GGUF); caché K/V en Q8_0 según configuración recomendada |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B-UD-Q4_K_XL.gguf`, ~2,9 GB de repo) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen3.5-4B en la documentación proporcionada. Lo que sí está documentado es la cadena de derivación: el modelo original Qwen3.5-4B de Qwen se cuantizó con una imatrix (importance matrix) específica para japonés por dahara1, dando lugar a la serie UD (Unsloth Dynamic, por las siglas empleadas en el nombre). Sobre esa cuantización, DJack aplica una corrección exclusivamente de metadatos.

La innovación técnica documentada no está en los pesos sino en la plantilla de chat. La plantilla original de Qwen3.5 incluye una condición que emite bloques think vacíos en turnos históricos sin razonamiento; la corrección añade una guarda (`and reasoning_content`) para que dichos bloques solo se generen cuando existe contenido de razonamiento real. La reescritura se realizó con la herramienta oficial `gguf-new-metadata` de gguf-py (llama.cpp) usando el flag `--chat-template-file`, que modifica únicamente metadatos y copia los datos tensoriales de forma literal. El autor verifica el proceso mediante hash SHA-256 del archivo origen (`e57e3a55...92f097`), diff de la plantilla extraída (una sola línea de diferencia) y reextracción posterior para confirmar la presencia de la guarda.

## Capacidades

- Generación de texto conversacional en japonés e inglés, según los idiomas declarados en la model card.
- Modo de razonamiento (thinking mode) conmutable: la configuración de PocketPal incluye un toggle de razonamiento y la opción de incluir o no el pensamiento en el contexto.
- Conversaciones multi-turno con reutilización de caché de prefijo gracias a la corrección de la plantilla incrustada.
- Uso con herramientas (tool use) en la medida en que la plantilla de chat corregida lo soporta; el repositorio menciona explícitamente conversaciones de tool-use entre los escenarios afectados por el bug de caché.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Despliegue en dispositivos móviles mediante PocketPal (validado en iPhone 16 Pro).
- No se documentan capacidades de visión, audio, código o matemáticas específicas en la información disponible.

## Casos de uso

- Chat multi-turno en dispositivos móviles: el modelo está validado en PocketPal sobre iPhone 16 Pro con 2 GB de memoria máxima de 8 GB disponibles, generando 15,0 tokens/s. Es adecuado para asistentes conversacionales locales en japonés sin conexión.
- Asistentes conversacionales en japonés con caché de prefijo: en aplicaciones donde el mismo system prompt y el historial se reutilizan entre turnos, la plantilla corregida evita el reprocesamiento completo del contexto, reduciendo latencia y consumo energético en cada respuesta.
- Agentes con tool calling en local: la corrección de la plantilla está motivada precisamente por conversaciones de tool-use, donde el prompt se reconstruye con frecuencia; el modelo es apropiado para pipelines de agentes ligeros desplegados con llama.cpp.
- Sustitución directa en despliegues existentes: al mantener el mismo nombre de archivo y los mismos ajustes, se puede reemplazar el GGUF del repositorio base sin cambiar configuración, obteniendo la mejora de caché en runtimes que usan la plantilla incrustada (llama.cpp, PocketPal).
- Prototipado e investigación de cuantizaciones: útil para quienes estudian el efecto de imatrices específicas de idioma (japonés) en modelos de ~4 B y quieren reproducir la cadena de derivación con herramientas oficiales de gguf-py.
- Inferencia en entornos con recursos muy limitados: con ~2,9 GB de pesos en Q4_K_XL y caché K/V en Q8_0, encaja en equipos consumer y móviles donde un modelo mayor no cabría; apropiado para demos, pruebas de concepto y aplicaciones de escritorio con llama.cpp.
- Evaluación de plantillas de chat: sirve como referencia práctica de cómo una única línea en la plantilla afecta al rendimiento en producción sin alterar la calidad de salida.

## Benchmarks y rendimiento

El repositorio solo publica mediciones de rendimiento de inferencia en dispositivo (iPhone 16 Pro, benchmark integrado de PocketPal), no benchmarks de calidad del modelo:

| Metrica | Valor | Entorno |
|---|---|---|
| Procesamiento de prompt (PP 512) | 182,9 tokens/s | iPhone 16 Pro, PocketPal |
| Generación de tokens (TG 128) | 15,0 tokens/s | iPhone 16 Pro, PocketPal |
| Memoria máxima utilizada | 2 GB / 8 GB | iPhone 16 Pro, PocketPal |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Para datos de calidad del modelo subyacente, el autor remite al repositorio base.

## Requisitos de hardware

- VRAM/RAM estimada: ~2,9 GB para los pesos en Q4_K_XL; con contexto de 8192 tokens y caché K/V en Q8_0, el uso medido en móvil es de 2 GB. En escritorio, presupuestar entre 3 y 4 GB de memoria total para margen.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería alojarlo; el caso validado es una GPU integrada de móvil (Metal en iPhone 16 Pro).
- Cabe en GPU consumer: sí, con amplio margen; también en dispositivos móviles de gama alta.
- Opciones de despliegue: llama.cpp (con `--chat-template-file` como alternativa a usar este GGUF) y PocketPal. No se documentan vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: 182,9 tokens/s de procesamiento de prompt y 15,0 tokens/s de generación en iPhone 16 Pro con las opciones indicadas (Flash Attention activado, 99 capas en GPU, batch 2048/512, 4 hilos de CPU).

## Comparativa con modelos similares

La información disponible no incluye datos de otros modelos comparables (ni parámetros, ni contexto, ni rendimiento) más allá de las referencias al modelo base y al original de Qwen. Se indica a continuación lo que sí está documentado:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DJack/Qwen3.5-4B-UD-Q4_K_XL-template-fixed | ~4,2 B | 8192 (config. recomendada) | Apache 2.0 | GGUF Q4_K_XL con plantilla de chat corregida |
| dahara1/Qwen3.5-4B-UD-japanese-imatrix | ~4,2 B | no disponible | Apache 2.0 | Mismo GGUF con plantilla incrustada sin corregir |
| Qwen/Qwen3.5-4B | ~4,2 B | no disponible | Apache 2.0 | Modelo original sin cuantizar |

No disponible para comparar con alternativas de otros desarrolladores (parámetros, contexto, benchmarks, disponibilidad) en la información proporcionada.

## Limitaciones y advertencias

- Repositorio no oficial: no está afiliado a dahara1 ni a Qwen; el autor lo publica como reproducción para una corrección exclusiva de metadatos.
- No cambia la calidad del modelo: la corrección afecta solo a la reutilización de caché en conversaciones multi-turno; la salida es idéntica a la del archivo original.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo de ~4 B, es razonable esperar limitaciones de fiabilidad factual, pero no hay datos que lo cuantifiquen.
- Idiomas: solo japonés e inglés declarados; el rendimiento en castellano no está documentado y no debería asumirse.
- Contexto: la configuración recomendada es de 8192 tokens; el límite nativo del modelo base no se especifica.
- Licencia: Apache 2.0 permite uso comercial, pero el autor remite al repositorio base para cualquier duda sobre el modelo en sí; conviene verificar la licencia del modelo original Qwen3.5-4B antes de producción.
- Dependencia de la plantilla incrustada: la mejora solo se aplica si el runtime usa la plantilla del GGUF (Jinja activado en PocketPal). En llama.cpp se puede lograr el mismo efecto con el archivo original y `--chat-template-file`.
- Configuración de generación sensible: los valores recomendados (temperatura 0,6, top-k 20, top-p 0,8, presence penalty 1,5) están ajustados al perfil del autor del modelo base; desviarse puede degradar la calidad.
- Fecha futura en los metadatos: el repositorio figura creado el 2026-11-15, lo que conviene tener en cuenta al evaluar su vigencia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/DJack/Qwen3.5-4B-UD-Q4_K_XL-template-fixed
- Repositorio base (dahara1): https://huggingface.co/dahara1/Qwen3.5-4B-UD-japanese-imatrix
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.5-4B
- Herramientas gguf-py / llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe del problema de caché en r/LocalLLaMA: https://www.reddit.com/r/LocalLLaMA/comments/1sg076h/i_tracked_a_major_cache_reuse_issue_down_to_qwen/
