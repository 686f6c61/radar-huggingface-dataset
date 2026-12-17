# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (Generation 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y un núcleo de "pozos de memoria" de modo Poisson (64 pozos en esta variante), entrenado como un flujo de gradiente de primer orden verdadero (denominado FO-b-PMX). El objetivo del experimento es aislar si el núcleo conservativo necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma rinde igual.

El modelo tiene una dimensión de 384 (etiqueta `d384`), dos capas (`l2`), no usa atención (`attention-free`) y ofrece inferencia con memoria constante. Se entrenó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto y calendario que el resto de la escalera Gen 3. Su relevancia actual es metodológica: forma parte de un estudio pre-registrado de ablación de mecanismos que compara pares de modelos de primer y segundo orden en tres corpus (OpenWebText, TinyStories y código Python), con la hipótesis de sustitución de memoria como lectura propuesta de los resultados.

La métrica principal publicada es la perplejidad de validación en bloque de 512 sobre OpenWebText: 54,02 en estado asentado (media de las tres últimas evaluaciones de 500 pasos), frente a 54,63 de su gemelo de segundo orden PMX, una diferencia de −1,1% que el autor interpreta como empate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, basado en potencial escalar y mecánica lagrangiana; pozos de memoria de modo Poisson (64) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluación en bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB); no se indica GGUF ni safetensors explícitamente |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo ("conservative language model") con potencial escalar, inspirado en mecánica lagrangiana y geometría riemanniana (geodésicas riemannianas, métrica de Jacobi). Incluye un potencial gaussiano anisotrópico, registros de modo Poisson (64 pozos de memoria en esta variante, etiqueta `pm64` y `pmx16`), integración mediante BAOAB y formulación en espacio de Fock (`parflm`). Es explícitamente no transformer, sin atención, y con inferencia de memoria constante. El modelo se entrenó como flujo de gradiente de primer orden verdadero (FO-b): los pozos y los modos rígidos se relajaron de forma exacta, sin velocidad en ningún punto.

El entrenamiento se realizó sobre `Skylion007/openwebtext` con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), coincidente con el de la escalera Gen 3. El estudio es pre-registrado (documento `First_vs_Second_Order_Series.md`, §7) e incluye dos predicciones explícitas (FBX1 y FBX2) que el autor declara como falladas (MISS). La innovación técnica destacable es la ablación controlada de mecanismos: pares de modelos de primer y segundo orden con todo lo demás idéntico, para medir el efecto de la dinámica de segundo orden con y sin pozos de memoria. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés (`pipeline_tag: text-generation`).
- Modelado de lenguaje autorregresivo evaluado mediante perplejidad en OpenWebText.
- Inferencia con memoria constante, gracias a su naturaleza sin atención.
- Formulación física conservativa (potencial escalar, dinámica lagrangiana) como mecanismo de memoria.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, matemáticas ni código en la información disponible.
- Capacidad multilingüe: no disponible; la model card solo declara inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventaja frente a un flujo de gradiente de primer orden en modelos conservativos.
- Ablación de mecanismos de memoria: al existir pares con 2, 16 y 64 pozos Poisson y con y sin segundo orden, permite medir el efecto de cada componente de forma aislada en un mismo presupuesto de tokens.
- Experimentos de inferencia con memoria constante: su naturaleza attention-free y de memoria constante lo hace adecuado para estudiar despliegue en entornos con restricciones de memoria frente a transformers de contexto largo.
- Reproducción de estudios pre-registrados: el modelo forma parte de una escalera Gen 3 con presupuesto y calendario fijos, útil para replicar resultados y validar hipótesis (como la hipótesis de sustitución de memoria).
- Evaluación de modelos de lenguaje sobre OpenWebText: sirve como referencia de perplejidad (54,02 en bloque 512) dentro de la familia SemSimula.
- Docencia y divulgación sobre modelos basados en energía y física: ilustra cómo se entrena un modelo de lenguaje con potencial escalar y dinámica lagrangiana en lugar de atención.
- Línea base para código y texto corto: el mismo diseño se ha entrenado en TinyStories y Python (variantes del estudio), lo que permite comparar el comportamiento del mecanismo en distintos dominios.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Corpus | Tokens | Orden | Perplejidad validación (bloque 512) |
|---|---|---:|---|---:|
| FO-b-PMX (este modelo) | OpenWebText | 532,5M | Primer orden, 64 pozos | 54,02 |
| PMX | OpenWebText | 532,5M | Segundo orden, 64 pozos | 54,63 |
| FO-b-PMX-K16 | OpenWebText | 532,5M | Primer orden, 16 pozos | 53,73 |
| PMX-K16 | OpenWebText | 532,5M | Segundo orden, 16 pozos | 54,24 |
| FO-b-PM2-PMX16 | OpenWebText | 532,5M | Primer orden, 2 pozos | 53,81 |
| PM2-PMX16 | OpenWebText | 532,5M | Segundo orden, 2 pozos | 54,71 |
| FO-b-OWT | OpenWebText | 532,5M | Primer orden, sin pozos | 61,16 |
| SR2 | OpenWebText | 532,5M | Segundo orden, sin pozos | 58,32 |

Notas del autor: perplejidad asentada de 54,02 (media de las tres últimas evaluaciones: 53,95, 54,16 y 53,96); mejor valor 52,18 en el paso 31.000. Diferencia frente al gemelo de segundo orden: −1,1%, interpretada como empate. En el resto de la escalera: TinyStories sin pozos +2,3% (peor en primer orden), con 2 pozos −0,5%; Python sin pozos +9,2%, con 2 pozos −1,6%. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 0,3 GB, lo que sugiere que el modelo cabe en GPUs de consumo, aunque no se confirma el tamaño en parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio (0,3 GB), pero no confirmada en la información.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch, por lo que el despliegue sería mediante código PyTorch propio.
- Latencia y throughput: no disponibles. La arquitectura sin atención y de memoria constante podría reducir el coste de memoria en contextos largos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FO-b-PMX (este modelo) | no disponible (d384, l2) | no disponible | 54,02 | CC-BY-4.0 | Hugging Face |
| PMX (gemelo segundo orden) | no disponible (d384, l2) | no disponible | 54,63 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 | no disponible (d384, l2) | no disponible | 53,73 | CC-BY-4.0 | Hugging Face |
| FO-b-OWT (sin pozos) | no disponible (d384, l2) | no disponible | 61,16 | CC-BY-4.0 | Hugging Face |

La comparación natural es con los pares de la misma escalera SemSimula Gen 3, que comparten arquitectura, presupuesto de tokens y calendario, variando solo el orden de la dinámica y el número de pozos. No se dispone de comparación con transformers estándar de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción; la propia model card lo etiqueta como `research`.
- Solo inglés: no hay soporte multilingüe declarado.
- Perplejidad de validación de 54,02 en OpenWebText, un valor alto en términos absolutos frente a transformers modernos; no se ofrecen benchmarks de tareas downstream.
- Riesgo de alucinación: no evaluado ni documentado.
- Sesgos: no documentados; el corpus OpenWebText hereda los sesgos de contenido web en inglés.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es experimental y no se garantiza su idoneidad.
- Los resultados del model-index están marcados como no verificados (`verified: false`) y proceden del propio autor.
- Las predicciones pre-registradas FBX1 y FBX2 se declaran falladas (MISS), lo que refleja que la hipótesis de partida no se cumplió.
- No se documentan métodos de cuantización, formatos GGUF ni herramientas de despliegue estándar, lo que dificulta su integración en pipelines convencionales.
- Longitud de contexto no disponible; la evaluación se realizó en bloques de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob
- Gemelo de segundo orden (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del estudio pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
