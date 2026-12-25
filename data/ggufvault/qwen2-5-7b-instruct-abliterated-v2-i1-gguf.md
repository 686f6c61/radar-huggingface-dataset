# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF

## Resumen

`ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2`, que a su vez deriva de `Qwen/Qwen2.5-7B-Instruct` de Alibaba Cloud. La variante "abliterated-v2" elimina (ablaciona) la direccion de rechazo del modelo original, de modo que el asistente responde a peticiones que el Instruct estandar rechazaria. La cuantizacion la publica el usuario ggufvault (1743 descargas, 0 likes, repositorio de 9,5 GB) el 15 de diciembre de 2026.

El modelo tiene 7.615.616.512 parametros (7,62 B), arquitectura `Qwen2ForCausalLM` (transformer denso decoder-only) y 32 768 tokens de ventana de contexto. Es relevante porque ofrece una alternativa local y sin censura de un modelo 7B ampliamente soportado por el ecosistema (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) con una licencia Apache 2.0 permisiva, lo que facilita su despliegue en entornos de investigacion sobre seguridad, jailbreaks y alineacion.

Esta edicion i1-GGUF emplea cuantizaciones no lineales del tipo `IQ4_NL` e `IQ4_XS` generadas con imatrix a partir de un corpus de calibracion propio ("bartowski_v6", mezcla de chat, tool calling, codigo y chain-of-thought). Para las cuantizaciones estaticas klassicas (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) el autor remite a otro repositorio (`ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 7,62 B (7.615.616.512) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion no lineal con imatrix, proteccion `sota_protect` en tensores de entrada/salida con Q8_0) |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en safetensors: `huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2`) |

Otros datos tecnicos: plantilla de chat ChatML (tomada del modelo huihui-ai, 2 508 caracteres, compatible con `--jinja`); tokens EOS/stop `<|im_end|>` y `<|im_start|>`; parametros de muestreo de `generation_config.json`: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`; corpus de calibracion `bartowski_v6` (Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K, python_code_instructions_18k_alpaca) con `--chunks 40 --chunk 512` (~20 480 tokens de calibracion).

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct de Alibaba Cloud, un transformer denso de 7,62 B parametros entrenado con pre-training masivo seguido de ajuste con instrucciones (SFT) y alineacion preferencial (RLHF/DPO segun la documentacion publica de Qwen2.5; la informacion proporcionada no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset). Sobre esta base, huihui-ai aplica la tecnica de abliteracion ("abliterated-v2"), que consiste en localizar y eliminar la direccion de activacion asociada al rechazo (refusal direction) en las capas del transformer, manteniendo los demas pesos intactos. El resultado conserva la arquitectura y la capacidad general del modelo original pero reduce la tendencia a negarse a responder peticiones sensibles.

La cuantizacion de esta ficha no modifica la arquitectura: convierte los pesos a formato GGUF mediante llama.cpp con una matriz de importancia (imatrix) calculada sobre el corpus mixto bartowski_v6, que combina conversacion multi-turno, tool/function calling, razonamiento matematico (GSM8K) y codigo Python. Los tensores criticos (entrada y output/embedding) se mantienen en Q8_0 para limitar la perdida de calidad en cuantizaciones `IQ4_*`. No hay informacion sobre tecnicas adicionales como decodificacion especulativa o attention lineal en esta edicion.

## Capacidades

- Generacion de texto conversacional multi-turno en 8 idiomas (incluido castellano).
- Razonamiento general y matematico (heredado de Qwen2.5-Instruct, entrenado con datos tipo GSM8K).
- Generacion de codigo y respuesta a instrucciones de programacion.
- Tool calling / function calling con formato XML `<tool_call>` y JSON, segun la plantilla ChatML integrada.
- Capacidad para agentes y razonamiento multi-paso (soportada por la plantilla y el formato de tool use; no se documentan benchmark especificos).
- Modo de conversacion sin filtros de rechazo ("abliterated", "uncensored") segun el autor.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- No se mencionan capacidades de vision, audio ni thinking mode explicito en la informacion disponible.

## Casos de uso

- Investigacion de seguridad y alineacion: analizar como responde un modelo abliterado frente a un ajuste Instruct estandar permite estudiar la robustez de las defensas y disenar filtros externos; la licencia Apache 2.0 y el punto de partida Qwen2.5-7B-Instruct (conocido) facilitan las comparativas.
- Red teaming y evaluacion de jailbreaks: el modelo sirve como sujeto de pruebas controladas para medir tasas de rechazo, deriva de comportamiento y sesgos; su ejecucion en llama.cpp permite reproducir experimentos en local sin coste por token.
- Generacion de codigo asistida en IDE: la cuantizacion IQ4 permite cargar el modelo en una GPU de consumo de 8 GB, integrarlo via Ollama y usarlo como autocompletado o explicador de codigo mediante la plantilla ChatML.
- Agentes locales con tool calling: la plantilla incluye soporte JSON para `<tools></tools>` y `<tool_call>`, lo que permite conectar el modelo a funciones locales (busqueda, ficheros, APIs HTTP) en pipelines de automatizacion sin depender de la nube.
- Asistente de escritura creativa y rewritingsin restricciones de contenido: util para periodismo, ficcion o guiones donde el modelo Instruct por defecto rechaza temas sensibles; se ejecuta localmente con LM Studio o Jan.
- Analisis de documentos multilingues: los 8 idiomas soportados y la ventana de 32 768 tokens permiten resumir o clasificar documentos en castellano, frances, aleman, italiano, portugues, ruso, chino e ingles con un solo modelo.
- Fine-tuning ligero o destilacion: al estar bajo Apache 2.0 y en formato GGUF/safetensors (via el repo base), puede usarse como punto de partida para LoRA en dominios especificos o como modelo docente en pipelines de ONNX/safetensors.
- Chatbot local en verticales reguladas (sanidad, legal): al ejecutarse en local no se envian datos a terceros; el trade-off es que el abliterado no tiene filtros propios, por lo que debe combinarse con moderacion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7,62 B parametros):
  - IQ4_NL / IQ4_XS: ~4,2-4,6 GB de pesos + KV cache del contexto (la KV cache aumenta con la longitud de contexto; con 32 768 tokens y 7B cabe en configuraciones de 12-24 GB).
  - Repositorio completo: 9,5 GB (incluye varias cuantizaciones).
- GPU recomendadas: NVIDIA RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080/4090, A10G, L4, A100/H100 para lotes grandes. Las cuantizaciones IQ4 caben en GPUs consumer de 8 GB (por ejemplo RTX 3060 Ti 8 GB, RTX 4060 8 GB) siempre que se limite la longitud de contexto.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Jan, Open WebUI, TGI (via safetensors del repo base), vLLM (via safetensors). Los GGUF solo corren en llama.cpp y derivados (Ollama, LM Studio).
- Latencia y throughput estimados: no se han publicado mediciones en la informacion proporcionada; con IQ4 y una RTX 4090, en modelos 7B de Qwen2.5 se suelen alcanzar cifras de decenas de tokens por segundo en generacion single-stream, pero no hay datos verificados en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (original) | 7,62 B | 32 768 | Apache 2.0 | HF: `Qwen/Qwen2.5-7B-Instruct` | Version con filtros de rechazo y alineacion estandar; mismo rendimiento base |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62 B | 32 768 | Apache 2.0 | HF (safetensors) | Modelo base de esta cuantizacion, ya abliterado; sin cuantizar |
| Qwen2.5-Coder-7B-Instruct | 7,62 B | 32 768 | Apache 2.0 | HF | Variante optimizada para codigo y tool calling, con filtros de seguridad |
| Llama 3.1 8B Instruct | 8,03 B | 131 072 | Llama 3.1 Community License | Meta / HF | Contexto mucho mayor; licencia con clausulas de uso comercial, no Apache |
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF | 7,62 B | 32 768 | Apache 2.0 | HF | Misma familia pero con cuantizaciones estaticas `Q8_0`/`Q6_K`/`Q5_K_M`/`Q4_K_M` en lugar de IQ4 |

## Limitaciones y advertencias

- El proceso de abliteracion (v2) reduce la tendencia al rechazo, pero no la elimina por completo ni garantiza comportamiento seguro; el modelo puede producir contenido sensible, ilegal segun jurisdiccion o inapropiado.
- Riesgo de alucinacion propio de los modelos 7B y de la cuantizacion IQ4 a 4 bits; la precisión numerica se degrada mas que en Q8_0.
- La licencia Apache 2.0 cubre el repo base (huihui-ai) y sirve para esta ficha, pero el autor de la cuantizacion (ggufvault) no publica documentos adicionales sobre compliance en produccion; verificar perfil de uso antes de desplegar.
- La cuantizacion IQ4_NL/IQ4_XS es experimental en llama.cpp y su soporte depende de la version del runtime; conviene fijar la version de llama.cpp/Ollama.
- Solo soporta esos 8 idiomas de forma verificada; otros idiomas (por ejemplo, lenguas minoritarias) no tienen garantia de calidad.
- El repositorio tiene 0 likes y 1743 descargas; el modelo base de huihui-ai esta derivado de Qwen2.5-7B-Instruct, pero no hay benchmarks publicados ni validacion externa de su calidad tras la abliteracion.
- Al ejecutarse en local sin moderacion, no incorpora ninguna capa de seguridad; en produccion deben anadirse filtros de entrada/salida y politicas de contenido.
- No se han documentado capacidades de vision, audio ni contexto extendido mas alla de 32 768 tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Cuantizaciones estaticas alternativas: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
