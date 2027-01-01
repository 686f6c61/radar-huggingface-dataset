# ggufvault/TwIL-8B-GGUF

## Resumen
TwIL-8B-GGUF es la version cuantizada en formato GGUF del modelo TwIL-8B, desarrollado originalmente por webAI-Official y empaquetado por ggufvault para su despliegue local. El modelo base parte de la linea Granite 4.2 de IBM (arquitectura GraniteForCausalLM) y presenta 8.791.592.960 parametros, con una ventana de contexto maxima de 131.072 tokens. Su enfoque principal combina razonamiento, matematicas, generacion de codigo y seguimiento de instrucciones, con soporte de tool calling y modo de razonamiento configurable.

El repositorio ofrece cuantizaciones estaticas K-Quant generadas con llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para ejecutarse en motores como Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La cuantizacion Q4_K_M es la opcion destacada del repo, que ocupa 5,7 GB en total. Esta ficha es relevante para desarrolladores que buscan un modelo de ~8,8B con razonamiento y tool calling ejecutable en hardware de consumo, sin depender de infraestructura en la nube.

La model card indica que el modelo base fue afinado con aprendizaje por refuerzo (GRPO) y que hereda la plantilla de chat ChatML con soporte de razonamiento. No se incluyen cifras numericas de benchmarks en el texto disponible: solo se referencia una imagen externa en el repositorio del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer denso) |
| Parametros totales | 8.791.592.960 (~8,79B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

Otros datos de interes: el repositorio ocupa 5,7 GB, la plantilla de chat ChatML (Qwen / Thinking-Ready) esta embebida en `tokenizer.chat_template` (9.013 caracteres), los tokens de parada son `<|im_end|>` y `<|im_start|>`, y los valores de muestreo por defecto son `temperature=1.0` y `top_p=0.95`.

## Arquitectura y entrenamiento
El modelo base es un transformer denso de la familia Granite 4.2 (IBM), con 8,79B de parametros y ventana de 128K tokens. La model card de la cuantizacion no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si indica que el afinamiento incluyo aprendizaje por refuerzo mediante GRPO, orientado a razonamiento, matematicas y seguimiento de instrucciones. La plantilla de chat admite etiquetas think y parametros como `enable_thinking`, `low_effort` y `reasoning_effort`.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant e imatrix. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, unos 20.480 tokens de calibracion.

## Capacidades
- Generacion de texto y seguimiento de instrucciones en conversaciones multi-turno.
- Razonamiento con modo thinking configurable (etiquetas think) y control de esfuerzo via `reasoning_effort` o `low_effort`.
- Matematicas: el modelo base se evalua en benchmarks de matematicas y fue afinado con GRPO sobre tareas de razonamiento.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de Python y el modelo esta etiquetado con capacidades de codigo.
- Tool calling / function calling: plantilla de chat con bloque `<tools>` y respuesta `<tool_call>` con argumentos JSON.
- Uso en agentes y razonamiento multi-paso, gracias a la ventana de 131.072 tokens y al formato de tool calling.
- Multilingue: limitado a ingles (tag `en`). No se declaran capacidades multilingues.
- Modo conversacional con plantilla ChatML embebida en el GGUF.
- Compatible con endpoints y con flujos de trabajo de Ollama, LM Studio y llama.cpp.

## Casos de uso
- Asistente de codigo local: con 8,79B y cuantizacion Q4_K_M cabe en una GPU de consumo; el modelo puede completar funciones, explicar codigo y depurar errores dentro de un IDE o plugin que use llama.cpp como backend.
- Agentes con tool calling: la plantilla ChatML con `<tools>` y `<tool_call>` permite conectar busquedas, APIs internas o ejecucion de comandos en un pipeline de agentes multi-paso sin salir de la maquina.
- Razonamiento matematico asistido: el modo thinking configurable permite resolver problemas paso a paso en entornos educativos o de analisis tecnico, ajustando `reasoning_effort` para controlar la longitud de la cadena de razonamiento.
- Atencion al cliente automatizada en ingles: con 131.072 tokens de contexto se pueden mantener conversaciones largas con historial extenso y documentos de soporte insertados en el prompt.
- Procesamiento de documentacion tecnica: resumen y preguntas y respuestas sobre manuales, especificaciones o codigo extenso aprovechando la ventana de 128K tokens en un entorno local.
- Despliegue en portatil o workstation sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecucion en CPU con llama.cpp u Ollama, util para prototipado y pruebas de concepto con datos sensibles que no deben salir del equipo.
- Integracion en pipelines de CI/CD: generar documentacion, revisar diffs o producir pruebas unitarias via llamadas locales a un endpoint compatible con la API de Ollama o llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card del repositorio GGUF referencia una imagen de benchmarks en el repositorio del modelo base (`webAI-Official/TwIL-8B/benchmarks.png`) que compara con Qwen3.5-9B, Gemma 4 12B y Gemma 4 31B en matematicas, conocimiento, seguimiento de instrucciones y codigo, pero los valores concretos no aparecen en el texto proporcionado.

## Requisitos de hardware
- VRAM estimada para Q4_K_M: aproximadamente 5-6 GB (el repo completo pesa 5,7 GB); Q5_K_M y Q6_K suben a unos 6-7 GB; Q8_0 ronda los 9-10 GB.
- GPU recomendadas para Q4_K_M: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10G; para Q8_0, GPU con 12 GB o mas (RTX 3090, RTX 4090, L4, A100 si se busca maxima holgura).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M (con margen ajustado en 8 GB si se usa contexto largo), y en 12-16 GB con cuantizaciones superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio no menciona vLLM ni TGI para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, la cuantizacion y la longitud de contexto. Con contexto de 131.072 tokens la memoria KV crece de forma apreciable, por lo que conviene limitar la ventana segun VRAM disponible.
- Modo CPU: viable con Q4_K_M y Q5_K_M en procesadores con suficiente RAM, aunque sin cifras de rendimiento publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TwIL-8B-GGUF (este) | 8,79B | 131.072 | other | GGUF | Base Granite 4.2, afinado GRPO, modo thinking, tool calling, solo ingles |
| Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible | Referenciado como comparativa en los benchmarks del modelo base |
| Gemma 4 12B | No disponible | No disponible | No disponible | No disponible | Referenciado como comparativa en los benchmarks del modelo base |
| Gemma 4 31B | No disponible | No disponible | No disponible | No disponible | Referenciado como comparativa en los benchmarks del modelo base |

Los datos de contexto, licencia y formato de las alternativas no figuran en la informacion proporcionada. La comparativa de rendimiento con estos modelos solo se referencia mediante la imagen de benchmarks del modelo base, sin cifras en el texto.

## Limitaciones y advertencias
- Solo soporta ingles (tag `en`); no hay evidencia de capacidades multilingues, por lo que no es adecuado para produccion en castellano sin evaluacion previa.
- Licencia `other`: no se especifican los terminos. Es necesario revisar la licencia del modelo base `webAI-Official/TwIL-8B` y de `ibm-granite/granite-4.2-8b` antes de cualquier uso comercial.
- Riesgo de alucinacion propio de modelos de 8,8B, especialmente en conocimiento factual y tareas de razonamiento extenso; el modo thinking puede mitigarlo pero no eliminarlo.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base; para tareas sensibles a la exactitud (matematicas, codigo critico) conviene usar Q6_K o Q8_0 y validar los resultados.
- El contexto de 131.072 tokens puede consumir memoria KV considerable en GPU de consumo; en produccion conviene fijar una ventana menor y medir el rendimiento real.
- El uso de etiquetas think y `reasoning_effort` requiere un cliente que respete la plantilla ChatML; los entornos que no la aplican pueden degradar la calidad de las respuestas.
- No hay resultados de benchmarks numericos verificables en la informacion disponible; cualquier decision de produccion deberia basarse en evaluacion propia.
- El repositorio tiene un uso y difusion muy reducidos (211 descargas, 1 like), lo que limita la validacion comunitaria del artefacto cuantizado.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/TwIL-8B-GGUF
- Modelo base: https://huggingface.co/webAI-Official/TwIL-8B
- Linea upstream Granite 4.2: https://huggingface.co/ibm-granite/granite-4.2-8b
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion referenciado: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K referenciado: https://huggingface.co/datasets/openai/gsm8k
- Dataset de instrucciones de Python referenciado: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Imagen de benchmarks del modelo base: https://huggingface.co/webAI-Official/TwIL-8B/resolve/main/benchmarks.png
