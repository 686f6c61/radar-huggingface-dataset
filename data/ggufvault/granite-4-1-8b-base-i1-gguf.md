# ggufvault/granite-4.1-8b-base-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo base `ibm-granite/granite-4.1-8b-base`, publicado por el usuario ggufvault bajo la edicion i1-GGUF con calibracion mediante matrices de importancia (imatrix). Incluye dos variantes de 4 bits no lineales, IQ4_NL e IQ4_XS, generadas con llama.cpp y listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

El modelo subyacente es un transformer causal de 8.380.551.168 parametros (8,38B) con arquitectura `GraniteForCausalLM` y una ventana de contexto maxima de 131.072 tokens. Es un modelo base, no instruido, por lo que su uso principal es la continuacion de texto y el ajuste fino posterior, no el dialogo directo.

Su relevancia practica radica en que comprime un modelo de 8,38B y 128K de contexto a ficheros de 4,81 GB (IQ4_XS) y 5,04 GB (IQ4_NL), lo que permite inferencia local en GPUs de consumo con 8-12 GB de VRAM. El repositorio tiene 1.701 descargas y 1 like, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`GraniteForCausalLM`), cuantizado a GGUF |
| Parametros totales | 8.380.551.168 (8,38B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw, 5,04 GB) e IQ4_XS (~4,25 bpw, 4,81 GB); calibracion imatrix con proteccion de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo; el modelo base se distribuye por separado) |

## Arquitectura y entrenamiento

El modelo original es un transformer decoder-only de tipo causal identificado como `GraniteForCausalLM`, con 8,38B de parametros y soporte de contexto de hasta 131.072 tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO; al tratarse de una variante base, no hay etapa de alineacion conversacional documentada.

La innovacion de este repositorio es la cuantizacion i1-GGUF con matrices de importancia (imatrix). Se calibro con el corpus `bartowski_v6` Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, llamadas a funciones, razonamiento matematico y codigo Python. El perfil de cuantizacion aplica proteccion de tensores (`sota_protect`, referencia `bartowski_v6`), manteniendo embeddings y tensores de salida en Q8_0. Segun la model card, IQ4_NL supera en calidad a Q4_K_S con un tamano similar.

## Capacidades

- Generacion de texto autoregresiva (modelo base, sin instrucciones ni modo chat nativo).
- Continuacion y finalizacion de texto en dominios generales y tecnicos.
- Ventana de contexto larga de hasta 131.072 tokens.
- Punto de partida para ajuste fino supervisado en tareas concretas (clasificacion, extraccion, resumen, codigo).
- Inferencia local con soporte de Jinja en llama.cpp/llama-server, lo que habilita plantillas de prompt y function calling si el modelo ajustado lo soporta.
- Capacidad multilingue: no documentada en la informacion disponible.
- No se documentan capacidades de vision, audio, ni modo de razonamiento explicito.

## Casos de uso

- Generacion de codigo asistida como punto de partida para ajuste fino: se parte del base con IQ4_XS y se aplica SFT sobre instrucciones de codigo propio; el modelo de 8,38B cabe en 8 GB de VRAM.
- Procesamiento de documentos largos en local: los 128K de contexto permiten analizar contratos, informes o expedientes completos de decenas de miles de tokens sin trocear.
- Base para clasificacion y etiquetado de texto: ajuste fino ligero con cabezal de clasificacion sobre el modelo cuantizado para despliegue en CPU o GPU de consumo.
- Prototipado offline en estaciones de trabajo sin conexion: el fichero IQ4_XS de 4,81 GB cabe en un portatil con 8 GB de RAM y se carga con Ollama o llama.cpp.
- Investigacion sobre cuantizacion: comparar IQ4_NL frente a K-Quants (Q4_K_M, Q4_K_S) en el mismo modelo base para medir perdida de perplejidad por bit.
- Generacion de datos sinteticos: usar el modelo base para producir continuaciones masivamente en servidor llama-server con contexto reducido a 8K-16K para maximizar el throughput.
- Evaluacion de infraestructura de inferencia: servir el GGUF mediante llama-server con API compatible con OpenAI (`--jinja`) y conectar Open WebUI o un cliente propio para pruebas de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni perplejidad para las variantes cuantizadas.

## Requisitos de hardware

- VRAM/RAM minima estimada en la model card: IQ4_NL ~6,1 GB; IQ4_XS ~5,9 GB (incluye headroom de cache KV).
- Regla indicada por el autor: elegir la cuantizacion mas alta cuyo tamano de fichero mas 1-2 GB de cache KV quepa en la VRAM de la GPU (o VRAM + RAM del sistema).
- GPU recomendadas: no especificadas en la informacion disponible; un modelo de 8,38B en 4 bits (4,8-5 GB) cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070/3080, RTX 4070/4080/4090), y en GPUs de datacenter como A100, H100, L40S.
- Cabe en GPU de consumo siempre que se reserven ~6 GB totales con contexto moderado; con contexto de 128K la cache KV crece y puede exceder los 8 GB de VRAM, exigiendo offload parcial.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve -hf ...:IQ4_XS -ngl 99 -fa auto`), Ollama (`ollama run hf.co/ggufvault/granite-4.1-8b-base-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap con `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-8b-base-i1-GGUF (este) | 8,38B | 131.072 | IQ4_NL, IQ4_XS (imatrix) | Apache 2.0 | Repo cuantizado, base no instruido |
| ggufvault/granite-4.1-8b-base-GGUF | 8,38B | 131.072 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Mismo autor, K-Quants estaticos |
| ibm-granite/granite-4.1-8b-base | 8,38B | 131.072 | Pesos completos (safetensors) | Apache 2.0 | Modelo base original |
| Otros modelos de 8B GGUF 4-bit | 7-9B | 8K-128K | IQ4/K-Quants | Variable | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base: no esta instruido ni alineado, por lo que no seguira instrucciones ni funcionara como asistente conversacional sin ajuste fino o plantilla adecuada.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el corpus de calibracion incluye datos mixtos que pueden introducir sesgos derivados del modelo base.
- Riesgo de alucinacion: presente en cualquier modelo generativo; no hay evaluacion publicada para estas cuantizaciones.
- Idiomas soportados: no documentados; no hay evidencia de rendimiento multilingue en la informacion disponible.
- La cuantizacion a 4 bits introduce perdida de calidad respecto al modelo en float; la model card afirma que IQ4_NL supera a Q4_K_S pero no aporta cifras de perplejidad.
- A contexto 128K, la cache KV puede consumir varios GB adicionales, lo que reduce el margen de VRAM y requiere offload a RAM.
- Al ser un repo de terceros (ggufvault, no IBM), la trazabilidad de la cuantizacion depende del proceso documentado por el autor; no hay verificacion independiente de calidad.
- Licencia Apache 2.0: permite uso comercial, con los requisitos habituales de atribucion y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-base-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Repositorio de K-Quants del mismo autor: https://huggingface.co/ggufvault/granite-4.1-8b-base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero IQ4_NL: https://huggingface.co/ggufvault/granite-4.1-8b-base-i1-GGUF/blob/main/granite-4.1-8b-base.i1-IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/ggufvault/granite-4.1-8b-base-i1-GGUF/blob/main/granite-4.1-8b-base.i1-IQ4_XS.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
