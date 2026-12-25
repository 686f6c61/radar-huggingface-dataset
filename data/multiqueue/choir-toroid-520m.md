# Multiqueue/choir-toroid-520m

## Resumen

Choir Toroid-520M (identificador interno `toroid-500m-spiral`) es un modelo de lenguaje base de 520,21 millones de parámetros desarrollado por Multiqueue. Se trata de un transformer recurrente en profundidad de pesos compartidos, con una arquitectura propia denominada Toroid Transformer v2, que sustituye el apilamiento estándar de capas por un núcleo recurrente que se ejecuta N veces, permitiendo variar la profundidad efectiva en inferencia sin cambiar los pesos.

El modelo se ha preentrenado desde cero en CUDA/C++ nativo (herramienta `choir_cli`) sobre 5.243 mil millones de tokens, con un optimizador Moonlight Muon y un currículum progresivo de profundidad de recurrencia (N máximo de 2 a 6). Su relevancia actual no radica en el rendimiento bruto, sino en su enfoque de interpretabilidad mecanicista: el repositorio publica los 83 checkpoints cronológicos cada 1.000 pasos, lo que permite estudiar la dinámica de representaciones a lo largo del entrenamiento, además de incluir mapas de alineación representacional entre familias de modelos (Xenobrane).

Es un modelo solo de texto, en inglés, con licencia Apache 2.0 y pesos en safetensors. No está ajustado para instrucciones ni para chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toroid Transformer v2: 2 capas Prelude + 6 x N núcleo Toroid con pesos compartidos + 2 capas Coda |
| Parametros totales | 520.212.992 (520,21 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el preentrenamiento usa S = 1024 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); 83 checkpoints adicionales en `checkpoints/` |
| Ancho / atencion | D = 2048, 16 cabezas de consulta, 4 cabezas KV (GQA), D_h = 128, QK-RMSNorm |
| Feed-forward | SwiGLU, intermediate_size = 5120 |
| Codificacion posicional | RoPE de mitad partida (theta = 500.000) |
| Profundidad efectiva | 10L (N=1), 28L (N=4), 40L (N=6), 76L (N=12) |
| Tokens de preentrenamiento | 5,243 mil millones (80.000 pasos x 65.536 tokens/paso) |
| Tokenizador | BPE de SmolLM2 con vocabulario V = 49.152 |
| Tamano del repositorio | 86,4 GB (incluye todos los checkpoints) |

## Arquitectura y entrenamiento

La arquitectura combina un preludio de 2 capas, un núcleo recurrente de 6 capas con pesos compartidos que se itera N veces, y una coda de 2 capas. El puente de recurrencia emplea inyección doblemente normalizada, una base de fase de Fourier de 16 dimensiones y una compuerta con fuga en tiempo continuo (`dt = 1/(N-1)`). Gracias a ello la profundidad efectiva es configurable en inferencia: 10 capas con N=1 hasta 76 capas con N=12, sin modificar el número de parámetros. La atención usa GQA (16 cabezas de consulta, 4 de clave/valor) con QK-RMSNorm y RoPE de mitad partida con theta 500.000.

El entrenamiento se realizó en CUDA/C++ nativo sobre 5.243 mil millones de tokens en 80.000 pasos de 65.536 tokens con secuencia de 1.024. El optimizador es Moonlight Muon (5 pasos de Newton-Schulz sobre matrices ocultas 2D) con AdamW para embeddings, normalizaciones y compuertas. El currículum fue de espiral sobre 7 dominios con profundidad de recurrencia progresiva (N máximo 2 -> 3 -> 4 -> 6). El repositorio conserva 83 checkpoints cronológicos cada 1.000 pasos más dos bifurcaciones naturales (`step-026000-fork` y `step-050000-fork`) para medir techos de ruido SGD entre ejecuciones. Existe un checkpoint de continuación orientado por mapa Xenobrane (`choir-toroid-520m-surgical`) con +22,94 M de tokens que reporta una reducción 5,0x en la brecha de PPL en datos reservados.

## Capacidades

- Generación de texto en inglés como modelo base preentrenado.
- Razonamiento multihop (65,0 % con N=4 según la evaluación del autor) y analogías/conocimiento del mundo (90,0 % con N=4).
- Profundidad de cómputo adaptativa en inferencia: el mismo modelo responde con 10, 16, 28, 52 o 76 capas efectivas según el valor de N.
- Modelado de lenguaje general, matemáticas y razonamiento según las métricas de perplejidad por dominio del autor.
- No dispone de ajuste por instrucciones, chat, tool calling, function calling ni modo de razonamiento explícito.
- No soporta visión, audio ni multimodalidad.
- Multilingüismo limitado al inglés.
- Su principal capacidad especial es investigativa: alineación representacional con otras familias de modelos (Xenobrane) e interpretabilidad mecanicista a lo largo del entrenamiento.

## Casos de uso

- Investigación en interpretabilidad mecanicista: los 83 checkpoints permiten trazar cómo evolucionan las representaciones y los circuitos internos a lo largo del entrenamiento, algo imposible con un único punto final.
- Estudio de profundidad de recurrencia: se puede fijar N=1, 2, 4, 8 o 12 y medir el compromiso entre profundidad efectiva, coste computacional y perplejidad (por ejemplo, 19,79 frente a 18,25 en `val_general`).
- Evaluación de dinámicas de optimizadores: las bifurcaciones en el paso 26.000 y 50.000 permiten estimar techos de ruido SGD entre repeticiones del entrenamiento.
- Fine-tuning experimental en tareas concretas de dominio inglés con un presupuesto de VRAM reducido (520 M de parámetros en BF16).
- Análisis de alineación representacional: comparar los espacios de representación del modelo con otros de hasta 763 B usando los mapas Xenobrane reportados (CKA de 0,915 en el conjunto de 7 familias).
- Prototipado de investigación sobre transformers de pesos compartidos frente a transformers apilados convencionales de tamaño comparable.
- Estudio de currículums de entrenamiento por dominios y de espirales progresivas, dado que el autor documenta la composición de 7 dominios.

## Benchmarks y rendimiento

Resultados publicados por el autor en el paso 80.000, medidos con `choir_cli` nativo en C++:

| Benchmark | N = 1 (10L) | N = 2 (16L) | N = 4 (28L) | N = 8 (52L) | N = 12 (76L) |
|---|---:|---:|---:|---:|---:|
| PPL `val_general` | 19,79 | 18,52 | **18,25** (0,903 BPB) | 18,26 | 18,27 |
| PPL `val_math` | 4,30 | 4,03 | **3,99** (0,766 BPB) | 3,99 | 3,99 |
| PPL `val_easy` | 2,70 | 2,62 | **2,61** | 2,61 | 2,61 |
| PPL `val_reasoning` | 1,51 | 1,51 | **1,51** | 1,51 | 1,51 |
| Razonamiento multihop | 56,7 % | 63,3 % | **65,0 %** | 63,3 % | -- |
| Analogía / mundo | 85,0 % | 90,0 % | **90,0 %** | 90,0 % | -- |

Alineación representacional Xenobrane (excluida de la tabla de referencia del autor):

| Conjunto | Métrica | Resultado | Posición |
|---|---|---|---|
| 7 familias frontera (1.000 conceptos, 33 M--763 B) | 25-NN mutuo | 69,49 % (CKA lineal 0,915) | supera a DeepSeek-V4.1 763B (65,63 %) e Inkling-2-Mini (69,04 %) |
| 10.000 artículos vitales de Wikipedia en 20 dominios (azar = 0,25 %) | 25-NN mutuo | 59,69 % (CKA lineal 0,899, 239x azar) | #2 de 7, detrás de NemoChonk-95B (62,85 %) y delante de Inkling-2-Mini (59,17 %), RoBERTa-Base (54,23 %), LFM3-1.7B (49,75 %) y Qwen4-35B (49,65 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo en BF16 (520,21 M de parámetros) requiere aproximadamente 1,3--1,5 GB de memoria, más la caché KV y activaciones según el valor de N. Con cuantización de 8 bits o 4 bits (no publicada por el autor) bajaría a ~0,6--0,8 GB.
- GPU recomendadas: cabe con holgura en cualquier GPU de consumo con 4 GB o más (RTX 3060, RTX 4070, RTX 4090). Con N=12 y secuencia 1.024 el coste computacional aumenta en proporción a la profundidad efectiva.
- Despliegue: los pesos están en safetensors BF16, por lo que son compatibles con cargadores estándar de la biblioteca `safetensors`/Transformers solo si el código de la arquitectura Toroid Transformer v2 está disponible. La inferencia de referencia del autor se realizó con `choir_cli` en C++/CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay ficheros GGUF.
- Latencia y throughput: no disponible.
- El repositorio completo ocupa 86,4 GB por incluir los 83 checkpoints; para inferencia basta el `model.safetensors` de la raíz.

## Comparativa con modelos similares

No hay datos comparativos publicados frente a modelos de tamaño comparable. Los únicos datos disponibles son las comparaciones de alineación representacional del autor frente a modelos de otros órdenes de magnitud, que no son equivalentes en propósito ni en parámetros:

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Resultado Xenobrane (7 familias) |
|---|---|---|---|---|---|
| Choir Toroid-520M | 520,21 M | No disponible | Base, transformador recurrente de pesos compartidos | Apache 2.0 | 69,49 % |
| DeepSeek-V4.1 | 763 B | No disponible | Base / razonamiento | No disponible | 65,63 % |
| Inkling-2-Mini | No disponible | No disponible | Base | No disponible | 69,04 % |
| NemoChonk-95B | 95 B | No disponible | Base | No disponible | No disponible (62,85 % en Wikipedia) |

Para referencia en modelos pequeños de la misma escala no se dispone de comparativas de perplejidad o benchmarks con este modelo en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no está ajustado a instrucciones, chat ni preferencias (sin RLHF/DPO documentado). Responderá como continuador de texto, no como asistente.
- Solo inglés; el vocabulario BPE tiene 49.152 entradas y el entrenamiento se hizo íntegramente en inglés.
- La longitud de contexto no está publicada; la secuencia de entrenamiento es S = 1024, por lo que la extrapolación a contextos más largos no está verificada.
- No hay ficheros GGUF ni cuantizaciones oficiales; el despliegue con herramientas de consumo (llama.cpp, Ollama) requiere conversión propia y código de arquitectura adaptado.
- Riesgo de alucinación propio de un modelo base de 520 M con 5.243 mil millones de tokens de entrenamiento; no se han publicado evaluaciones de hechos ni de seguridad.
- La arquitectura Toroid Transformer v2 es novedosa y propia del autor: sin código de modelado público en el repositorio, la integración en Transformers u otros frameworks puede requerir trabajo adicional.
- Los benchmarks de razonamiento son escalas reducidas (multihop y analogía) y no sustituyen evaluaciones estándar (MMLU, HumanEval, GSM8K), que no se han publicado.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero al ser un modelo base sin ajuste de seguridad, cualquier aplicación en producción debe evaluar sesgos y contenido dañino.
- El perfil nativo en CUDA/C++ (`choir_cli`) es específico del autor; parte de las métricas dependen de ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multiqueue/choir-toroid-520m
- Checkpoint de continuación por mapa Xenobrane: https://huggingface.co/Multiqueue/choir-toroid-520m-surgical
- Writeup y visores 3D interactivos: https://azoa.online/writing/an-fmri-for-llms.html
