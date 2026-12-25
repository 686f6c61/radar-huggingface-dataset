# Multiqueue/braid-toroid-520m

## Resumen

Choir Toroid-520M (`braid-toroid-520m`) es un modelo de lenguaje de tipo base, desarrollado por el usuario Multiqueue, con 520,21 millones de parametros y entrenado desde cero en CUDA/C++ nativo (`choir_cli`) sobre 5.243 mil millones de tokens. Su interes principal no es el rendimiento bruto, sino su arquitectura experimental: un transformer recurrente de profundidad variable con pesos compartidos en el nucleo, inspirado en el paradigma de "Toroid Transformer v2". El modelo aplica una fase continua (base de Fourier de 16 dimensiones) y una compuerta `dt` dependiente de la profundidad efectiva, de modo que el mismo bloque de pesos se reutiliza `N` veces.

El modelo esta pensado para investigacion en interpretabilidad mecanica, estudio de dinamicas de representacion a lo largo de checkpoints de entrenamiento y analisis de profundidad recurrente. La model card lo describe explicitamente como un modelo base no afinado para instrucciones ni chat. Se publica bajo licencia Apache 2.0 y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toroid Transformer v2: transformer recurrente con pesos compartidos en el nucleo, atencion con GQA y RoPE, preludio y coda fijos |
| Parametros totales | 520.212.992 (520,21 M) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento; no se especifica extension en inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en el checkpoint raiz) |

Datos adicionales de arquitectura proporcionados por el autor:

| Parametro | Valor |
|---|---|
| Topologia | 2 capas de preludio + 6 x N capas de nucleo Toroid con pesos compartidos + 2 capas de coda |
| Profundidad efectiva | 10L (N=1), 28L (N=4), 40L (N=6), 76L (N=12) |
| Ancho / atencion | D=2048, 16 cabezas de consulta, 4 cabezas KV (GQA), D_h=128, QK-RMSNorm |
| Feed-forward | SwiGLU con `intermediate_size = 5120` |
| Codificacion posicional | RoPE con particion mitad-mitad y `theta = 500.000` |
| Puente de recurrencia | Inyeccion con doble normalizacion, base de fase de Fourier de 16 dimensiones y compuerta con fuga `dt = 1/(N-1)` |
| Optimizador | Moonlight Muon (5 pasos de Newton-Schulz) sobre matrices ocultas 2D; AdamW para embeddings, normalizaciones y compuertas |
| Vocabulario | 49.152 tokens (tokenizador BPE de SmolLM2, embeddings compartidos) |
| Tamano del repositorio | 86,4 GB (incluye 83 checkpoints intermedios) |

## Arquitectura y entrenamiento

El modelo se basa en el paradigma "Toroid Transformer v2", un transformer recurrente con pesos compartidos: en lugar de apilar bloques independientes, tiene un preludio de 2 capas, un nucleo de 6 capas que se itera `N` veces con los mismos parametros, y una coda de 2 capas. La profundidad efectiva varia con `N` (de 10L a 76L). El puente de recurrencia combina una inyeccion con doble normalizacion, una base de fase de Fourier de 16 dimensiones y una compuerta de fuga continua con `dt = 1/(N-1)`, lo que convierte la recurrencia en un proceso de tiempo continuo condicionado por fase. La atencion usa GQA con 16 cabezas de consulta y 4 de clave-valor, con QK-RMSNorm y RoPE con `theta = 500.000`.

El entrenamiento se realizo desde cero en `choir_cli` (CUDA/C++ nativo) sobre 5.243 mil millones de tokens, en 80.000 pasos de 65.536 tokens con longitud de secuencia S=1024. Se uso un curriculum en espiral de 7 dominios y una progresion de profundidad de recurrencia (`N_max: 2 -> 3 -> 4 -> 6`). El optimizador principal es Moonlight Muon con 5 pasos de Newton-Schulz para las matrices ocultas 2D, complementado con AdamW para embeddings, normalizaciones y compuertas. El repositorio incluye 83 checkpoints cronologicos de 1.000 pasos (de `step-000000` a `step-080000`) mas dos bifurcaciones naturales (`step-026000-fork` y `step-050000-fork`) empleadas para medir el ruido SGD entre ejecuciones.

## Capacidades

- Generacion de texto autorregresiva en ingles sobre ventana de 1024 tokens.
- Razonamiento multi-salto evaluado en la model card (65,0% con N=4) y tareas de analogia/ mundo (90,0%).
- Modo de profundidad recurrente ajustable en inferencia (`N` de 1 a 12), permitiendo intercambiar computo por calidad sin cambiar los pesos.
- Capacidades interpretativas: la estructura de pesos compartidos y la fase continua permiten estudiar la dinamica de representaciones y la evolucion a lo largo de los checkpoints.
- No es un modelo instruccional: no incluye fine-tuning supervisado, RLHF ni DPO, ni soporte de tool calling o function calling.
- No tiene capacidades de vision, audio ni agentes multi-paso documentadas.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el acceso a 83 checkpoints permite analizar la emergencia de features y la alineacion de representaciones a lo largo del entrenamiento, con la misma arquitectura de pesos compartidos.
- Estudio de profundidad recurrente: comparar el rendimiento con `N=1, 2, 4, 8, 12` permite caracterizar el compromiso entre profundidad efectiva, calidad y coste de inferencia en un modelo de 520 M.
- Investigacion en alineacion de representaciones (Xenobrane): la model card reporta resultados de alineacion 25-NN entre familias, con lo que el modelo puede usarse como referencia pequena en estudios comparativos de espacios representacionales.
- Fine-tuning para dominios especificos: al ser un modelo base, puede ajustarse para tareas de clasificacion de secuencias, modelado de lenguaje de dominio o continuacion de texto en ingles.
- Experimentos de decodificacion y entrenamiento con curricula: los checkpoints intermedios permiten reproducir y estudiar el efecto de curricula en espiral y profundidad progresiva sobre la perdida.
- Evaluation harness educativo: su tamano (520 M) y su arquitectura atipica lo hacen adecuado para docencia e investigacion metodologica sobre transformers recurrentes frente a transformers apilados convencionales.
- Generacion de texto experimental con profundidad dynamic: en entornos con presupuesto de computo variable, ajustar `N` permite escalar la calidad sin recargar pesos.

## Benchmarks y rendimiento

Resultados publicados en la model card (checkpoint Step 80.000, `choir_cli` nativo):

| Benchmark | N=1 (10L) | N=2 (16L) | N=4 (28L) | N=8 (52L) | N=12 (76L) |
|---|---:|---:|---:|---:|---:|
| `val_general` PPL | 19,79 | 18,52 | **18,25** (0,903 BPB) | 18,26 | 18,27 |
| `val_math` PPL | 4,30 | 4,03 | **3,99** (0,766 BPB) | 3,99 | 3,99 |
| `val_easy` PPL | 2,70 | 2,62 | **2,61** | 2,61 | 2,61 |
| `val_reasoning` PPL | 1,51 | 1,51 | **1,51** | 1,51 | 1,51 |
| Multi-Hop Reasoning | 56,7% | 63,3% | **65,0%** | 63,3% | -- |
| Analogy / World | 85,0% | 90,0% | **90,0%** | 90,0% | -- |

Resultados de alineacion de representaciones reportados por el autor (excluidos de la referencia anterior segun la model card):

- 7-Family Frontier Xenobrane (1.000 conceptos, 33M--763B): 69,49% de 25-NN mutuo (Linear CKA = 0,915), por encima de DeepSeek-V4.1 (65,63%) e Inkling-2-Mini (69,04%).
- Balanced Full Human Knowledge (10.000 articulos vitales de Wikipedia en 20 dominios, probabilidad al azar = 0,25%): 59,69% de 25-NN mutuo (Linear CKA = 0,899, 239x al azar), posicion numero 2 de 7 modelos, por detras de NemoChonk-95B (62,85%) y por delante de Inkling-2-Mini (59,17%), RoBERTa-Base (54,23%), LFM3-1.7B (49,75%) y Qwen4-35B (49,65%).

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 520 M parametros en BF16, el peso ronda 1 GB, por lo que la huella total depende del overhead de activaciones en la fase recurrente (mas profunda a mayor `N`).
- GPU recomendadas: no disponibles de forma explicita; por tamano, cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: si, con cualquier GPU con al menos 6 GB de VRAM para BF16 y overhead de inferencia.
- Opciones de despliegue: no disponibles en la informacion proporcionada. La implementacion de referencia es `choir_cli` (CUDA/C++ nativo); los pesos estan en safetensors, que no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Choir Toroid-520M | 520,21 M | 1024 | Toroid Transformer v2 (transformer recurrente con pesos compartidos) | Apache 2.0 | Modelo base en ingles, orientado a interpretabilidad |
| SmolLM2 (rango 135M-1.7B) | 135M--1.7B | 2048--8192 | Transformer apilado convencional | Apache 2.0 | Referencia habitual en este rango; no disponible en la informacion proporcionada para comparar rendimiento |
| Pythia (rango 70M-2.8B) | 70M--2.8B | 2048 | Transformer apilado con checkpoints | Apache 2.0 | Suite con checkpoints para estudios de entrenamiento; no disponible para comparar rendimiento |

El modelo no dispone de comparaciones publicadas frente a alternativas de su misma categoria en la informacion proporcionada; las cifras de alineacion Xenobrane no son directamente equivalentes a benchmarks estandar y no se acompanan de comparativas de perplexity con SmolLM2 o Pythia.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no ajustado para instrucciones ni chat: no responde a prompts conversacionales y puede generar texto incoherente o repetitivo sin tecnicas de prompting adecuadas.
- Ventana de contexto corta (1024 tokens), limitada para tareas de documentos largos.
- Solo entrenado en ingles: no hay rendimiento fiable en castellano ni otros idiomas.
- Sesgos y alucinacion: no se han publicado evaluaciones de sesgos ni tasas de alucinacion; el modelo se entrenado con 5.243 B tokens sin filtrado documentado.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de fine-tuning y de evaluaciones de seguridad desaconseja su uso en produccion sin adaptacion y control.
- El repositorio tiene 86,4 GB por incluir 83 checkpoints intermedios; la descarga del modelo final es mucho mas pequena que el repositorio completo.
- La arquitectura recurrente con pesos compartidos y profundidad variable es experimental; el soporte en frameworks estandar (vLLM, TGI, Ollama, llama.cpp) no esta documentado.
- Las cifras de alineacion de representaciones estan marcadas como "excluidas de referencia" en la model card, por lo que su valor comparativo debe tomarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Multiqueue/braid-toroid-520m
- Checkpoint de continuacion "surgical": https://huggingface.co/Multiqueue/choir-toroid-520m-surgical
- Articulo y visualizadores 3D: https://azoa.online/writing/an-fmri-for-llms.html
