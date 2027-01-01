# ggufvault/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-2B, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 2.516 millones de parametros con arquitectura LlamaForCausalLM y una ventana de contexto maxima de 131.072 tokens, pensado para despliegue local y en dispositivo (on-device) mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo base esta orientado a conversacion, llamada a herramientas (tool calling), razonamiento de codigo y contextos largos, y se distribuye en cuatro variantes de cuantizacion estatica K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M). Su relevancia inmediata reside en que ofrece un perfil de 2,5 mil millones de parametros con contexto de 128K, una combinacion poco frecuente en modelos de este tamano, y en que la cuantizacion reduce el peso de los pesos hasta niveles compatibles con GPU de consumo y hardware de borde.

Este repositorio concreto no contiene los pesos en precision completa: es una reedicion cuantizada del modelo. Para precisiones menores o cuantizaciones ponderadas con iMatrix se remite a un repositorio hermano del mismo autor (ggufvault/MiniCPM5-2B-i1-GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 2.516.756.480 (2,52 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M y similares disponibles en repositorio separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp; repo de 8,6 GB en total) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer decoder-only bajo la clase LlamaForCausalLM, con 2.516.756.480 parametros. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimensiones de atencion, tipo de atencion (lineal o estandar) ni cabezas. La ventana de contexto documentada es de 131.072 tokens.

Los datasets listados en los metadatos del modelo base son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605, lo que indica un entrenamiento mixto de datos web, matematicas, codigo y una fase de ajuste supervisado. El grafico referenciado en el model card habla de "RL + OPD Score Gains", lo que apunta a fases de refuerzo y destilacion on-policy, pero no se detallan hiperparametros, numero de tokens vistos ni si hubo DPO o RLHF concreto.

La cuantizacion es un proceso de conversion estatica K-Quants realizado con llama.cpp sobre el modelo original. El corpus de calibracion es "bartowski_v6", descrito como una mezcla hibrida multi-dominio que combina Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla ChatML con soporte de thinking (etiquetas think) y modo de razonamiento previo a la respuesta.
- Razonamiento matematico y logica, reforzado por el dataset UltraData-Math y por gsm8k en el corpus de calibracion.
- Generacion de codigo, entrenado con UltraData-Code y con el dataset de instrucciones de codigo Python usado en calibracion.
- Tool calling y function calling mediante bloques `<tools>`, invocaciones `<function name=...>` y respuestas `<tool_response>`.
- Encadenamiento de pasos de herramientas (multi-step tool use), contemplado explicitamente en la plantilla Jinja incrustada en el GGUF.
- Contexto largo de hasta 131.072 tokens, lo que permite el procesamiento de documentos extensos.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento conversacional con temperatura y top_p por defecto de 1,0 y 0,95 respectivamente, segun el generation_config.json del modelo base.
- No se documentan capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite cagar historiales largos de cliente y politicas internas en el mismo prompt sin truncar. Con 2,5 B de parametros y cuantizacion Q4_K_M puede ejecutarse en una GPU de consumo o incluso en portatil.
- Asistente local de programacion con llama.cpp u Ollama: el soporte de tool calling permite conectar el modelo con herramientas de lectura de ficheros, ejecucion de comandos o consulta de APIs, y su cuantizacion Q8_0 o Q6_K conserva calidad suficiente para autocompletado y generacion de codigo en CPU.
- Agente de automatizacion de tareas con encadenamiento de herramientas: la plantilla incluye soporte explicito de multi-step tool use, adecuado para flujos en los que el modelo consulta una API, interpreta el resultado y decide una segunda accion.
- Procesamiento de documentos y resumen de contratos o articulos largos: la ventana de 131.072 tokens admite cargar documentos enteros sin troceado agresivo. En una GPU con 24 GB se puede usar Q5_K_M o Q6_K con contexto muy amplio.
- Despliegue en dispositivos de borde y entornos sin red: al ser un GGUF compatible con Ollama, LM Studio, Jan y Open WebUI, el modelo se puede empaquetar en un servicio local que no envia datos a la nube.
- Generacion de cuestionarios y ejercicios matematicos: el entrenamiento con UltraData-Math y GSM8K lo hace util para generar y comprobar problemas aritmeticos en contextos educativos.
- Clasificacion y enrutado de soporte tecnico: con prompts cortos y pocas decenas de tokens de salida, un modelo de 2,5 B ofrece baja latencia para clasificacion de tickets, etiquetado de intents o extraccion de datos estructurados en formularios.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion proporcionada. El model card enlaza una imagen del repositorio OpenBMB/MiniCPM con incrementos de puntuacion "RL + OPD" del modelo base, pero no se detallan cifras concretas ni tablas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (sin overhead de KV cache): aproximadamente 2,5-2,8 GB en Q4_K_M, 4,0-4,5 GB en Q5_K_M, 4,8-5,2 GB en Q6_K y 6,5-7,0 GB en Q8_0. La KV cache a 128K de contexto anade varios GB adicionales, por lo que para contextos largos conviene reservar 8-12 GB de VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo a 128K y batching alto; RTX 4090 o RTX 3090 para Q8_0 con contexto largo; RTX 4060 Ti de 16 GB o RTX 4070 de 12 GB para Q5_K_M o Q6_K con contexto moderado.
- GPU de consumo: si cabe en tarjetas de 8 GB con Q4_K_M y contexto reducido, y en GPUs de 12-16 GB con Q6_K o Q8_0 y contexto medio. Tambien cabe en Apple Silicon (M1/M2/M3/M4) con 16 GB de memoria unificada o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la documentacion tambien anuncia compatible_endpoints. vLLM y TGI no estan mencionados en la informacion disponible para este formato GGUF.
- Latencia y throughput: no disponibles; no se documentan mediciones en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks en la informacion proporcionada para modelos como Qwen2.5-1.5B/3B Instruct o Llama 3.2 1B/3B. La comparacion se limita a los atributos declarados en la ficha.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato disponible |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF (este repo) | 2,52 B | 131.072 | en, zh | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| openbmb/MiniCPM5-2B (base) | 2,52 B | 131.072 | en, zh | Apache 2.0 | pesos completos en el Hub |
| ggufvault/MiniCPM5-2B-i1-GGUF | 2,52 B | 131.072 (heredado) | en, zh | Apache 2.0 | GGUF con cuantizaciones ponderadas (IQ4_NL, IQ4_XS, IQ3_M) |
| Alternativas de ~2-3 B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: al entrenarse con corpus web (Ultra-FineWeb) y mixtos abiertos, el modelo puede reproducir sesgos presentes en esos datos; no se ha publicado una evaluacion de sesgo en la informacion disponible.
- Alucinacion: es un modelo de 2,5 B; en tareas facticas o de conocimiento extenso el riesgo de alucinacion es alto y conviene anclarlo con fuentes en el prompt o con tool calling.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y puede ser sensiblemente inferior. No usar como modelo principal para produccion en otros idiomas sin evaluacion previa.
- Calidad tras cuantizacion: Q4_K_M introduce mayor perdida que Q8_0, especialmente en razonamiento matematico y tool calling; en produccion conviene validar la variante elegida con el propio conjunto de evaluacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, distribucion y modificacion con atribucion; no hay clausulas de uso prohibido adicionales en la informacion proporcionada.
- Contexto largo: aunque la ventana es de 131.072 tokens, no hay medicion publica de calidad en contextos muy largos ni de la degradacion por posicion (lost in the middle); el coste de KV cache crece linealmente con la longitud.
- Model card parcial: la informacion disponible esta truncada, por lo que faltan detalles sobre entrenamiento, evaluacion y limite de contexto efectivo.
- Produccion: pese a ser un modelo pequeno y desplegable, no se han publicado datos de latencia ni de estabilidad en cargas concurrentes; requiere prueba propia antes de exponerlo a usuarios.

## Enlaces

- Repositorio Hugging Face de los pesos cuantizados: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio hermano con cuantizaciones ponderadas iMatrix: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM

No se han facilitado en la busqueda web enlaces adicionales a papers, blogs, demos o repositorios oficiales del modelo.
