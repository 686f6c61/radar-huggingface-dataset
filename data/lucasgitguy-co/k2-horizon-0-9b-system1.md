# Lucasgitguy-co/K2-Horizon-0.9B-System1

## Resumen

K2-Horizon-0.9B-System1 es un ajuste fino del modelo de razonamiento IFM/K2-Horizon-0.9B, publicado por el usuario Lucasgitguy-co bajo licencia Apache 2.0. El modelo base esta disenado para escribir un bloque de razonamiento extenso (etiquetas think) antes de cada respuesta, con hasta 32K tokens de salida recomendados. Este fine-tune convierte ese comportamiento en modo "System 1": responde de forma directa sin bloque de razonamiento, mostrando solo una o dos lineas de trabajo cuando la tarea lo requiere.

La relevancia practica del ajuste es la eficiencia: en matematicas, el modelo genera aproximadamente 5 veces menos tokens que el base en modo sin razonamiento manteniendo la misma precision en MATH-500 (45,0). Ademas, elimina casi por completo las fugas de etiquetas think en la respuesta visible (de 72 a 3 sobre 684 respuestas) y reduce las truncaciones al limite de 2.048 tokens (del 9,5 % al 2,9 %). El modelo conserva los modos de razonamiento originales mediante el parametro `reasoning_effort` con valores `none` (nuevo valor por defecto), `low`, `medium` y `high`.

El desarrollo se realizo integramente en un MacBook Air M4 de 16 GB usando MLX, mediante destilacion propia (self-distillation) del modo System 2 al System 1, siguiendo el articulo *Distilling System 2 into System 1* (Yu et al., 2024) y la fusion de modos de razonamiento al estilo Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (ruta de codigo k2_horizon, RoPE con YaRN x16) |
| Parametros totales | 0,9B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base recomienda hasta 32K tokens de salida) |
| Tipos de cuantizacion | Safetensors (fp32/bf16), MLX 8-bit, MLX 4-bit, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, MLX, GGUF |

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-0.9B utiliza una arquitectura transformer tipo Llama con 28 capas y RoPE con escalado YaRN x16. Segun la model card, con esta configuracion la ruta de codigo `k2_horizon` equivale a un Llama estandar; se verifico la paridad de logits con el codigo remoto original de Transformers en fp32 (diferencia maxima de 2,4e-4 sobre un prompt de 16,8K tokens y 100 % de acuerdo top-1).

El fine-tune se realizo por self-distillation: el propio modelo base actuo como profesor respondiendo prompts del split de entrenamiento con `reasoning_effort="high"` y hasta 8K tokens de razonamiento, conservando solo respuestas verificadas (matematicas contra ground truth, codigo que pasa sus tests, instrucciones que pasan los verificadores de restricciones). Aproximadamente el 85 % de los ejemplos de entrenamiento son System 1 (prompt, bloque think vacio y respuesta final del profesor sin el razonamiento) y el 15 % restante conserva el razonamiento completo para mantener operativo el modo de alto esfuerzo. Se aplico LoRA de rango 16 y escala 2 sobre todas las proyecciones de atencion y MLP de las 28 capas, con tasa de aprendizaje 1e-4, schedule coseno, 2 epocas y perdida solo sobre tokens del asistente, fusionando despues los adaptadores en los pesos.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas directas sin bloque de razonamiento por defecto.
- Razonamiento matematico en modo directo (GSM8K 71,5 %; MATH-500 45,0 %) y en modo de alto esfuerzo con etiquetas think.
- Generacion de codigo con tasa de aprobacion del 48,2 % en HumanEval+ (164 problemas).
- Seguimiento de instrucciones con precision estricta del 47,0 % en IFEval.
- Control del esfuerzo de razonamiento mediante `reasoning_effort` (`none`, `low`, `medium`, `high`).
- Razonamiento de multiples pasos cuando se activa el modo de alto esfuerzo.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles con respuestas inmediatas y sin el coste de latencia de un bloque de razonamiento extenso, lo que reduce el tiempo hasta el primer token en produccion.
- Generacion de codigo asistida: con un 48,2 % de tasa de aprobacion en HumanEval+ y respuestas breves (mediana de 161 tokens frente a 219 del base en modo sin razonamiento), es adecuado para autocompletado y sugerencias en editores donde la latencia importa.
- Resolucion de problemas matematicos de nivel escolar: alcanza un 71,5 % en GSM8K generando una mediana de 183 tokens, aproximadamente la mitad que el base (322), lo que abarata el coste por consulta en tutoria automatica.
- Clasificacion y extraccion de informacion: el modo directo sin razonamiento visible permite usar el modelo como clasificador o extractor en pipelines donde no se desea que el modelo "piense en voz alta".
- Evaluacion de instrucciones y prompts: con un 47,0 % en IFEval estricto, sirve para tareas de formateo y restricciones estructuradas en aplicaciones de generacion controlada.
- Despliegue en dispositivos de recursos limitados: al ser un modelo de 0,9B con variantes GGUF Q4_K_M y MLX 4-bit, puede ejecutarse en portatiles y equipos de consumo para prototipado y demos locales.
- Razonamiento bajo demanda en tareas dificiles: activando `reasoning_effort="high"` se recupera el comportamiento de System 2 (GSM8K 14/15 y MATH-500 11/15 en la comprobacion con 15 items), util para problemas que el modo directo no resuelve.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), todos en modo sin razonamiento (`reasoning_effort="none"`), temperatura 0,6, top-p 0,95, limite de 2.048 tokens y una muestra por prompt:

| Modelo | GSM8K (200) | MATH-500 (100) | HumanEval+ (164) | IFEval estricto (200) | Chat (20) |
|---|---:|---:|---:|---:|---:|
| K2-Horizon-0.9B, no-think | 68,5 | 45,0 | 51,8 | 52,0 | 100 |
| K2-Horizon-0.9B-System1 | 71,5 | 45,0 | 48,2 | 47,0 | 100 |

Tokens de salida medianos:

| Modelo | GSM8K | MATH-500 | HumanEval+ | IFEval | Chat |
|---|---:|---:|---:|---:|---:|
| K2-Horizon-0.9B, no-think | 322 | 1.580 | 219 | 105 | 36 |
| K2-Horizon-0.9B-System1 | 183 | 317 | 161 | 215 | 113 |

Comprobacion de System 2 (alto esfuerzo, 30 prompts de matematicas, limite de 6.144 tokens): GSM8K 14/15 en ambos; MATH-500 12/15 en el base frente a 11/15 en el fine-tune (dentro del ruido con 15 items); mediana de salida de 970 tokens en el base frente a 857 en el fine-tune.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el entrenamiento completo se ejecuto en un MacBook Air M4 con 16 GB de memoria unificada, lo que sugiere que la inferencia en cuantizacion 4-bit cabe comodamente en equipos de consumo.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el tamano del modelo (0,9B), cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente en cuantizacion 4-bit u 8-bit.
- Cabe en GPU consumer: si, con las variantes GGUF Q4_K_M y MLX 4-bit; el repo de safetensors ocupa 2,2 GB.
- Opciones de despliegue: Transformers (con codigo remoto `k2_horizon`), llama.cpp, Ollama y LM Studio mediante los GGUF, y mlx-lm mediante las variantes MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | HumanEval+ | Licencia |
|---|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1 | 0,9B | no disponible | 71,5 | 45,0 | 48,2 | Apache 2.0 |
| K2-Horizon-0.9B (base, no-think) | 0,9B | no disponible | 68,5 | 45,0 | 51,8 | Apache 2.0 |
| K2-Horizon-0.9B (base, high effort) | 0,9B | no disponible | 14/15 (15 items) | 12/15 (15 items) | no disponible | Apache 2.0 |

No se dispone de datos comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados; las muestras son pequenas (100 a 200 items), con aproximadamente ±5 puntos de ruido en el corte de 100 items de MATH-500.
- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- En HumanEval+ e IFEval el fine-tune rinde ligeramente peor que el base en modo sin razonamiento (48,2 frente a 51,8 y 47,0 frente a 52,0), y genera mas tokens en IFEval (215 frente a 105) y en chat (113 frente a 36).
- En tareas dificiles el modo de alto esfuerzo es claramente superior al modo System 1; la model card recomienda usarlo en problemas complejos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de 0,9B, la fiabilidad en tareas abiertas es limitada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el modelo requiere codigo remoto (`custom_code`) para cargarse en Transformers, lo que anade una dependencia de confianza en el repositorio.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Variante MLX 8-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-4bit
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/k2-horizon-system1-distill
- Articulo de referencia (arXiv 2407.06023): https://arxiv.org/abs/2407.06023
