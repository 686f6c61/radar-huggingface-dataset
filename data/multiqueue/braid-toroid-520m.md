# Multiqueue/braid-toroid-520m

## Resumen

Braid Toroid-520M (etiqueta interna `toroid-500m-spiral`) es un modelo de lenguaje base de 520,21 millones de parametros desarrollado por Multiqueue. Se trata de un transformer recurrente con pesos compartidos y condicionado por fase, denominado Toroid Transformer v2, entrenado desde cero en CUDA/C++ nativo (`braid_cli`) sobre 5.243 mil millones de tokens con el optimizador Moonlight Muon y un curriculum progresivo de profundidad de recurrencia (N de 2 a 6).

Su relevancia no reside en el rendimiento absoluto, sino en su diseno experimental: expone 83 checkpoints cronologicos cada 1.000 pasos, incluidos dos forks naturales (pasos 26.000 y 50.000) para medir el ruido SGD entre ejecuciones, y publica evaluaciones de alineamiento representacional contra familias de modelos de 33M a 763B parametros. Es, por tanto, una pieza orientada a interpretabilidad mecanica, estudios de dinamica de representaciones y analisis de profundidad recurrente, no un asistente listo para produccion.

El modelo esta liberado bajo licencia Apache 2.0, solo en ingles, con pesos en safetensors (BF16) y un repositorio de 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toroid Transformer v2: transformer recurrente con pesos compartidos y condicionado por fase (2 capas Prelude + 6 x N Toroid Core + 2 capas Coda) |
| Parametros totales | 520.212.992 (520,21M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencia S = 1024) |
| Tipos de cuantizacion | No disponible; pesos publicados en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); 83 checkpoints adicionales en `checkpoints/` |

Datos arquitectonicos adicionales: ancho D = 2048, 16 cabezas de query y 4 de KV (GQA), D_h = 128, QK-RMSNorm, feed-forward SwiGLU con `intermediate_size` = 5120, RoPE half-split con theta = 500.000, vocabulario V = 49.152 con embeddings BPE de SmolLM2 (tied). Profundidad efectiva: 10L con N = 1, 28L con N = 4, 40L con N = 6 y 76L con N = 12.

## Arquitectura y entrenamiento

El nucleo del modelo es un bloque Toroid Core que se aplica repetidamente N veces compartiendo pesos, en lugar de apilar capas independientes. La conexion entre iteraciones se realiza mediante un puente de recurrencia con inyeccion doblemente normalizada, una base de fase de Fourier de 16 dimensiones y una puerta leaky de tiempo continuo con dt = 1/(N-1). Esta formulacion permite variar la profundidad efectiva en inferencia sin cambiar los pesos, lo que convierte al modelo en un banco de pruebas para estudiar como escala el rendimiento con la profundidad de recurrencia.

El entrenamiento se realizo desde cero en CUDA/C++ nativo con 80.000 pasos de 65.536 tokens cada uno (S = 1024), totalizando 5.243B tokens, con un curriculum de 7 dominios en espiral y profundidad de recurrencia progresiva (N_max: 2 -> 3 -> 4 -> 6). La optimizacion combina Moonlight Muon con 5 pasos de Newton-Schulz sobre matrices ocultas 2D y AdamW para embeddings, normalizaciones y puertas. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo estrictamente base.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento multi-salto y analogias: el autor reporta 65,0% en Multi-Hop Reasoning y 90,0% en Analogy / World con N = 4.
- Profundidad de recurrencia configurable en inferencia (N = 1, 2, 4, 8, 12), con rendimiento maximo alrededor de N = 4.
- Alineamiento representacional medible: el autor publica metricas de 25-NN mutuo y Linear CKA frente a otras familias de modelos.
- Reproducibilidad experimental: 83 checkpoints cronologicos y dos forks para medir ruido SGD.
- No dispone de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.
- No es un modelo instruido ni de chat.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el modelo permite analizar la evolucion de representaciones internas a lo largo de 80.000 pasos de entrenamiento gracias a los 83 checkpoints publicados, algo poco habitual en modelos de este tamano.
- Estudios de profundidad recurrente: al poder fijar N en inferencia, se puede medir la relacion entre profundidad efectiva (de 10L a 76L) y perplejidad o precision en tareas de razonamiento sin reentrenar.
- Analisis de ruido SGD y estabilidad del entrenamiento: los forks en los pasos 26.000 y 50.000 permiten comparar trayectorias divergentes desde el mismo estado y estimar el techo de ruido entre ejecuciones.
- Alineamiento representacional entre modelos: las metricas de 25-NN mutuo y CKA sobre 1.000 conceptos y 10.000 articulos de Wikipedia permiten usar el modelo como referencia en estudios comparativos de espacios latentes.
- Fine-tuning downstream en tareas de ingles: al ser un modelo base de 520M con licencia Apache 2.0, es adecuado como punto de partida para ajuste supervisado en clasificacion, extraccion o generacion de dominio acotado.
- Docencia y prototipado de arquitecturas recurrentes: el codigo y los checkpoints permiten reproducir un entrenamiento completo de 5.243B tokens en un modelo de medio billon de parametros, util como caso de estudio en cursos de arquitecturas de transformers.
- Banco de pruebas para tecnicas de compresion o cuantizacion: el modelo es lo bastante pequeno para experimentar con cuantizacion y comparar el impacto en tareas de razonamiento multi-salto.

## Benchmarks y rendimiento

Resultados publicados en la model card para el paso 80.000, evaluados con `braid_cli` nativo en C++:

| Benchmark | N = 1 (10L) | N = 2 (16L) | N = 4 (28L) | N = 8 (52L) | N = 12 (76L) |
|---|---:|---:|---:|---:|---:|
| `val_general` PPL | 19,79 | 18,52 | 18,25 (0,903 BPB) | 18,26 | 18,27 |
| `val_math` PPL | 4,30 | 4,03 | 3,99 (0,766 BPB) | 3,99 | 3,99 |
| `val_easy` PPL | 2,70 | 2,62 | 2,61 | 2,61 | 2,61 |
| `val_reasoning` PPL | 1,51 | 1,51 | 1,51 | 1,51 | 1,51 |
| Multi-Hop Reasoning | 56,7% | 63,3% | 65,0% | 63,3% | no disponible |
| Analogy / World | 85,0% | 90,0% | 90,0% | 90,0% | no disponible |

Alineamiento representacional (excluido de la referencia principal por el autor):

| Evaluacion | Resultado |
|---|---|
| Frontier Xenobrane, 1.000 conceptos, 7 familias (33M-763B) | 69,49% 25-NN mutuo, Linear CKA = 0,915 |
| Human Knowledge, 10.000 articulos vitales de Wikipedia, 20 dominios (azar = 0,25%) | 59,69% 25-NN mutuo, Linear CKA = 0,899 (239x azar), puesto 2 de 7 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,04 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de secuencia y batch.
- En cuantizacion de 8 bits, los pesos ocuparian unos 520 MB; en 4 bits, unos 260 MB (estimacion a partir del numero de parametros; el autor no publica recetas de cuantizacion).
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o Apple Silicon con memoria unificada.
- GPU recomendadas para entrenamiento o evaluacion a gran escala: A100, H100 o similares; para inferencia, cualquier GPU con 4 GB o mas.
- Opciones de despliegue: el autor solo menciona `braid_cli` (C++ nativo) y la libreria safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura recurrente con pesos compartidos probablemente requiera implementacion especifica.
- Latencia y throughput: no disponibles. Como referencia estructural, el coste por token crece con N, ya que el Toroid Core se ejecuta N veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Braid Toroid-520M | 520,21M | no disponible (entrenado con S = 1024) | Apache 2.0 | Transformer recurrente con pesos compartidos, condicionado por fase | Hugging Face, safetensors BF16 |
| SmolLM2-360M | 360M | 8.192 tokens (segun especificaciones habituales de la familia) | Apache 2.0 | Transformer denso estandar | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens (segun especificaciones habituales) | Apache 2.0 | Transformer denso estandar | Hugging Face |
| Pythia-410M | 410M | 2.048 tokens (segun especificaciones habituales) | Apache 2.0 | Transformer denso, con checkpoints intermedios | Hugging Face |

La diferencia clave frente a estas alternativas no es el rendimiento, sino la propuesta experimental: Braid Toroid-520M ofrece profundidad efectiva variable en inferencia, 83 checkpoints y evaluaciones de alineamiento representacional, mientras que los modelos citados son transformers densos orientados a uso general. Los datos de contexto de las alternativas son orientativos y no provienen de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni por conversacion: no responde de forma fiable a prompts de chat o de sistema.
- Solo ingles; no hay soporte multilingue documentado.
- Longitud de contexto no especificada; el entrenamiento se realizo con secuencias de 1.024 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Riesgo de alucinacion propio de un modelo base de 520M entrenado con 5.243B tokens: la perplejidad en `val_general` es de 18,25, lejos de modelos de mayor escala.
- Las metricas de alineamiento representacional (25-NN mutuo, CKA) son medidas por el propio autor y no equivalen a rendimiento en tareas generativas; la model card las excluye explicitamente de la referencia principal.
- No se documentan sesgos especificos, pero el corpus de entrenamiento no esta descrito en detalle (solo se menciona un curriculum de 7 dominios).
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- El soporte de herramientas de inferencia es minimo: no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, lo que anade coste de ingenieria para desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Multiqueue/braid-toroid-520m
- Checkpoint de continuacion con Xenobrane map-targeted: https://huggingface.co/Multiqueue/braid-toroid-520m-surgical
- Writeup y visores 3D interactivos: https://azoa.online/writing/an-fmri-for-llms.html
