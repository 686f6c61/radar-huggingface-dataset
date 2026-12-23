# domain-specific-clts/l1b-mathmix-fft-25m-l7

## Resumen

`l1b-mathmix-fft-25m-l7` es un cross-layer transcoder (CLT) entrenado por el usuario `domain-specific-clts` para el modelo `meta-llama/Llama-3.2-1B`. No es un modelo de lenguaje generativo, sino una herramienta de interpretabilidad mecanicista: un transcoder que sustituye los componentes internos de Llama-3.2-1B para analizar qué características (features) se activan durante la inferencia y cómo se conectan entre capas. Se obtiene mediante fine-tuning completo del CLT base `mntss/clt-llama-3.2-1b-524k` sobre el dominio **mathmix** (mezcla de problemas matemáticos y texto educativo).

La arquitectura mantiene la del CLT base: 16 capas con 32.768 features por capa, activación JumpReLU, decoders cross-layer, lectura desde `hook_resid_mid` y escritura en `hook_mlp_out`, con pesos en bfloat16 y formato `circuit-tracer`. El entrenamiento consume 24.985.600 tokens en una época con coeficiente de dispersión L0 = 7 y learning rate 2e-05.

Su relevancia radica en que mejora sustancialmente al CLT base en el dominio matemático: la varianza explicada media sube de 0,6198 a 0,7496, el KL baja de 2,4660 a 1,0623 y el top-1 sube de 0,3926 a 0,5927, con una diferencia pareada de +0,0521 ± 0,0037 en el score de replicación de grafo (177 de 200 prompts por delante del baseline).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) sobre Llama-3.2-1B: 16 capas x 32.768 features, activacion JumpReLU, decoders cross-layer |
| Parametros totales | no disponible (el nombre del repo sugiere ~25M de parametros entrenables, no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 64 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponibles (el modelo base es Llama-3.2-1B, multilingue) |
| Licencia | no disponible |
| Formato de pesos | formato circuit-tracer, bfloat16 |

## Arquitectura y entrenamiento

El CLT opera como un transcoder que reemplaza componentes del transformer de Llama-3.2-1B. Cada una de las 16 capas contiene 32.768 features con activación JumpReLU y decoders que escriben en capas posteriores (cross-layer). Lee la activación residual intermedia (`hook_resid_mid`) y escribe en la salida del bloque MLP (`hook_mlp_out`). Los parámetros entrenables son `W_enc`, `b_enc`, `log_threshold`, `W_dec` y `b_dec`, todos en fp32 durante el fine-tuning.

El entrenamiento es un fine-tune completo del CLT base `mntss/clt-llama-3.2-1b-524k` sobre una mezcla de datos por proporción de tokens: `orca-math-word-problems-200k` (46 %), `OpenMathInstruct-2` (36 %), `fineweb-edu` (15 %) y `gsm8k` (3 %, que quedó 11,1M tokens por debajo de su cuota del 25 %). Se usó una muestra aleatoria de documentos completos, 24.985.600 tokens en una época, coeficiente de dispersión L0 = 7, learning rate 2e-05 y el entrenador CLT-Forge con ventanas de 64 tokens. La ejecución se identifica como `XS25L7`.

## Capacidades

- Interpretabilidad mecanicista de Llama-3.2-1B en el dominio matemático: extracción de features y construcción de grafos de atribución.
- Reemplazo de componentes internos del modelo base para analizar distribuciones de siguiente token con el CLT insertado (métrica KL y top-1).
- Evaluación de fidelidad de sustitución (output replication score y graph replication score).
- Análisis de completitud de grafos de atribución (graph completeness).
- Especialización en prompts matemáticos y de razonamiento aritmético (mathmix).
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes.

## Casos de uso

- Análisis de circuitos en problemas matemáticos: usar el CLT para construir grafos de atribución sobre prompts de GSM8K u orca-math y localizar qué features contribuyen a la respuesta. Es adecuado porque fue entrenado específicamente sobre mathmix y mejora el baseline en varianza explicada y fidelidad.
- Auditoría de razonamiento aritmético de Llama-3.2-1B: sustituir el modelo por el CLT con `ReplacementModel` y medir KL y top-1 sobre un conjunto de validación matemático para detectar qué features codifican operaciones intermedias.
- Investigación de mecanismos de generalización: comparar grafos de atribución entre problemas de distinta dificultad para estudiar si las features compartidas corresponden a pasos de razonamiento o a plantillas superficiales.
- Estudio de dispersión y selectividad: con L0 = 7 por capa, analizar qué features permanecen activas en prompts matemáticos frente a texto general de fineweb-edu incluido en el entrenamiento.
- Validación de metodologías de interpretabilidad: usar las métricas de replicación de grafo (0,7441) y completitud (0,9255) como referencia para comparar nuevos CLTs o transcoders sobre el mismo modelo base.
- Detección de sesgos en el dominio matemático: inspeccionar features activas en problemas con enunciados similares pero distinta respuesta para identificar atajos aprendidos por el modelo base.
- Docencia y divulgación de interpretabilidad: emplear el CLT como ejemplo reproducible de cómo un transcoder cross-layer se especializa en un dominio concreto mediante fine-tuning.

## Benchmarks y rendimiento

Evaluación sobre `mathmix/val` (2.048 documentos held-out). El baseline es el CLT base `mntss/clt-llama-3.2-1b-524k`. L0 se suma sobre todas las capas; EV es varianza explicada; KL y top-1 comparan la distribución de siguiente token con el CLT insertado; los scores de grafo provienen de grafos de atribución de 200 prompts.

| CLT | L0 sum | EV mean ↑ | KL ↓ | top-1 ↑ | output repl. score ↑ | graph repl. score ↑ | paired diff vs baseline | graph compl. ↑ |
|---|---|---|---|---|---|---|---|---|
| baseline | 270 | 0,6198 | 2,4660 | 0,3926 | 0,8094 | 0,6920 | - | 0,9073 |
| XS25L7 | 252 | 0,7496 | 1,0623 | 0,5927 | 0,9203 | 0,7441 | +0,0521 ± 0,0037 (177 / 200 ahead) | 0,9255 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,4 GB en disco; los pesos están en bfloat16. La inferencia requiere cargar también el modelo base Llama-3.2-1B (~2,5 GB en bfloat16) junto con el CLT. No se especifica un requisito exacto de VRAM en la información disponible.
- GPU recomendadas: no disponible. Por el tamaño del artefacto (20,4 GB) y el modelo base de 1B, se necesita una GPU con al menos ~24 GB de VRAM para cargar todo en bfloat16; no se confirma en la model card.
- GPU de consumo: no confirmado. Una RTX 4090 (24 GB) podría ser suficiente en bfloat16, pero no hay datos oficiales.
- Opciones de despliegue: `circuit-tracer` mediante `ReplacementModel.from_pretrained("meta-llama/Llama-3.2-1B", "domain-specific-clts/l1b-mathmix-fft-25m-l7")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Capas x features | L0 sum | EV mean | KL | top-1 | graph repl. | Licencia |
|---|---|---|---|---|---|---|---|---|
| `l1b-mathmix-fft-25m-l7` (XS25L7) | Llama-3.2-1B | 16 x 32.768 | 252 | 0,7496 | 1,0623 | 0,5927 | 0,7441 | no disponible |
| `mntss/clt-llama-3.2-1b-524k` (baseline) | Llama-3.2-1B | 16 x 32.768 | 270 | 0,6198 | 2,4660 | 0,3926 | 0,6920 | no disponible |

No se dispone de datos de otros CLTs comparables en la información proporcionada.

## Limitaciones y advertencias

- El CLT está especializado en mathmix; su fidelidad fuera del dominio matemático puede degradarse respecto al baseline, aunque no se reportan métricas fuera de dominio.
- La mezcla de entrenamiento no cumplió la cuota de gsm8k (3 % frente al 25 % objetivo, con 11,1M tokens de déficit), lo que puede sesgar la cobertura de problemas aritméticos de ese estilo.
- Es un artefacto de interpretabilidad, no un modelo para producción generativa: no debe usarse como sustituto de Llama-3.2-1B en tareas de usuario final.
- La licencia no está declarada en la información disponible; conviene verificar los términos antes de cualquier uso comercial o redistribución.
- El modelo base es Llama-3.2-1B, por lo que hereda sus sesgos y limitaciones de conocimiento.
- Las métricas de grafo se calculan sobre 200 prompts; el intervalo de confianza de la diferencia pareada (±0,0037) indica que la mejora es estadísticamente robusta en ese conjunto, pero no se reportan intervalos para el resto de métricas.
- No se especifican requisitos de VRAM, latencia ni throughput, lo que complica planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/domain-specific-clts/l1b-mathmix-fft-25m-l7
- Modelo base del CLT: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Modelo base Llama-3.2-1B: https://huggingface.co/meta-llama/Llama-3.2-1B
- Librería circuit-tracer: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
