# ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF

## Resumen
AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF es una cuantizacion GGUF en formato IQ4_XS del modelo instructivo turco AlicanKiraz0-Bilge-9B-Instruct-BF16, realizada por el proyecto ggufvault mediante llama.cpp e imatrix. El modelo base procede de la linea BILGEM-AI/Bilge-9B-base, tiene 9.031 millones de parametros (9,03B) y emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 40.960 tokens.

El modelo esta orientado a generacion de texto conversacional en turco (codigo de idioma "tr") y su proposito es facilitar el despliegue local del modelo original en entornos sin GPUs de gran memoria, comprimiendolo a 5,49 GB con una cuantizacion no lineal de 4 bits (~4,25 bpw) que protege las matrices de salida y embeddings con Q8_0. Es relevante para desarrolladores que necesiten ejecutar un asistente turco de 9B en Ollama, llama.cpp, LM Studio o Jan con requisitos moderados de memoria (~6,7 GB minimos).

El repositorio publica una unica variante IQ4_XS; las cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformador decoder-only) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (imatrix, ~4,25 bpw), con tensores de salida y embeddings protegidos en Q8_0 |
| Idiomas soportados | turco (tr) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); base original en BF16/safetensors |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Qwen3ForCausalLM, un transformador causal de tipo decoder-only con 9,03B de parametros. La version cuantizada conserva la plantilla de chat ChatML del modelo instructivo original, con tokens de parada `<|im_end|>` y `<|im_start|>`. La cuantizacion IQ4_XS se genero con llama.cpp usando una matriz de importancia (imatrix) calibrada sobre el corpus "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multiturno, llamadas a herramientas, razonamiento matematico y codigo.

No se dispone de detalles sobre el dataset de preentrenamiento ni sobre el proceso de ajuste (RLHF, DPO o SFT) del modelo base, ya que la ficha corresponde a un derivado cuantizado. La model card cita unas cifras del modelo base (Instruct 69,55 % y Base 59,29 %) presentadas como imagen de referencia pre-cuantizacion, pero no especifica a que benchmark corresponden.

## Capacidades
- Generacion de texto conversacional en turco con plantilla ChatML.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON, documentado en la plantilla de prompt.
- Capacidad de razonamiento multiturno y encadenamiento de pasos, inferida del tag "conversational" y del corpus de calibracion que incluye CoT y GSM8K.
- Generacion y asistencia con codigo, respaldada por el dataset de calibracion de instrucciones de codigo Python.
- Contexto largo de hasta 40.960 tokens para conversaciones extensas o documentos largos.
- Compatibilidad con endpoints (tag endpoints_compatible) y plantilla Jinja2 lista para `--jinja` en llama.cpp.
- No se documentan capacidades de vision ni audio, ni un modo "thinking" explicito; las etiquetas think no aparecen en la informacion disponible.

## Casos de uso
- Atencion al cliente en turco: el modelo gestiona conversaciones multiturno con hasta 40.960 tokens de contexto, lo que permite mantener historiales largos y multiples sesiones en un mismo hilo.
- Asistente local offline para usuarios turcos: con 5,49 GB de GGUF se puede ejecutar en un portatil con ~6,7 GB de RAM/VRAM libre usando Ollama o LM Studio, sin conexion a la nube.
- Automatizacion de llamadas a herramientas: la plantilla incluye formato `<tool_call>` con JSON, lo que permite integrar el modelo en agentes que consultan APIs, bases de datos o servicios externos.
- Generacion de codigo y documentacion en turco: util en equipos que trabajan con documentacion o comentarios en turco y necesitan asistencia de codigo con contexto largo.
- Reescritura, resumen y traduccion de documentos turcos extensos: la ventana de 40.960 tokens permite procesar informes o normativas largas en un solo pase.
- Prototipado de chatbots especializados: al ser GGUF y compatible con Open WebUI y Jan, se puede desplegar rapidamente una interfaz web para pruebas internas con requisitos de hardware modestos.

## Benchmarks y rendimiento
La model card incluye una imagen de referencia del modelo base (Instruct 69,55 % · Base 59,29 %) sin identificar el benchmark ni el conjunto de evaluacion. No hay resultados numericos de benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Modelo | Figura citada | Benchmark | Notas |
|---|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-BF16 | 69,55 % | No especificado | Referencia pre-cuantizacion (imagen) |
| Bilge-9B-base | 59,29 % | No especificado | Referencia pre-cuantizacion (imagen) |

## Requisitos de hardware
- VRAM/RAM estimada para la unica cuantizacion publicada (IQ4_XS): minimo ~6,7 GB, con un archivo de 5,49 GB.
- Nombre de cuantizacion IQ4_XS (4 bits no lineal, ~4,25 bpw) con salida y embeddings en Q8_0, lo que anade algo de memoria respecto a un Q4_K_M estandar.
- Cabe en GPU de consumo: se puede ejecutar en tarjetas con 8 GB de VRAM o mas (por ejemplo RTX 3070/4060 Ti 8 GB) y en Apple Silicon con 16 GB de memoria unificada o superior.
- Para mayor throughput: GPUs profesionales como A10G, L4, A100 o H100, aunque el tamano no requiere estas para inferencia basica.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; no se menciona vLLM para este GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF (este) | 9,03B | 40.960 | turco | other | GGUF (IQ4_XS) | Hugging Face |
| AlicanKiraz0-Bilge-9B-Instruct-BF16 (base) | 9,03B | 40.960 | turco | other | BF16 / safetensors | Hugging Face |
| ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF | 9,03B | 40.960 | turco | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Las alternativas de mismo tamano o tarea fuera de esta familia (otros modelos turcos de ~9B) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias
- El modelo solo declara soporte para turco; su rendimiento en castellano u otros idiomas no esta documentado y no debe asumirse.
- La licencia es "other" sin texto de condiciones explicito en la ficha; es necesario consultar la licencia del modelo base antes de cualquier uso comercial.
- La cuantizacion IQ4_XS introduce perdida de precision frente al BF16 original; puede degradar tareas sensibles como matematicas o codigo.
- Como cualquier modelo de 9B, existe riesgo de alucinacion, especialmente en contextos largos de 40.960 tokens.
- Las cifras de benchmark citadas provienen de una imagen del modelo base y carecen de benchmark identificado; no son comparables directamente con resultados publicados de otros modelos.
- La model card del cuantizador no documenta el proceso de entrenamiento ni el ajuste del modelo base, por lo que no se conocen datos, sesgos ni composicion del dataset original.
- El repositorio solo publica la variante IQ4_XS; si se necesita mayor fidelidad, hay que acudir al repositorio de K-Quants o al BF16 base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF
- Archivo IQ4_XS: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF/blob/main/AlicanKiraz0-Bilge-9B-Instruct-BF16.i1-IQ4_XS.gguf
- Modelo base instructivo: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16
- Linea ascendente: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio de K-Quants: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
