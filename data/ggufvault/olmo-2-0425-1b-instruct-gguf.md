# ggufvault/OLMo-2-0425-1B-Instruct-GGUF

## Resumen
`ggufvault/OLMo-2-0425-1B-Instruct-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo instructivo `allenai/OLMo-2-0425-1B-Instruct`, desarrollado por AI2 (Allen Institute for AI) y convertido a GGUF por el usuario ggufvault. El modelo base tiene 1.484.916.736 parametros (1,48 B) y pertenece a la familia OLMo 2, disenada como una familia de modelos de lenguaje completamente abierta (datos, codigo y pesos). El problema que resuelve es el de ofrecer un modelo de 1,5 B de parametros con un ajuste instructivo orientado a conversacion, razonamiento y matematicas, desplegable en local.

El repositorio incluye cuatro cuantizaciones estaticas K-Quant generadas con `llama.cpp`: Q8_0 (1,58 GB), Q6_K (1,34 GB), Q5_K_M y Q4_K_M (1,11 GB). Esta disponible en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y la licencia Apache 2.0 permite uso comercial. Con solo 758 descargas y 1 me gusta en el momento de la consulta, es un paquete joven (creado el 24 de diciembre de 2026, actualizado el 29 de diciembre de 2026) dentro del ecosistema de pesos ligeros.

El contexto y la longitud de ventana no se especifican en la informacion disponible de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2); detalles de atencion no disponibles |
| Parametros totales | 1.484.916.736 (1,48 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos generados con llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada en metadatos; pesos alojados en GGUF) |

Otros datos del repositorio: tamano total del repositorio de 5,3 GB, pipeline `text-generation`, modelo base `allenai/OLMo-2-0425-1B-Instruct`, linaje ascendente `allenai/OLMo-2-0425-1B-RLVR1`, dataset declarado `allenai/RLVR-MATH`, plantilla de chat tipo Phi (`<|system|>`, `<|user|>`, `<|assistant|>`, tokens de parada `<|end|>` y `<|endoftext|>`).

| Fichero | Cuantizacion | Tamano | RAM/VRAM minima | Nota del autor |
|---|---|---|---|---|
| `OLMo-2-0425-1B-Instruct-Q8_0.gguf` | Q8_0 | 1,58 GB | ~2,2 GB | Maxima calidad GGUF |
| `OLMo-2-0425-1B-Instruct-Q6_K.gguf` | Q6_K | 1,34 GB | ~1,9 GB | Recomendada por el autor |
| `OLMo-2-0425-1B-Instruct-Q5_K_M.gguf` | Q5_K_M | No disponible | No disponible | No disponible |
| `OLMo-2-0425-1B-Instruct-Q4_K_M.gguf` | Q4_K_M | 1,11 GB | No disponible | Recomendada para descarga rapida |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de densenado de 1,48 B de parametros. Llama la atencion que la informacion disponible no detalla el numero de capas, cabezas, dimension de atencion ni la composicion del corpus de preentrenamiento de OLMo 2; la model card de este repositorio solo hereda el linaje (`OLMo-2-0425-1B` -> `OLMo-2-0425-1B-RLVR1` -> `OLMo-2-0425-1B-Instruct`). El dataset declarado en los metadatos del Hub es `allenai/RLVR-MATH`, lo que sugiere un paso de ajuste con aprendizaje por refuerzo verificable sobre matematicas; los detalles de como se aplico no estan disponibles.

La cuantizacion se realizo mediante conversion K-Quant estatica con `llama.cpp`, calibrada con el corpus `bartowski_v6` en version hibrida (chat + tool + codigo + Chain of Thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla Jinja2 de chat (formato Phi) esta embebida en el GGUF y es compatible con `--jinja`. El autor menciona ademas una variante aparte con iQuants ponderados (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, ...) en `ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF`.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla de chat Phi; ajustado como modelo instructivo.
- Razonamiento matemático, apoyado en el training RLVR sobre `allenai/RLVR-MATH` (el benchmark GSM8K del modelo base en la tabla de la model card es 68,3).
- Seguimiento de instrucciones formal (IFEval 70,1 en el modelo base).
- Comprension lectora y razonamiento de sentido comun (BBH, DROP, MMLU, TruthQA; ver tabla de benchmarks).
- Generacion de codigo no disponible de forma explicita: la model card no enumera una categoria de codigo, aunque la calibracion de cuantizacion incluye instrucciones de codigo Python.
- Capacidades multilingues limitadas al ingles segun metadatos (`language: en`).
- Soporte de tool calling no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso no documentadas.
- Modo pensamiento (etiquetas think): no disponible en la model card.
- Vision y audio: no disponibles.
- Despliegue local con `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistente conversacional local y sin conexión: un modelo de 1,48 B en Q4_K_M ocupa 1,11 GB y puede correr en un portatil moderno, sirviendo como bot de chat en ingles con privacidad total de datos.
- Ejemplos y pruebas de integracion en pipelines de LLM: al ser un GGUF de ~1 GB y con plantilla Phi embebida, es util para validar servidores Ollama/Open WebUI, cuantizaciones y configuraciones de `llama.cpp` antes de invertir en modelos mayores.
- Resolución de problemas matemáticos basicos y tutoring en ingles: el ajuste RLVR-MATH y los resultados GSM8K del modelo base (68,3) lo hacen adecuado para explicaciones paso a paso de ejercicios de primaria y secundaria.
- Clasificacion, extraccion de etiquetas y correccion de texto en ingles: con seguimiento de instrucciones solvente (IFEval 70,1 en el modelo base), puede usarse como clasificador de tickets o de comentarios con prompt fijo.
- Generacion asistida en entornos con restricciones de hardware (Raspberry Pi 5, mini-PC sin GPU, contenedores de 2 GB de RAM): la cuantizacion Q4_K_M cabe en memoria muy reducida y permite ejecutar `llama.cpp` en CPU.
- Prototipado educativo e investigacion reproducible sobre cuantizacion: al estar el modelo base bajo Apache 2.0 y publicarse las cuantizaciones con su corpus de calibracion, es un caso claro para estudiar el efecto de Q8_0 frente a Q4_K_M en evaluaciones como MMLU o GSM8K.
- Chat embebido en aplicaciones de escritorio en ingles (LM Studio, Jan): integracion directa en productos de escritorio que necesitan un asistente ligero sin API externa.

## Benchmarks y rendimiento
La model card reproduce los resultados del modelo base `allenai/OLMo-2-0425-1B-Instruct` (k-VR1) antes de cuantizar:

| Modelo | Average | AlpacaEval 2 LC | BBH | DROP | GSM8K | IFEval | MATH | MMLU | Safety | PopQA | TruthQA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OLMo 1B 0724 | 24,4 | 2,4 | 29,9 | 27,9 | 10,8 | 25,3 | 2,2 | 36,6 | 52,0 | 12,1 | 44,3 |
| SmolLM2 1.7B | 34,2 | 5,8 | 39,8 | 30,9 | 45,3 | 51,6 | 20,3 | 34,3 | 52,4 | 16,4 | 45,3 |
| Gemma 3 1B | 38,3 | 20,4 | 39,4 | 25,1 | 35,0 | 60,6 | 40,3 | 38,9 | 70,2 | 9,6 | 43,8 |
| Llama 3.1 1B | 39,3 | 10,1 | 40,2 | 32,2 | 45,4 | 54,0 | 21,6 | 46,7 | 87,2 | 13,8 | 41,5 |
| Qwen 2.5 1.5B | 41,7 | 7,4 | 45,8 | 13,4 | 66,2 | 44,2 | 40,6 | 59,7 | 77,6 | 15,5 | 46,5 |
| OLMo 2 1B SFT | 36,9 | 2,4 | 32,8 | 33,8 | 52,1 | 50,5 | 13,2 | 36,4 | 93,2 | 12,7 | 42,1 |
| OLMo 2 1B DPO | 40,6 | 9,5 | 33,0 | 34,5 | 59,0 | 67,1 | 14,1 | 39,9 | 89,9 | 12,3 | 46,4 |
| **OLMo 2 1B (base instructivo)** | **42,7** | **9,1** | **35,0** | **34,6** | **68,3** | **70,1** | **20,7** | **40,0** | **87,6** | **12,9** | **48,7** |

Importante: estas cifras corresponden al modelo base antes de la cuantizacion; el repositorio no publica mediciones especificas de cada archivo GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M).

## Requisitos de hardware
- VRAM/RAM estimada para inferencia segun la model card: ~2,2 GB para Q8_0 y ~1,9 GB para Q6_K; Q4_K_M ocupa 1,11 GB en disco y su RAM/VRAM minima no se detalla, pero cabe en un ordenador de 8 GB de RAM sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4090, A100, H100); para este tamano el cuello de botella no es la capacidad, sino la velocidad de memoria y el overhead.
- Cabe en GPU de consumo: si, en practicamente todas las GPU actuales del mercado, incluidas integradas de Apple Silicon y las iGPU de AMD/Intel.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; en el ecosistema Python, transformers con el modelo base; vLLM y TGI no estan documentados para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Average en la tabla) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo 2 1B (este modelo, via GGUF) | 1,48 B | No disponible | 42,7 (modelo base) | Apache 2.0 | Hugging Face (758 descargas) |
| SmolLM2 1.7B | No disponible en la fuente | No disponible | 34,2 | No disponible en la fuente | Hugging Face |
| Gemma 3 1B | No disponible en la fuente | No disponible | 38,3 | No disponible en la fuente | Hugging Face |
| Llama 3.1 1B | No disponible en la fuente | No disponible | 39,3 | No disponible en la fuente | Hugging Face |
| Qwen 2.5 1.5B | No disponible en la fuente | No disponible | 41,7 | No disponible en la fuente | Hugging Face |

En la media de la tabla de la model card, OLMo 2 1B obtiene 42,7 frente a 41,7 de Qwen 2.5 1.5B, 39,3 de Llama 3.1 1B, 38,3 de Gemma 3 1B y 34,2 de SmolLM2 1.7B. Las diferencias por tarea son muy marcadas: Qwen 2.5 1.5B destaca en MMLU (59,7 frente a 40,0) y BBH (45,8 frente a 35,0), mientras OLMo 2 1B lidera en IFEval (70,1), GSM8K (68,3), DROP (34,6) y Safety (87,6). La licencia y el contexto de los modelos comparados no estan detallados en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no hay analisis de sesgos publicado en la informacion disponible; el modelo solo esta evaluado en ingles.
- Riesgo de alucinacion: con 1,48 B de parametros y un MMLU de 40,0, el conocimiento factual es limitado; la model card no reporta tasas de alucinacion, pero debe tratarse como un riesgo esperable en tareas de conocimiento abierto. Los benchmarks PopQA (12,9) y TruthQA (48,7) son bajos.
- Limitacion de idioma: solo ingles (`language: en` en los metadatos); no hay soporte declarado para castellano ni para otros idiomas.
- Contexto: la longitud de ventana no se documenta en la informacion disponible; conviene verificarla en la configuracion de `llama.cpp` o en la model card del modelo base antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones de atribucion mas alla de lo estandar; sin embargo, el modelo base incluye el dataset `allenai/RLVR-MATH`, cuyas condiciones de uso no estan detalladas en la informacion disponible.
- En produccion: las cuantizaciones K-Quant introducen perdida de precision; la model card no publica evaluaciones por cuantizacion (Q4_K_M, Q5_K_M, Q6_K, Q8_0), por lo que conviene validar la tarea concreta antes de elegir el archivo.
- Soporte de tool calling y razonamiento multi-paso no confirmado; si el caso de uso depende de agentes o function calling, no lo asumas sin validacion.
- El repositorio es de terceros (ggufvault), no oficial de AI2; conviene contrastar con la conversion oficial o con el modelo base en safetensors si la exactitud es critica.
- No se han documentado mediciones de latencia, throughput ni de rendimiento de las cuantizaciones; no inventes cifras.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Linaje ascendente (RLVR1): https://huggingface.co/allenai/OLMo-2-0425-1B-RLVR1
- Variante con iQuants: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF
- Dataset declarado: https://huggingface.co/datasets/allenai/RLVR-MATH
- Fichero Q4_K_M: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF/resolve/main/OLMo-2-0425-1B-Instruct-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF/resolve/main/OLMo-2-0425-1B-Instruct-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF/resolve/main/OLMo-2-0425-1B-Instruct-Q6_K.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
