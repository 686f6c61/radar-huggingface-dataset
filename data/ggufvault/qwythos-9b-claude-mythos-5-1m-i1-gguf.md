# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF es un repositorio de cuantizaciones GGUF publicados por ggufvault a partir del modelo base empero-ai/Qwythos-9B-Claude-Mythos-5-1M, que a su vez deriva de la familia Qwen3.5-9B. El modelo es un transformer de aproximadamente 9.000 millones de parametros (8.953.803.264 en los metadatos del Hub, 9,41B segun la model card) con una ventana de contexto declarada de 1 millon de tokens, orientado a generacion de texto, razonamiento, llamadas a funciones y uso como agente.

La propuesta de este repositorio no es un modelo nuevo, sino una distribucion empaquetada en formato GGUF compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. ggufvault aplica cuantizaciones no lineales del perfil IQ4_NL e IQ4_XS calibradas con una matriz de importancia (imatrix) generada sobre un corpus hibrido de chat, tool calling, codigo y razonamiento matematico.

Es relevante porque permite ejecutar localmente un modelo de 9B con contexto muy largo y soporte declarado de tool calling y modo de razonamiento, en hardware de consumo, bajo licencia Apache 2.0. La ficha documenta asimismo las limitaciones: la model card solo declara ingles como idioma soportado, la etiqueta "uncensored" implica ausencia de filtros de seguridad, y no se publican resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (`Qwen3_5ForConditionalGeneration`), autorescalado/autorregresivo |
| Parametros totales | 8.953.803.264 (~8,95B) segun metadatos del Hub; 9,41B segun la model card |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 1.000.000 de tokens (declarada en el nombre y en la model card; no se detalla mecanismo de escalado) |
| Tipos de cuantizacion | GGUF en `IQ4_NL` e `IQ4_XS` (cuantizacion no lineal con proteccion de tensores `Q8_0` en embeddings/salida); los k-quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se distribuyen en un repo aparte |
| Idiomas soportados | Ingles (`en`) segun la model card; el resto de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 12,3 GB); el modelo base esta en pesos de transformers |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura Qwen3.5, responsable de la clase `Qwen3_5ForConditionalGeneration` que aparece en los metadatos del GGUF. Se trata de un transformer autoregresivo de unos 9B de parametros con una ventana de contexto declarada de 1M de tokens. La plantilla de chat embebida en el GGUF (`tokenizer.chat_template`) es ChatML y admite `--jinja`; incluye marcadores `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>` en la definicion de la plantilla, aunque la model card del repo cuantizado no detalla un modulo de vision operativo. El modelo declara un modo de razonamiento mediante etiquetas think en la plantilla y soporte de tool calling con un bloque `<tool_call>` en JSON.

El checkpoin base de empero-ai se etiqueta como resultado de un fine-tune completo (SFT) sobre Qwen/Qwen3.5-9B, orientado a razonamiento, uso de herramientas y contexto largo. No hay informacion disponible en esta ficha sobre numero de tokens de entrenamiento, composicion del dataset original, ni sobre el uso de RLHF o DPO. El proceso de cuantizacion de ggufvault si esta documentado: usa el corpus de calibracion `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y chain-of-thought), construido a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion) y un perfil de proteccion de tensores `sota_protect`.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla ChatML.
- Razonamiento explicito en modo thinking (etiquetas think) segun la plantilla incluida.
- Tool calling / function calling con esquema JSON en bloque `<tool_call>`, previa declaracion de herramientas en la seccion `# Tools` del mensaje de sistema.
- Uso como agente con razonamiento multi-paso, en la medida en que el soporte de tool calling y el modo de razonamiento lo permiten.
- Contexto declarado de hasta 1M de tokens para procesar documentos largos.
- Generacion de codigo y resolucion de problemas matematicos (la calibracion incluye GSM8K y codigo Python, aunque esto no implica garantias de rendimiento).
- Capacidad multilingue: solo ingles esta declarado; comportamiento en castellano no especificada.
- El tag del repositorio incluye `uncensored`, lo que indica que no se ha aplicado un filtrado de seguridad agresivo.

## Casos de uso

- Asistente de atencion al cliente local: el modelo puede gestionar conversaciones multi-turno en ingles con contexto muy largo (hasta 1M de tokens) y llamar a funciones de consulta de pedidos o base de conocimiento mediante el formato de tool calling documentado. Adecuado para despliegues on-premise donde no se puede enviar datos a la nube.
- Analisis de repositorios y documentos extensos: con la ventana declarada de 1M de tokens se puede cargar documentacion tecnica o ficheros de codigo completos en una sola pasada y pedir resumenes, preguntas concretas o refactorizaciones. Requiere confirmar en las pruebas que el contexto efectivo coincide con el declarado.
- Agente de automatizacion de tareas en local: combinando el modo thinking con tool calling se pueden construir bucles de razonamiento multi-paso sobre herramientas definidas por el usuario (lectura de archivos, llamadas HTTP, scripts) ejecutados con llama.cpp u Ollama.
- Generacion de codigo asistida en editores locales: integracion con LM Studio, Jan u Open WebUI para autocompletado y explicacion de codigo en estaciones sin conexion a servicios en la nube.
- Investigacion en modelos sin filtros: la etiqueta `uncensored` lo hace util en estudios sobre comportamiento de modelos, evaluacion de seguridad y comparativas de alineamiento, siempre con las cautelas de uso responsable.
- Prototipado de evaluacion de cuantizaciones: para investigadores interesados en el efecto de IQ4_NL frente a IQ4_XS, el repo permite comparar dos tecnicas no lineales sobre el mismo modelo base con una calibracion documentada.
- Chatbot offline en hardware de consumo: con ~6-7 GB de pesos en Q4, el modelo cabe en GPU de consumo de 8 GB o en RAM de portatiles modernos via llama.cpp, viable para asistentes personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo cuantizado solo detalla el corpus de calibracion y los parametros de cuantizacion, sin cifras de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: en IQ4_NL o IQ4_XS, alrededor de 5,5-6,5 GB para los pesos (aprox. 4,7 bits por parametro sobre 8,95B) mas overhead de KV cache. La KV cache es el factor dominante si se aprovecha el contexto largo: a 1M de tokens, el requisito crece a decenas o cientos de GB, no siendo viable en hardware de consumo sin reduccion de contexto.
- GPU recomendadas para contexto corto-medio (hasta 32K): RTX 4090 (24 GB), RTX 4080, RTX 5070 Ti o superiores; A6000 o L40S para despliegues de servidor; H100/A100 solo en escenarios de contexto masivo.
- Cabe en GPU de consumo con 8 GB (por ejemplo RTX 4060, RTX 3060 Ti) en cuantizacion Q4 con contexto moderado. Para contexto de 128K o superior se necesita hardware con 24 GB o mas, y para 1M de tokens, memoria mucho mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (compatibles por el formato GGUF y la plantilla Jinja); en servidor, `llama-server` de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF (este) | ~8,95B | 1M declarado | Apache 2.0 | GGUF en este repo; base en HF | Cuantizado IQ4_NL/IQ4_XS, fine-tune completo del base |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | ~8,95B | 1M declarado | Apache 2.0 | Pesos transformers en HF | Modelo base sin cuantizar; mayor precision pero mayor requisito de memoria |
| Qwen/Qwen3.5-9B | ~9B | No confirmado en esta informacion; 1M heredado segun linaje | Apache 2.0 (heredada) | Pesos en HF | Modelo original sobre el que se fine-tunea |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community License | HF | Alternativa con licencia no Apache; contexto mucho menor |

La comparativa se limita a los datos disponibles en esta informacion; no se dispone de resultados de benchmarks para ninguno de los modelos listados en este contexto.

## Limitaciones y advertencias

- Sesgos: no se documenta mitigacion de sesgos; al derivar de Qwen3.5 con un fine-tune y etiquetarse como `uncensored`, el modelo puede reproducir contenido sensible sin filtros.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, el riesgo no esta cuantificado; el modo thinking no garantiza veracidad.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado y puede degradarse.
- Contexto: la ventana de 1M de tokens esta declarada pero no hay evaluacion publicada de "needle in a haystack" ni de degradacion con longitudes extremas; ademas, el consumo de KV cache a esa escala lo hace inviable en hardware de consumo.
- Licencia Apache 2.0 permisiva para uso comercial, pero las obligaciones (aviso de cambios, atribucion) siguen aplicando.
- Los GGUF de cuantizacion corta (IQ4_NL, IQ4_XS) pueden degradar calidad frente al modelo base en tareas largas o de razonamiento; consultar el repo de k-quants si se necesita mayor fidelidad.
- No se detalla si el modulo de vision (marcadores `<|vision_start|>` y `<|image_pad|>` en la plantilla) es funcional en esta edicion; asumir que no sin verificacion adicional.
- No se publica informacion sobre procedencia exacta del fine-tune (datos SFT, filtros, evaluaciones); la model card es generica.

## Enlaces

- Repo GGUF cuantizado (este): https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Modelo base fine-tuneado: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo de k-quants estaticos de ggufvault: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
