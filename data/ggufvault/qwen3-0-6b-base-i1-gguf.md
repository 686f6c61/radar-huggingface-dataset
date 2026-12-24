# ggufvault/Qwen3-0.6B-Base-i1-GGUF

## Resumen
`ggufvault/Qwen3-0.6B-Base-i1-GGUF` es un repositorio de pesos cuantizados en formato GGUF derivados de `Qwen/Qwen3-0.6B-Base`, un modelo de lenguaje causal de 596 millones de parametros (596.049.920 segun los metadatos del Hub) desarrollado por el equipo Qwen (Alibaba). El problema que resuelve es el de disponer de una version compacta y lista para ejecucion local del modelo base, cuantizada con el metodo `IQ4_XS` de llama.cpp y una matriz de importancia (`imatrix`) calibrada con un corpus mixto de chat, tool calling, codigo y razonamiento (CoT).

La arquitectura es `Qwen3ForCausalLM`, un transformer causal con una ventana maxima de contexto de 32.768 tokens. Al tratarse de una cuantizacion y no de un modelo nuevo, las innovaciones de entrenamiento (datos, RLHF/DPO, mezcla del corpus) no se documentan en la model card del repositorio y deben consultarse en el modelo base original.

Su relevancia practica reside en el despliegue: el repositorio ocupa 0,4 GB y los ficheros GGUF son compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite ejecutar inferencia en CPU o en GPU de consumo. La licencia Apache 2.0 facilita el uso comercial y la redistribucion. Es una cuantizacion estatica de un modelo base con 0 descargas y 0 likes en el momento de la consulta, creada el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 596.049.920 (596M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS (cuantizacion no lineal compacta con proteccion de tensores de entrada/salida en Q8_0); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se ofrecen en el repo hermano ggufvault/Qwen3-0.6B-Base-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso de 596 millones de parametros con identificador de arquitectura `Qwen3ForCausalLM` y soporte de contexto de 32.768 tokens. El repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si se aplicaron fases de RLHF o DPO; esos datos corresponden al modelo original `Qwen/Qwen3-0.6B-Base`.

La innovacion tecnica de este repositorio esta en el proceso de cuantizacion: se emplean cuantizaciones no lineales `IQ*` (`IQ4_XS`) generadas con llama.cpp, con proteccion de tensores de salida y embeddings en `Q8_0` y un perfil tensor-protegido (`kaggle_27b_q8`) referenciado a la matriz de importancia de bartowski v6. La calibracion usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multirrondo, function/tool calling, matematicas con cadena de pensamiento y fragmentos de codigo.

La plantilla de chat incluida en el GGUF es ChatML (estilo Qwen / preparada para etiquetas think), con 4.116 caracteres, compatible con `--jinja`, y tokens de parada/EOS `<|im_end|>` y `<|im_start|>`. Se incluye ademas una seccion especifica para tool calling con etiquetas XML `<tools>` y `<tool_call>`.

## Capacidades
- Generacion de texto autoregresiva en el dominio del modelo base Qwen3-0.6B-Base.
- Razonamiento con cadena de pensamiento y etiquetas think en la plantilla ChatML (la model card la describe como "thinking-ready" y conserva el campo `reasoning_content`).
- Soporte de tool calling / function calling mediante bloques `<tools>` y `<tool_call>` con argumentos en JSON.
- Conversaciones multirrondo con contexto restringido a 32.768 tokens.
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Integracion en transformers (el repo declara la libreria `transformers` y la etiqueta `endpoints_compatible`).
- Orientacion del ajuste de cuantizacion hacia codigo, matematicas tipo GSM8K y chat; no se documentan capacidades de vision, audio ni agentes multimodales.

## Casos de uso
- Inferencia en CPU y equipos sin GPU: con un repo de 0,4 GB y cuantizacion IQ4_XS, el modelo cabe en memoria RAM convencional y permite pruebas de generacion de texto offline con llama.cpp o Ollama.
- Prototipado de chat conversacional multirrondo: la plantilla ChatML con tokens `<|im_start|>`/`<|im_end|>` permite levantar un asistente local en Open WebUI con historial de conversacion dentro de la ventana de 32K tokens.
- Evaluacion comparativa de cuantizaciones: al existir un repo hermano con Q8_0, Q6_K, Q5_K_M y Q4_K_M, el IQ4_XS sirve para medir la perdida de calidad frente a K-quants estaticos sobre un mismo modelo base.
- Pruebas de function calling en local: la plantilla con `<tools>` y `<tool_call>` permite validar flujos de llamada a herramientas en entornos de desarrollo antes de migrar a un modelo mayor.
- Generacion asistida de codigo y tareas de matematicas basicas: el corpus de calibracion prioriza codigo Python y GSM8K, lo que hace del cuantizado una opcion razonable para autocompletado y ejercicios aritmeticos en local.
- Despliegue en contenedores sin acceso a red: los ficheros GGUF se empaquetan con el binario de llama.cpp para entornos aislados o clientes sin GPU.
- Uso como modelo destilado/teacher de bajo coste en pipelines de etiquetado masivo offline, aprovechando su reduccion de tamano y la licencia Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo detalla el corpus de calibracion (`bartowski_v6` con OpenHermes-2.5, GSM8K y Python code instructions), sin cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros cuantizados.

## Requisitos de hardware
- VRAM/RAM estimada en inferencia: con IQ4_XS y 596M de parametros, el modelo ronda los 0,4 GB de fichero; con overhead de contexto de 32K tokens se recomienda reservar entre 1 y 2 GB de RAM/VRAM dependiendo del backend.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM es suficiente; se mencionan GTX 1060, RTX 3060, RTX 4090, A100 o H100 como opciones sobradas para lo que el modelo necesita.
- Cabe en GPU de consumo, incluso integradas (la mayoria de iGPU modernas con >= 2 GB asignados).
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con la plantilla Jinja embebida y lista para `--jinja`. El repo se etiqueta como `endpoints_compatible` para transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 596M con cuantizacion 4 bits, se espera generacion en tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| ggufvault/Qwen3-0.6B-Base-i1-GGUF (este) | 596M | 32K | IQ4_XS (imatrix) | Apache 2.0 | Disponible |
| ggufvault/Qwen3-0.6B-Base-GGUF | 596M | 32K | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Disponible (repo hermano) |
| Qwen/Qwen3-0.6B-Base | 596M | 32K | safetensors (original) | Apache 2.0 | Disponible |
| Otros cuantizados GGUF de Qwen3-0.6B-Base | 596M | 32K | no disponible | Apache 2.0 | No verificado en esta ficha |

## Limitaciones y advertencias
- Es un modelo base: la model card lo etiqueta como `base` y prepara la plantilla para chat, pero el comportamiento conversacional y de tool calling puede ser debil en un modelo base de solo 596M sin instruccion afinada.
- Riesgo de alucinacion razonablemente alto dado el tamano de 596M; no se han publicado evaluaciones que lo acoten.
- Idiomas soportados no documentados; al ser un modelo base con 0 descargas y 0 likes, no hay informacion empirica publica sobre multilingue.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al safetensors original; comparense resultados antes de usar en tareas sensibles.
- La matriz de importancia se ha calibrado con un corpus concreto (chat, codigo, GSM8K); la calidad puede degradar en dominios fuera de esa mezcla.
- La plantilla ChatML incluye etiquetas think y campos `reasoning_content`; algunos backends pueden no interpretarlas sin `--jinja` o version reciente de llama.cpp.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero exige mantener avisos de licencia y atribucion al modelo base Qwen3-0.6B-Base.
- Es una cuantizacion recien publicada (24 de diciembre de 2026) sin validacion comunitaria ni descargas; no hay garantia de calidad frente a cuantizaciones mas contrastadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-0.6B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repo hermano con K-quants estaticos: https://huggingface.co/ggufvault/Qwen3-0.6B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
