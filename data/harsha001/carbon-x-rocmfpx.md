# Harsha001/Carbon-X-ROCmFPX

## Resumen

Carbon-X-ROCmFPX es una cuantización en formato GGUF del modelo Carbon-X (14.822 millones de parámetros), un modelo de lenguaje especializado en comprensión y generación de ADN desarrollado por Hugging Face Bio. La cuantización la publica el usuario Harsha001 mediante ROCmFPX, un fork de llama.cpp que añade tipos de peso de baja precisión orientados a GPU AMD (Vulkan y HIP/ROCm), con especial atención a Strix Halo (`gfx1151`).

El modelo resuelve una tarea poco cubierta por los LLM generalistas: recibir secuencias de ADN en bruto dentro de un mensaje de chat y responder en inglés sobre efectos de variantes, regiones reguladoras, grupos de organismos o predicción de bases siguientes. El repositorio ofrece cuatro ficheros entre 8 y 15 GB (8, 6 y 4 bits), evaluados frente al modelo BF16 original mediante perplejidad y divergencia KL en texto y en ADN humano.

Es relevante ahora porque demuestra una vía práctica para ejecutar un modelo bioinformático de 14,8B en hardware AMD de consumo o de gama de escritorio, aunque con dos caveats importantes: los ficheros solo cargan en un build ROCmFPX de llama.cpp y, según el propio autor, no se han probado todavía en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base HuggingFaceBio/Carbon-X; tokenizador híbrido de ADN) |
| Parametros totales | 14.822.046.720 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 40960`) |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (publicado como Q6_K), Q4_0_ROCMFP4_STRIX, Q4_0_ROCMFP4_FAST |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos propietarios de ROCmFPX; embeddings y salida en Q8_0 en los ficheros de 4 bits) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Carbon-X (tipo de transformer, número de capas, atención, datos de entrenamiento o si hubo RLHF/DPO). Lo que sí documenta la model card es que el modelo fue post-entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking: false`), y que incorpora un tokenizador híbrido de ADN: las secuencias de bases A/C/G/T dentro de un prompt se etiquetan como ADN y se dividen automáticamente en tokens de 6 bases. Este soporte proviene del PR upstream [#30825](https://github.com/ggml-org/llama.cpp/pull/30825) de llama.cpp e está incluido en el fork ROCmFPX.

El proceso de cuantización documentado es el siguiente: conversión a BF16 con `convert_hf_to_gguf.py`, cálculo de una importance matrix sobre el corpus `calibration_datav3` en bloques de 512 tokens, y cuantización con `llama-quantize --imatrix`, usando `--token-embedding-type q8_0 --output-tensor-type q8_0` en los ficheros de 4 bits. Los tensores de embedding y salida, que contienen los tokens de ADN, se mantienen en Q8_0 porque bajarlos a 4 bits empeoraba claramente el resultado (KLD en ADN de 0,129 y 63,0 % de coincidencia en el token siguiente, frente a 0,0968 y 71,85 % con Q8_0). Un tipo Q3_0_ROCMFPX fue medido pero no publicado por su elevada degradación (KLD de texto 0,134 y de ADN 0,169).

## Capacidades

- Generación de texto en inglés y respuesta conversacional sobre secuencias biológicas.
- Comprensión de ADN en bruto: efectos de variantes (por ejemplo, cambios de base y su efecto en codones), regiones reguladoras y grupos de organismos.
- Predicción de las bases siguientes en una secuencia.
- Tokenización automática de tramos de A/C/G/T en tokens de 6 bases, validada frente al tokenizador Python de Hugging Face Bio en 9 cadenas de prueba (bases en minúscula, longitudes no múltiplas de 6, códigos de ambigüedad como `N`, bloques separados por espacios, palabras cortas como "CAT", formato de chat y 1.000 bases de ADN humano).
- Modo de razonamiento desactivable mediante `enable_thinking`; el modelo se post-entrenó y evaluó con él desactivado.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con plantilla de chat Jinja (`--jinja`).
- No se documentan capacidades de visión, audio, tool calling ni uso como agente.

## Casos de uso

- Anotación asistida de variantes: introducir un fragmento de referencia y un fragmento con la variante en el prompt y obtener una descripción en inglés del cambio de posición y de codón (el ejemplo de la model card responde "The variant changes position 21 from A to T, so GAG becomes GTG").
- Exploración de regiones reguladoras: pasar secuencias no codificantes y pedir hipótesis sobre su función reguladora, útil como primera pasada antes de validación experimental.
- Clasificación de origen de secuencia: consultar a qué grupo de organismos es más probable que pertenezca un fragmento de ADN.
- Predicción de continuación de bases: usar el modelo como generador autorregresivo sobre contexto de 512 tokens para completar secuencias, con la advertencia de que el genoma en bruto es casi aleatorio y la confianza del modelo es baja.
- Prototipado en estaciones de trabajo AMD: con el fichero de 6 bits (12,2 GB) cabe en una GPU Strix Halo de memoria unificada y permite iterar localmente sin depender de la nube.
- Evaluación comparativa de cuantizaciones: los datos de KLD y coincidencia en el token siguiente permiten a un equipo decidir entre el fichero de 6 bits (recomendado) y los de 4 bits según su presupuesto de memoria.
- Integración en pipelines de bioinformática vía `llama-server`: el servidor expone una API HTTP con plantilla de chat, lo que permite envolver el modelo en un servicio interno de consulta sobre secuencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que las métricas miden cuánto cambia cada cuantización las predicciones respecto al BF16, no la exactitud en tareas.

Métricas de fidelidad frente a BF16 (perplejidad BF16: 9,2710 en WikiText-2; 1446,4 en ADN humano GRCh38):

| Fichero | Tamano | KLD texto | Same top texto | KLD ADN | Same top ADN |
|---|---:|---:|---:|---:|---:|
| `Carbon-X-Q8_0_ROCMFPX.gguf` | 15,3 GB | 0,0032 | 97,24 % | 0,0238 | 79,54 % |
| `Carbon-X-Q6_K_ROCMFPX.gguf` | 12,2 GB | 0,0084 | 95,57 % | 0,0290 | 78,72 % |
| `Carbon-X-Q4_0_ROCMFP4_STRIX.gguf` | 8,7 GB | 0,0721 | 88,78 % | 0,0968 | 71,85 % |
| `Carbon-X-Q4_0_ROCMFP4_FAST.gguf` | 8,7 GB | 0,0734 | 88,68 % | 0,0963 | 72,01 % |
| Referencia: `Q4_K_M` estándar | 9,6 GB | 0,0334 | no disponible | 0,0486 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el contexto; entre 8,7 GB (4 bits) y 15,3 GB (8 bits) de pesos, más la caché KV para el contexto configurado (el ejemplo usa 40.960 tokens).
- GPU objetivo: AMD con soporte ROCm o Vulkan; el fichero STRIX está ajustado para `gfx1151` (Strix Halo) y se menciona `gfx1100` (RX 7900) como objetivo alternativo de compilación.
- Cabe en GPU de consumo con memoria unificada o dedicada de 16 GB o más para el fichero de 6 bits; los de 4 bits (8,7 GB) caben en tarjetas de 12 GB.
- Opciones de despliegue: exclusivamente un build ROCmFPX de llama.cpp (Vulkan o HIP/ROCm), con `llama-server`. No funciona en llama.cpp estándar, LM Studio ni Ollama; para esos entornos hay que usar `HuggingFaceBio/Carbon-X-GGUF`.
- Latencia y throughput: no disponibles. El autor advierte que los ficheros no se han probado aún en hardware AMD.
- Ajustes de muestreo recomendados: `--temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`, con `enable_thinking: false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Carbon-X-ROCmFPX (este) | 14,8B | no disponible | GGUF ROCmFPX | Apache 2.0 | Solo llama.cpp ROCmFPX; sin probar en AMD |
| HuggingFaceBio/Carbon-X-GGUF | 14,8B (base) | no disponible | GGUF estándar | Apache 2.0 | Compatible con llama.cpp, LM Studio y Ollama; su `Q4_K_M` pierde menos que los 4 bits ROCmFPX |
| HuggingFaceBio/Carbon-X (BF16) | 14,8B | no disponible | safetensors/BF16 (no confirmado) | Apache 2.0 | Referencia de calidad; perplejidad 9,2710 en texto y 1446,4 en ADN |

No se dispone de información sobre otros modelos comparables de la misma categoría (LLM para genómica) en la documentación proporcionada.

## Limitaciones y advertencias

- Los ficheros solo cargan en un build ROCmFPX de llama.cpp; no son compatibles con llama.cpp estándar, LM Studio ni Ollama.
- El autor indica que los ficheros no se han probado en hardware AMD; el rendimiento real en GPU es desconocido.
- Aviso del 13 de diciembre de 2026: los ficheros del repositorio se eliminarán en una o dos semanas; el README permanecerá como documentación.
- No es una release oficial de Hugging Face Bio.
- Los ficheros de 4 bits pierden bastante más calidad en ADN que en texto (KLD 0,0968 frente a 0,0290 del 6 bits); si se necesita 4 bits, el `Q4_K_M` estándar de Hugging Face Bio es mejor opción.
- En ADN la coincidencia en el token siguiente es baja incluso en 8 bits (79,54 %) porque el genoma en bruto es casi aleatorio; conviene interpretar los resultados con cautela.
- No se han medido benchmarks de exactitud en tareas; las métricas publicadas solo reflejan fidelidad respecto a BF16.
- El modelo está orientado al inglés y no se documentan capacidades multilingües.
- Riesgo de alucinación en interpretaciones biológicas: las respuestas sobre efectos de variantes o regiones reguladoras no deben tomarse como evidencia clínica o experimental sin validación.
- El modelo se post-entrenó con el modo de razonamiento desactivado; activarlo puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Carbon-X-ROCmFPX
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- GGUF oficial del modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X-GGUF
- Fork ROCmFPX (autor original): https://github.com/charlie12345/ROCmFPX
- Fork ROCmFPX usado para cuantizar: https://github.com/HV3002/ROCmFPX
- PR de soporte del tokenizador de ADN en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30825
- Modelo relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
