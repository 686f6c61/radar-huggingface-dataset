# Lucasgitguy-co/K2-Horizon-0.9B-System1

## Resumen

K2-Horizon-0.9B-System1 es un ajuste fino (fine-tune) del modelo de razonamiento IFM/K2-Horizon-0.9B, publicado por el usuario Lucasgitguy-co. El modelo base escribe un bloque de razonamiento extenso (etiquetas think) antes de cada respuesta y su model card solicita hasta 32K tokens de salida. Esta variante convierte ese comportamiento "System 2" en un modo "System 1": responde de inmediato, sin bloque de pensamiento, y solo muestra una o dos líneas de desarrollo cuando la tarea lo requiere.

El modelo resuelve un problema práctico: el coste y la latencia de los modelos de razonamiento en tareas que no necesitan cadenas de pensamiento largas. Según la model card, en matematicas usa aproximadamente 5 veces menos tokens que el modelo base en modo sin pensamiento con la misma precision en MATH-500. Mantiene los modos de pensamiento originales mediante el parametro `reasoning_effort`, que ahora acepta `none` (nuevo valor por defecto), `low`, `medium` y `high`.

Con 1.078.285.824 parametros (aproximadamente 1,08B) y un repositorio de 2,2 GB en safetensors, es un modelo pequeno orientado a generacion de texto en ingles, con licencia Apache 2.0 y arquitectura derivada de Llama. Su interes actual radica en demostrar que la autodestilacion de System 2 a System 1 puede reducir drasticamente el numero de tokens generados sin sacrificar precision en tareas de matematicas, todo entrenado en un unico MacBook Air M4 de 16 GB con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (la model card indica que la ruta de codigo k2_horizon es Llama plano con YaRN x16 RoPE) |
| Parametros totales | 1.078.285.824 (aproximadamente 1,08B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona prompts de 16,8K tokens en la comprobacion de paridad y un tope de salida de 2.048 tokens en las evaluaciones |
| Tipos de cuantizacion | Safetensors en bfloat16; variantes MLX 8-bit y 4-bit; GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), MLX (8-bit y 4-bit), GGUF (Q8_0 y Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-0.9B es un transformer tipo Llama con RoPE escalado mediante YaRN x16. La model card indica que, con la configuracion empleada, la ruta de codigo `k2_horizon` se comporta como Llama plano, y que la paridad de logits con el codigo remoto original de Transformers en fp32 se verifico con una diferencia maxima de 2,4e-4 sobre un prompt de 16,8K tokens y una coincidencia top-1 del 100%.

El entrenamiento consistio en autodestilacion de System 2 a System 1, siguiendo el trabajo *Distilling System 2 into System 1* (Yu et al., 2024) y la fusion de modos de pensamiento al estilo Qwen3. El profesor fue el propio modelo base respondiendo prompts del split de entrenamiento con `reasoning_effort="high"` y hasta 8K tokens de pensamiento; solo se conservaron respuestas verificadas (matematicas comprobadas contra la verdad de referencia, codigo que pasa sus tests, instrucciones que pasan los verificadores de restricciones), descartando el pensamiento truncado. Alrededor del 85% de los ejemplos son System 1 (prompt, bloque think vacio y respuesta final del profesor) y cerca del 15% conservan el pensamiento completo para que el modo de alto esfuerzo siga funcionando.

Se aplico LoRA de rango 16, escala 2, sobre todas las proyecciones de atencion y MLP de las 28 capas, con learning rate 1e-4, schedule coseno, 2 epocas y perdida solo sobre los tokens del asistente, fusionando despues los pesos. El conjunto de publicacion tiene 142 ejemplos (134 de entrenamiento, 8 de validacion, mayoritariamente matematicas). Todo el proceso se ejecuto en un MacBook Air M4 con 16 GB usando MLX. Otras dos variantes (anadir 1.000 respuestas autodestiladas sin pensamiento de instrucciones, codigo y chat, y una fusion de pesos 50/50) obtuvieron peores resultados medios y no se publicaron.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas directas y sin bloque de pensamiento por defecto.
- Razonamiento matematico en modo System 1, con una o dos lineas de desarrollo cuando la tarea lo requiere.
- Generacion de codigo (evaluado con HumanEval+).
- Seguimiento de instrucciones con restricciones verificables (evaluado con IFEval).
- Modos de razonamiento configurables mediante `reasoning_effort`: `none` (por defecto), `low`, `medium` y `high`; el modo `high` recupera el bloque de pensamiento completo.
- Autodestilacion: el modelo ha aprendido a comprimir el razonamiento del profesor en respuestas breves.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistencia matematica de baja latencia: el modelo resuelve problemas tipo GSM8K y MATH-500 con una mediana de 183 y 317 tokens de salida respectivamente, frente a 322 y 1.580 del base en modo sin pensamiento, lo que reduce coste y latencia en entornos de produccion con alto volumen de consultas.
- Generacion de codigo en pipelines automatizados: con una mediana de 161 tokens en HumanEval+ y 48,2 de precision, es adecuado para autocompletar funciones o generar tests en flujos de CI/CD donde la velocidad prima sobre la exploracion exhaustiva.
- Chat conversacional cotidiano: obtiene 100 sobre 100 en el conjunto de chat de 20 prompts (respuesta no vacia y sin bucles de repeticion), con una mediana de 113 tokens, apropiado para asistentes de proposito general en ingles.
- Clasificacion y transformacion de texto con instrucciones estrictas: su rendimiento en IFEval (47,0 estricto) permite usarlo en tareas de formato controlado, aunque con menor margen que el base.
- Despliegue en hardware de consumo: al caber en un MacBook Air M4 de 16 GB y ofrecerse en MLX 4-bit/8-bit y GGUF Q4_K_M, sirve para prototipos locales, demos y aplicaciones de escritorio sin GPU dedicada.
- Enrutamiento por dificultad: combinado con `reasoning_effort="high"` para problemas dificiles y `none` para consultas simples, permite construir un sistema de dos niveles que ahorra tokens en la mayoria de peticiones y activa el razonamiento completo solo cuando hace falta.
- Evaluacion e investigacion sobre destilacion: el dataset de entrenamiento y el codigo de puntuacion (`pipeline/`) publicados permiten reproducir y estudiar la autodestilacion System 2 a System 1 en modelos pequenos.

## Benchmarks y rendimiento

Resultados de la model card, todos en modo sin pensamiento (`reasoning_effort="none"`), sobre 684 prompts reservados, temperatura 0,6, top-p 0,95, tope de 2.048 tokens y una muestra por prompt:

| Modelo | GSM8K (200) | MATH-500 (100) | HumanEval+ (164) | IFEval estricto (200) | Chat (20) |
|---|---:|---:|---:|---:|---:|
| K2-Horizon-0.9B, sin pensamiento | 68,5 | 45,0 | 51,8 | 52,0 | 100 |
| K2-Horizon-0.9B-System1 | 71,5 | 45,0 | 48,2 | 47,0 | 100 |

Tokens de salida medianos:

| Modelo | GSM8K | MATH-500 | HumanEval+ | IFEval | Chat |
|---|---:|---:|---:|---:|---:|
| K2-Horizon-0.9B, sin pensamiento | 322 | 1.580 | 219 | 105 | 36 |
| K2-Horizon-0.9B-System1 | 183 | 317 | 161 | 215 | 113 |

Comprobacion de System 2 (esfuerzo alto, 30 prompts de matematicas, tope de 6.144 tokens): GSM8K 14/15 en ambos modelos; MATH-500 12/15 en el base frente a 11/15 en el fine-tune (dentro del ruido con 15 items); mediana de salida de 970 tokens en el base frente a 857 en el fine-tune; 1 frente a 3 respuestas alcanzaron el tope. La model card advierte que las muestras son pequenas: un corte de 100 items de MATH-500 tiene aproximadamente mas o menos 5 puntos de ruido.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,2 GB en bfloat16 para los pesos; aproximadamente 1,1 GB en MLX 4-bit o GGUF Q4_K_M, mas el coste de la cache KV segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones de 4 bits; A100, H100 o RTX 4090 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, incluidas RTX 3060/4060 y superiores; el autor lo entreno y ejecuto en un MacBook Air M4 de 16 GB.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), MLX (variantes 8-bit y 4-bit), llama.cpp, Ollama y LM Studio mediante los GGUF Q8_0 y Q4_K_M.
- Latencia y throughput: no se publican cifras de latencia ni throughput; la reduccion de tokens de salida (por ejemplo, de 1.580 a 317 en MATH-500) implica una mejora proporcional en tiempo de generacion a igual velocidad por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | HumanEval+ | IFEval estricto | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| K2-Horizon-0.9B-System1 | 1,08B | No disponible | 71,5 | 45,0 | 48,2 | 47,0 | Apache 2.0 |
| K2-Horizon-0.9B (base, sin pensamiento) | 1,08B | No disponible | 68,5 | 45,0 | 51,8 | 52,0 | No disponible en la informacion |
| K2-Horizon-0.9B (base, esfuerzo alto) | 1,08B | No disponible | 14/15 (30 prompts) | 12/15 (15 prompts) | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos de benchmarks de otros modelos de tamano comparable en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 1,08B; la model card no documenta evaluaciones de veracidad factual.
- Las muestras de evaluacion son pequenas (100 items en MATH-500, 15 en la comprobacion de System 2), con un margen de error de aproximadamente mas o menos 5 puntos, por lo que las diferencias frente al base pueden no ser significativas.
- El fine-tune pierde rendimiento frente al base en HumanEval+ (48,2 frente a 51,8) e IFEval estricto (47,0 frente a 52,0), aunque gana en GSM8K (71,5 frente a 68,5).
- El conjunto de entrenamiento es muy reducido (142 ejemplos, 134 de entrenamiento, mayoritariamente matematicas), lo que limita la generalizacion a otros dominios.
- El modelo base en modo sin pensamiento filtraba etiquetas think en 72 de 684 respuestas y truncaba el 9,5% de las salidas; tras el entrenamiento los filtrados bajan a 3 y los truncamientos al 2,9%, pero no desaparecen.
- Para problemas dificiles, el modo de alto esfuerzo sigue siendo claramente superior a System 1; usar `none` por defecto en tareas complejas puede degradar la calidad.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base IFM/K2-Horizon-0.9B en la informacion disponible, lo que conviene verificar antes de un despliegue comercial.
- El modelo requiere `trust_remote_code=True` por el codigo remoto de la arquitectura k2_horizon, lo que implica ejecutar codigo no auditado.
- No hay informacion sobre sesgos, datos de preentrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Variante MLX 8-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-4bit
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/k2-horizon-system1-distill
- Paper de referencia (Distilling System 2 into System 1, Yu et al., 2024): https://arxiv.org/abs/2407.06023
