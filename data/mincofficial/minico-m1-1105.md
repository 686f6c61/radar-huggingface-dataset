# Mincofficial/Minico-M1-1105

## Resumen

Minico M1 1105 es un modelo de lenguaje de 354 millones de parametros afinado por Mincofficial a partir de LiquidAI/LFM2.5-350M, un modelo base de la familia Liquid Foundation Models (LFM2) con arquitectura hibrida orientada a dispositivos de borde. Su propuesta central es ofrecer razonamiento explicito con cinco niveles de esfuerzo configurables (`off`, `low`, `medium`, `high`, `max`) en un tamano que cabe holgadamente en un portatil, algo poco habitual por debajo de los 400 millones de parametros.

El modelo se presenta como una revision completa de una version previa (Minico M1 Preview) que arrastraba problemas de repeticion en bucle, niveles de esfuerzo inoperativos y razonamiento duplicado en la respuesta final. Esta version corrige esos fallos, reduce la tasa de bucle al 0% y anade soporte de tool calling con una tasa de acierto del 100% en el test propio del autor. El contexto y el entrenamiento exacto no se detallan en la informacion disponible.

Es relevante para desarrolladores que necesitan un modelo pequeno con control fino del coste de inferencia (via nivel de esfuerzo), capacidades de function calling y despliegue en hardware modesto: aproximadamente 229 MB en cuantizacion Q4_K_M y 371 tokens/s en un MacBook Air sin ventilador con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de la familia LFM2 (Liquid Foundation Models); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0, etiquetada como "other") |
| Formato de pesos | safetensors (transformers), GGUF, MLX, ONNX |
| Modelo base | LiquidAI/LFM2.5-350M |
| Tamano del repositorio | 0.7 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un modelo de la familia LFM2 de Liquid AI, que emplea una arquitectura hibrida (combinacion de capas de atencion y capas recurrentes/convolucionales, segun la linea LFM) disenada para eficiencia en dispositivos de borde. Minico M1 1105 es un fine-tune sobre esa base, no un entrenamiento desde cero; la model card no especifica el volumen de tokens de ajuste, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable es el sistema de cinco niveles de esfuerzo de razonamiento, que controla el numero de tokens de pensamiento antes de la respuesta (mediana de 0 tokens en `off`, 40 en `low`, 54 en `medium`, 66 en `high` y 78 en `max`). El modelo cierra siempre el bloque de razonamiento con la etiqueta think de cierre y emite una unica respuesta posterior, con una tasa de razonamiento sin cerrar del 0% en todos los niveles. No se dispone de informacion sobre el proceso de alineacion ni sobre datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno (99/100 en el test propio de multi-turno).
- Razonamiento explicito configurable en cinco niveles de esfuerzo (`off`, `low`, `medium`, `high`, `max`).
- Tool calling / function calling: 100% de llamadas correctas en el test del autor (frente al 54,8% del modelo base).
- Razonamiento matematico basico (aritmetica, problemas de nivel escolar) y respuesta a preguntas de conocimiento general.
- Instrucciones con formato estricto (IFEval prompt-level strict: 72,5).
- Capacidad de identificarse correctamente como el modelo que es (100% en el test del autor).
- Sin soporte de vision, audio ni otros modos: solo texto.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Asistente conversacional en local para portatiles y equipos sin GPU dedicada: con ~229 MB en Q4_K_M y 371 tokens/s en un MacBook Air, puede ejecutarse como chatbot de escritorio sin conexion.
- Clasificacion y extraccion de informacion en pipelines de borde: su ventana de contexto no documentada limita el uso a documentos cortos, pero el bajo coste por token permite procesar lotes grandes en CPU.
- Agente con tool calling en automatizaciones ligeras: la tasa de acierto del 100% en llamadas a funciones permite integrarlo en flujos que consultan APIs o bases de datos, siempre con validacion externa de argumentos.
- Control de esfuerzo en produccion: el nivel `off` reduce coste y latencia cuando no se necesita razonamiento, mientras que `low`/`medium` mejoran la correccion en tareas aritmeticas (20/20 en el ejemplo de la model card frente a 7/20 en `off`).
- Prototipado rapido de aplicaciones LLM: al estar disponible en transformers, GGUF, MLX y ONNX, permite probar la misma logica en Python, llama.cpp, Ollama o entornos Apple Silicon sin cambiar de modelo.
- Educacion y demos interactivas: el ejemplo publico en WebGPU permite mostrar razonamiento paso a paso en el navegador sin enviar datos a un servidor.
- Filtrado y preprocesado de texto a gran escala: tareas de etiquetado, resumen corto o reescritura donde el throughput importa mas que la profundidad de razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor, con el mismo harness, mismas preguntas y muestreo casi greedy (temperatura 0,1, top_k 50, repetition penalty 1,05). Minico M1 1105 se evalua con razonamiento desactivado (`off`).

| Modelo | Parametros | GSM8K | MATH-500 | IFEval | MMLU-Pro | Multi-turno | Media | Tasa de bucle |
|---|---|---|---|---|---|---|---|---|
| Minico M1 1105 (off) | 350M | 39,8 | 19 | 72,5 | 18,8 | 99 | 49,8 | 0% |
| Minico M1 Preview | 350M | 25,8 | 15,5 | 50,3 | 11,2 | 66 | 33,8 | 18,8% |
| Gemma 3 270M | 270M | 17,2 | 6 | 26,1 | 11,5 | 60 | 24,2 | 18,8% |
| Granite 4.0 350M | 350M | 41,5 | 17 | 48,8 | 12,6 | 98 | 43,6 | 1,2% |
| LFM2 350M | 350M | 26,8 | 22 | 55,3 | 17,1 | 71 | 38,4 | 0% |
| LFM2.5 350M (base) | 350M | 35 | 19 | 71,7 | 18,4 | 91 | 47 | 0% |
| SmolLM2 360M | 360M | 11,2 | 0 | 32,4 | 10,8 | 44 | 19,7 | 2,5% |
| Qwen2.5 0.5B | 494M | 47,8 | 36 | 28,8 | 14,6 | 81 | 41,6 | 7,5% |

Desglose por nivel de esfuerzo en GSM8K y MATH-500:

| Esfuerzo | GSM8K | MATH-500 | Tokens de razonamiento (mediana) | Razonamiento sin cerrar |
|---|---|---|---|---|
| off | 39,8 | 19 | 0 | 0% |
| low | 31,5 | no disponible | 40 | 0% |
| medium | 34,8 | 12,5 | 54 | 0% |
| high | 37 | 18,5 | 66 | 0% |
| max | 34,8 | no disponible | 78 | 0% |

El propio autor advierte que en GSM8K el razonamiento no mejora la correccion (`off` rinde igual o mejor que `high`) y que diferencias inferiores a 3 puntos estan dentro del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 229 MB en Q4_K_M; el repo en safetensors ocupa 0,7 GB, por lo que en fp16 requiere en torno a 0,7-0,8 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo esta pensado para CPU y Apple Silicon. En GPU dedicada, una RTX 3060 o superior es mas que suficiente; A100/H100 no aportan ventaja practica a este tamano.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.), y tambien en iGPU y CPU.
- Despliegue: transformers, llama.cpp, Ollama, MLX (Apple Silicon), ONNX Runtime y WebGPU en navegador.
- Rendimiento conocido: 371 tokens/s en un MacBook Air sin ventilador con llama.cpp (Q4_K_M). No se dispone de datos de latencia o throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media (5 benchmarks) | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Minico M1 1105 | 350M | no disponible | 49,8 | 100% (test del autor) | LFM Open License v1.0 | HF (safetensors, GGUF, MLX, ONNX) |
| LFM2.5 350M (base) | 350M | no disponible | 47,0 | 54,8% (test del autor) | LFM Open License v1.0 | HF |
| Granite 4.0 350M | 350M | no disponible | 43,6 | no disponible | Apache 2.0 (segun IBM) | HF |
| Qwen2.5 0.5B | 494M | no disponible | 41,6 | no disponible | Apache 2.0 | HF |
| Gemma 3 270M | 270M | no disponible | 24,2 | no disponible | Gemma Terms of Use | HF |

Minico M1 1105 supera a la base LFM2.5-350M en la media de los cinco benchmarks y en tool calling, y supera a Qwen2.5 0.5B (un 41% mas grande) en IFEval, MMLU-Pro y multi-turno, aunque Qwen2.5 0.5B gana en GSM8K y MATH-500. Granite 4.0 350M solo supera a Minico en GSM8K.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion inherente a un modelo de 350M: los resultados en MMLU-Pro (18,8) y MATH-500 (19) indican conocimiento factual y matematico limitados.
- El razonamiento no mejora sistematicamente la exactitud: en GSM8K el nivel `off` iguala o supera a `high`, y en el ejemplo aritmetico el nivel `off` fallo 13 de 20 veces.
- Los benchmarks son autoinformados por el autor con su propio harness; no hay evaluacion independiente. El autor reconoce que las diferencias menores de 3 puntos son ruido.
- Licencia LFM Open License v1.0: es necesario revisar el archivo LICENSE antes de uso comercial, ya que puede incluir restricciones adicionales respecto a licencias permisivas como Apache 2.0.
- El modelo base es un fine-tune de terceros; la calidad del ajuste depende de datos no publicados, lo que dificulta auditar sesgos.
- No dispone de vision, audio ni otras modalidades.
- En produccion conviene validar externamente las llamadas a funciones y los argumentos generados, pese al 100% reportado en el test del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mincofficial/Minico-M1-1105
- Version GGUF: https://huggingface.co/Mincofficial/Minico-M1-1105-GGUF
- Version MLX: https://huggingface.co/Mincofficial/Minico-M1-1105-MLX
- Version ONNX: https://huggingface.co/Mincofficial/Minico-M1-1105-ONNX
- Version previa (Preview): https://huggingface.co/Mincofficial/Minico-M1-Preview
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Demo en navegador (WebGPU): https://minico.mincoffical.codes/try/
- Licencia: LICENSE incluida en el repositorio de Hugging Face
