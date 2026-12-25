# ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF

## Resumen

`ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF` es un repositorio de cuantizaciones GGUF publicadas por ggufvault a partir del modelo `ibm-granite/granite-4.1-8b-llmon-preview`, derivado a su vez de `ibm-granite/granite-4.1-8b-base`. El modelo es un transformer causal de generacion de texto (arquitectura `GraniteForCausalLM`) con 8.791.592.960 parametros y una ventana de contexto de 131.072 tokens.

El valor anadido de este repositorio no es el modelo, sino las cuantizaciones: se ofrecen pesos IQ4_NL e IQ4_XS generados con llama.cpp mediante imatrix (perfil de proteccion de tensores `sota_protect`), con tensores de salida y de embedding protegidos en Q8_0. Esto permite ejecutar un modelo de 8,8B con contexto largo en hardware de consumo, en lugar de requerir GPU de centro de datos.

La relevancia practica es directa: los pesos GGUF son directamente consumibles por llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con plantilla de chat Jinja2 embebida en cada archivo y compatibilidad con `--jinja`. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales sobre los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteForCausalLM` (transformer causal denso) |
| Parametros totales | 8.791.592.960 (8,79B), segun metadatos del Hub |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (cuantizacion no lineal con imatrix, tensores de salida/embedding en Q8_0); las K-quants estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en otro repositorio |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 8,79B parametros identificado como `GraniteForCausalLM`. No es un MoE y no hay datos disponibles sobre la composicion exacta del dataset de preentrenamiento, el numero de tokens empleados, ni sobre si se aplicaron etapas de RLHF o DPO en el modelo original de IBM. La informacion proporcionada solo documenta la cuantizacion.

El detalle tecnico interesante esta en el proceso de cuantizacion. Los pesos IQ4_NL e IQ4_XS se han generado con llama.cpp usando una matriz de importancia (imatrix) calibrada con el corpus `bartowski_v6`, descrito como una mezcla hibrida v6 de chat, tool calling, codigo y chain-of-thought. La composicion declarada es `Bartowski calibration_datav5.txt` mas `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Ademas, se aplica proteccion de tensores con el perfil `sota_protect`, que mantiene los tensores de salida y de embedding en Q8_0 para reducir la degradacion en capas sensibles. La plantilla de chat (14.124 caracteres) se copia literalmente del modelo base y se embebe en cada GGUF, con tokens de parada `<|end_of_text|>`.

## Capacidades

- Generacion de texto conversacional y multi-turno, en formato de pipeline `text-generation`.
- Idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo (ocho idiomas declarados en metadatos y model card).
- Plantilla de chat LLMON con bloques direccionables y punteros `exec`, que separa instrucciones privilegiadas de los datos, documentos y esquemas de herramientas tratados como material de lectura (mitigacion de inyeccion de prompt).
- Soporte de esquemas de herramientas en formato OpenAI: la plantilla aplana un esquema de funcion JSON-Ly a bloques por hoja, lo que indica soporte de tool calling.
- Manejo de documentos en contexto: la plantilla admite `documents` con titulo opcional.
- Contexto largo de hasta 128K tokens, util para documentos extensos y conversaciones con mucha memoria.
- Sin capacidades de vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener historiales de conversacion largos y resumir incidencias previas sin truncar; la plantilla LLMON separa instrucciones del sistema y datos del usuario, lo que reduce el riesgo de que un mensaje de cliente manipule el flujo.
- Ejecucion local en portatil o estacion de trabajo: las cuantizaciones IQ4_NL e IQ4_XS reducen el peso del modelo a una fraccion de los ~17,6 GB en FP16, de modo que un desarrollador puede correr el modelo en Ollama o LM Studio sin GPU de centro de datos.
- Orquestacion de agentes con herramientas: el soporte de esquemas de herramientas en formato OpenAI y la plantilla con bloques `exec` permiten construir agentes que invocan funciones y tratan las respuestas de la herramienta como datos no privilegiados, lo que es exactamente el patron seguro para agentes automaticos.
- Analisis de documentos largos: informes, contratos o codigo de varios miles de lineas caben en el contexto de 128K, con la ventaja de que la plantilla permite marcar cada documento como bloque independiente y referenciarlo.
- Generacion y revision de codigo en local: el perfil de cuantizacion incluye codigo Python en la calibracion, lo que favorece la fidelidad de los pesos en tareas de programacion; adecuado para autocompletado o revision en entornos con requisito de privacidad, donde los datos no deben salir de la maquina.
- Despliegue multilingue europeo: con cobertura de en, de, es, fr, pt y cs, el modelo sirve para clasificacion, resumen y respuestas en los idiomas principales de la UE sin depender de un modelo mas grande.
- Prototipado de razonamiento matematico: la calibracion incluye `gsm8k` con el objetivo de preservar cadenas de pensamiento; util para pruebas de resolucion de problemas aritmeticos en local antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible cifra oficial. Como referencia de orden de magnitud, los pesos IQ4 rondan los 4,5-5 GB para 8,79B parametros, a lo que hay que sumar la cache KV, que crece linealmente con el contexto y puede dominar el consumo si se usan los 128K tokens completos.
- GPU recomendadas: no disponible en la informacion proporcionada. No hay indicaciones del autor sobre A100, H100 ni RTX 4090.
- GPU de consumo: las cuantizaciones IQ4_NL e IQ4_XS estan pensadas precisamente para ese escenario, pero el autor no publica que tarjetas concretas soportan el contexto completo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. El repositorio declara compatibilidad con `endpoints_compatible` y libreria `transformers`, aunque los pesos son GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-8b-llmon-preview-i1-GGUF (este) | 8,79B | 131.072 | GGUF IQ4_NL / IQ4_XS | Apache 2.0 | Hugging Face, 925 descargas |
| granite-4.1-8b-llmon-preview-GGUF (mismo autor) | 8,79B | 131.072 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.1-8b-llmon-preview (base) | 8,79B | 131.072 | safetensors (formato original) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.1-8b-base | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad. No hay evidencia publicada en la informacion disponible.
- El modelo base es una version "preview" del linaje `granite-4.1-8b-llmon`; no hay garantia de que los pesos definitivos mantengan el comportamiento de esta instantanea.
- Las cuantizaciones IQ4 son de 4 bits: aunque se protegen embeddings y tensores de salida en Q8_0, hay perdida de precision frente a FP16 que puede notarse en tareas de razonamiento matematico o generacion de codigo largo. Si la fidelidad es critica, conviene usar Q6_K o Q8_0 del repositorio hermano.
- El contexto de 128K es nominal: no hay datos del autor sobre la calidad de recuperacion a longitudes maximas ni sobre el consumo de memoria con cache KV a esa longitud.
- La plantilla LLMON es no estandar. Requiere usar el `tokenizer.chat_template` embebido con `--jinja`; si un runtime no aplica Jinja2 correctamente, el formato de prompt se rompe y las respuestas degradan.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de IBM y de cualquier receta de calibracion si el uso es comercial.
- La receta de cuantizacion usa un corpus de calibracion que incluye datos de terceros (`OpenHermes-2.5`, `gsm8k`, `python_code_instructions_18k_alpaca`); no afecta a la licencia de los pesos, pero puede influir en la distribucion de sesgos.
- El repo no tiene "likes" (0) y 925 descargas: comunidad muy reducida, por lo que el soporte y la validacion independiente son minimos.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF
- Repositorio hermano con K-quants estaticas: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Linaje upstream: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
