# ggufvault/DR-Tulu2-4B-i1-GGUF

## Resumen

DR-Tulu2-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo allenai/DR-Tulu2-4B, un modelo de 4,54B de parametros especializado en deep research, busqueda web y flujos agente. La cuantizacion la ha realizado ggufvault mediante la metodologia iMatrix, con el formato principal IQ4_XS y proteccion de tensores de salida y embeddings en Q8_0. El objetivo es permitir el despliegue local del modelo en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base deriva de Qwen/Qwen3.5-4B y utiliza la arquitectura Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML compatible con modo thinking y con soporte de tool calling. Se ha entrenado sobre los datasets allenai/dr-tulu2-web, allenai/dr-tulu2-science y allenai/dr-tulu2-finance, lo que lo orienta a tareas de investigacion con fuentes, razonamiento multi-paso y sintesis de informacion.

Su relevancia actual radica en que ofrece, en un tamano apto para GPU de consumo, un rendimiento medio de 49,3 en la bateria de 10 benchmarks de deep research del modelo base, muy por encima de su modelo de partida Qwen3.5-4B (30,8) y cerca de Qwen3.5-397B (50,2). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, con soporte multimodal image-text-to-text en la plantilla) |
| Parametros totales | 4.205.751.296 (~4,21B segun metadatos del Hub; 4,54B segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix), con tensores de salida y embeddings en Q8_0; los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo ggufvault/DR-Tulu2-4B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibrado con llama.cpp; repo de 2,7 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer autoregresivo de la familia Qwen3.5 con plantilla de chat ChatML (7.756 caracteres, compatible con `--jinja`) que admite etiquetas think para razonamiento y bloques `<tool_call>` para llamadas a funciones. La plantilla incluye soporte de imagenes y video mediante tokens de vision, aunque la model card cuantizada no detalla el modulo de vision ni el numero de tokens de contexto.

El proceso de cuantizacion de ggufvault ha utilizado un corpus de calibracion hibrido v6 (chat, tool calling, codigo y chain-of-thought) compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, con el perfil de proteccion de tensores kaggle_27b_q8 y el corpus de referencia bartowski_v6. Los datos de entrenamiento del modelo base son los tres datasets de AllenAI citados (web, science y finance); no se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de modo thinking mediante etiquetas think.
- Razonamiento multi-paso orientado a deep research: busqueda web, sintesis de fuentes y respuesta a preguntas complejas.
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidades de agente para tareas encadenadas (search agent, planificacion, uso de herramientas).
- Razonamiento en dominios especificos: web, ciencia y finanzas, segun los datasets de entrenamiento del modelo base.
- Codigo y matematicas a nivel basico-intermedio, heredados de Qwen3.5-4B y reforzados por el corpus de calibracion.
- Soporte multimodal image-text-to-text en la plantilla (tokens de vision para imagen y video), aunque no se documenta en la informacion disponible la calidad ni el alcance real de la vision tras la cuantizacion.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion web automatizada: el modelo puede ejecutar bucles de busqueda, lectura y sintesis para responder preguntas abiertas (BrowseComp, DeepSearchQA), encajando en un 4B desplegable localmente.
- Asistentes de deep research en finanzas: dado el dataset allenai/dr-tulu2-finance y el resultado FinSearchComp de 57,8, es adecuado para resumen de informes financieros y consultas con fuentes.
- Investigacion cientifica asistida: con FrontierScience-Research (39,0) y SEAL-0 (46,8) como referencia, sirve para explorar literatura y comparar resultados en entornos de investigacion con datos sensibles que no deben salir a la nube.
- Agentes de escritorio con tool calling: integrado en LM Studio, Ollama o Open WebUI, puede invocar funciones locales (ficheros, APIs, calculadora) gracias a bloques `<tool_call>`.
- Generacion y revision de codigo en pipelines de desarrollo: util para explicar codigo, generar snippets y responder dudas tecnicas en un IDE local (HSCodeComp 41,8 en el base).
- Chat de atencion al cliente en ingles: el modelo gestiona conversaciones multi-turno con plantilla ChatML, aunque la ventana de contexto no esta documentada, por lo que conviene limitar la longitud de las sesiones.
- Evaluacion comparativa de modelos de investigacion: por su rendimiento cercano a Qwen3.5-397B a una fraccion del tamano, sirve como linea base barata en experimentos de deep research.
- Prototipado offline en entornos sin acceso a internet: la cuantizacion IQ4_XS (~2,7 GB de repo) permite ejecutar el modelo en portatiles con GPU de 6-8 GB.

## Benchmarks y rendimiento

Resultados del modelo base allenai/DR-Tulu2-4B (referencia pre-cuantizacion, copiados de su model card):

| Benchmark | DR-Tulu2-4B |
|---|---:|
| BrowseComp | 44,6 |
| BrowseComp-Plus (BM25) | 53,1 |
| FinSearchComp | 57,8 |
| FrontierScience-Research | 39,0 |
| SEAL-0 | 46,8 |
| GAIA | 78,7 |
| DeepSearchQA | 57,7 |
| HLE | 31,7 |
| HSCodeComp | 41,8 |
| DeepResearch Bench II (rubric score) | 41,3 |
| Media (10 benchmarks) | 49,3 |

Comparativa de medias en la misma bateria de 10 benchmarks:

| Modelo | Media |
|---|---:|
| DR-Tulu2-4B | 49,3 |
| Tongyi-DR (con summarizer) | 39,6 |
| Qwen3.5-4B (modelo de partida) | 30,8 |
| Qwen3.5-397B | 50,2 |
| Nemotron 3 Super | 40,8 |
| GPT-5 | 52,0 |
| GPT-6.1-sol | 67,9 |

No se han publicado en la informacion disponible resultados especificos de la version cuantizada IQ4_XS que permitan medir la degradacion respecto al base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,7 GB en IQ4_XS, por lo que se requieren aproximadamente 3,0-3,5 GB de VRAM o memoria unificada incluyendo cache KV y overhead del runtime.
- GPUs recomendadas: cualquier GPU con 6 GB o mas; una RTX 3060 6 GB, RTX 4060 8 GB, RTX 3070/4070 8-12 GB o superiores ejecutan el modelo con holgura. En datacenter, A100, H100 o L40S lo soportan sobradamente.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizacion IQ4_XS; con contexto largo o procesamiento multimodal puede requerir 8 GB o mas.
- Opciones de despliegue: llama.cpp (con soporte `--jinja` para la plantilla), Ollama, LM Studio, Jan y Open WebUI; la model card tambien menciona compatibilidad con transformers y endpoints compatibles (endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada; en un 4B a IQ4_XS se espera una generacion fluida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en 10 benchmarks de deep research | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B-i1-GGUF (este) | 4,21B-4,54B | No disponible | 49,3 (base) | Apache 2.0 | GGUF en HF (ggufvault), tambien K-quants en repo separado |
| Qwen3.5-4B | 4B | No disponible | 30,8 | Apache 2.0 (heredada de Qwen) | Pesos originales en HF (allenai usa esta base) |
| Tongyi-DR (con summarizer) | No disponible | No disponible | 39,6 | No disponible | No disponible |
| Nemotron 3 Super | No disponible | No disponible | 40,8 | No disponible | No disponible |
| Qwen3.5-397B | 397B | No disponible | 50,2 | Apache 2.0 | No disponible en detalle |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar de Qwen3.5-4B y entrenarse sobre datasets especificos de AllenAI, es probable que los sesgos del modelo base persistan.
- Riesgo de alucinacion: como modelo de investigacion, necesita verificacion de fuentes; las metricas HLE (31,7) y FrontierScience-Research (39,0) indican margen de error alto en tareas muy dificiles.
- Idioma y contexto: solo se declara soporte de ingles; la longitud de contexto no esta publicada, lo que complica el diseno de sesiones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (allenai/DR-Tulu2-4B) y de Qwen3.5-4B, ya que la cuantizada hereda las obligaciones de la cadena.
- Calidad tras cuantizacion: IQ4_XS introduce perdida de precision frente a Q8_0 o los pesos originales; no hay benchmarks publicados de la version cuantizada.
- Vision no verificada: aunque la plantilla soporta image-text-to-text y tokens de vision, no se confirma que el modelo cuantizado conserve la calidad multimodal del base.
- Etiquetas think: el modelo es thinking-ready; en llama.cpp asegurate de usar `--jinja` y una temprana parada correcta con los EOS `<|im_end|>` y `<|im_start|>` para evitar generaciones truncadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DR-Tulu2-4B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Linea base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Repo de K-quants de ggufvault: https://huggingface.co/ggufvault/DR-Tulu2-4B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset web: https://huggingface.co/datasets/allenai/dr-tulu2-web
- Dataset science: https://huggingface.co/datasets/allenai/dr-tulu2-science
- Dataset finance: https://huggingface.co/datasets/allenai/dr-tulu2-finance
