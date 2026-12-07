# Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-8bit

## Resumen

K2-Horizon-0.9B-System1-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo K2-Horizon-0.9B-System1, un ajuste fino "System 1" del modelo base IFM/K2-Horizon-0.9B. El autor del build es Lucasgitguy-co, mientras que el modelo original procede del desarrollador IFM. La caracteristica principal es que responde de forma directa, sin generar un bloque largo de razonamiento previo, lo que reduce la latencia en el primer token util y abarata la inferencia en tareas conversacionales.

El modelo tiene una arquitectura de tipo Llama con aproximadamente 1.078 millones de parametros totales (segun los safetensors del repositorio) y un contexto original de 8.000 tokens que se extiende mediante YaRN RoPE con un factor de escala de 16. Esta version esta empaquetada con la libreria mlx-lm y el tipo de modelo `llama`, por lo que esta pensada para ejecutarse en hardware Apple Silicon.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional pequeno y ligero en Macs, con licencia Apache-2.0 y pesos en safetensors de 8 bits, sin necesidad de infraestructura GPU dedicada. El repositorio ocupa aproximadamente 1,1 GB y acumula 91 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo `llama` en mlx-lm) |
| Parametros totales | 1.078.285.824 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K original, extendida con YaRN RoPE x16 |
| Tipos de cuantizacion | 8-bit MLX (existe tambien una variante 4-bit y quants GGUF dinamicos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con forma de Llama, segun indica la model card, y se carga en mlx-lm bajo el tipo de modelo `llama`. El contexto original es de 8.000 tokens y se amplia mediante YaRN RoPE con un factor de 16, una tecnica de interpolacion de posiciones que permite extrapolar la ventana de atencion mas alla de la longitud vista en entrenamiento.

El modelo es un ajuste fino "System 1" del modelo base IFM/K2-Horizon-0.9B: responde de inmediato en lugar de escribir primero un bloque de razonamiento largo. La model card indica que el metodo de entrenamiento, los resultados y las limitaciones estan documentados en la tarjeta del modelo principal, y que el repositorio incluye una carpeta `training/` con explicaciones sobre el entrenamiento y como reajustar el modelo. Tambien incluye una carpeta `calibration/` con el conjunto de calibracion, el conjunto de validacion, resultados y comandos para los quants GGUF dinamicos, generados con la herramienta lvw-calibrate. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion practica destacable es la posibilidad de conmutar el modo de razonamiento: pasar `reasoning_effort="high"` en `apply_chat_template` activa el modo de pensamiento completo, mientras que por defecto el modelo responde en modo directo. La model card indica que las respuestas greedy a 5 prompts de prueba coinciden con el modelo bf16, con una deriva leve en la formulacion para el quant de 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Respuesta directa en modo "System 1", sin bloque de razonamiento previo.
- Modo de razonamiento completo conmutable mediante `reasoning_effort="high"`.
- Razonamiento aritmetico basico (la model card usa como ejemplo "What is 17*23?").
- Capacidad de ajuste fino posterior: el repositorio incluye material de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Vision, audio u otras modalidades: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente conversacional en local para macOS: al estar empaquetado para MLX y ocupar 1,1 GB, se puede cargar en un Mac con Apple Silicon y servir respuestas conversacionales sin conexion, usando la plantilla de chat integrada.
- Chatbot de baja latencia: el modo System 1 evita el bloque de razonamiento previo, lo que reduce el tiempo hasta la primera respuesta util en aplicaciones interactivas donde la inmediatez importa mas que la profundidad del razonamiento.
- Clasificacion y respuesta a preguntas cortas: para tareas de extraccion de informacion o respuesta a FAQs donde el contexto cabe en la ventana extendida por YaRN, el modelo ofrece una alternativa ligera.
- Prototipado rapido de aplicaciones LLM: con `pip install mlx-lm` y una unica llamada a `mlx_lm.generate` se puede integrar en un prototipo sin infraestructura GPU, ideal para validar ideas antes de escalar a modelos mayores.
- Ajuste fino especifico de dominio: la carpeta `training/` documenta como reajustar el modelo, de modo que equipos con datos propios pueden adaptarlo a su vertical (soporte, documentacion tecnica, etc.) partiendo de una base de 0,9B.
- Evaluacion comparativa de cuantizaciones: al existir variantes 8-bit y 4-bit MLX y quants GGUF dinamicos, sirve para medir el impacto de la cuantizacion en calidad y latencia antes de elegir el formato de despliegue.
- Experimentacion con modos de razonamiento: permite comparar en el mismo modelo el comportamiento directo frente al modo de pensamiento completo, util para investigar cuando merece la pena el coste de razonar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una comprobacion cualitativa: las respuestas greedy a 5 prompts de prueba coinciden con el modelo bf16, con una deriva leve en la formulacion para el quant de 4 bits. No se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~1,08B parametros en 8 bits, el peso ocupa aproximadamente 1,1 GB; la memoria necesaria en inferencia sera algo superior por el contexto y los buffers de atencion, pero cabe holgadamente en equipos con 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y sucesivos) por el uso de MLX; no esta pensado para GPU NVIDIA.
- GPU consumer: no aplica en su formato MLX; para GPU NVIDIA habria que recurrir a los quants GGUF dinamicos mencionados en la model card.
- Opciones de despliegue: `mlx-lm` (libreria nativa de este build); los quants GGUF permiten usar llama.cpp u otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-MLX-8bit | ~1,08B | 8K original, YaRN x16 | Apache-2.0 | safetensors MLX | Build 8-bit para Apple Silicon |
| K2-Horizon-0.9B-System1 (bf16) | ~1,08B | 8K original, YaRN x16 | Apache-2.0 | safetensors | Modelo de referencia sin cuantizar |
| IFM/K2-Horizon-0.9B | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva el ajuste System 1 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: inherente a los modelos de ~1B parametros; el modo System 1, al responder sin razonamiento previo, puede aumentar la probabilidad de errores en tareas que requieren verificacion.
- Contexto: la ventana original es de 8K tokens; la extension por YaRN x16 es una extrapolacion y puede degradar la calidad en posiciones muy alejadas del rango entrenado.
- Idiomas: no se especifican los idiomas soportados, por lo que no se debe asumir un buen rendimiento multilingue sin evaluacion previa.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base IFM/K2-Horizon-0.9B antes de redistribuir o desplegar en produccion.
- Plataforma: este build concreto esta atado a MLX y Apple Silicon; para otros entornos hay que usar los quants GGUF o el modelo bf16 original.
- Deriva de cuantizacion: la model card advierte de una deriva leve en la formulacion del quant de 4 bits; el 8-bit se valido contra el bf16 en 5 prompts, una muestra reducida.
- Madurez: el repositorio tiene 91 descargas y 0 likes, y el autor es un particular; no hay garantias de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-8bit
- Modelo base del ajuste System 1: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo original: https://huggingface.co/IFM/K2-Horizon-0.9B
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Libreria mlx-lm: no disponible como enlace en la informacion proporcionada
