# ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP es la variante con modo razonamiento y decodificacion especulativa multitoken (MTP) del modelo Mellum 2.1 de JetBrains. Se trata de un transformer de tipo MoE con 12,15 mil millones de parametros totales y 2,5 mil millones activos por token, orientado a generacion de codigo, matematicas, uso de herramientas y tareas agenticas. Esta ficha cubre la version cuantizada en GGUF publicada por ggufvault con la edicion i1-GGUF (cuantizacion ponderada con importance matrix), pensada para ejecucion local en llama.cpp, Ollama y LM Studio.

La relevancia de esta publicacion reside en que traslada un modelo de contexto de 131.072 tokens a formatos de 4 bits optimizados con calibration multidisciplinar (chat, llamada a herramientas, codigo y cadena de pensamiento), lo que permite desplegarlo en GPUs de consumo. El modelo base declara resultados destacados en LiveCodeBench v6 (82,0) y HumanEval+ (91,5) dentro de su rango de tamano.

Este repositorio concreto solo distribuye las cuantizaciones IQ4_NL e IQ4_XS; los k-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (clase `MellumForCausalLM`), con MTP para decodificacion especulativa |
| Parametros totales | 12,15B (recuento sin verificar) |
| Parametros activos | 2,5B (segun el identificador del modelo) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1, con importance matrix; los k-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio aparte) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Mellum de JetBrains y usa una arquitectura de mezcla de expertos: 12,15B de parametros totales con unos 2,5B activos, lo que reduce el coste de inferencia frente a un modelo denso equivalente. Adopta una cabeza de prediccion multitoken (MTP), empleada para decodificacion especulativa: el modelo propone varios tokens por paso y un verificador los valida, lo que acelera la generacion. La variante "Thinking" incorpora un modo de razonamiento explicito mediante etiquetas think en la secuencia de salida.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del corpus ni el uso de tecnicas de alineacion como RLHF o DPO. La cuantizacion i1-GGUF si documenta su proceso: se aplico una importance matrix calibrada con el corpus `bartowski_v6` (40 fragmentos de 512 tokens, unos 20.480 tokens de calibracion) que mezcla `calibration_datav5.txt` de Bartowski, OpenHermes-2.5, GSM8K y un conjunto de instrucciones de codigo en Python. Esta mezcla busca proteger a nivel de tensor (bloqueo `sota_protect`) los pesos mas sensibles al razonamiento, las herramientas y el codigo.

## Capacidades

- Generacion de texto en modo conversacional con plantilla ChatML (`<|im_start|>`, `<|im_end|>`).
- Modo de razonamiento ("Thinking") con cadena de pensamiento antes de la respuesta.
- Generacion y edicion de codigo, con resultados declarados en LiveCodeBench v6, HumanEval+ y MBPP+.
- Razonamiento matematico y resolucion de problemas, evaluado en AIME y GSM-Plus.
- Llamada a funciones y herramientas (tool calling) con formato `<tool_call>` en JSON dentro de la plantilla de chat.
- Capacidades agenticas y razonamiento multi-paso, evaluadas en SWE-bench, Terminal-Bench y WorkBench.
- Seguimiento de instrucciones, evaluado en IFEval.
- Decodificacion especulativa multitoken (MTP) para acelerar la inferencia.
- Contexto largo de hasta 131.072 tokens.
- Soporte unicamente en ingles; no se declaran otros idiomas.

## Casos de uso

- Asistente de programacion en local: integrado en un IDE o CLI mediante llama.cpp u Ollama, el modelo resuelve tareas de completado y refactor con su ventana de 131.072 tokens, que permite cargar ficheros completos y contexto de repositorio sin truncar.
- Agentes de ingenieria de software: con tool calling en formato ChatML y un score declarado de 47,0 en SWE-bench Verified, puede encadenar lectura de ficheros, edicion y ejecucion de pruebas dentro de un bucle agentico.
- Automatizacion de CI/CD: el modelo puede revisar diffs, generar parches y redactar mensajes de commit o descripciones de PR en pipelines donde no se permite enviar codigo a APIs externas.
- Tutoria matematica y resolucion guiada: el modo Thinking expone el razonamiento paso a paso, util para explicar soluciones de problemas de nivel competitivo (AIME 25/26: 83,3) en aplicaciones educativas.
- Chat de atencion al cliente con herramientas: el soporte de tool calling y de turnos multi-turno permite conectar el modelo a funciones de consulta de pedidos o bases de conocimiento locales.
- Analisis de documentacion tecnica extensa: gracias al contexto de 131.072 tokens y a la cuantizacion de 4 bits, cabe procesar manuales o especificaciones completas en una GPU de consumo.
- Uso en entornos air-gapped: al distribuirse en GGUF con licencia Apache 2.0, puede desplegarse en infraestructura aislada sin conexion a servicios en la nube.

## Benchmarks y rendimiento

Los datos siguientes son cifras declaradas por JetBrains para el modelo base antes de la cuantizacion, tal y como las reproduce la model card de este repositorio. No hay mediciones de rendimiento publicadas para las cuantizaciones IQ4_NL e IQ4_XS.

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (menor es mejor) | 8,5 | 21,5 | 38,1 | 6,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion de 4 bits sobre 12,15B de parametros, el peso ocupa aproximadamente 6,5-7 GB; sumando cache KV para contexto largo, el consumo crece de forma proporcional a los tokens en contexto (no se han publicado cifras exactas para 131K en este repositorio).
- GPU recomendadas: para contexto corto y 4 bits, una GPU de 8-12 GB (RTX 3070/4060 Ti/4070) es suficiente; para contexto muy largo o mayor velocidad, se recomiendan GPU de 24 GB (RTX 4090, RTX 3090) o tarjetas de centro de datos como A100 o H100.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ4_NL e IQ4_XS con contexto moderado; el contexto de 131.072 tokens completo exige mas memoria de la disponible en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (los etiquetados por el autor); tambien es compatible con transformers segun los metadatos del repositorio.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP deberia mejorar el throughput frente a la generacion autoregresiva, pero no hay cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

La model card del modelo base aporta una comparativa directa con Mellum2 Thinking, Gemma 4 (E4B) y Qwen3.5 (9B), incluida en la tabla de benchmarks. A continuacion se resumen las diferencias clave de esa comparativa, sin datos adicionales de especificaciones (tamano, contexto o licencia) de los modelos alternativos, que no estan disponibles en la informacion proporcionada.

| Aspecto | Mellum2.1 Thinking (12B-A2.5B) | Qwen3.5 (9B) | Gemma 4 (E4B) | Mellum2 Thinking |
|---|---|---|---|---|
| Codigo (HumanEval+, LCB v6) | 91,5 / 82,0 | 89,6 / 75,4 | 89,1 / 69,4 | 90,9 / 69,4 |
| Agentico (SWE-bench V.) | 47,0 | 50,0 | 23,0 | 2,0 |
| Herramientas (BFCL v4) | 62,3 | 58,5 | 52,5 | 49,6 |
| Matemáticas (AIME 25/26) | 83,3 | 86,7 | 45,0 | 60,1 |
| Parametros, contexto, licencia | ver tabla de especificaciones | no disponible | no disponible | no disponible |

En sintesis, Mellum2.1 Thinking lidera en HumanEval+, MBPP+, SWE-bench Verified (frente a Gemma y Mellum2) y BFCL v4, mientras que Qwen3.5 (9B) obtiene ventaja en SWE-bench Pro, AIME, IFEval, GPQA Diamond y MMLU-Redux.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado ni anunciado.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir codigo o respuestas plausibles pero incorrectas, especialmente en tareas de contexto muy largo; el score de 47,0 en SWE-bench Verified implica que mas de la mitad de las tareas agenticas fallan.
- Fiabilidad de las cuantizaciones: las metricas publicadas corresponden al modelo base; las cuantizaciones IQ4_NL e IQ4_XS introducen perdida de precision que no se ha medido en esta informacion.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; XSTest (88,8) y HarmBench (8,5) son los unicos indicadores de seguridad aportados.
- Licencia: Apache 2.0 permite uso comercial y modificacion, con la obligacion de conservar el aviso de licencia; conviene verificar que el modelo base de JetBrains mantiene la misma licencia (aqui figura como Apache 2.0).
- Contexto: alcanzar los 131.072 tokens puede degradar la precision y disparar el uso de memoria; la groundwork de evaluacion no documenta calidad en contextos extremos.
- Advertencia de uso: las etiquetas think y el formato de llamada a herramientas deben respetarse en la plantilla; usos incorrectos de la plantilla pueden invalidar el modo razonamiento o el tool calling.
- Datos sin verificar: el recuento de parametros no ha sido validado por el autor del repositorio; las cifras de rendimiento provienen de terceros (JetBrains).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Linaje upstream (base): https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Cuantizaciones k-quant adicionales: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion `imatrix.dat`: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de benchmarks del modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP/resolve/main/mellum21_summary.png
