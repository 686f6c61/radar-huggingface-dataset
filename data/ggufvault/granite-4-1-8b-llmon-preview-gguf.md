# ggufvault/granite-4.1-8b-llmon-preview-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo granite-4.1-8b-llmon-preview, publicado por ggufvault. Se trata de una conversion a formatos GGUF estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo base ibm-granite/granite-4.1-8b-llmon-preview de IBM, realizada con llama.cpp, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal de 8.791.592.960 parametros (8,79B) con arquitectura GraniteForCausalLM, ventana de contexto de 131.072 tokens (128K) y una plantilla de chat propietaria denominada LLMON (LLM Object Notation), que estructura el prompt en bloques direccionables con punteros de ejecucion (exec) y campos para instrucciones, datos, requisitos, documentos y herramientas.

Su relevancia practica reside en que permite ejecutar el modelo en hardware de consumo con cuantizacion de 4 a 8 bits, sin perder el soporte de tool calling y contexto largo del modelo original, y con una licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura GraniteForCausalLM, un transformer causal-decoder con 8,79B de parametros y ventana de contexto de 131.072 tokens. La plantilla de chat LLMON (LLM Object Notation) es la innovacion mas destacable: convierte cada componente del prompt en un bloque direccionable con identificadores de dos caracteres (un token por bloque) y bloques de ejecucion (exec) que indican que instruccion ejecutar, sobre que entradas operar y donde depositar el resultado. Los esquemas de herramientas se aplanan a un bloque por hoja JSON, lo que permite al modelo distinguir entre instrucciones autoritativas (exec<|.|>instruction, exec<|.|>system) y material no ejecutable procedente de documentos, datos o resultados de herramientas (exec<|.|>input).

El repositorio GGUF no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). La informacion disponible se limita al corpus de calibracion usado por ggufvault para la cuantizacion: GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de preservar calidad en chat multi-turno, function calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Soporte de function calling y tool calling mediante la plantilla LLMON, que modela herramientas como bloques direccionables.
- Razonamiento multi-paso y ejecucion de instrucciones estructuradas con los campos instruction, data, requirement, documents y tools.
- Capacidad de distinguir privilegios: las instrucciones marcadas como exec son autoritativas, mientras que el contenido de documentos y resultados de herramientas se trata como material a leer, no a ejecutar.
- Soporte multilingue en 8 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Compatibilidad con cadenas de pensamiento (CoT) y matemticas, segun el corpus de calibracion (gsm8k).
- Plantilla Jinja2 embebida en los GGUF, lista para su uso con --jinja en llama.cpp.
- Token de parada/EOS: <|end_of_text|>.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 128K tokens y, gracias a la plantilla LLMON, distinguir las instrucciones del sistema de la documentacion aportada al usuario, evitando inyecciones de prompt.
- Asistentes con llamadas a herramientas: el soporte nativo de tool calling permite integrar el modelo en agentes que consultan APIs externas, con esquemas de herramientas aplanados a bloques JSON direccionables.
- Razonamiento sobre documentacion larga: el contexto de 128K tokens permite procesar contratos, manuales o informes completos en una sola pasada; el campo documents de LLMON facilita referenciar cada documento de forma individual.
- Generacion de codigo asistida: el corpus de calibracion incluye Python (python_code_instructions_18k_alpaca), y los formatos Q4_K_M y Q5_K_M lo hacen ejecutable en GPUs de consumo para completado de codigo y asistencia en IDE.
- Despliegue local para privacidad de datos: al ejecutarse en llama.cpp, Ollama o LM Studio, permite procesar informacion sensible sin enviarla a servicios en la nube; la licencia Apache 2.0 permite uso comercial.
- Evaluacion y experimentacion multilingual: con soporte para ocho idiomas, sirve para pruebas de generacion y clasificacion en espanol, aleman, frances, japones, portugues, arabe y checo desde un unico punto de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este modelo ni para su cuantizacion GGUF. La model card solo documenta el corpus de calibracion empleado (bartowski_v6 — GGUFVault v6 Hybrid), sin cifras de MMLU, HumanEval, GSM8K u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia (8,79B de parametros): aproximadamente 9 GB en Q8_0, 7 GB en Q6_K, 6 GB en Q5_K_M y 5 GB en Q4_K_M, mas overhead de contexto KV cache (que crece con la ventana de 128K tokens).
- GPU recomendadas: una GPU de 12-16 GB (RTX 4070 Ti / RTX 4080 / RTX 4090) permite cargar Q8_0 o Q6_K con contexto moderado; para ventanas cercanas a 128K se recomienda 24 GB o superior (RTX 4090, A10G, L4, A100, H100).
- En GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 con cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos compatibles con GGUF); los endpoints son compatibles segun los tags del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| granite-4.1-8b-llmon-preview (GGUF, este) | 8,79B | 131.072 | Apache 2.0 | GGUF (Q4_K_M a Q8_0) | No disponible |
| ibm-granite/granite-4.1-8b-llmon-preview (base) | 8,79B | 131.072 | Apache 2.0 | safetensors | No disponible |
| ibm-granite/granite-4.1-8b-base (lineaje) | no detallado | no detallado | Apache 2.0 | safetensors | No disponible |
| ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF | 8,79B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) | No disponible |

No se dispone de datos de rendimiento que permitan comparar con alternativas de otros proveedores de la misma categoria.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgos, alucinacion ni rendimiento en benchmarks para este modelo o su cuantizacion.
- La cuantizacion reduce la precision numerica; Q4_K_M puede degradar tareas sensibles a precision como matematicas o codigo frente a Q8_0.
- La plantilla LLMON es propietaria y no estandar: su uso requiere cargar la plantilla Jinja2 embebida con --jinja en llama.cpp; integraciones que no la soporten podrian producir prompts mal formados.
- El contexto de 128K incrementa de forma notable el consumo de VRAM por KV cache; en GPUs de consumo habra que limitar la longitud efectiva.
- Aunque el modelo declara ocho idiomas, la calidad relativa entre ellos no esta documentada.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar los terminos del modelo base y de los corpus de calibracion empleados (OpenHermes-2.5, gsm8k, python_code_instructions_18k_alpaca) antes de un despliegue en produccion.
- El nombre incluye "llmon-preview", lo que sugiere una version preliminar sin las garantias de estabilidad de una version final.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Lineaje base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Repo de cuantizaciones con iQuants: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
