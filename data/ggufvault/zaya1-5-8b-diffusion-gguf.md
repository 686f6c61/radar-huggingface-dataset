# ggufvault/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es la version cuantizada en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario ggufvault. Se trata de una conversion estatica mediante llama.cpp en cuatro niveles de cuantizacion K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensada para ejecucion local en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal (arquitectura ZayaForCausalLM) de aproximadamente 9.51B parametros segun la model card (8.84B segun los metadatos del Hub), con una ventana de contexto de 131.072 tokens y soporte declarado de tool calling, modo conversacional y decodificacion especulativa. La model card lo etiqueta tambien como diffusion y mixture-of-experts, si bien no se detalla la configuracion concreta de expertos ni el mecanismo de difusion.

Su relevancia radica en que permite desplegar un modelo de casi 10.000 millones de parametros con contexto de 128K en hardware de consumo mediante cuantizacion GGUF, con licencia Apache 2.0 y plantilla de chat ChatML compatible con el ecosistema Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal; etiquetado como diffusion y mixture-of-experts en los tags) |
| Parametros totales | 9.51B segun la model card; 8.840.069.624 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como ZayaForCausalLM, un transformer causal con ventana de contexto de 131.072 tokens. Los tags del repositorio incluyen las etiquetas `diffusion`, `speculative-decoding` y `mixture-of-experts`, pero no se proporciona informacion sobre el numero de expertos, la tasa de activacion, el mecanismo de difusion ni el proceso de decodificacion especulativa. Tampoco se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La informacion disponible sobre entrenamiento corresponde unicamente al proceso de cuantizacion: se empleo el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid, combinando chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion).

## Capacidades

- Generacion de texto conversacional con plantilla ChatML (compatible con Qwen y "thinking-ready").
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Modo de razonamiento configurable mediante el parametro `enable_thinking` de la plantilla Jinja (valores `hybrid` por defecto) y `preserve_thinking`.
- Capacidad de contexto largo: hasta 131.072 tokens.
- Etiquetado como modelo de difusion y con decodificacion especulativa, aunque sin detalles tecnicos publicados.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Asistente conversacional local: el modelo gestiona dialogos multi-turno con hasta 128K tokens de contexto, adecuado para mantener historiales largos en aplicaciones de escritorio con Ollama o LM Studio.
- Agentes con tool calling: la plantilla ChatML incluye bloques `<tools>` y `<tool_call>`, lo que permite integrar el modelo en flujos de agentes que invocan funciones externas (APIs, busquedas, calculadoras) en local.
- Generacion de codigo asistida: la calibracion incluye `python_code_instructions_18k_alpaca`, y el soporte de tool calling facilita su uso en asistentes de programacion integrados en editores.
- Razonamiento matematico paso a paso: el corpus de calibracion incorpora GSM8K y el modo thinking permite cadenas de razonamiento explicitas para problemas aritmeticos.
- Procesamiento de documentos largos: con 131.072 tokens de contexto puede resumir o responder preguntas sobre contratos, informes o bases de codigo extensas sin fragmentacion.
- Despliegue en entornos sin conexion: al ser GGUF y Apache 2.0, es apto para instalaciones air-gapped en estaciones de trabajo con GPU de consumo.
- Prototipado de pipelines de IA en investigacion: permite evaluar un modelo de ~9.5B con contexto de 128K en una sola GPU antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q8_0: en torno a 10-11 GB de pesos; ~12-14 GB con contexto moderado.
  - Q6_K: en torno a 8-9 GB de pesos; ~10-12 GB con contexto moderado.
  - Q5_K_M: en torno a 7-8 GB de pesos; ~9-10 GB con contexto moderado.
  - Q4_K_M: en torno a 5,5-6,5 GB de pesos; ~7-8 GB con contexto moderado.
  - Con contexto completo de 128K, la KV cache incrementa sustancialmente el consumo, especialmente en Q8_0.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo y alto throughput; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q5_K_M/Q6_K con contexto medio.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con Q4_K_M y contexto reducido; 12 GB o mas para Q5_K_M/Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien indica compatibilidad con endpoints y transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-GGUF (este) | ~9.51B (card) / 8.84B (Hub) | 131.072 | Apache 2.0 | GGUF en HF; base en safetensors | Tool calling, ChatML, etiquetas diffusion/MoE |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | ~9.51B | 131.072 | Apache 2.0 | Safetensors en HF | Modelo original sin cuantizar |
| ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF | ~9.51B | 131.072 | Apache 2.0 | GGUF iMatrix | Variantes IQ4_NL, IQ4_XS, IQ3_M |
| Alternativas de ~8-9B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano no esta garantizado ni documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a modelos comparables.
- La model card mezcla etiquetas de diffusion, mixture-of-experts y decodificacion especulativa sin detallar la implementacion, lo que dificulta evaluar el comportamiento real en produccion.
- Riesgo de alucinacion no cuantificado; como todo modelo generativo, requiere validacion en tareas factuales.
- La cuantizacion K-Quant introduce perdida de precision respecto al modelo base, especialmente en Q4_K_M; para tareas sensibles conviene Q6_K o Q8_0.
- El contexto de 128K exige memoria significativa; en hardware limitado habra que truncar o usar tecnicas de compresion de KV cache.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base por si existen condiciones adicionales no reflejadas en este repositorio.
- El repositorio ocupa 46,5 GB, por lo que la descarga completa requiere espacio en disco considerable.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variantes iMatrix: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
