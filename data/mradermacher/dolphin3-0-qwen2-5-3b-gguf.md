# mradermacher/Dolphin3.0-Qwen2.5-3b-GGUF

## Resumen

Dolphin3.0-Qwen2.5-3b-GGUF es la version cuantizada en formato GGUF del modelo Dolphin3.0-Qwen2.5-3b, un ajuste fino realizado por el equipo de Cognitive Computations (dphn) sobre la base Qwen2.5-3B de Alibaba. Esta publicacion concreta la firma mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad, y su proposito es facilitar la ejecucion local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo original es un transformer decoder-only denso de aproximadamente 3.085 millones de parametros (3,08 mil millones), pensado para tareas conversacionales, generacion de codigo, razonamiento matematico y function calling. Su relevancia radica en que combina un tamano reducido (apto para GPUs de gama media e incluso CPU) con un entrenamiento de ajuste fino sobre una mezcla amplia de datasets orientados a instrucciones, agentes y matematicas, lo que lo hace atractivo para prototipado rapido y despliegues con recursos limitados.

Esta version GGUF incluye un abanico de cuantizaciones desde Q2_K (1,4 GB) hasta f16 (6,3 GB), lo que permite elegir el equilibrio entre calidad y consumo de memoria. La licencia del modelo base es Qwen Research (no Apache-2.0 pese a lo que figure en algunos metadatos), un detalle importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen2.5-3B) |
| Parametros totales | 3.085.938.688 (3,08 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles declarado; herencia multilingue de Qwen2.5 no confirmada en la ficha) |
| Licencia | qwen-research (enlace a LICENSE de Qwen2.5-3B); los metadatos tambien listan apache-2.0, dato contradictorio |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Qwen2.5 con 3,08 mil millones de parametros. Sobre esa base, Cognitive Computations aplico un ajuste fino supervisado (SFT) utilizando una mezcla extensa de datasets que incluye OpenCoder (opc-sft-stage1 y stage2), Orca AgentInstruct 1M, Orca Math Word Problems 200K, Hermes Function Calling v1, NuminaMath-CoT, NuminaMath-TIR, Tulu-3 SFT Mixture, Dolphin Coder, SmolTalk, Samantha Data, CodeFeedback-Filtered-Instruction y Code-Feedback.

La composicion del dataset sugiere un enfasis claro en tres areas: generacion y correccion de codigo (OpenCoder, CodeFeedback, Dolphin Coder), razonamiento matematico con cadena de pensamiento (NuminaMath-CoT y TIR) y comportamiento agentico con function calling (Orca AgentInstruct, Hermes Function Calling). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la presencia de RLHF/DPO posterior ni innovaciones arquitectonicas adicionales mas alla de las propias de Qwen2.5. Esta version concreta es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) generada con llama.cpp; existe una variante con cuantizaciones ponderadas/imatrix en el repositorio i1-GGUF del mismo autor.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Generacion y explicacion de codigo, con soporte para instrucciones de programacion gracias a los datasets OpenCoder y CodeFeedback.
- Razonamiento matematico, incluyendo cadenas de pensamiento (NuminaMath-CoT) y razonamiento con herramientas (NuminaMath-TIR).
- Function calling / tool calling, entrenado con Hermes Function Calling v1 y Orca AgentInstruct.
- Comportamiento agentico de varios pasos derivado de los datos de agent instruct.
- Razonamiento general e instrucciones diversas via Tulu-3 SFT Mixture y SmolTalk.
- Conversacion estilo asistente personal (Samantha Data).
- Capacidades multilingues: no confirmadas en la informacion disponible; la ficha declara unicamente ingles.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o CLI para autocompletar, explicar y corregir fragmentos de codigo, aprovechando su entrenamiento sobre OpenCoder y CodeFeedback y su reducido tamano para ejecucion en portatiles con GPU de 6-8 GB.
- Prototipado de agentes con tool calling: gracias al entrenamiento con Hermes Function Calling y Orca AgentInstruct, sirve para construir agentes que invoquen APIs o funciones en flujos de varios pasos, con la ventaja de caber en una sola GPU de consumo.
- Tutoria matematica y resolucion de problemas paso a paso: los datos de NuminaMath-CoT permiten generar explicaciones razonadas de ejercicios, util en herramientas educativas o generadores de problemas.
- Chatbot de atencion al cliente para despliegues con recursos limitados: su tamano de 3B permite servirlo en CPU o GPU modesta con llama.cpp u Ollama, manteniendo conversaciones multi-turno en ingles.
- Generacion de codigo en pipelines de CI/CD: la cuantizacion Q4_K_M (2,0 GB) permite ejecutarlo en runners modestos para tareas de revision, generacion de tests o documentacion automatica.
- Experimentacion e investigacion: al ser un ajuste fino abierto sobre Qwen2.5-3B con mezcla de datasets documentada, es util para estudiar el efecto del SFT en modelos pequenos y para ablaciones de cuantizacion comparando Q4 frente a Q8 o f16.
- Despliegue en edge o entornos sin GPU: las cuantizaciones Q2_K a Q4 caben en 1,4-2,0 GB de RAM, lo que permite ejecucion en dispositivos de bajos recursos o contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K ~1,4 GB; Q3_K_S ~1,6 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas para cuantizaciones Q4/Q5 (GTX 1650, RTX 3050, RTX 4060, etc.); 6-8 GB para Q8_0 o contextos largos (RTX 3060, RTX 4060 Ti, RTX 4070); f16 requiere 8-10 GB (RTX 3080, RTX 4070 Ti, A10).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas usando Q4_K_M; tambien es viable en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; a titulo orientativo, un modelo de 3B en Q4 suele superar decenas de tokens por segundo en GPU de consumo, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dolphin3.0-Qwen2.5-3b (este, GGUF) | 3,08B | no disponible | qwen-research | GGUF | Ajuste fino conversacional/codigo/mates |
| Qwen2.5-3B (base) | 3,09B | no disponible | qwen-research | safetensors, GGUF | Base sin ajuste conversacional especifico de Dolphin |
| Llama 3.2 3B Instruct | 3,2B | no disponible | Llama 3.2 Community | safetensors, GGUF | Alternativa de tamano similar; licencia mas restrictiva |
| Phi-3-mini (3,8B) | 3,8B | no disponible | MIT | safetensors, GGUF | Mayor tamano, licencia permisiva |

Los datos de contexto y rendimiento de los modelos comparados no se han verificado en la informacion disponible; la tabla recoge unicamente parametros y licencias conocidos.

## Limitaciones y advertencias

- La ficha declara unicamente ingles; el rendimiento en castellano no esta garantizado aunque la base Qwen2.5 sea multilingue.
- Riesgo de alucinacion propio de modelos de 3B: menor fidelidad factica que modelos de mayor tamano, especialmente en tareas de conocimiento extenso.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Licencia qwen-research: restringe el uso comercial en determinados supuestos; conviene revisar los terminos de Qwen2.5-3B antes de desplegar en producto. Los metadatos del repo mezclan apache-2.0 y qwen-research, lo que exige verificacion legal.
- El modelo es un ajuste fino de comunidad sin garantias de seguridad alineada; puede producir contenido inapropiado o seguir instrucciones daninas sin salvaguardas robustas.
- No se dispone de informacion sobre longitud de contexto efectiva ni sobre el impacto del SFT en la ventana nativa de Qwen2.5.
- El repo ocupa 27,9 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario para evitar consumo innecesario de disco.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Dolphin3.0-Qwen2.5-3b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/dphn/Dolphin3.0-Qwen2.5-3b
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Dolphin3.0-Qwen2.5-3b-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Dolphin3.0-Qwen2.5-3b-GGUF
- Licencia del modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor de las cuantizaciones: https://www.nethype.de/
