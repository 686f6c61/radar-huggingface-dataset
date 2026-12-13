# ibrahim14072003/Qwen2.5-1.5B-Instruct-s1K-merged

## Resumen

Qwen2.5-1.5B-Instruct-s1K-merged es un ajuste fino del modelo Qwen2.5-1.5B-Instruct de Alibaba, entrenado por el autor independiente ibrahim14072003 aplicando la receta s1 (Muennighoff et al., 2025) sobre el conjunto de datos s1K de trazas de razonamiento. El adaptador LoRA resultante se ha fusionado en un modelo BF16 autónomo, de modo que los pesos publicados son exactamente los evaluados. El resultado es un artefacto de investigación orientado al razonamiento matemático con un presupuesto de cómputo controlado en tiempo de inferencia (budget forcing), no un modelo de producción.

El modelo parte de una arquitectura transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) con el tokenizador y la plantilla de chat de Qwen2.5. La innovación que persigue no es el rendimiento bruto, sino la reproducibilidad de un pipeline de ajuste fino con LoRA sobre hardware de consumo (una única NVIDIA RTX A2000 de 12 GB) y la caracterización honesta de sus límites: el propio autor documenta que el ajuste no mejora al modelo base y que el 63 % de las salidas no terminan de razonar antes del límite de 8.192 tokens.

Su relevancia actual es metodológica. Publica tablas completas de exactitud frente a longitud de generación en MATH-500, verificación de la fusión de pesos a nivel de logits y análisis de intervalos de confianza, lo que lo convierte en un caso de estudio útil para quien quiera entender por qué la destilación de trazas de razonamiento en modelos pequeños no siempre traslada ganancias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens configurados en la inferencia de referencia (max_model_len); la ventana nativa de Qwen2.5 es mayor, pero no se documenta en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés; el autor limita explícitamente el alcance a razonamiento matemático en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La base es Qwen2.5-1.5B-Instruct en la revisión `989aa79`, un transformer decoder-only denso con atención causal estándar y RoPE. Sobre él se aplica un ajuste LoRA con rango 64, alpha 128, dropout 0,05 y cobertura de todas las capas lineales del decoder. La fusión se realizó en FP32 y el resultado se guardó en BF16; la verificación reportada indica que la fusión en FP32 coincide con el modelo sin fusionar dentro de 0,0017 logits, y que tras el casteo a BF16, 43 de 48 posiciones de sondeo conservan el mismo token top-1 (las 5 restantes eran casi empates con margen top-2 inferior a 0,06 logits).

Los datos son s1K en la revisión `278d72b`: 896 ejemplos de entrenamiento y 100 de desarrollo, tras eliminar 4 filas por solapamiento con MATH-500. El entrenamiento usa AdamW (betas 0,9 y 0,95), weight decay 1e-4, learning rate 1e-4, 14 pasos de warm-up y decaimiento coseno hasta cero, con batch efectivo de 16 durante 5 épocas (280 actualizaciones). El modelo publicado corresponde a la época 5. No se documenta RLHF ni DPO; el pipeline es exclusivamente supervisado sobre trazas de razonamiento. La innovación operativa es el uso de budget forcing en inferencia: el modelo razona tras un encabezado `think` y responde tras uno `answer`, y como rara vez se detiene solo, se limita la fase de pensamiento a un número fijo de tokens y se fuerza el encabezado de respuesta.

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-1.5B-Instruct, con plantilla de chat nativa.
- Razonamiento matemático con formato de traza explícita (encabezados `think` y `answer`), orientado a problemas de competición tipo MATH.
- Control del presupuesto de razonamiento en tiempo de inferencia mediante budget forcing, con parada forzada y truncado a un número de tokens configurable.
- Generación determinista con decodificación greedy, que es el régimen evaluado y documentado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este ajuste concreto (aunque el modelo base Qwen2.5-Instruct lo incluye, el autor no lo evalúa ni lo garantiza tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: no evaluadas; el autor limita el alcance a razonamiento matemático en inglés.
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- Capacidades especiales: no se documentan visión, audio ni modo thinking nativo adicional al esquema de dos encabezados.

## Casos de uso

- Investigación sobre destilación de trazas de razonamiento: sirve como punto de comparación controlado frente al modelo base con el mismo formato de prompt, ya que el autor publica ambas cifras (41,2 % frente a 41,8 %) y el intervalo de confianza del efecto del entrenamiento.
- Estudio de budget forcing en modelos pequeños: permite medir la relación entre tokens de pensamiento y exactitud con los datos ya publicados (34,2 % a 256 tokens, 41,0 % a 1.024, 41,8 % a 2.048), útil para diseñar políticas de truncado en pipelines propios.
- Reproducción de pipelines LoRA en hardware de consumo: el entrenamiento cabe en una RTX A2000 de 12 GB, por lo que el repositorio sirve de plantilla para replicar el flujo completo con un solo GPU de gama media.
- Evaluación de técnicas de fusión de adaptadores: los scripts de verificación de logits y el fichero de sondeo permiten auditar el impacto del casteo a BF16 en la fidelidad del modelo fusionado.
- Docencia y formación en evaluación de modelos: las tablas de resultados con intervalos de confianza y el análisis del fallo de no terminación constituyen material didáctico sobre cómo reportar resultados negativos de forma rigurosa.
- Pruebas de integración con vLLM y transformers: el código de ejemplo con generación en dos fases y parada por token especial es directamente reutilizable para validar despliegues de modelos con esquemas de razonamiento personalizados.
- Línea base para comparativas de modelos de 1,5B en matemáticas: al estar los pesos exactos y las condiciones de evaluación documentadas, sirve como referencia reproducible en experimentos de ajuste posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre MATH-500 (500 problemas, decodificación greedy). No están verificados de forma independiente.

| Condición | Exactitud | Tokens generados medios |
|---|---:|---:|
| Razonamiento natural (hasta 8.192 tokens de pensamiento) | 41,2 % | 6.787 |
| Pensamiento limitado a 1.024 tokens | 41,0 % | 1.884 |
| Pensamiento limitado a 2.048 tokens | 41,8 % | 2.715 |
| Pensamiento limitado a 256 tokens | 34,2 % | 1.314 |
| Una extensión `Wait` forzada | 41,4 % | 7.228 |
| Modelo base con prompt "solve step by step" | 56,6 % | 808 |
| Modelo base con el mismo formato s1 | 41,8 % | 923 |

El efecto del entrenamiento a formato fijo es de −0,6 puntos porcentuales, con intervalo de confianza al 95 % de [−5,6, +4,4], por lo que no es estadísticamente significativo. El 63 % de las salidas no terminan de razonar antes del límite de 8.192 tokens, que es el principal modo de fallo documentado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, más caché KV y overhead; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB (estimaciones a partir del número de parámetros; no hay variantes cuantizadas publicadas).
- GPU recomendadas: NVIDIA RTX A2000 12 GB (la usada en el entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100. Cabe holgadamente en cualquier GPU de consumo con 8 GB o más.
- Despliegue: vLLM es la vía documentada y la empleada en la evaluación de referencia, con `dtype="bfloat16"` y `max_model_len=16384`. También carga con transformers mediante `AutoModelForCausalLM`. No se documentan recetas para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluación reporta longitudes de generación medias, pero no tiempos por petición ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen2.5-1.5B-Instruct-s1K-merged | 1,54B | 16.384 configurados en inferencia | 41,2 % (natural) / 41,0 % (1.024 tokens) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | superior, no detallado aquí | 56,6 % con prompt paso a paso; 41,8 % en formato s1 | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Adaptador LoRA sin fusionar (mismo autor) | 1,54B + adaptador | igual | mismas cifras por época, ver repositorio del adaptador | Apache 2.0 | Hugging Face |

La comparación relevante es interna: el ajuste no supera al modelo base en ninguno de los regímenes medidos, y el propio autor recomienda usar el base con prompting de cadena de pensamiento para maximizar exactitud. No se dispone de datos de otros modelos de 1,5B evaluados bajo el mismo protocolo en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste no mejora al modelo base: la diferencia de −0,6 puntos porcentuales no es significativa y el base con prompting paso a paso alcanza 56,6 %.
- El 63 % de las salidas no terminan de razonar antes del límite de 8.192 tokens; sin budget forcing, el coste en tokens es muy alto (6.787 tokens medios para 41,2 % de exactitud).
- Evaluación con una sola semilla y decodificación greedy; no hay estimación de varianza entre semillas.
- Ajuste con LoRA en lugar de fine-tuning completo, lo que limita la capacidad de modificar representaciones profundas.
- Alcance restringido a razonamiento matemático en inglés; no se ha evaluado para seguridad, chat general ni otras lenguas.
- Riesgo de alucinación en razonamientos matemáticos no verificado: el modelo puede producir cadenas plausibles con conclusiones incorrectas, y no hay verificación automática en el pipeline.
- Sesgos: no documentados por el autor; hereda los del modelo base Qwen2.5-1.5B-Instruct, que tampoco se analizan aquí.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin evaluación de seguridad, no se recomienda su despliegue en producción sin auditoría adicional.
- Sin variantes cuantizadas publicadas ni recetas para motores distintos de vLLM y transformers.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahim14072003/Qwen2.5-1.5B-Instruct-s1K-merged
- Adaptador LoRA del mismo autor: https://huggingface.co/ibrahim1522025/Qwen2.5-1.5B-Instruct-s1K-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset s1K: https://huggingface.co/datasets/simplescaling/s1K
- Paper de la receta s1: https://arxiv.org/abs/2501.19393
- Código y notebook: https://github.com/Mibrahim2003/NLP-Project
