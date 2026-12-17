# antcano/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

`antcano/Qwen2.5-0.5B-Instruct-GGUF` es un repositorio de cuantizaciones GGUF del modelo Qwen2.5-0.5B-Instruct de Alibaba Cloud, publicado por el usuario antcano como trabajo de clase de 2º DAM (Fundamentos de la Inteligencia Artificial Generativa, práctica RA3). El objetivo es disponer de un asistente pequeño que funcione en local sin enviar datos a terceros: en portátiles sin conexión mediante LM Studio y en un servidor propio detrás de un bot de Telegram.

El modelo base es un transformer decoder-only de 494.032.768 parámetros (0,5 B) con soporte para español e inglés, licencia Apache 2.0 y contexto declarado de 8.192 tokens en las pruebas del autor. El repositorio ofrece dos cuantizaciones: Q8_0 (531,1 MB, 8,50 bits por peso efectivos) y Q4_K_M (397,8 MB, 6,35 bits por peso efectivos), generadas con llama.cpp b13132 a partir de los pesos originales en safetensors.

Es relevante ahora porque demuestra el flujo completo de conversión y cuantización de un modelo instructivo moderno a GGUF en hardware de consumo (Ryzen 5 5600X, 32 GB de RAM, Radeon RX 6700 XT 12 GB), con cifras de rendimiento medidas y caveats documentados de forma explícita sobre las limitaciones de la cuantización K-quant en este tamaño de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), pesos cuantizados a GGUF |
| Parametros totales | 494.032.768 (0,5 B); el GGUF mantiene los embeddings atados a la capa de salida (`tie_word_embeddings`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en las pruebas del autor); no disponible el máximo nativo declarado en el repositorio |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado desde safetensors del modelo base) |

Ficheros incluidos en el repositorio:

| Fichero | Cuantizacion | Tamano | Bits por peso (efectivos) | Recomendado para |
|---|---|---|---|---|
| `qwen05-Q8_0.gguf` | Q8_0 | 531,1 MB (506,5 MiB) | 8,50 | Equipos con GPU o RAM de sobra |
| `qwen05-Q4_K_M.gguf` | Q4_K_M | 397,8 MB (379,4 MiB) | 6,35 | Equipos solo con CPU (un 22 % mas rapida que Q8_0 en pruebas del autor) |
| `LICENSE` | — | — | — | Licencia Apache 2.0 del modelo original |

## Arquitectura y entrenamiento

El modelo es Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 M parámetros con dimensión oculta de 896 y embeddings atados a la matriz de salida. El repositorio no entrena ni ajusta el modelo: solo convierte los pesos safetensors originales a GGUF F16 con `convert_hf_to_gguf.py` de llama.cpp b13132 (commit `756aea7`) y los cuantiza con `llama-quantize` a Q8_0 y Q4_K_M. No se ha usado matriz de importancia (imatrix) ni ajuste fino alguno.

La cuantización Q4_K_M presenta una particularidad técnica documentada por el autor: las K-quants requieren que el número de columnas de cada matriz sea múltiplo de 256, y el tamaño oculto de Qwen2.5-0.5B es 896 (= 3,5 × 256). Por ello, llama-quantize avisa de que 144 de los 290 tensores usan un tipo de respaldo (132 en Q5_0 y 12 en Q8_0) y solo 12 matrices (la mitad de las `ffn_down`) quedan realmente en Q4_K. El fichero resultante es válido pero ocupa más que una Q4_K_M convencional (6,35 bits por peso frente a ~4,9). Además, los GGUF de este repositorio son aproximadamente un 20 % más pequeños que los GGUF oficiales de Qwen con la misma cuantización (531,1 MB frente a 675,7 MB en Q8_0) porque no duplican la matriz de salida. No se dispone de datos sobre el dataset de entrenamiento, tokens vistos ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en español e inglés, con plantilla de chat de Qwen incluida en el propio GGUF.
- Generación de código básico: en las pruebas del autor, ambas cuantizaciones escriben correctamente una función `es_primo(n)` en Python.
- Respuestas a preguntas factuales sencillas: acierta el año de llegada de Colón en las pruebas realizadas.
- Redacción sencilla y respuestas cortas, adecuado para asistentes ligeros en local.
- Ejecución mediante API compatible con OpenAI a través de `llama-server`, y carga directa en LM Studio.
- No se ha documentado en el repositorio soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking). No disponible.

## Casos de uso

- Asistente local sin conexión en portátil: cargando el GGUF Q4_K_M en LM Studio se obtiene un chatbot que funciona sin enviar datos a terceros, con 397,8 MB de disco y unos 521 MB de memoria en GPU según las mediciones del autor.
- Bot de Telegram autoalojado: el autor indica que uno de los objetivos es servir el modelo en un servidor propio detrás de un bot de Telegram, exponiendo `llama-server` con API compatible con OpenAI en el puerto 8080 y clave de API.
- Generación de código básico en pipelines ligeros: el modelo produce funciones Python sencillas como `es_primo(n)`, útil para autocompletado o snippets en entornos con recursos muy limitados, siempre con revisión humana.
- Redacción de textos cortos en español: respuestas breves, resúmenes sencillos y borradores de mensajes en un entorno ofimático local, aprovechando el soporte de español declarado.
- Prototipado y docencia: el repositorio sirve como ejemplo reproducible del flujo `hf download` → `convert_hf_to_gguf.py` → `llama-quantize` → LM Studio, documentado paso a paso con versiones exactas de herramientas.
- Pruebas de despliegue en CPU: la Q4_K_M rinde 52,2 tokens/s frente a 42,7 tokens/s de la Q8_0 en CPU según las pruebas del autor (+22 %), lo que la hace adecuada para servidores sin GPU.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de Q4_K_M frente a Q8_0 en seguimiento de instrucciones y velocidad antes de elegir una cuantización para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor incluye mediciones propias de velocidad y memoria:

| Metrica | Q8_0 | Q4_K_M |
|---|---|---|
| Tamano del fichero | 531,1 MB | 397,8 MB |
| Memoria con el modelo cargado (GPU) | 647 MB | 521 MB |
| Velocidad en GPU (respuesta de codigo) | 306 tokens/s | 308 tokens/s |
| Velocidad en CPU (media de 9 generaciones, GGUF oficiales de Qwen) | 42,7 tokens/s | 52,2 tokens/s (+22 %) |

Entorno de medida: LM Studio 0.4.30 (motor llama.cpp 2.86.1), AMD Ryzen 5 5600X (6 núcleos), 32 GB de RAM, AMD Radeon RX 6700 XT 12 GB (Vulkan), Windows, temperatura 0, contexto de 8.192 tokens.

Comprobación cualitativa del autor (3 preguntas): ambas cuantizaciones escriben correctamente `es_primo(n)` en Python y aciertan el año de llegada de Colón, pero fallan la multiplicación 17 × 23 (responden 401 o 451). El autor indica que queda pendiente una batería completa con `validar_modelo.py`.

## Requisitos de hardware

- VRAM estimada: 647 MB con Q8_0 cargado en GPU y 521 MB con Q4_K_M, según mediciones del autor en LM Studio.
- GPU recomendadas: el autor ha validado con AMD Radeon RX 6700 XT 12 GB (Vulkan). Por tamaño, cualquier GPU con 1 GB o más de VRAM libre debería ser suficiente; no se han publicado pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con amplio margen; también funciona solo con CPU (Ryzen 5 5600X en las pruebas).
- Opciones de despliegue: LM Studio (importación con `lms import`), `llama-server` de llama.cpp con API compatible con OpenAI, y cualquier runtime que consuma GGUF (llama.cpp, Ollama, entre otros). No se mencionan vLLM ni TGI en el repositorio.
- Latencia y throughput: 306-308 tokens/s en GPU (RX 6700 XT) y 42,7-52,2 tokens/s en CPU (Ryzen 5 5600X), según las mediciones del autor; las cifras dependen mucho del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| antcano/Qwen2.5-0.5B-Instruct-GGUF (Q8_0) | 494 M | 8.192 tokens (pruebas) | 306 tokens/s GPU, 42,7 tokens/s CPU | Apache 2.0 | Hugging Face, GGUF |
| GGUF oficial de Qwen2.5-0.5B-Instruct (Q8_0) | 630 M (duplica matriz de salida) | No disponible en esta informacion | 42,7 tokens/s CPU (medido por el autor con el oficial) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen2.5-0.5B-Instruct (safetensors) | 494 M | No disponible en esta informacion | No disponible | Apache 2.0 | Hugging Face, safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, Llama 3.2 1B o Gemma 2 2B) en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeño (0,5 B parámetros): comete errores de cálculo (falla 17 × 23 en las pruebas del autor) y puede inventarse datos o explicaciones (el autor documenta una justificación con un inexistente «algoritmo de Euclides»). No debe usarse en tareas con consecuencias sin revisión humana.
- Q4_K_M y seguimiento de instrucciones: en las pruebas del autor, la Q4_K_M ignoró instrucciones de formato que la Q8_0 sí siguió (por ejemplo, «responde en una frase»). Si el formato importa, se recomienda Q8_0.
- Temperatura 0 no garantiza respuestas idénticas: la misma pregunta dio 451 o 401 según el procesamiento (primera generación, regeneración, CPU o GPU).
- Cuantización Q4_K_M subóptima por tamaño de matriz: 144 de 290 tensores usan tipos de respaldo (Q5_0 y Q8_0) porque la dimensión oculta 896 no es múltiplo de 256; el fichero ocupa más que una Q4_K_M convencional.
- Validación limitada: solo probado en Windows con LM Studio y llama.cpp; las cifras de velocidad dependen del hardware.
- Contexto: el autor usa 8.192 tokens, pero no se documenta el máximo nativo del modelo base en el repositorio.
- Metadatos: el nombre interno del GGUF (`general.name`) es «Qwen05 Hf», por lo que LM Studio lo muestra como «Qwen05».
- Licencia: Apache 2.0, permite uso comercial; los ficheros son una versión modificada (convertida y cuantizada) de Qwen/Qwen2.5-0.5B-Instruct, sin cambios en el entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un trabajo de clase, no un modelo con soporte mantenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antcano/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
