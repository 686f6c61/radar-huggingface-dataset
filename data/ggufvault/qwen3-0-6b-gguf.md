# ggufvault/Qwen3-0.6B-GGUF

## Resumen

Qwen3-0.6B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-0.6B, desarrollado por el equipo Qwen (Alibaba) y convertida por ggufvault mediante `llama.cpp`. Se trata de un modelo de generacion de texto de 752 millones de parametros con arquitectura `Qwen3ForCausalLM`, una ventana de contexto de 40.960 tokens y licencia Apache 2.0. El repositorio distribuye los pesos en cuantizaciones estaticas K-Quant (`Q6_K`, `Q5_K_M` y `Q4_K_M`), pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar un LLM conversacional en hardware modesto: al tratarse de una cuantizacion de 0,6B con contexto de 40K, es viable en CPU, en GPUs integradas y en tarjetas consumer de gama baja, manteniendo soporte de chat multi-turno, plantilla ChatML lista para modo pensamiento y function calling. Es relevante ahora porque la familia Qwen3 incorpora razonamiento hibrido (modo pensamiento activable), plantilla de herramientas y un contexto muy superior al de modelos de su tamano de generaciones anteriores.

El repo pesa 1,9 GB e incluye la plantilla Jinja2 de chat embebida en el GGUF (`tokenizer.chat_template`), con lo que el modelo puede consumirse directamente con `--jinja` en llama.cpp y con los endpoints compatibles de Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, denso) |
| Parametros totales | 751.632.384 (752M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors: Qwen/Qwen3-0.6B) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3, con 752 millones de parametros y una ventana maxima de 40.960 tokens. La plantilla de chat es ChatML compatible con modo pensamiento: el template Jinja2 detecta y separa el contenido de razonamiento mediante etiquetas think, de modo que los mensajes del asistente pueden llevar un bloque de razonamiento previo a la respuesta final. El modelo base original es Qwen/Qwen3-0.6B, derivado a su vez de Qwen/Qwen3-0.6B-Base.

La cuantizacion se realizo con `llama.cpp` mediante conversion estatica K-Quant. Como corpus de calibracion se uso `bartowski_v6` en la variante "GGUFVault v6 Hybrid", compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla es deliberadamente estratificada: combina chat multi-turno, llamada a funciones/herramientas, cadenas de pensamiento matematicas y fragmentos de codigo, con el objetivo de preservar la calidad en esos dominios tras la cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion completa del dataset de preentrenamiento ni si se aplico RLHF, DPO u otra fase de alineamiento. Los parametros de muestreo por defecto indicados en `generation_config.json` son `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento en modo pensamiento (bloques de razonamiento con etiquetas think dentro del template).
- Soporte de tool calling / function calling mediante el formato `<tools>` y `<tool_call>` con argumentos en JSON.
- Multi-step reasoning con llamadas encadenadas a herramientas: el template maneja mensajes con `<tool_response>` y multiples pasos.
- Generacion de codigo, con calibracion especifica sobre instrucciones de codigo Python.
- Aritmetica y problemas de matematicas basicos (calibracion sobre GSM8K).
- Plantilla Jinja2 embebida en el GGUF, lista para `--jinja`, con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Capacidad multilingue: no disponible (no se documentan idiomas soportados).
- Vision y audio: no disponibles.

## Casos de uso

- Chat local en portatil o mini-PC: con cuantizacion Q4_K_M el modelo ocupa alrededor de 0,5 GB, por lo que puede ejecutarse en CPU o en GPU integrada dentro de Ollama o LM Studio para un asistente personal sin conexion.
- Atencion al cliente automatizada en entornos con recursos limitados: el contexto de 40.960 tokens permite mantener histologos de conversacion largos con multiples turnos y documentos de referencia sin truncar.
- Agentes sencillos con function calling: el soporte nativo de `<tool_call>` y de respuestas `<tool_response>` permite construir agentes que consultan APIs, bases de datos o herramientas internas de forma secuencial.
- Generacion de codigo asistida en editor: el modelo puede integrarse en complementos tipo Continue o en pipelines de CI/CD para autocompletar, explicar o revisar fragmentos de Python, aprovechando la calibracion sobre instrucciones de codigo.
- Clasificacion y extraccion de informacion en lote: al ser un modelo pequeno, puede procesar muchos documentos cortos en paralelo en una sola GPU consumer para tareas de etiquetado, resumen o extraccion JSON.
- Prototipado rapido de aplicaciones LLM: sirve como modelo de pruebas en desarrollo para validar plantillas ChatML, flujos de tool calling y prompts antes de migrar a modelos de mayor tamano con la misma familia y template.
- Asistente de razonamiento academico o educativo para problemas matematicos basicos: el modo pensamiento con etiquetas think permite generar cadenas de razonamiento antes de la respuesta final en ejercicios de aritmetica.
- Chat offline en movil o Raspberry Pi con llama.cpp: el formato GGUF y los tamanos de cuantizacion disponibles hacen viable la ejecucion en dispositivos con menos de 1 GB de RAM libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q4_K_M, 0,55 GB con Q5_K_M y 0,65 GB con Q6_K (cifras orientativas para 752M de parametros; no se indican cifras oficiales en la ficha).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer reciente (GTX 1060 6GB, RTX 3050, RTX 4060, RTX 4090) o incluso una iGPU puede ejecutar el modelo con margen amplio.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye la plantilla Jinja2 embebida (`--jinja` listo) y un endpoint compatible con el pipeline `text-generation`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-GGUF (este repo) | 752M | 40.960 | Apache 2.0 | GGUF (Q6_K, Q5_K_M, Q4_K_M) | Cuantizado por ggufvault, plantilla ChatML embebida |
| Qwen/Qwen3-0.6B (base) | 752M | 40.960 | Apache 2.0 | safetensors | Mismo modelo sin cuantizar |
| Volcado i1 GGUF (ggufvault/Qwen3-0.6B-i1-GGUF) | 752M | 40.960 | Apache 2.0 | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Variante iMatrix del mismo modelo para menor huella |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de 752M de parametros, la capacidad de razonamiento, conocimiento factual y adherencia a instrucciones es limitada en comparacion con modelos de mayor tamano; se espera mayor tasa de alucinacion en preguntas abiertas.
- No se documentan idiomas soportados: la calidad multilingue fuera del ingles no esta verificada.
- El modo pensamiento puede incrementar la longitud de las respuestas y el consumo de tokens si no se controla; las etiquetas think forman parte del contrato de la plantilla y deben gestionarse adecuadamente en produccion.
- La cuantizacion a Q4_K_M puede degradar ligeramente la precision en tareas de matematica y codigo frente a Q6_K; conviene validar la cuantizacion elegida en el caso de uso concreto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias; el autor original (Qwen) no respalda esta cuantizacion.
- El repo esta orientado a inferencia local: no se indican datos de throughput ni de latencia en produccion.
- El modelo base y la cuantizacion usan tokens de parada especificos (`<|im_end|>`, `<|im_start|>`); ignorarlos en el cliente puede provocar generaciones mal formadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Qwen3-0.6B-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
