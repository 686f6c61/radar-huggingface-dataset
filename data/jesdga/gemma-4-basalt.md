# jesdga/Gemma-4-Basalt

## Resumen

Gemma-4-Basalt es un repositorio de cuantizacion del usuario jesdga que empaqueta tres variantes de la familia Gemma 4 de Google en el formato propietario `.basalt`, disenado para el motor de inferencia local Basalt, orientado a GPUs NVIDIA Blackwell (sm_120). Incluye los modelos Gemma 4 26B A4B (mixture of experts con 128 expertos enrutados y top 8), Gemma 4 31B (denso) y Gemma 4 12B (denso, solo texto), todos derivados de los checkpoints BF16 instruction-tuned de Google.

El valor del repositorio no esta en el modelo base, sino en la cuantizacion: los expertos del 26B A4B y las proyecciones MLP del 31B se cuantizan a NVFP4 (codigos E2M1 con escala UE4M3 por cada 16 valores y escala FP32 por matriz), mientras que las proyecciones de atencion y el head de salida usan FP8 E4M3. El embedding de tokens se mantiene en BF16 en RAM del sistema, lo que permite ejecutar cada modelo completo en una unica tarjeta Blackwell.

Es relevante porque reduce un modelo de 26B A4B a 18,4 GB, un 31B a 26,1 GB y un 12B a 14,4 GB, con perdida de calidad medida frente a BF16 (KLD entre 0,0126 y 0,0319 y acuerdo top-1 entre 96,25 % y 97,34 %), y ofrece velocidades de decodificacion de hasta 705 tokens/s en una RTX 5090. El repositorio acumula 181.941 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; MoE en 26B A4B (128 expertos enrutados, top 8) y denso en 31B y 12B |
| Parametros totales | 26B (26B A4B), 31B y 12B segun variante |
| Parametros activos | 4B en 26B A4B; no aplica en 31B y 12B (densos) |
| Longitud de contexto | Hasta 262.144 tokens en 26B A4B y 12B; hasta 229.376 en 31B; por defecto 8.192 (`--max-context`) |
| Tipos de cuantizacion | NVFP4 (E2M1, escala UE4M3 por 16 valores, escala FP32 por matriz) para expertos y MLP; FP8 E4M3 para atencion, MLP compartida del 26B A4B, 12B y head de salida; BF16 para embedding de tokens y torre de vision; F32 para router, normas y escalares |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los modelos base son los checkpoints BF16 instruction-tuned de Google: Gemma 4 26B A4B (MoE con 128 expertos enrutados y top 8 por capa), Gemma 4 31B (denso) y Gemma 4 12B (denso, solo texto). El repositorio no entrena modelos nuevos: cada parte de los pesos se redondea una sola vez desde los BF16 originales de Google, sin calibracion sobre datos, y se empaqueta junto con el tokenizador, la plantilla de chat, el drafter asistente de Google y, en el caso del 26B A4B y el 31B, la torre de vision.

La innovacion tecnica principal es el esquema de precision mixta: NVFP4 con escalas UE4M3 por bloque de 16 valores y escala FP32 por matriz para los componentes mas pesados (expertos enrutados y MLP), FP8 E4M3 para atencion y head de salida, y BF16 para el embedding de tokens, que se mantiene en RAM del sistema en lugar de la VRAM. Ademas, los archivos incluyen un drafter asistente de Google para decodificacion especulativa: los tokens redactados se verifican, de modo que la salida es la del modelo original; se desactiva con `--spec 0`. El motor soporta cache KV en FP8 (`--kv fp8`) para reducir a la mitad la memoria de las capas de atencion completa, mientras que las capas de ventana deslizante mantienen un anillo fijo.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Modo de razonamiento (thinking) activado por defecto; se desactiva con esfuerzo de razonamiento `none`. Las etiquetas think se gestionan en el motor.
- Tool calling y function calling a traves del servidor, con API compatible con OpenAI y Anthropic.
- Vision en 26B A4B y 31B: hasta 280 tokens por imagen, codificada dentro del motor con `--vision dynamic`. El 12B es solo texto y no incluye torre de vision ni entradas de audio.
- Decodificacion especulativa con drafter asistente de Google incluido en cada archivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada (los idiomas del modelo base no se detallan).

## Casos de uso

- Atencion al cliente automatizada: el 26B A4B y el 12B admiten hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentacion de producto en la misma ventana; el 26B A4B con 4B parametros activos ofrece decodificacion rapida en conversacion (438 tokens/s en RTX 5090).
- Generacion de codigo en produccion: el tool calling y la API compatible con OpenAI y Anthropic permiten integrar el modelo en pipelines de CI/CD y agentes que invocan herramientas; el 31B con 263 tokens/s en modo estructurado es adecuado para generacion de codigo con formato controlado.
- Analisis de documentos con imagenes: el 26B A4B y el 31B procesan hasta 280 tokens por imagen con `--vision dynamic`, util para extraccion de datos de facturas, capturas de pantalla o diagramas tecnicos.
- Asistentes locales con privacidad de datos: el despliegue en una unica GPU Blackwell con pesos en la tarjeta y embedding en RAM permite ejecutar modelos de 12B a 31B sin salida a la nube, con 14,4 GB a 26,1 GB de huella.
- Razonamiento multi-paso y agentes: el modo thinking activado por defecto y el tool calling del servidor facilitan tareas de planificacion y ejecucion encadenada; el 26B A4B alcanza 705 tokens/s en decodificacion estructurada, lo que reduce la latencia en bucles de agente.
- Procesamiento de contexto largo en lote: con `--max-context 262144` y cache KV FP8, el 12B procesa prompts de 16K a 10.922 tokens/s de prefill, adecuado para resumen y clasificacion de documentos extensos.
- Sustitucion de modelos BF16 en entornos con VRAM limitada: las metricas de calidad medidas (KLD 0,0126 en el 12B y 0,0293 en el 26B A4B frente a BF16) permiten evaluar si la cuantizacion es aceptable para una tarea concreta antes de migrar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad frente a BF16 y de velocidad:

| Modelo | Build | Conversaciones | KLD medio | Mismo top-1 |
|---|---|---:|---:|---:|
| 26B A4B | `Gemma-4-26B-A4B-it-NVFP4-F8.basalt` | 410 | 0,0293 +/- 0,0015 | 96,25 +/- 0,12 % |
| 26B A4B | Unsloth UD-Q4_K_M GGUF (comparacion, no distribuido) | 417 | 0,0146 | 97,40 % |
| 31B | `Gemma-4-31B-it-NVFP4-F8.basalt` | 410 | 0,0319 +/- 0,0014 | 96,34 +/- 0,11 % |
| 12B | `Gemma-4-12B-it-F8.basalt` | 410 | 0,0126 +/- 0,0006 | 97,34 +/- 0,08 % |

Velocidad en una RTX 5090 (400 W) en solitario, KV en FP8 y drafter activado, con prefill de 16K:

| Modelo | Contexto | Prefill 16K (tokens/s) | Decode conversacion | Decode estructurado | Decode prosa |
|---|---:|---:|---:|---:|---:|
| 26B A4B | 262.144 | 21.882 | 438 | 705 | 380 |
| 31B | 229.376 | 5.526 | 165 | 263 | 125 |
| 12B | 262.144 | 10.922 | 259 | 485 | 223 |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,4 GB (26B A4B), 26,1 GB (31B) y 14,4 GB (12B) para los pesos; el embedding de tokens en BF16 reside en RAM del sistema. La cache KV es adicional y puede reducirse a la mitad en capas de atencion completa con `--kv fp8`.
- GPU recomendadas: NVIDIA Blackwell (sm_120), es decir, RTX 5090 y tarjetas de la misma generacion; el motor esta disenado para ejecutar cada modelo en una unica tarjeta Blackwell.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB), donde el autor reporta las velocidades de la tabla anterior. No se indica compatibilidad con GPUs anteriores a Blackwell.
- Opciones de despliegue: exclusivamente el motor Basalt (version 0.6.0 o posterior), con API compatible con OpenAI y Anthropic; no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI. La conversion local es posible con `tools/convert/convert.py`.
- Latencia y throughput estimados: prefill de 16K entre 5.526 y 21.882 tokens/s segun modelo; decodificacion entre 125 y 705 tokens/s segun modelo y tipo de salida (prosa, conversacion o estructurada) en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Basalt 26B A4B | 26B totales, 4B activos (MoE) | 262.144 | KLD 0,0293 frente a BF16; 438 tokens/s decode conversacion en RTX 5090 | Apache-2.0 | Formato `.basalt`, solo motor Basalt |
| Gemma-4-Basalt 31B | 31B denso | 229.376 | KLD 0,0319; 165 tokens/s decode conversacion | Apache-2.0 | Formato `.basalt`, solo motor Basalt |
| Gemma-4-Basalt 12B | 12B denso | 262.144 | KLD 0,0126; 259 tokens/s decode conversacion | Apache-2.0 | Formato `.basalt`, solo motor Basalt |
| Unsloth UD-Q4_K_M GGUF (26B A4B) | 26B totales, 4B activos | No disponible | KLD 0,0146; 97,40 % mismo top-1 (mejor fidelidad que la version NVFP4) | No disponible | GGUF, compatible con motores estandar |
| Checkpoints BF16 originales de Google | 12B, 26B A4B y 31B | 262.144 (hasta 229.376 en 31B) | Referencia de calidad | No disponible en la informacion proporcionada | Safetensors en Hugging Face |

## Limitaciones y advertencias

- Dependencia total del motor Basalt: los archivos `.basalt` no son safetensors ni GGUF y no se pueden cargar en vLLM, llama.cpp, Ollama o TGI. Requiere Basalt 0.6.0 o posterior y GPU NVIDIA Blackwell (sm_120).
- La cuantizacion NVFP4 del 26B A4B y del 31B introduce una perdida de fidelidad medible frente a BF16 (KLD 0,0293 y 0,0319; acuerdo top-1 de 96,25 % y 96,34 %). La comparativa incluida en la model card muestra que el GGUF UD-Q4_K_M de Unsloth obtiene mejor KLD (0,0146) en el 26B A4B, por lo que NVFP4 no es la opcion mas fiel en todos los casos.
- El 12B es solo texto: no incluye torre de vision ni entradas de audio en su archivo, a diferencia del 26B A4B y el 31B.
- El contexto por defecto es de 8.192 tokens; usar la ventana completa de 262.144 requiere configurar `--max-context` y aumenta el consumo de cache KV.
- El modo thinking esta activado por defecto, lo que incrementa la latencia y el numero de tokens generados; debe desactivarse con esfuerzo de razonamiento `none` cuando no se necesite.
- Sesgos conocidos y riesgo de alucinacion: no se detallan en la informacion proporcionada; son los heredados de los checkpoints base de Google.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 declarada por el autor del repositorio; conviene verificar las condiciones de los checkpoints base de Google antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/Gemma-4-Basalt
- Web del proyecto: https://basaltllm.com
- Motor Basalt en GitHub: https://github.com/jesdga95/basalt
- Documentacion de precision de Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/precision/gemma4.md
- Suite de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Dataset de referencias BF16: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Documentacion de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Modelo base 26B A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base 31B: https://huggingface.co/google/gemma-4-31B-it
- Modelo base 12B: https://huggingface.co/google/gemma-4-12B-it
