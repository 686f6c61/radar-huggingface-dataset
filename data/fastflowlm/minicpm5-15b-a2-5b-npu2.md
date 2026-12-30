# FastFlowLM/MiniCPM5-15B-A2.5B-NPU2

## Resumen
MiniCPM5-15B-A2.5B-NPU2 es una version cuantizada del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB, publicada por FastFlowLM para ejecutarse en la NPU AMD XDNA 2 (Strix Halo) mediante el runtime `flm` (FastFlowLM). El modelo base tiene 15 000 millones de parametros totales con aproximadamente 2500 millones activos por token, arquitectura dispersa con 27 capas de mezcla de expertos (160 expertos enrutados, 16 activos por token, mas un experto compartido), attention de grupo de consultas con puerta de salida y un vocabulario de 130 560 tokens.

La relevancia de esta ficha no esta en el modelo base, sino en la distribution: al no existir hojas de ruta estandares para NPUs de AMD en inferencia de modelos transaccionales, FastFlowLM publica una cuantizacion especifica en formato `q4nx` con prefill y decode ejecutados integramente en NPU, manteniendo un paquete de 9,2 GB. Incluye matriz de importancia (imatrix) de bartowski para reducir el error de cuantizacion en Q4_K, y soporte nativo de tool calling y modo de razonamiento con etiquetas think.

Su valor practico es permitir inferencia local de un MoE de 15B en portatiles y estaciones con Ryzen AI MAX+ PRO 395 sin GPU discreta, con grandes ventanas de contexto (128K) a velocidades que rondan 28,7 tok/s en decode en contextos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas: primera densa, 27 con 160 expertos enrutados; GQA con puerta de salida) |
| Parametros totales | ~15 000 millones |
| Parametros activos | ~2500 millones por token (16 expertos enrutados + 1 compartido) |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Q4_K (4,5 bits/peso) en attention (q, k, v, output gate, o), FFN densa y expertos; Q8_0 en `lm_head`; BF16 en embedding, router, normas (sesgo de expertos en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato de FastFlowLM, no cargable por otros runtimes) |

## Arquitectura y entrenamiento
Arquitectura transformer MoE con 28 capas: una capa inicial densa y 27 capas de mezcla de expertos con 160 expertos enrutados por capa, de los que se activan 16 por token, mas un experto compartido por capa. La attention es de grupo de consultas (GQA) con puerta de salida (output gate) y el vocabulario asciende a 130 560 tokens. Los 15 000 millones de parametros totales se reducen a unos 2500 millones activos, lo que es lo que hace viable su ejecucion en NPU.

El modelo base fue entrenado por OpenBMB; este repo es una derivacion cuantizada y no documenta el dataset de entrenamiento ni si hubo RLHF o DPO. La puerta de salida y el experto compartido son las innovaciones estructurales destacadas. La cuantizacion usa Q4_K con escalas y minimos elegidos con imatrix de bartowski (`MiniCPM5-15B-A2.5B-imatrix.gguf`, calibrada con `MiniCPM5-15B-A2.5B-calibration-v6.txt`), partiendo del GGUF BF16 de bartowski. Con todos los matrices en Q4_K todas las capas ejecutan kernels Q4_K rapidos en NPU, y el formato, tamano y velocidad no cambian respecto a un Q4_K sin ponderar; solo se altera el redondeo.

## Capacidades
- Generacion de texto entrada-salida, con modo conversacional.
- Modo de razonamiento o thinking activado por defecto en la plantilla de chat, desactivable por peticion (las etiquetas think aparecen en la model card de la plantilla).
- Tool calling / function calling nativo (etiqueta `tool-calling`).
- Ventana de contexto de 128K tokens para documentos largos y multiturno.
- Ejecucion acelerada con prefill y decode (incluyendo `lm_head`) en la NPU AMD XDNA 2.
- El repo no declara capacidades de vision, audio ni multimodalidad (pipeline `text-generation`).

## Casos de uso
- Asistente local de codigo en portatil con Ryzen AI MAX+ PRO 395: el modelo cabe en 16 GB de memoria NPU y alcanza ~28 tok/s en contextos cortos, util para autocompletado y explicacion de codigo sin GPU discreta.
- Reasoning con tool calling integrado: el modo thinking y la compatibilidad con function calling permiten construir agentes de paso multiple que invocan APIs locales, utilizar la plantilla de chat del modelo y actuar con la etiqueta `tool-calling`.
- Analisis de documentos extensos: la ventana de 128K permite ingerir contratos, informes o codebases grandes; la model card ofrece rendimiento medido hasta 32K.
- Servicio local tipo API: `flm serve minicpm5:15b-a2.5b` expone el modelo como servidor para clientes OpenAI-compatibles u otras integraciones del stack FastFlowLM.
- Chat asistente en dominio regulado o con requisitos de privacidad: el despliegue 100% local en NPU evita enviar datos a la nube, y la licencia Apache 2.0 simplifica el uso comercial.
- Evaluacion comparativa de cuantizaciones: la tabla de divergencia KL frente a BF16 (0,097 WikiText-2 y 0,052 Code para la version con imatrix) facilita decidir si la perdida de calidad es aceptable frente a un GGUF Q4_K_M de referencia.
- Clasificacion/extraccion de campos anidados en pipelines internos, donde un MoE de 15B con 2,5B activos y ventana larga cubre lotes de informes sin salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La documentacion reporta metricas de calidad de cuantizacion frente al modelo BF16 (divergencia KL de la distribucion del siguiente token en 100 x 512 tokens):

| Pesos | WikiText-2 | Code |
|---|---:|---:|
| GGUF Q4_K_M oficial (Q4_K / Q6_K mixto) | 0,053 | 0,032 |
| Todo Q4_K, sin imatrix | 0,189 | 0,095 |
| Todo Q4_K con imatrix de bartowski (este paquete) | 0,097 | 0,052 |

Ademas, en NPU (computo bf16) los logits se mantienen cercanos a una ejecucion CPU de los mismos pesos Q4_K, con divergencia KL entre 0,005 y 0,020 en prompts cortos de chat, multiturno, matemáticas, codigo, tool-call y documentos de 2,7K tokens.

Rendimiento de inferencia en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB) con FLM v1.0.18 (`main`, modo Performance, `flm bench -c 32768 --bench-iterations 3`):

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tok/s) | 1869 | 2214 | 2143 | 1846 | 1455 | 1011 |
| Decode (tok/s) | 28,7 | 27,4 | 25,8 | 22,6 | 18,3 | 13,2 |

## Requisitos de hardware
- Paquete de pesos de 9,2 GB; una vez cargado con contexto por defecto de 128K ocupa unos 16 GB, y hasta ~21,5 GB cuando sostiene un prompt completo de 128K.
- Hardware de destino: NPU AMD XDNA 2 integrada, documentada con AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB).
- No cabe ni se ejecuta en GPUs consumer (RTX 4090 y similares) via este formato: el runtime `flm` esta orientado a NPU AMD; los pesos `q4nx` no son cargables por otros runtimes.
- Para uso en CPU o GPU seria necesario recurrir a un GGUF equivalente (por ejemplo, el publicado por bartowski) con llama.cpp/Ollama/VLLM, lo cual no esta soportado por este repo.
- Requiere FLM >= v1.0.15 (v1.0.18 para las medidas publicadas). Comandos: `flm run minicpm5:15b-a2.5b` y `flm serve minicpm5:15b-a2.5b`.
- Latencia y throughput: los indicados en la seccion de rendimiento (prefill 1011-2214 tok/s, decode 13,2-28,7 tok/s segun contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-NPU2 | ~15B | ~2,5B | 128K | Apache 2.0 | q4nx / FLM (NPU AMD) | Este repo |
| MiniCPM5-15B-A2.5B (BF16, OpenBMB) | ~15B | ~2,5B | 128K | Apache 2.0 | Safetensors / transformers | HF OpenBMB |
| MiniCPM5-15B-A2.5B-GGUF (bartowski) | ~15B | ~2,5B | 128K | Apache 2.0 | GGUF / llama.cpp | HF bartowski |

La comparativa con otros MoE de tamano equivalente (por ejemplo Qwen MoE de ~15B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Solo se ejecuta con FLM en NPU AMD XDNA 2; los archivos `q4nx` no son cargables por otros runtimes. Usar otro hardware o stack requiere una cuantizacion alternativa del modelo base.
- La cuantizacion Q4_K introduce perdida de calidad frente a BF16 (KL 0,097 en WikiText-2 y 0,052 en codigo con imatrix); el GGUF Q4_K_M oficial recomienda menor divergencia en WikiText-2 (0,053) aunque con mezcla Q4_K/Q6_K y kernels mas heterogeneos.
- Dependencia de una version minima de FLM (>= v1.0.15); no se garantizan estas metricas en versiones anteriores.
- La model card no declara idiomas soportados; la evaluacion multilingue no esta documentada.
- Riesgo de alucinacion propio de modelos de 2,5B activos: razonamientos largos y tareas tecnicas de alta precision deben verificarse.
- No hay datos publicados de sesgos; el entrenamiento del modelo base no esta descrito en este repo.
- Licencia Apache 2.0 permite uso comercial y modificaciones, pero la redistribucion de pesos cuantizados conviene hacerla citando obligaciones de la licencia y los creditos a OpenBMB y bartowski.
- Las medidas de velocidad corresponden a un unico sistema (Ryzen AI MAX+ PRO 395, 128 GB, modo Performance); en SKUs inferiores o modos de bajo consumo el rendimiento sera distinto.
- Contexto efectivo de 128K requiere hasta ~21,5 GB de memoria; en configuraciones con menos RAM o NPU asignada puede provocar paginacion o fallos.

## Enlaces
- Hugging Face: https://huggingface.co/FastFlowLM/MiniCPM5-15B-A2.5B-NPU2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Cuantizacion GGUF e imatrix de bartowski: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- Perfil bartowski: https://huggingface.co/bartowski
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
