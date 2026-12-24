# lemoncmd/duo-scaling-tinystories-small

## Resumen

`lemoncmd/duo-scaling-tinystories-small` es un repositorio de investigación que contiene una rejilla de cinco modelos de difusión discreta de estado uniforme (uniform-state discrete diffusion) denominados Duo (`duo_base`), entrenados sobre distintos subconjuntos anidados del dataset TinyStories para estudiar leyes de escalado respecto al volumen de datos. Lo publica el usuario de Hugging Face `lemoncmd` y tiene como objetivo servir como material reproducible de un estudio de fracciones de datos (0,01 %, 1 %, 5 %, 10 % y 100 % de los bloques de entrenamiento), no como modelo listo para producción.

Cada uno de los cinco modelos es idéntico salvo por el tamaño del conjunto de entrenamiento: un backbone DiT (Diffusion Transformer) de 12 bloques, dimensión oculta 768 y 12 cabezas, con 169.627.218 parámetros en el backbone, contexto de 1.024 tokens y tokenizador GPT-2 (vocabulario de 50.258 entradas). El algoritmo es `duo_base`, difusión discreta de estado uniforme entrenada sobre el NELBO exacto con una programación de ruido log-lineal.

El repositorio ocupa 520,4 GB porque incluye checkpoints completos (pesos crudos, EMA, estado del optimizador y del muestreador) en 40 pasos fijos por cada una de las cinco ejecuciones, además de métricas y evaluaciones post-hoc. En la fecha de la información, el entrenamiento seguía en curso (objetivo de 1.000.000 de pasos) y cuatro de las cinco ejecuciones habían alcanzado dicha cifra; la fracción de 0,05 estaba en 650.000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con difusión discreta de estado uniforme (`duo_base`) |
| Parametros totales | 169.627.218 (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoints publicados en bf16 / precisión mixta; no se documentan versiones GGUF o cuantizadas) |
| Idiomas soportados | no disponible (dataset monolingüe en inglés, TinyStories) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch Lightning checkpoints (`.ckpt`), además de archivos `.npy`, `.npz` y `.jsonl` de métricas y evaluación |

## Arquitectura y entrenamiento

El modelo sigue la familia Duo, una formulación de difusión discreta de estado uniforme en la que la distribución de corrupción es la uniforme sobre el vocabulario y el entrenamiento optimiza el NELBO exacto, con una programación de ruido log-lineal y sin currículo ni destilación. El backbone es un DiT de configuración `small`: 12 bloques, hidden size 768, 12 cabezas de atención, 169.627.218 parámetros, contexto de 1.024 tokens, embeddings no atados (`untied embeddings`), tokenizador GPT-2 de 50.258 entradas y dropout de 0,1.

El entrenamiento es idéntico en las cinco ejecuciones: AdamW con learning rate 3e-4 constante tras 2.500 pasos de calentamiento, weight decay 0, gradient clipping 1.0, EMA con decaimiento 0.9999, precisión mixta bf16 y lote global de 512 secuencias × 1.024 tokens (4 GPU × micro-batch 32 × acumulación de gradiente 4), semilla 1, con un objetivo de 1.000.000 de pasos. Los datos son TinyStories (revisión `f54c09fd`), tokenizados con GPT-2 y unidos con `<|endoftext|>` en bloques de 1.024 tokens: 462.709 bloques de entrenamiento (unos 474 M de tokens) y 4.647 bloques de validación. Cada fracción *f* usa los primeros ⌊*f*·*N* + 0,5⌋ bloques de una permutación fija con semilla 20250927, de modo que los subconjuntos están anidados. El código es una versión modificada de `s-sahoo/duo` (rama de estudio de escalado), con commits registrados por ejecución en `code_sha`.

Estado de las cinco ejecuciones (NELBO de validación con pesos EMA, nats/token):

| Fraccion | Bloques (1.024 tokens) | Paso | Epocas | Val NELBO | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0,0001 | 46 | 1.000.000 | 11.130.435 | 15,0000 | 228 |
| 0,01 | 4.627 | 1.000.000 | 110.655 | 4,0706 | 205 |
| 0,05 | 23.135 | 650.000 | 14.385 | 2,3543 | 140 |
| 0,1 | 46.271 | 1.000.000 | 11.065 | 1,6703 | 221 |
| 1,0 | 462.709 | 1.000.000 | 1.107 | 1,2900 | 212 |

## Capacidades

- Generación de texto mediante muestreo ancestral iterativo (denoising) sobre el proceso de difusión discreta, no mediante decodificación autorregresiva convencional.
- Modelado de lenguaje con puntuación de secuencias a través del NELBO, útil para análisis de likelihood por token.
- Recuperación de tokens corruptos (`corrupt-token recovery`): el repositorio incluye código y resultados para restaurar bloques completos con ruido a *t* = 0,25, 0,5 y 0,75 mediante muestreador ancestral.
- Registro de entropías por token en proceso de corrupción y recuperación (`H_t`, `H_0`) y máscaras empaquetadas en bits de tokens perturbados y corregidos.
- Trazabilidad de trayectorias de entrenamiento: pesos crudos y EMA, estado del optimizador y del bucle/muestreador en 40 pasos fijos por ejecución (denso al principio y cada 50k en las fases tardías).
- Análisis de leyes de escalado respecto al volumen de datos y de normas de pesos (`norms_raw.jsonl`, `norms_ema.jsonl` cada 500 pasos).
- No dispone de soporte documentado de tool calling, agentes, modo razonamiento, visión ni audio.
- No hay información sobre capacidades multilingües más allá del inglés presente en TinyStories.

## Casos de uso

- Estudio de leyes de escalado en datos limitados: comparar el NELBO de validación entre las cinco fracciones (15,0000 frente a 1,2900 nats/token) permite ajustar curvas de rendimiento frente a tokens vistos y calibrar cuántos datos hacen falta antes de saturar. Es el uso principal del repositorio.
- Investigación sobre difusión discreta de estado uniforme: los 40 checkpoints por ejecución permiten analizar la evolución temporal de la pérdida, las normas de pesos y la calidad de muestreo frente al número de pasos, sin reentrenar.
- Reproducción de experimentos: los checkpoints incluyen estado del optimizador y del muestreador, y los `code_sha` y `run_info.json` fijan versiones, semillas y permutaciones, de modo que otro grupo puede reanudar o replicar exactamente una ejecución.
- Reanudación y ajuste fino controlado: como el checkpoint guarda pesos crudos y EMA por separado, se puede hacer fine-tuning desde cualquier paso intermedio o usar los pesos EMA (los usados en la evaluación) como punto de partida estable.
- Evaluación de la calidad de recuperación de tokens: el código `eval_recovery.py` y los datos `.npz` permiten medir la fidelidad del muestreador ancestral a distintos niveles de ruido, útil para validar implementaciones de difusión discreta.
- Docencia sobre modelos generativos no autorregresivos: los modelos son pequeños (169,6 M de parámetros, contexto de 1.024) sobre TinyStories, y la rejilla de diez modelos sobre el dataset TinyStories ofrece un caso didáctico de un solo dataset con cinco réplicas controladas.
- Análisis de correlación entre normas de pesos y NELBO: los ficheros de normas cada 500 pasos y las métricas de entrenamiento permiten estudiar fenómenos de dinámica de entrenamiento (por ejemplo, los cambios en las normas) y su relación con el sobreajuste en subconjuntos de 46 bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son NELBO de validación (nats/token, pesos EMA, primeros 4.608 de los 4.647 bloques de validación, ruido fijo, calculado cada 500 pasos):

| Fraccion de datos | Paso | Val NELBO (nats/token) |
|---|---|---|
| 0,0001 | 1.000.000 | 15,0000 |
| 0,01 | 1.000.000 | 4,0706 |
| 0,05 | 650.000 | 2,3543 |
| 0,1 | 1.000.000 | 1,6703 |
| 1,0 | 1.000.000 | 1,2900 |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- El entrenamiento se realizó en 4 GPU con precisión mixta bf16 y micro-batch 32 (lote global 512 × 1.024 tokens); 1.000.000 de pasos supusieron entre 205 y 228 horas de entrenamiento según la ejecución. El modelo de las GPU no se especifica en la información disponible.
- VRAM estimada para inferencia: no disponible en la información; con 169,6 M de parámetros en bf16 los pesos rondan los 340 MB, a los que habría que sumar activaciones y caché para contexto de 1.024 tokens, que no están cuantificados.
- GPU recomendadas: no disponible; ningún modelo concreto se menciona. En cualquier caso, por tamaño de pesos, un único acelerador consumer con memoria suficiente para el formato del checkpoint (sin el estado del optimizador) debería bastar, aunque no hay datos verificados.
- Opciones de despliegue: no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI. El consumo previsto es vía PyTorch (`torch.load`), tal como se muestra en la model card, cargando únicamente las claves `backbone.` y aplicando las sombras EMA si se desea el estado evaluado.
- Latencia y throughput: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 520,4 GB, por lo que descargar los 5 conjuntos de 40 checkpoints completos exige capacidad de disco considerable; los checkpoints incluyen estado del optimizador (el paso 0 ocupa aproximadamente la mitad por no tenerlo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lemoncmd/duo-scaling-tinystories-small | 169,6 M (backbone) | 1.024 tokens | Difusión discreta de estado uniforme (Duo) | Apache-2.0 | Hugging Face (backup de checkpoints en curso) |
| s-sahoo/duo (repositorio base) | no disponible | no disponible | Difusión discreta de estado uniforme (Duo) | no disponible en la informacion | Código en GitHub; se menciona la rama de estudio de escalado |
| Modelos GPT-2 `small` entrenados sobre TinyStories | 124 M | 1.024 tokens | Autorregresivo (transformer) | no disponible | Ampliamente disponibles en la comunidad (familias TinyStories), pero sin referencia concreta en la información |
| Modelos DiT de difusión de texto para TinyStories | no disponible | no disponible | Difusión (variantes) | no disponible | No se ha identificado una alternativa concreta en la información |

No hay disponibles datos de rendimiento comparativos (MMLU, perplejidad o NELBO) de los modelos alternativos dentro de la información proporcionada; la única comparativa numérica posible es interna, entre las cinco fracciones de datos del propio estudio.

## Limitaciones y advertencias

- Modelo de investigación: la model card declara explícitamente que el entrenamiento está en curso y que el repositorio es un backup de checkpoints de la rejilla, no un modelo finalizado ni validado para producción.
- Sesgos: TinyStories contiene texto sintético en inglés de temática infantil; cualquier sesgo del generador del dataset se hereda. No hay evaluación de sesgos en la información.
- Riesgo de alucinación y coherencia: con 46 bloques (fracción 0,0001) el NELBO de validación es de 15,0000 nats/token frente a 1,2900 de la fracción completa, lo que indica que el modelo con subconjunto mínimo es extremadamente limitado y probablemente sobreajustado. El modelo de fracción 1,0 se entrenó sobre menos de 474 M de tokens, por debajo de modelos de lenguaje estándar de su tamaño.
- Limitaciones de contexto e idioma: contexto de 1.024 tokens y datos exclusivamente en inglés; no hay evaluación multilingüe.
- Restricciones de licencia: Apache-2.0 es permisiva para uso comercial, pero el dataset TinyStories tiene su propia licencia y condiciones que deben respetarse al usar los derivados.
- Caveat de producción: el muestreo requiere proceso iterativo (muestreador ancestral) que no está optimizado en este repositorio; no hay benchmarks de latencia ni integración con servidores de inferencia estándar. Los checkpoints incluyen estado del optimizador, lo que obliga a filtrar las claves para obtener los pesos del backbone.
- Reproducibilidad: la ordenación de los datos depende del paso del optimizador y no del diseño de las GPU, según la model card, pero la fracción 0,0001 se desvía del resto (46 bloques, menos que un lote global, con pasadas encadenadas de 10 a 13 repeticiones por paso), por lo que no es comparable en igualdad de condiciones de optimización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-tinystories-small
- Repositorio de código base citado en la model card: https://github.com/s-sahoo/duo
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
