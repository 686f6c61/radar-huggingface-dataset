# ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF es la version cuantizada en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, un modelo de lenguaje de 12,15B de parametros con arquitectura MellumForCausalLM, ventana de contexto de 131.072 tokens y soporte de modo de razonamiento (thinking) y Multi-Token Prediction (MTP) para decodificacion especulativa. La cuantizacion la firma ggufvault y emplea matrices de importancia (imatrix) para generar ficheros IQ4_NL e IQ4_XS.

El modelo base esta orientado a generacion de texto conversacional, programacion, matematicas y uso de herramientas (tool calling), con enfasis declarado en tareas agenticas como SWE-bench Verified (47,0 puntos) y BFCL v4 (62,3 de accuracy). Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para entornos de produccion.

La relevancia de esta ficha radica en que el modelo original se distribuye en pesos compatibles con transformers, mientras que estas cuantizaciones i1-GGUF permiten desplegarlo localmente con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, reduciendo el requisito de memoria desde los ~24 GB en BF16 a un rango mucho menor para uso en GPU de consumo. El repositorio ocupa 14,5 GB e incluye el fichero de calibracion imatrix.dat y la plantilla de chat ChatML embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformers); cuantizacion GGUF para llama.cpp |
| Parametros totales | 12,15B |
| Parametros activos | 2,5B (denominacion A2.5B en el nombre del modelo) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion iMatrix); los K-Quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base) |

Datos adicionales: tamano del repositorio 14,5 GB; autor de la cuantizacion ggufvault; modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP; plantilla de chat ChatML con soporte de razonamiento (4.849 caracteres embebidos en cada GGUF); tokens de parada `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura MellumForCausalLM, implementada en transformers, con 12,15B de parametros totales y 2,5B activos en la denominacion del modelo, lo que sugiere un diseno de mezcla de expertos (MoE) segun la nomenclatura A2.5B. Incluye Multi-Token Prediction (MTP), que permite decodificacion especulativa al predecir varios tokens por paso y acelera la generacion. El nombre Thinking indica que dispone de un modo de razonamiento previo a la respuesta, con etiquetas think en la plantilla.

La cuantizacion i1-GGUF de ggufvault se realizo con matrices de importancia (imatrix) ponderadas, protegiendo ciertos tensores mediante un mecanismo denominado sota_protect. El corpus de calibracion esbartowski_v6, una mezcla hibrida de chat, tool calling, codigo y razonamiento encadenado (CoT), compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtap.run/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). La model card no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens de preentrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 131.072 tokens.
- Razonamiento en modo thinking previo a la respuesta (etiquetas think en la plantilla ChatML).
- Generacion de codigo, con resultados reportados de 82,0 en LiveCodeBench v6 y 91,5 en HumanEval+.
- Razonamiento matematico: 83,3 en AIME 25/26, 88,3 en GSM-Plus.
- Tool calling y function calling, con formato de prompt documentado para `<tools>` y `<tool_call>`; 62,3 de accuracy en BFCL v4.
- Capacidades agenticas: SWE-bench Verified 47,0, Terminal-Bench 2.1 17,4, WorkBench 44,6.
- Multi-Token Prediction (MTP) para decodificacion especulativa y menores tiempos de generacion.
- Conocimiento general: MMLU-Redux 87,8, GPQA Diamond 64,6, MixEval-Hard 46,4.
- Seguimiento de instrucciones: IFEval 90,6.
- Idioma principal ingles; no se declara soporte multilingue adicional.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o editores asistidos para autocompletar y generar funciones, apoyandose en sus resultados en HumanEval+ (91,5) y LiveCodeBench v6 (82,0) y en la plantilla de tool calling.
- Agentes de programacion sobre repositorios: con 131.072 tokens de contexto y un 47,0 en SWE-bench Verified, puede abrir issues reales, navegar por el codigo y proponer parches con contexto amplio de varios ficheros.
- Asistentes de atencion al cliente: la ventana de 131K permite mantener conversaciones multi-turno extensas con historial completo; IFEval 90,6 asegura cierto respeto de instrucciones y la cuantizacion IQ4 reduce el coste por instancia.
- Automatizacion de tareas con herramientas externas: BFCL v4 62,3 y ToolHop 49,1 lo hacen apto para agentes que invocan APIs, bases de datos o shells mediante el formato `<tool_call>` documentado en la model card.
- Razonamiento matematico en tutoria o resolucion de problemas: 83,3 en AIME 25/26 y 88,3 en GSM-Plus permiten usarlo como motor de calculo simbolico asistido con paso de thinking.
- Despliegue local en estaciones de trabajo o portatiles: los ficheros IQ4_NL e IQ4_XS preparados con llama.cpp se ejecutan en Ollama, LM Studio, Jan u Open WebUI para prototipado y privacidad de datos.
- Evaluacion de agentes en terminal: Terminal-Bench 2.1 (17,4) permite incluirlo en proyectos de automatizacion de tareas de linea de comandos aunque con expectativas moderadas.
- Generacion de codigo controlada por empresa: la licencia Apache 2.0 del modelo base permite fine-tuning y redistribucion sin obligaciones de apertura.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP) y copiados en la model card de la cuantizacion:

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
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

Estos valores corresponden al modelo base antes de la cuantizacion; la model card no publica mediciones post-cuantizacion para IQ4_NL ni IQ4_XS. No se han publicado resultados de benchmarks especificos de la version cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay cifras publicadas en la model card para IQ4_NL ni IQ4_XS. El repositorio ocupa 14,5 GB en total (suma de cuantizaciones); el modelo base en BF16 se situa aproximadamente en el entorno de 24 GB, pero esta cifra no la confirma la informacion proporcionada.
- GPU recomendadas: no disponible en la documentacion; el repositorio no incluye recomendaciones de GPU.
- GPU de consumo: las cuantizaciones IQ4_NL e IQ4_XS estan orientadas a llama.cpp y a entornos como Ollama, LM Studio, Jan y Open WebUI, pero la model card no especifica si caben en tarjetas de 8, 12, 16 o 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la model card); los K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M se ofrecen en el repositorio ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF.
- Latencia y throughput estimados: no disponibles; la decodificacion especulativa mediante MTP puede reducirla teoricamente, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntos clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking (este) | 12,15B totales / 2,5B activos | 131.072 | LCB v6 82,0; SWE-bench V 47,0; BFCL v4 62,3 | Apache 2.0 | GGUF (iMatrix y K-Quants), base en HF |
| Mellum2-12B-A2.5B-Thinking | 12B / 2,5B activos | no disponible | LCB v6 69,4; SWE-bench V 2,0 | no disponible | HF JetBrains |
| Gemma 4 (E4B) | no disponible | no disponible | LCB v6 69,4; SWE-bench V 23,0 | no disponible | Referenciado en tabla del autor |
| Qwen3.5 (9B) | 9B | no disponible | LCB v6 75,4; SWE-bench V 50,0 | no disponible | Referenciado en tabla del autor |

La comparativa se basa en los numeros publicados por el autor del modelo base; no se dispone de ficha detallada de los modelos Gemma 4 y Qwen3.5 en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el uso en otros idiomas puede degradar la calidad, especialmente si no ha sido evaluado.
- La model card no documenta sesgos conocidos ni composicion del dataset de entrenamiento del modelo base, por lo que el riesgo de sesgo y alucinacion no esta cuantificado.
- Los benchmarks reportados son del modelo base pre-cuantizacion; la perdida de calidad introducida por IQ4_NL e IQ4_XS no se mide en la informacion disponible.
- La comparativa incluye numeros de terceros (Gemma 4 E4B, Qwen3.5 9B) sin ficha completa verificada; utilicese como referencia orientativa del autor.
- En XSTest el modelo obtiene 88,8 frente a 95,6 de Qwen3.5 (9B); en HarmBench 8,5 (cuanto menor, mejor). La seguridad frente a contenidos daninos es un punto a validar en despliegue.
- WorkBench (44,6) esta por debajo de Gemma 4 E4B (46,1); para tareas largas de agente conviene medir el rendimiento real.
- La licencia Apache 2.0 cubre el modelo base, sin restricciones conocidas para uso comercial; aun asi, conviene verificar la eventual existencia de terminos adicionales en el repositorio original de JetBrains.
- La plantilla de chat depende de `<|im_end|>` y `<|im_start|>` como tokens de parada; integrar en servidores desconocidos puede requerir ajustar el EOS.
- El total de parametros mostrado en la metadata de HF no esta verificado; la cifra 12,15B proviene de la model card.

## Enlaces

- Cuantizacion: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Lineaje upstream: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Cuantizaciones K-Quants: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero de calibracion: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
