# ggufvault/VibeThinker-1.5B-i1-GGUF

## Resumen

VibeThinker-1.5B-i1-GGUF es una cuantizacion GGUF del modelo WeiboAI/VibeThinker-1.5B, publicada por el usuario ggufvault el 23 de diciembre de 2026. Se trata de un modelo de generacion de texto de 1,78 mil millones de parametros con arquitectura Qwen2ForCausalLM y una ventana de contexto maxima de 131.072 tokens, orientado a tareas de razonamiento matematico, codigo y GPQA.

El modelo base deriva de Qwen/Qwen2.5-Math-1.5B y ha sido ajustado para conversacion en ingles con plantilla ChatML, incluyendo soporte de llamadas a herramientas mediante etiquetas XML `tool_call`. Esta variante concreta aplica cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp e imatrix, con proteccion de tensores de salida y embeddings en Q8_0, lo que permite ejecutar el modelo en equipos con recursos modestos.

Su relevancia actual radica en que ofrece un modelo de razonamiento compacto y cuantizado, listo para desplegar localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con licencia MIT que facilita el uso comercial y la integracion en pipelines de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (proteccion Q8_0 en output/embedding) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion causal estandar, heredada de Qwen/Qwen2.5-Math-1.5B y ajustada por WeiboAI para tareas de razonamiento conversacional. La cuantizacion se ha realizado con llama.cpp e imatrix usando un corpus de calibracion hibrido denominado `bartowski_v6` (GGUFVault v6 Hybrid), que combina chat multi-turno, llamadas a funciones, codigo y chain-of-thought.

El corpus de calibracion integra `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar el rendimiento en matematicas, codigo y conversacion tras la cuantizacion. La plantilla de chat es ChatML, copiada del modelo base (2.441 caracteres) y compatible con `--jinja`. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Razonamiento matematico paso a paso, con salida de respuesta final en formato `\boxed{}`.
- Generacion y asistencia de codigo (el modelo base se entrena sobre instrucciones de codigo Python y otros lenguajes).
- Soporte de tool calling / function calling mediante etiquetas XML `tool_call` y definicion de herramientas en `tools`.
- Razonamiento de multiples pasos (chain-of-thought) gracias a su origen en Qwen2.5-Math.
- Capacidad de responder preguntas de GPQA (segun los tags del repositorio).
- Ventana de contexto larga de 131.072 tokens, adecuada para documentos extensos y conversaciones largas.
- Compatibilidad con endpoints y runtimes de tipo OpenAI a traves de llama.cpp, Ollama y LM Studio.

## Casos de uso

- **Asistente de resolucion de problemas matematicos**: el modelo puede recibir enunciados complejos y descomponerlos paso a paso hasta la solucion final en `\boxed{}`, gracias a su entrenamiento sobre GSM8K y su herencia de Qwen2.5-Math.
- **Generacion de codigo en pipelines de CI/CD**: con tool calling y 131K de contexto, puede integrarse en herramientas de revision de codigo o generacion de tests dentro de un flujo automatizado.
- **Chatbot de atencion tecnica en ingles**: su formato ChatML y su capacidad conversacional permiten mantener dialogos multi-turno con contexto largo para resolver dudas de desarrollo.
- **Agente local con llamadas a herramientas**: el soporte de `tool_call` en JSON permite conectar el modelo a funciones externas (calculadora, busqueda, APIs) en un bucle de agente multi-paso.
- **Asistente de estudio de fisica y matematicas (GPQA)**: util para responder preguntas de nivel avanzado con explicaciones razonadas.
- **Despliegue en local en portatiles y equipos de sobremesa**: con cuantizaciones IQ3/IQ4 el modelo cabe en GPU consumer y puede ejecutarse con Ollama o LM Studio para prototipos offline.
- **Generacion de documentacion tecnica y explicaciones de codigo**: su ventana de 131K tokens permite procesar modulos completos y resumirlos o explicarlos.
- **Evaluacion de modelos en entornos aislados**: al ser GGUF y MIT, es adecuado para entornos sin conexion y para comparar cuantizaciones IQ frente a K-quants estandar.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| GPQA | no disponible (mencionado en tags, sin cifra) |

La model card del repositorio cuantizado enlaza imagenes con cifras del modelo base (WeiboAI/VibeThinker-1.5B) pero no incluye valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - IQ3_M (~2,2 GB de pesos en disco; ~1,8-2,0 GB en VRAM con overhead): apto para GPUs de 4 GB.
  - IQ4_XS / IQ4_NL (~2,5-2,8 GB en disco; ~2,5-3,0 GB en VRAM): apto para GPUs de 4 GB o 6 GB.
  - Con contexto activo de 131.072 tokens, la KV cache anade varios GB adicionales; para uso con contexto corto (4K-8K tokens) basta una GPU de 6 GB.
- **GPU recomendadas**: NVIDIA RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB (holgada), A100 y H100 (para lots grandes o inferencia en produccion).
- **Cabe en consumer GPU**: si, en GPUs con 6 GB o mas (RTX 3050 6GB, RTX 3060, RTX 4060, RTX 4090).
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, endpoints compatibles con la API de OpenAI en llama.cpp.
- **Latencia y throughput estimados**: no disponible de forma oficial; con 1,78B parametros cuantizados a ~4 bits en una RTX 4060 se esperan decenas de tokens por segundo, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/VibeThinker-1.5B-i1-GGUF | 1,78B | 131.072 | MIT | HF (GGUF) | Cuantizacion IQ con imatrix |
| ggufvault/VibeThinker-1.5B-GGUF | 1,78B | 131.072 | MIT | HF (GGUF) | Cuantizaciones K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| WeiboAI/VibeThinker-1.5B | 1,78B | 131.072 | MIT | HF (safetensors) | Modelo base sin cuantizar |
| Qwen/Qwen2.5-Math-1.5B | 1,78B | 131.072 | no disponible en la informacion | HF | Ancestro del modelo base, orientado a matematicas |

## Limitaciones y advertencias

- **Idioma**: solo soporta ingles; no hay capacidades multilingues declaradas.
- **Riesgo de alucinacion**: como todo modelo de 1,78B, puede inventar hechos y pasos intermedios en razonamientos matemáticos complejos.
- **Rendimiento tras cuantizacion**: las cuantizaciones IQ3_M e IQ4_XS degradan la precision numerica respecto al modelo en safetensors; conviene validar la precision en tareas criticas.
- **Contexto largo real**: aunque la ventana es de 131.072 tokens, en modelos tan pequenos la calidad suele degradarse en contextos muy extensos, y la KV cache crece mucho.
- **Licencia**: MIT, permite uso comercial siempre que se conserve el aviso de licencia y la atribucion.
- **Tool calling**: depende de la plantilla ChatML con etiquetas `tool_call`; no todos los runtimes los parsean automaticamente (Ollama y llama.cpp con `--jinja` lo soportan mejor).
- **Sin datos de benchmarks verificados**: las cifras del modelo base no aparecen numericamente en la model card; cualquier evaluacion debe medirse por uno mismo.
- **Etiquetas think**: la model card no las menciona, pero si el modelo base las emite, algunos runtimes pueden necesitar filtrarlas.
- **Deriva de calibracion**: el corpus de calibracion incluye codigo y chat en ingles; otros dominios pueden sufrir un mayor error de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VibeThinker-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Cuantizaciones K estandar: https://huggingface.co/ggufvault/VibeThinker-1.5B-GGUF
- Lineage Qwen2.5-Math: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
