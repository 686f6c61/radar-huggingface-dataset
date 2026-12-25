# ggufvault/Qwen3.5-9B-abliterated-GGUF

## Resumen

Qwen3.5-9B-abliterated-GGUF es la version cuantizada en formato GGUF por parte de ggufvault del modelo lukey03/Qwen3.5-9B-abliterated, a su vez derivado de Qwen/Qwen3.5-9B. Se trata de un modelo de lenguaje conversacional de 8.953.803.264 parametros (8,95B) con arquitectura Qwen3_5ForCausalLM (qwen3_5_text) y una ventana de contexto maxima de 262.144 tokens.

Su principal particularidad es que proviene de una variante "abliterated" (eliminacion de la direccion de rechazo en los pesos), lo que reduce el comportamiento de negativa a responder en determinados temas, orientandolo a usos donde se requiere menor censura editorial. El repositorio distribuye cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Con 2.191 descargas y un tamano de repositorio de 30,9 GB, la ficha cubre un caso de uso muy concreto: ejecucion local de un modelo de casi 9B con contexto muy largo y plantilla ChatML compatible con tool calling. Su relevancia actual radica en que permite desplegar un contexto de 256K en hardware de consumo mediante cuantizacion a 4-5 bits por peso, algo impractico con los pesos originales en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder-only, clase `Qwen3_5ForCausalLM` (implementacion `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (8,95B), segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); variantes ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers, llama.cpp); archivos en `safetensors` solo en el modelo base no incluidos en este repo |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only identificado como `qwen3_5_text` dentro de la familia Qwen3.5, con 8,95B de parametros y capacidad de atender hasta 262.144 tokens de contexto. La plantilla de chat embebida en la metadatos GGUF (`tokenizer.chat_template`) es ChatML estilo Qwen, con marcas `<|im_start|>` y `<|im_end|>` como tokens de fin de turno y EOS, y estructura compatible con "thinking" (modo de razonamiento) segun la etiqueta `Thinking-Ready`. Los parametros de pesos completos son 8.953.803.264, coherentes con un modelo denso de ~9B; la informacion disponible no indica que se trate de una arquitectura MoE.

Respecto al proceso de cuantizacion y calibracion, ggufvault aplica conversion K-Quant estatica con llama.cpp sobre el modelo abliterated. El corpus de calibracion es "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens. No se informa de datos sobre el entrenamiento original del modelo base Qwen3.5-9B ni de RLHF/DPO, ni de innovaciones tecnicas especificas del linaje abliterated mas alla de la eliminacion de la direccion de rechazo.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de turnos multiples y contexto de hasta 256K tokens.
- Razonamiento en modo thinking: la plantilla ChatML "Thinking-Ready" permite habilitar trazas de razonamiento; se recomienda usar la etiqueta think correspondiente (no se transcriben las etiquetas literales).
- Tool calling y function calling: la plantilla incluye soporte de bloque `<tools>{tools_json}</tools>` y llamadas `<tool_call>{"name": ..., "arguments": ...}</tool_call>`, con `--jinja` habilitado.
- Capacidad de seguir formatos estructurados (JSON) en las llamadas a herramientas.
- Capacidad multilingue limitada: la etiqueta de idioma del repositorio es unicamente `en`; no se anuncia soporte multilingue adicional.
- Capacidad de procesar contenido multimodal en la plantilla (referencias a imagen y video con `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), aunque el repositorio es de texto (`qwen3_5_text`) y no se anuncia modelo de vision funcional en este repo.
- Comportamiento menos restrictivo en rechazos editoriales por el proceso abliterated (sin cuantificar en que dominios concretos).
- Generacion de codigo y matematicas: el corpus de calibracion incluye Python y GSM8K, pero no hay datos de evaluacion que acrediten rendimiento.

## Casos de uso

- Asistente conversacional local en ingles: el modelo cabe en un portatil con GPU de consumo en Q4_K_M y atiende 256K tokens de contexto, adecuado para conversaciones largas con historial extenso.
- Analisis de documentos extensos: con 256K de contexto se pueden procesar informes, libros o repositorios completos en una sola pasada, algo que modelos de 9B con contexto de 32K no permiten.
- Agentes y automatizacion de flujos: la plantilla soporta `tools` y `<tool_call>`, lo que permite integrar el modelo en agentes que invocan APIs o funciones en multiples pasos.
- Generacion de codigo en entornos locales: al distribuirse en GGUF para llama.cpp y Ollama, se puede integrar en IDE o en pipelines de desarrollo sin dependencias de nube; el corpus de calibracion incluye instrucciones de Python.
- Procesamiento de conjuntos de datos en lote (batch) en servidor modesto: con Q4_K_M o Q5_K_M el modelo se ejecuta en una unica GPU de 24 GB o incluso 16 GB, permitiendo extraccion o clasificacion de texto a gran escala.
- Investigacion sobre seguridad y alineacion: la variante abliterated sirve como caso de estudio para comparar tasas de rechazo, sesgos y utilidad frente al modelo original Qwen3.5-9B.
- Prototipos de chatbots con menor restriccion editorial: util en entornos creativos o escenarios de red team donde interesa analizar respuestas no filtradas; debe usarse con las advertencias legales y eticas correspondientes.
- Evaluacion de calidad de cuantizacion K-Quant: el repositorio permite comparar Q8_0 frente a Q4_K_M y medir degradacion en tareas de tool calling y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas ni metricas (MMLU, HumanEval, GSM8K u otras); solo describe el corpus de calibracion y los parametros de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de KV cache minima, sin contar cache de 256K completo):
  - Q8_0: ~9,5-10,5 GB de pesos; con KV cache y overhead, ~11-13 GB.
  - Q6_K: ~7,5-8,0 GB de pesos; ~9-10 GB en total.
  - Q5_K_M: ~6,5-7,0 GB de pesos; ~8-9 GB en total.
  - Q4_K_M: ~5,2-5,7 GB de pesos; ~7-8 GB en total.
- Nota sobre contexto largo: activar los 256K tokens completa el KV cache y puede multiplicar la VRAM necesaria; para maxima longitud conviene cuantizacion KV (Q8_0/Q4_0) o GPUs con >24 GB.
- GPU recomendadas: NVIDIA A100, H100, L40S o similares para contexto completo y latencia alta; minificado en RTX 3090/4090 (24 GB) para Q8_0 con contexto largo; RTX 4070 Ti/4080 (16 GB) suficiente para Q5_K_M/Q4_K_M con contexto moderado.
- Sociedad en GPU de consumo: si. Cabe comodamente en GPUs de 8-12 GB con Q4_K_M para contexto corto/medio, y en GPUs de 16 GB con Q5_K_M/Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo tambien se publica como transformers con archivos GGUF. Para servidores con `--jinja` habilitado en llama.cpp para usar la plantilla ChatML con tool calling.
- Latencia y throughput: no disponibles. No se datos de tokens por segundo en la informacion proporcionada.
- CPU-only: viable pero con contexto largo muy lento; no se recomienda para 256K sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-abliterated-GGUF (este) | 8,95B | 262.144 | apache-2.0 | Hugging Face (GGUF, K-Quant) | Variante abliterated, calibracion v6 hybrid |
| lukey03/Qwen3.5-9B-abliterated | no disponible | no disponible | apache-2.0 (heredado) | Hugging Face | Modelo base abliterated sin cuantizar |
| Qwen/Qwen3.5-9B | no disponible | no disponible | apache-2.0 (upstream) | Hugging Face | Modelo original sin abliterar |
| ggufvault/Qwen3.5-9B-abliterated-i1-GGUF | ~8,95B | 262.144 | apache-2.0 | Hugging Face | Variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Idioma: el repositorio declara unicamente ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Abliteration: la eliminacion de la direccion de rechazo reduce la negativa a responder, lo que puede producir contenido sensible, ofensivo o inapropiado en produccion; requiere filtros de salida o politicas de contenido propias.
- Riesgo de alucinacion: no hay datos de evaluacion que acoten la tasa de alucinacion; como modelo de 9B, el riesgo en tareas facticas y de razonamiento complejo es significativo.
- Contexto de 256K: la ventana nominal no implica que el modelo use todo el contexto de forma fiable; en modelos de este tamano la degradacion en longitudes extremas suele ser notable, pero no hay datos publicados al respecto.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse que el modelo base y el linaje abliterated respeten las condiciones de Qwen/Qwen3.5-9B; la info proporcionada no detalla condiciones adicionales del modelo Qwen original.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M introducen perdida de calidad; para tool calling o JSON estricto se recomienda Q6_K o Q8_0. No hay metricas de degradacion publicadas.
- Modelo sin revision: solo 0 likes y 2.191 descargas; el estado del repo puede cambiar sin aviso (actualizado el 2026-12-24, creado el 2026-12-15).
- Multimodalidad: la plantilla contiene referencias a vision, pero el repositorio es `qwen3_5_text`; no usar como modelo de vision sin verificar.
- Tokens de parada: si no se configuran `<|im_end|>` y `<|im_start|>` como stop tokens, la generacion puede descontrolarse en agregados conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio iMatrix iQuants: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibracion bartowski: https://github.com/bartowski1182 (referencia en la model card como `Bartowski calibration_datav5.txt`)
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
