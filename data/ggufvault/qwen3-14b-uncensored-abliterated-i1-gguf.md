# ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF

## Resumen

`ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF` es un repositorio de pesos cuantizados en formato GGUF generado por ggufvault a partir del modelo base `yyyy614/Qwen3-14B-uncensored-abliterated`, que a su vez deriva de la familia Qwen3-14B de Alibaba. La cuantizacion se ha realizado con `llama.cpp` empleando cuantizaciones no lineales `IQ4_NL` e `IQ4_XS` calibradas con un corpus híbrido de chat, tool calling, código y razonamiento matemático (`bartowski_v6`).

El modelo conserva la arquitectura `Qwen3ForCausalLM` del base, con 14.768.307.200 parametros (14,77 B) y una ventana de contexto maxima de 40.960 tokens. Su proposito es ofrecer una version local, ejecutable en CPU y GPU de gama consumer, del modelo Qwen3-14B con los filtros de seguridad de alineamiento eliminados mediante la tecnica de abliteration (proyeccion fuera de las direcciones de rechazo), lo que lo hace relevante para equipos que necesitan un modelo denso de 14 B sin censura para investigacion, evaluacion de seguridad o despliegue con requisitos de contenido personalizados.

La relevancia operativa inmediata es la combinacion de: formato GGUF compatible con Ollama, LM Studio, llama.cpp, Jan y Open WebUI; plantilla ChatML con soporte de tool calling y etiquetas think; y una cuantizacion de 4 bits que reduce la huella del modelo respecto a los pesos en bf16 (aproximadamente 29,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `Qwen3ForCausalLM` |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (cuantizacion no lineal iMatrix, con proteccion de tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (repo de 36,1 GB con multiples ficheros de cuantizacion) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3 (`Qwen3ForCausalLM`) con 14,77 B de parametros. Uso como base el modelo `yyyy614/Qwen3-14B-uncensored-abliterated`, derivado de Qwen3-14B de Alibaba. La variante abliterated modifica los pesos en bf16 del original aplicando ortogonalizacion sobre las direcciones de rechazo para reducir la propension del modelo a negarse a responder.

La cuantizacion ha sido realizada por ggufvault con `llama.cpp` en su perfil i1-GGUF (iMatrix). El proceso de calibracion empleo el corpus `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, combinando conversaciones multi-turno, llamadas a herramientas, razonamiento matemático y código en Python. La calibracion se ejecuto con los parametros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Los tensores de salida y embeddings del modelo se mantienen en Q8_0 como proteccion frente a la degradacion tipica de las cuantizaciones de 4 bits.

No se han publicado detalles en la model card sobre el numero total de tokens de entrenamiento del modelo base, ni sobre si se aplico RLHF, DPO, SFT u otras fases de post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general conversacional en un formato ChatML compatible con Qwen y con soporte de etiquetas think para cadenas de pensamiento.
- Llamada a herramientas marcada con vocabulario XML: llamada `tool_call` dentro de contenido asistente con objeto JSON indicando funcion y argumentos; la plantilla definida en el GGUF gestiona conversaciones multi-step con `tool_response`.
- Razonamiento de varios pasos orientado a agentes: la plantilla soporta multiples llamadas a herramientas consecutivas dentro de la misma conversacion.
- Generacion de codigo en varios lenguajes, reforzada por la inclusion de `iamtarun/python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Razonamiento matemático, apoyado en `openai/gsm8k` durante la calibracion.
- Ventana de contexto de 40.960 tokens para tareas que requieran mantener documentos largos o historiales extensos en memoria.
- Al no ser cuantizado con la tecnica de clipping agresivo (IQ4_NL/IQ4_XS preserva tensores sensibles via Q8_0), mantiene estabilidad de generacion en la mayoria de los casos de uso.
- El modelo conserva la plantilla Jinja2 completa del base, lo que incluye el manejo de mensajes con `reasoning_content`, aunque el vocabulario especifico de think esta definido en la plantilla.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo, al no rechazar prompts considerados sensibles por seguridad, es util para generar datasets adversarios o evaluar la robustez de filtros de produccion en una organizacion. Debe ejecutarse aislado, unicamente sobre prompts autorizados y con revision humana de las salidas antes de cualquier uso.
- Asistentes conversacionales locales con requisitos de contenido personalizados: en despliegues on-premise donde la politica de contenido la controla la organizacion y no un proveedor SaaS, el modelo ofrece contexto de 40.960 tokens y formato ChatML estandar, integrable con Open WebUI.
- Generacion de codigo asistida en local: la cuantizacion IQ4_XS (~8-9 GB en disco) permite ejecutar el modelo en una GPU consumer con 12-16 GB de VRAM mediante llama.cpp u Ollama; es util para tareas de autocompletado o generacion de fragmentos con explicacion del codigo generado.
- Pipelines de razonamiento multi-paso con tool calling: la plantilla ChatML + XML de herramientas permite construir agentes que ejecuten funciones externas (consulta a APIs, calculadora, ejecucion de codigo) en entornos cerrados.
- Resolucion de problemas matematicos guiados: el refuerzo por GSM8K en la calibracion y la ventana de contexto larga permiten tareas de resolver problemas paso a paso y explicar el resultado, validas para prototipos de tutoria automatica.
- Despliegue en estaciones de trabajo sin GPU: dado que GGUF puede correr en CPU con llama.cpp, es viable ejecutar el modelo en maquinas con 32-64 GB de RAM en cuantizacion IQ4_XS con rendimiento moderado para tareas no interactivas.
- Evaluacion previa de modelos abliterated antes de integrarlos en stacks propietarios: usar este repo como banco de pruebas para medir tasas de rechazo, alucinacion y comportamiento en dominios especificos frente al Qwen3-14B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card del repositorio no incluye tablas con MMLU, HumanEval, GSM8K ni ninguna otra evaluacion del modelo cuantizado ni del base abliterated. Tampoco se declaran metricas de perplexidad tras la cuantizacion (por ejemplo, comparativa IQ4_NL frente a Q4_K_M o bf16). Se recomienda medir el comportamiento real en la propia tarea antes de integrarlo en produccion, ya que la combinacion abliteration + cuantizacion de 4 bits introduce degradacion adicional no cuantificada.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: aproximadamente 8-9 GB de pesos mas KV cache; con 40.960 tokens de contexto y un lote pequeño la KV cache puede anadir varios GB adicionales, por lo que en la practica se recomienda al menos 12-16 GB de VRAM para contexto completo.
- VRAM estimada para IQ4_NL: ligeramente superior al IQ4_XS (aproximadamente 9-10 GB de pesos), mismo rango practico de 12-16 GB con contexto largo.
- En cuantizaciones mas agresivas no disponibles en este repo (Q4_K_M o Q3_K_M) la huella puede bajar a 9-10 GB y 7-8 GB respectivamente; referencia para planificar en GPUs de 8 GB.
- GPUs recomendadas: RTX 4080/4090, RTX 5070/5080, A10, L4, A40, A100 o H100 para despliegues con mucho trafico y contexto largo.
- Cabe en GPU consumer: sí en RTX 4070 Ti Super o superiores con 16 GB; en GPUs de 12 GB funciona limitando el contexto a 8K-16K tokens o usando offload parcial a RAM.
- Opciones de despliegue: llama.cpp (binario o servidor), Ollama, LM Studio, Jan, Open WebUI y cualquier stack compatible con GGUF; los tags del repositorio incluyen `llama.cpp`, `ollama` y `lmstudio`, y los ficheros se han generado en formato compatible con `--jinja`.
- Throughput y latencia estimados: no disponibles (no se aportan mediciones). Como referencia estructural, un modelo denso de 14 B en IQ4_XS rinde del orden de 30-60 tokens/s en una RTX 4090 y de 5-15 tokens/s en CPU moderna con AVX2, pero estos valores dependen del motor y no estan verificados para este repo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| `ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF` | 14,77 B | 40.960 | Denso, cuantizado IQ4 | other | iMatrix, calibracion bartowski_v6, abliterated |
| `ggufvault/Qwen3-14B-uncensored-abliterated-GGUF` | 14,77 B | 40.960 | Denso, cuantizado Q_K (Q8_0/Q6_K/Q5_K_M/Q4_K_M) | other | Mismo base, cuantizaciones estaticas K-quants |
| `yyyy614/Qwen3-14B-uncensored-abliterated` | 14,77 B | 40.960 (segun base Qwen3-14B) | Denso bf16 | other | Base sin cuantizar del que deriva este repo |
| `Qwen/Qwen3-14B` (original) | 14,8 B aproximadamente | 40.960 | Denso | Apache 2.0 (segun el modelo original) | Modelo sin abliteration, con alineamiento de seguridad activo |

La comparativa con otros modelos de la misma categoria (14 B densos) no puede realizarse con datos de rendimiento porque no hay benchmarks publicados en la informacion disponible. La diferencia verificable frente al Qwen3-14B original es la eliminacion del alignment de rechazo y la cuantizacion a 4 bits; frente a la version de K-quants de ggufvault, la IQ proporciona mejor preservacion de tensores sensibles (embeddings y salida en Q8_0) a coste de un procesado ligeramente mayor.

## Limitaciones y advertencias

- Sesgo y contenido: el proceso de abliteration reduce los mecanismos de rechazo del modelo, por lo que puede generar contenido dañino, ilegal o sensible sin friccion. Su uso en productos de cara al usuario final requiere una capa adicional de filtrado propio.
- Riesgo de alucinacion: no hay mediciones publicadas tras la cuantizacion; el modelo base Qwen3-14B es propenso a generar explicaciones plausibles pero incorrectas cuando se le pide informacion factual, y la abliteration no lo mitiga.
- Degradacion por cuantizacion: IQ4_NL e IQ4_XS a 4 bits pueden introducir errores de generacion en tareas sensibles como codigo con sintaxis estricta o matematica; conviene validar con eval propia.
- Licencia: `other` — no queda explicitamente detallado en la model card que el uso comercial este permitido ni bajo que condiciones. Antes de produccion conviene consultar la licencia del base Qwen3-14B original y del modelo `yyyy614/Qwen3-14B-uncensored-abliterated`.
- Idiomas: no se ha publicado ningun campo `languages` en los metadatos del repo; no se garantiza cobertura multilingue fuera de ingles y chino (idiomas habituales de la familia Qwen3).
- Plantilla prompt: aunque la model card muestra una plantilla ChatML compatible con tool calling, la salida de las llamadas depende del runtime; con `--jinja` en llama.cpp funciona como en el base, pero en otros frontends puede requerir la plantilla proporcionada explicitamente.
- Contexto: 40.960 tokens es el maximo de la arquitectura, pero a 4 bits de cuantizacion y contexto muy largo la calidad degrada; para tareas que requieran contexto realmente largo conviene usar IQ4_NL o una K-quant superior.
- No se ha documentado el proceso exacto de abliteration aplicado por `yyyy614` (que capa, que metodo, que dataset de calibracion), lo que limita la reproducibilidad de la evaluacion del comportamiento resultante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Repositorio de cuantizaciones K-quant separado: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
