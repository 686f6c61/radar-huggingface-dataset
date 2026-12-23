# ggufvault/LFM2.5-2.6B-i1-GGUF

## Resumen

LFM2.5-2.6B-i1-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 2,70 mil millones de parametros orientado a despliegue en el borde (edge) y en entornos locales, con una ventana de contexto de 131.072 tokens y soporte para ocho idiomas (arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano).

Esta publicacion concreta no es un modelo entrenado desde cero, sino una derivacion cuantizada con el metodo i1-GGUF de ggufvault, que emplea cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y una matriz de importancia (imatrix) calibrada sobre un corpus hibrido de chat, tool calling, codigo y razonamiento. El objetivo es reducir el peso del modelo a unos pocos gigabytes manteniendo la calidad, de modo que pueda ejecutarse en GPU de consumo, portatiles y dispositivos con recursos limitados mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

Su relevancia actual radica en que combina un tamano pequeno (2,70B) con capacidades de tool calling, razonamiento multi-paso y contexto largo, lo que lo hace adecuado para agentes locales y aplicaciones conversacionales en produccion con costes de inferencia muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal, familia LFM2 de LiquidAI) |
| Parametros totales | 2.697.198.592 (2,70B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con imatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2.5-2.6B, de la familia LFM2 de LiquidAI, con arquitectura Lfm2ForCausalLM y 2,70B de parametros. La model card de esta publicacion no detalla la composicion del dataset de preentrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui, por lo que se consideran no disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se usan cuantizaciones no lineales IQ con proteccion de tensores de salida y embeddings en Q8_0, y una matriz de importancia calibrada con el corpus bartowski_v6 Hybrid (chat + tool + codigo + CoT). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con un perfil de proteccion de tensores denominado sota_protect. La plantilla de chat es ChatML (compatible con Qwen y con etiquetas think), extraida de LiquidAI/LFM2.5-2.6B, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y matematicas: el modelo base reporta 51,87 en AIME25, lo que indica capacidad de resolucion de problemas matematicos competitivos.
- Generacion de codigo: 59,41 en LiveCodeBench v6 en el modelo base.
- Tool calling y function calling: soporte explicito en la plantilla de chat con bloques `<tool_call>` y seccion `# Tools` en el mensaje de sistema; benchmarks BFCLv4 (56,88) y ToolSandbox (77,83).
- Agentes y razonamiento multi-paso: evaluado en Claw-Eval (62,85 de media en ingles), PinchBench (68,22) y BrowseComp+ (26,89).
- Seguimiento de instrucciones: IFBench (59,17), Multi-IF (80,07) e IFStruct (85,49) en el modelo base.
- Capacidades multilingues en ocho idiomas: arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano.
- Modo de razonamiento con etiquetas think, segun la plantilla de chat incluida en el GGUF (parametro `preserve_thinking`).
- Compatibilidad con endpoints y despliegue local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en portatil: con cuantizacion IQ4_XS o IQ3_M el modelo ocupa pocos gigabytes y puede ejecutarse en CPU o en GPU integrada mediante Ollama, gestionando conversaciones multi-turno con contexto amplio.
- Agente de automatizacion con tool calling: la plantilla ChatML con bloque `<tool_call>` y los resultados de BFCLv4 y ToolSandbox permiten integrarlo en flujos que invocan APIs, bases de datos o funciones del sistema en varios pasos.
- Generacion de codigo en entornos sin conexion: el modelo base obtiene 59,41 en LiveCodeBench v6, por lo que es util para autocompletado, explicacion y refactorizacion de codigo en IDE locales sin depender de la nube.
- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener historiales largos de conversacion y documentos de referencia en el mismo prompt, con coste de inferencia bajo.
- Procesamiento de documentos extensos en el borde: resumen, extraccion de entidades y preguntas y respuestas sobre contratos o informes de decenas de miles de tokens en dispositivos con recursos limitados.
- Evaluacion y prototipado de agentes: gracias a los benchmarks de agentes publicados por LiquidAI (Claw-Eval, PinchBench, BrowseComp+), sirve como modelo de referencia economico para comparar pipelines de agentes antes de escalar a modelos mayores.
- Soporte multilingue en mercados locales: cobertura de arabe, hindi, indonesio, chino, frances, aleman e italiano, adecuada para aplicaciones de traduccion o asistencia en esos idiomas.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base LiquidAI/LFM2.5-2.6B antes de la cuantizacion, copiados de su model card. No se han publicado resultados de benchmarks especificos para las cuantizaciones i1-GGUF en la informacion disponible.

| Benchmark | LFM2.5-2.6B (2,6B) | gemma-4-E2B-it (5,1B) | gemma-4-E4B-it (8B) | Qwen3.5-4B (4,7B) | Qwen3.5-9B (9,7B) |
|---|---:|---:|---:|---:|---:|
| AA-Omni-Public Index | -29,50 | -74,47 | -49,03 | -54,30 | -50,43 |
| AA-Omni-Public Acc | 8,13 | 6,37 | 8,33 | 17,63 | 21,30 |
| AA-Omni-Public Non-hallu | 59,04 | 13,67 | 37,42 | 12,66 | 8,84 |
| AIME25 | 51,87 | 26,33 | 34,27 | 49,33 | 56,07 |
| LiveCodeBench v6 | 59,41 | 54,92 | 63,77 | 60,85 | 69,86 |
| IFBench | 59,17 | 34,08 | 39,24 | 48,40 | 56,47 |
| Multi-IF | 80,07 | 69,44 | 77,35 | 55,67 | 62,55 |
| IFStruct | 85,49 | 64,85 | 76,65 | 36,25 | 78,50 |
| BFCLv4 | 56,88 | 36,98 | 46,39 | 50,56 | 60,13 |
| ToolSandbox | 77,83 | 52,40 | 65,00 | 75,55 | 76,44 |
| tau3-Bench Banking | 5,67 | 3,35 | 4,12 | 5,45 | 5,15 |
| Claw-Eval average (EN) | 62,85 | 53,14 | 58,02 | 62,28 | 66,53 |
| PinchBench | 68,22 | 44,24 | 55,09 | 71,26 | 71,45 |
| BrowseComp+ (OpenClaw) | 26,89 | 8,31 | 15,90 | 24,46 | 27,23 |

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_XS o IQ4_NL el peso ronda los 1,5-1,8 GB, mas la cache KV; con IQ3_M baja de 1,5 GB. Con contexto de 131.072 tokens la cache KV puede superar con holgura el peso del modelo, por lo que conviene limitar el contexto segun la VRAM disponible.
- GPU recomendadas: cualquier GPU de consumo con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para cuantizaciones IQ4 con contexto moderado; para contexto completo de 128K se recomienda una GPU de 24 GB o superior (RTX 4090, A10, L40S).
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas para cuantizaciones IQ3_M e IQ4_XS con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja compatible con `--jinja`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-2.6B (i1-GGUF) | 2,70B | 131.072 | other | GGUF en Hugging Face |
| gemma-4-E2B-it | 5,1B | no disponible | no disponible | no disponible |
| gemma-4-E4B-it | 8B | no disponible | no disponible | no disponible |
| Qwen3.5-4B | 4,7B | no disponible | no disponible | no disponible |
| Qwen3.5-9B | 9,7B | no disponible | no disponible | no disponible |

En rendimiento, LFM2.5-2.6B supera a gemma-4-E2B-it y gemma-4-E4B-it en AIME25, IFBench, Multi-IF, IFStruct, BFCLv4, ToolSandbox, Claw-Eval y BrowseComp+, y queda por debajo de Qwen3.5-9B en la mayoria de pruebas. Frente a Qwen3.5-4B, LFM2.5-2.6B es mejor en Multi-IF, IFStruct, BFCLv4, ToolSandbox, Claw-Eval y BrowseComp+, y peor en AIME25, LiveCodeBench v6, IFBench y PinchBench. Los datos de contexto, licencia y disponibilidad de los modelos comparados no estan en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ3_M e IQ4_XS introduce perdida de calidad respecto al modelo base; los benchmarks mostrados corresponden al modelo sin cuantizar y no garantizan el mismo rendimiento tras la cuantizacion.
- Riesgo de aluhcinacion: el indice AA-Omni-Public Non-hallu del modelo base es 59,04, lo que indica que una parte significativa de las respuestas puede contener contenido no fiel; conviene validar en produccion.
- La licencia es "other" y no se detallan los terminos en la informacion disponible; es necesario revisar la licencia del modelo base LiquidAI/LFM2.5-2.6B antes de cualquier uso comercial.
- El contexto de 131.072 tokens es nominal; el rendimiento en contextos muy largos puede degradarse y la cache KV consume VRAM adicional.
- La cobertura multilingue se limita a los ocho idiomas declarados; no hay datos de calidad por idioma.
- El modelo esta orientado a texto; no se declaran capacidades de vision ni audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad de las cuantizaciones publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-2.6B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- K-quants estaticos: https://huggingface.co/ggufvault/LFM2.5-2.6B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
