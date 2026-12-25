# ggufvault/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini es un modelo de lenguaje de tipo Mixture of Experts (MoE) de 11,92 mil millones de parametros totales desarrollado por Aleph Alpha, disenado para generacion de texto conversacional en aleman e ingles. Esta ficha documenta la version GGUF, un proceso de cuantizacion realizado por ggufvault a partir del modelo original `Aleph-Alpha/Bienenelfe-Mini`, publicada el 13 de diciembre de 2026.

La arquitectura `Bienenelfe1ForCausalLM` ofrece una ventana de contexto maxima de 262.144 tokens y soporta modo de razonamiento configurable (deshabilitado, bajo, medio y alto). Su relevancia actual radica en que es una de las pocas opciones cuantizadas en formato GGUF de un modelo base de Aleph Alpha, lo que facilita el despliegue local en herramientas como llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de infraestructura en la nube.

El repositorio pesa 40,9 GB e incluye cuatro variantes de cuantizacion estatica K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`), ademas de una plantilla de chat ChatML compatible con tool calling y con etiquetas think para el modo de razonamiento. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (Mixture of Experts) |
| Parametros totales | 11.924.513.024 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatica); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | aleman, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 6.236 caracteres, compatible con `--jinja` |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 40,9 GB |
| Parametros de muestreo por defecto | temperature=1.0, top_p=0.99, top_k=128, min_p=0.0 |

## Arquitectura y entrenamiento

Bienenelfe-Mini utiliza una arquitectura Mixture of Experts (MoE) denominada `Bienenelfe1ForCausalLM`, con un total de 11,92 mil millones de parametros. La configuracion concreta de expertos (numero de expertos, dimensiones, parametros activos por token) no esta disponible en la informacion proporcionada. El modelo soporta una ventana de contexto extendida de 262.144 tokens, pensada para tareas que requieren mantener informacion de contexto muy extensa.

El proceso de cuantizacion se realizo mediante llama.cpp con cuantizacion estatica K-Quant. La calibracion empleo el corpus `bartowski_v6`, descrito como un hibrido que combina chat, herramientas, codigo y cadena de pensamiento. La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, lo que supone aproximadamente 20.480 tokens de calibracion.

En cuanto al entrenamiento del modelo base, la informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La plantilla de chat incorpora un sistema de esfuerzo de razonamiento configurable (`reasoning_effort`) con niveles minimal, low, medium, high, xhigh y max, ademas de la opcion de deshabilitar el razonamiento, lo que sugiere un entrenamiento orientado a cadena de pensamiento controlable.

## Capacidades

- Generacion de texto conversacional multi-turno en aleman e ingles.
- Razonamiento con esfuerzo configurable: modo deshabilitado, bajo, medio y alto, controlado mediante la variable `reasoning_effort` o `enable_thinking`.
- Cadena de pensamiento (chain-of-thought) orientada a matematicas, evidenciada por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Generacion de codigo, respaldada por la inclusion de `iamtarun/python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Tool calling y function calling mediante etiquetas `<tool_call>` con especificacion JSON de herramientas en el bloque `# Tools`.
- Modo conversacional con plantilla ChatML y soporte para system prompt.
- Procesamiento de contexto largo de hasta 262.144 tokens.
- Capacidades de agentes y razonamiento multi-paso derivadas del soporte de tool calling y del esfuerzo de razonamiento configurable.
- No se han documentado capacidades de vision, audio ni modalidad multiple.

## Casos de uso

- Atencion al cliente automatizada en aleman e ingles: el modelo puede gestionar conversaciones multi-turno con contexto extenso gracias a su ventana de 262.144 tokens, manteniendo el historial completo de la interaccion sin truncar. El modo de razonamiento configurable permite ajustar la profundidad de las respuestas segun la complejidad de la consulta.
- Asistentes de documentacion tecnica y analisis de repositorios: con 262.144 tokens de contexto, el modelo puede procesar ficheros o documentacion extensa en una sola pasada, y la cuantizacion GGUF permite ejecutarlo en infraestructura local sin exponer codigo propietario a servicios en la nube.
- Automatizacion de agentes con tool calling: la plantilla ChatML incluye soporte nativo para `<tool_call>` con especificacion JSON, lo que permite integrar el modelo en pipelines que invocan APIs, bases de datos o funciones externas, y encadenar multiples pasos de razonamiento.
- Generacion y revision de codigo en entornos locales: el corpus de calibracion incluye instrucciones de codigo Python, y el despliegue via llama.cpp u Ollama facilita su integracion en flujos de desarrollo con privacidad de datos.
- Procesamiento de documentos legales o administrativos en aleman: Aleph Alpha tiene especializacion en el mercado aleman, y la ventana de contexto larga permite analizar contratos o expedientes completos sin fragmentacion.
- Razonamiento matematico y resolucion de problemas: el modelo se calibro con datos de GSM8K y soporta modo de cadena de pensamiento configurable, lo que lo hace adecuado para asistencia en calculos y verificacion de resultados paso a paso.
- Chatbots locales en escritorio: los ficheros GGUF son compatibles con LM Studio, Jan y Open WebUI, lo que permite desplegar un asistente conversacional privado en estaciones de trabajo sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun la cuantizacion, para un modelo de 11,92B parametros en formato GGUF: `Q8_0` aproximadamente 12-13 GB; `Q6_K` aproximadamente 10-11 GB; `Q5_K_M` aproximadamente 8,5-9,5 GB; `Q4_K_M` aproximadamente 7-8 GB. Estas cifras son estimaciones basadas en el tamano del modelo y no se han confirmado con mediciones de la model card.
- Cabe en GPU de consumo: `Q4_K_M` y `Q5_K_M` deberian caber en GPU con 10-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB). `Q8_0` requiere GPU con 16 GB o mas (RTX 4080, RTX 4090).
- GPU recomendadas para produccion: A100 40 GB, H100 80 GB o L40S para servicios con contexto largo y batching. Para uso individual, RTX 4090 (24 GB) permite cargar cualquier cuantizacion incluida con margen para contexto extendido.
- Ten en cuenta que la ventana de 262.144 tokens incrementa significativamente el consumo de memoria KV cache, por lo que el contexto maximo real dependera de la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card). Tambien se indica compatibilidad con vLLM en los tags, aunque con GGUF la ruta principal es llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato cuantizado | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini (GGUF, ggufvault) | 11,92B (MoE) | 262.144 tokens | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M; iQuants en repo separado | Hugging Face |
| Aleph-Alpha/Bienenelfe-Mini (base) | 11,92B (MoE) | 262.144 tokens | Apache 2.0 | Pesos originales (safetensors) | Hugging Face |
| Modelo comparable en 11-14B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada. La unica comparacion solida es con el modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. Al ser un modelo de Aleph Alpha entrenado principalmente en aleman e ingles, se espera sesgo hacia contenidos europeos y anglosajones, pero no hay datos documentados.
- Riesgo de alucinacion: como todo modelo de lenguaje de este tamano, existe riesgo de generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento complejo y contextos largos.
- Limitaciones de contexto: aunque la ventana es de 262.144 tokens, el rendimiento puede degradarse en tareas que requieren recuperacion precisa de informacion en posiciones muy distantes del contexto (needle in a haystack). No hay benchmarks publicados que confirmen el rendimiento efectivo a contexto maximo.
- Limitacion de idiomas: el modelo solo declara soporte para aleman e ingles. El rendimiento en castellano no esta documentado y su uso en produccion en otros idiomas conlleva riesgo.
- La cuantizacion afecta a la calidad: los ficheros `Q4_K_M` y `Q5_K_M` introducen perdida de precision respecto al modelo base. Para tareas criticas de razonamiento se recomienda validar la cuantizacion elegida con una bateria propia de tareas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. Conviene verificar la licencia del modelo base original `Aleph-Alpha/Bienenelfe-Mini` por si existen terminos adicionales no reflejados en el repositorio GGUF.
- Advertencia de produccion: la model card no documenta parametros activos del MoE, lo que complica estimar el coste real de inferencia en comparacion con un modelo denso de tamanio equivalente. Ademas, el repositorio tiene 40,9 GB, lo que exige espacio en disco y ancho de banda considerables para la descarga.
- Los iQuants ponderados (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) no estan en este repositorio sino en `ggufvault/Bienenelfe-Mini-i1-GGUF`; no deben buscarse aqui.

## Enlaces

- Repositorio Hugging Face de la cuantizacion GGUF: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Modelo base original: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Repositorio de iQuants ponderados: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
