# ggufvault/Arch-Router-1.5B-GGUF

## Resumen

Arch-Router-1.5B es un modelo especializado en enrutamiento de consultas (*routing*) y seleccion de preferencias, desarrollado por Katanemo y distribuido aqui en formato GGUF cuantizado por ggufvault. Se trata de un modelo derivado de Qwen/Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros (1,54B) y una ventana de contexto de 32.768 tokens, pensado para decidir a que modelo, herramienta o politica conviene dirigir una peticion dentro de un sistema multi-modelo.

Su relevancia actual radica en que los pipelines de inferencia cada vez combinan varios LLM (un modelo pequeno para tareas simples, uno grande para razonamiento complejo) y necesitan un router barato, rapido y desplegable en local que clasifique la consulta sin consumir los recursos de un modelo frontier. Al estar disponible en GGUF con cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M), puede ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos de llama.cpp); iQuants IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (transformers como library_name del repo) |

Plantilla de chat: ChatML heredada de katanemo/Arch-Router-1.5B (2.506 caracteres, compatible con `--jinja`). Tokens de parada: `<|im_end|>` e `<|im_start|>`. Valores de muestreo por defecto de `generation_config.json`: temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.1.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only Qwen2ForCausalLM de 1,54B parametros, con el linaje Qwen/Qwen2.5-1.5B-Instruct y un ajuste posterior de Katanemo para tareas de routing y preferencia. La model card no detalla la composicion del dataset de entrenamiento ni si se aplico RLHF o DPO en la fase upstream; unicamente describe los datos usados para la calibracion de la cuantizacion.

La calibracion del GGUF se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought), combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que cubra conversacion multi-turno, llamadas a funciones, matematicas con razonamiento y fragmentos de codigo. La conversion a GGUF se hizo con llama.cpp mediante K-Quants estaticos.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Clasificacion y enrutamiento de consultas: seleccion de modelo, herramienta o politica de preferencia segun la intencion del usuario.
- Soporte de tool calling y function calling mediante bloques `<tools>`/`<tool_call>`/`<tool_response>` en la plantilla Jinja.
- Respuesta a prompts de sistema personalizados dentro de la misma conversacion.
- Manejo de contexto largo (hasta 32.768 tokens), util para incluir historial de conversacion o catalogos de modelos en el prompt.
- Capacidad conversacional multi-turno (tag `conversational`).
- Capacidad de generacion de codigo y matematicas limitada, heredada de Qwen2.5-1.5B-Instruct; la model card no cuantifica estas capacidades.
- No dispone de vision, audio ni modo thinking declarado en la informacion disponible.

## Casos de uso

- Router de modelos en una plataforma multi-LLM: dado un historial de chat y un listado de modelos disponibles (embebido en el prompt como JSON), Arch-Router decide cual debe atender la peticion. Es adecuado porque su tamano de 1,54B permite latencia baja en CPU o GPU de consumo, y porque ha sido ajustado especificamente para routing.
- Enrutamiento de agentes por herramienta: en un sistema con funciones registradas (busqueda, calculadora, base de datos), el modelo elige la herramienta correcta y emite la llamada en formato JSON dentro de `<tool_call>`, aprovechando la plantilla ChatML con soporte de `tools`.
- Gateway de API con control de costes: antes de invocar un modelo frontier, un servicio intermedio ejecuta Arch-Router cuantizado en Q4_K_M para enviar consultas triviales a modelos pequenos y las complejas a modelos grandes, reduciendo el gasto medio por peticion.
- Seleccion de politica de preferencia en sistemas de recomendacion o priorizacion de tickets: dado un conjunto de criterios descritos en lenguaje natural, el modelo elige la opcion coherente con las preferencias del usuario.
- Despliegue local en portatil o estacion de trabajo: al estar en GGUF, se puede cargar con Ollama o LM Studio y usarse como clasificador de intenciones en prototipos sin conexion a la nube, con cuantizaciones Q4_K_M que reducen el peso de forma sustancial.
- Servicio auxiliar dentro de un pipeline de CI/CD: integrado en un workflow que enruta peticiones de generacion de codigo (revision, explicacion, generacion) hacia distintos modelos o agentes, usando el modelo en CPU para no competir con las tareas de generacion.
- Clasificacion previa de prompts de usuario en chatbots: preprocesar el mensaje con Arch-Router para decidir si se responde directamente, se lanza una busqueda externa o se escala a un humano, dado su bajo coste de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (1,54B parametros, pesos aproximados sin overhead): Q8_0 en torno a 1,7-1,8 GB, Q6_K en torno a 1,3 GB, Q5_K_M en torno a 1,2 GB, Q4_K_M en torno a 1,0 GB. Anadir 1-2 GB adicionales para cache KV si se usa toda la ventana de 32.768 tokens.
- GPU recomendadas: cualquier GPU moderna de 8 GB o mas ejecuta las cuantizaciones con holgura; RTX 4090, RTX 3090 o superiores quedan sobredimensionadas y permiten throughput alto. En A100/H100 es viable con lotes grandes para servir como router de alto volumen.
- GPU de consumo: cabe comodamente en GPU consumer de 4-8 GB (GTX 1650 4 GB con Q4_K_M y contexto reducido, RTX 3060 12 GB con Q8_0 y contexto completo, GPUs integradas de Apple Silicon con CUDA/Metal alternativos).
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card. El repo no menciona soporte especifico de vLLM o TGI para GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un coste de ejecucion muy inferior al de modelos de 7B o superiores, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/Arch-Router-1.5B-GGUF (este) | 1,54B | 32.768 | Routing y preferencia | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| katanemo/Arch-Router-1.5B | 1,54B | 32.768 | Routing y preferencia (original) | other | safetensors (base) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Chat e instrucciones generales | segun su model card en Hugging Face | safetensors, GREEDy cuantizaciones GGUF de terceros |
| ggufvault/Arch-Router-1.5B-i1-GGUF | 1,54B | 32.768 | Routing con cuantizaciones iQuant | other | GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) |

La diferencia principal con Qwen2.5-1.5B-Instruct es el ajuste especifico de Katanemo para routing y tareas de preferencia, con el mismo presupuesto de parametros y contexto. Frente al original en safetensors, este repo solo cambia el formato y la cuantizacion; frente al repo i1-GGUF, la diferencia es el metodo de cuantizacion (K-Quants estaticos frente a iQuants con matriz ponderada).

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el uso en castellano u otros idiomas no esta garantizado por la model card.
- La licencia es `other`; antes de usarlo en produccion hay que revisar los terminos exactos de Katanemo y de Qwen2.5 sobre los que se construye. El repo no transcribe la licencia completa.
- Hereda los sesgos y el riesgo de alucinacion de Qwen2.5-1.5B-Instruct; al tratarse de un modelo de 1,54B, el razonamiento complejo y el conocimiento factual son limitados y la salida debe validarse en decisiones criticas.
- La calibracion de las cuantizaciones usa un corpus mixto; las cuantizaciones agresivas (Q4_K_M) pueden degradar ligeramente la precision en decisiones de routing finas, algo que no se ha medido publicamente.
- No hay benchmarks publicados que respalden el rendimiento del modelo en tareas de routing; la evaluacion debe hacerla el usuario.
- El modelo esta pensado para routing y clasificacion; no esta optimizado para generacion larga ni para tareas creativas.
- No dispone de modos de vision, audio ni razonamiento extendido; capacidades que si pueden ofrecer modelos mas grandes.
- El repo GGUF no incluye integracion con vLLM/TGI documentada; para servir a gran escala habria que usar llama.cpp server o convertir los pesos a otro formato.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF
- Modelo base: https://huggingface.co/katanemo/Arch-Router-1.5B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Cuantizaciones iQuant: https://huggingface.co/ggufvault/Arch-Router-1.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
