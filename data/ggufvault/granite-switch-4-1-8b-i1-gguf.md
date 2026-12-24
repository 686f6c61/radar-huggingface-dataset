# ggufvault/granite-switch-4.1-8b-i1-GGUF

## Resumen

`granite-switch-4.1-8b-i1-GGUF` es un repositorio de cuantizaciones GGUF publicadas por el usuario ggufvault sobre el modelo base `ibm-granite/granite-switch-4.1-8b` de IBM, orientado a inferencia local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base sigue la arquitectura `GraniteSwitchForCausalLM` (etiqueta `granite_switch`), con 9,77 mil millones de parametros y una ventana de contexto maxima de 131.072 tokens.

La particularidad del modelo es su caracter de "decision model": el chat template embebido define un mapa de adaptadores (LoRA y aLoRA) con marcadores especificos para tareas como `answerability`, `citations`, `hallucination_detection`, `query_clarification`, `query_rewrite`, `guardian-core` y `decision`, que se activan mediante tokens dedicados dentro del prompt. Esto permite reutilizar un mismo modelo como clasificador o enrutador de decisiones y como generador conversacional.

Esta variante i1-GGUF emplea cuantizaciones no lineales `IQ4_NL` e `IQ4_XS` generadas con imatrix y calibradas sobre un corpus hibrido (chat, tool calling, codigo y cadena de pensamiento), con proteccion de tensores de salida y embedding en `Q8_0`. Se distribuye bajo licencia Apache-2.0 y esta pensada para despliegue en GPU de consumo y equipos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteSwitchForCausalLM (`granite_switch`) |
| Parametros totales | 9,77B (9.963.933.696 segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (perfil i1-GGUF con imatrix; tensor protection `sota_protect`); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repo |
| Idiomas soportados | No disponible (la model card no lista idiomas y la ficha del Hub los marca como no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 16,3 GB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Granite de IBM y la model card lo identifica con la arquitectura `GraniteSwitchForCausalLM` (`granite_switch`), un transformer causal de 9,77B de parametros con ventana de contexto de 131.072 tokens. La model card del cuantizador no aporta detalles sobre composicion de datos de preentrenamiento, si hubo RLHF/DPO ni innovaciones de atencion, por lo que esos extremos quedan como no disponibles en la informacion proporcionada.

La cuantizacion i1-GGUF se ha generado con llama.cpp aplicando imatrix (importance matrix) y un esquema de cuantizacion no lineal compacto (`IQ4_NL`, `IQ4_XS`) con proteccion de los tensores de salida y de embedding en `Q8_0`. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, que mezcla chat, tool calling, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El chat template embebido es Jinja2 (copiado del tokenizador del modelo base, 12.730 caracteres, compatible con `--jinja`) y expone los adaptadores LoRA/aLoRA para las tareas de decision.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Jinja2 y token EOS `<|end_of_text|>`.
- Modo "decision" mediante adaptadores LoRA/aLoRA seleccionables con marcadores (`decision`, `answerability`, `citations`, `hallucination_detection`, `query_clarification`, `query_rewrite`, `guardian-core`).
- Soporte de tool calling / function calling: el system prompt describe herramientas en XML `<tools>` y las llamadas se emiten en `<tool_call>` con JSON.
- Deteccion de alucinaciones y verificacion de citas mediante adaptadores dedicados.
- Reescritura y clarificacion de consultas para pipelines de recuperacion.
- Contexto largo de 128K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: usando el adaptador `query_clarification` el modelo puede reformular preguntas ambiguas antes de responder, y con la ventana de 128K mantiene historiales de conversacion largos con documentacion adjunta.
- Sistemas RAG con verificacion de citas: activando `citations`, el modelo produce respuestas con referencias explicitas a los fragmentos recuperados, util en entornos legales o de compliance donde la trazabilidad es requisito.
- Filtrado de alucinaciones en produccion: el adaptador `hallucination_detection` permite marcar respuestas no sustentadas por el contexto antes de mostrarlas al usuario.
- Enrutado de decisiones con `decision`: el modelo actua como clasificador de intencion o politica en pipelines de agentes, decidiendo si derivar a una herramienta, a un humano o al propio modelo conversacional.
- Asistentes con tool calling en local: el formato `<tool_call>` con JSON habilita agentes multi-paso en equipos sin GPU de datacenter, integrables con Ollama o LM Studio.
- Generacion de codigo y soporte tecnico en escritorio: el corpus de calibracion incluye instrucciones de codigo Python y GSM8K, lo que permite tareas de programacion asistida y matematicas basicas en entornos con 4-6 GB de VRAM en cuantizacion IQ4.
- Moderacion y guardianado: el adaptador `guardian-core` permite anadir una capa de control de contenido en aplicaciones conversacionales desplegadas via llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador solo documenta el corpus de calibracion, sin metricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB en IQ4_XS/IQ4_NL para un modelo de 9,77B (cifra derivada del tamano, no publicada en la model card); los K-quants Q4_K_M rondarian 6-6,5 GB.
- GPU recomendadas: RTX 4090, RTX 4080 y RTX 3090 para ejecucion comoda sin offload; A100 o H100 si se necesita contexto largo completo (128K) o alto throughput.
- GPU de consumo: cabe en RTX 4070 Ti (12 GB) y RTX 4060 Ti 16 GB sin problemas; con 8 GB (RTX 3060 Ti, RTX 4060) es viable en IQ4 con contexto reducido y offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con OpenAI via llama.cpp server (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-switch-4.1-8b (base) | 9,77B | 128K | Apache-2.0 | Hugging Face (`ibm-granite/granite-switch-4.1-8b`) |
| granite-switch-4.1-8b i1-GGUF (este repo) | 9,77B | 128K | Apache-2.0 | Hugging Face (`ggufvault/granite-switch-4.1-8b-i1-GGUF`) |
| granite-switch-4.1-8b-GGUF (K-quants) | 9,77B | 128K | Apache-2.0 | Hugging Face (`ggufvault/granite-switch-4.1-8b-GGUF`) |

No se dispone de comparativas con modelos de otras familias (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo, composicion de idiomas ni evaluaciones de seguridad.
- El riesgo de alucinacion no esta mitigado por defecto: los adaptadores `hallucination_detection` y `citations` solo funcionan si se invocan explicitamente mediante el chat template.
- Los adaptadores LoRA/aLoRA requieren que el runtime respete la plantilla Jinja2 (`--jinja` en llama.cpp); en runtimes incompletos el modelo puede emitir marcadores sin efecto.
- La model card no declara idiomas soportados; no asumir un rendimiento multilingue equiparable al ingles sin validacion.
- Compatibilidad comercial: la licencia Apache-2.0 permite uso comercial, pero habra que respetar las notas de licencia del modelo base `ibm-granite/granite-switch-4.1-8b`.
- El perfil de cuantizacion `sota_protect` y los IQ4 reducen precision; no se han publicado evaluaciones de degradacion respecto al modelo en BF16.
- La documentacion del cuantizador esta incompleta (sin nombres de autores, sin ejemplos de ejecucion detallados en la parte visible) y las descargas y likes son cero, por lo que la validacion de calidad en produccion requiere pruebas propias.

## Enlaces

- Repositorio de cuantizaciones i1-GGUF: https://huggingface.co/ggufvault/granite-switch-4.1-8b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-switch-4.1-8b
- Cuantizaciones K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/granite-switch-4.1-8b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
