# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13`, dentro de la familia SemSimula. No es un transformer: se trata de un modelo basado en mecánica lagrangiana con un potencial escalar, etiquetado como energy-based model y physics-informed, sin mecanismo de atención y con memoria constante durante la inferencia. El checkpoint pertenece a un estudio escalonado ("ladder study") pre-registrado que compara dinámica de segundo orden frente a primer orden con presupuesto de tokens emparejado.

El modelo concreto corresponde a la variante PM2-PMX16 (dos "pozos" de modo Poisson, 16 canales) con profundidad 384, entrenada sobre TinyStories durante 315.392.000 tokens en una única sesión, con un schedule WSD seguido de 3.000 pasos al learning rate mínimo. Su relevancia es fundamentalmente de investigación: sirve para evaluar si el núcleo conservativo de SemSimula necesita dinámica de segundo orden (velocidad e inercia) o si un gemelo de primer orden entrenado igual rinde de forma equivalente.

El resultado declarado por el autor es una perplejidad de validación de 4,987 (media de las tres últimas evaluaciones cada 500 pasos en bloque 512), frente a 5,16 de la variante sin pozos (SO-TS) y 4,96 de su gemelo de primer orden (FO-b-PM2-TS). El modelo está orientado a generación de texto en inglés y su licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo conservativo basado en mecánica lagrangiana con potencial escalar (energy-based, physics-informed), sin atención, con integrador BAOAB y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un "conservative language model" con potencial escalar, formulado mediante mecánica lagrangiana y dinámica de segundo orden. Incorpora dos "pozos" de modo Poisson (PM2) con 16 canales (PMX16), un potencial gaussiano anisotrópico, integración BAOAB y formulación completamente conservativa sobre geometría riemanniana con geodésicas y métrica de Jacobi. La inferencia tiene memoria constante al no emplear atención. La nomenclatura del checkpoint indica profundidad 384 (`d384`), dos capas (`l2`), ausencia de normalización de recompensa o componente `norc`, y semilla 2 (`sr2`).

El entrenamiento se realizó sobre TinyStories (`roneneldan/TinyStories`) con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión: schedule WSD durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo, con la misma curva que sus pares SO-TS y FO-TS. El gemelo de primer orden parte del mismo paso 0 y semilla 0, de modo que las evaluaciones están emparejadas paso a paso. El autor declara que el estudio estaba pre-registrado (nota `First_vs_Second_Order_Series.md`, casos TS-K2) y que la salud del entrenamiento fue limpia: 0 disparos de watchdog, 0 capturas de spikes y monitor SCAF limpio en las 4 auditorías.

## Capacidades

- Generación de texto autorregresiva en inglés, orientada a historias cortas y textos simples similares a TinyStories.
- Modelado de lenguaje con perplejidad competitiva dentro de su familia experimental (4,987 en validación, bloque 512).
- Inferencia con memoria constante gracias a la ausencia de mecanismo de atención.
- Comportamiento de modelo de energía con dinámica de segundo orden, lo que permite estudiar trayectorias y estabilidad del potencial.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado frente a un GPT-2 emparejado en tokens y schedule, para medir la brecha de perplejidad (+11,6% respecto al GPT-2 de referencia según el autor).
- Estudio de ablaciones de mecanismo: al existir variantes con y sin pozos de modo Poisson (PM2 frente a SO-TS), permite aislar el efecto de componentes concretos del potencial sobre la perplejidad.
- Evaluación de dinámica de primer frente a segundo orden: el par PM2-TS / FO-b-PM2-TS está emparejado por paso y semilla, lo que lo hace adecuado para experimentos de comparación con control estadístico.
- Generación de historias cortas en inglés para prototipos y demos: el entrenamiento sobre TinyStories produce texto sencillo y coherente a nivel de cuento breve, útil para validar pipelines de generación sin depender de un transformer.
- Despliegue con memoria constante en entornos con restricciones de memoria: al no usar atención, la huella de memoria durante la generación no crece con la longitud de la secuencia, lo que simplifica el diseño de inferencia en dispositivos limitados.
- Reproducción de experimentos pre-registrados: el autor publica notas de pre-registro y pares de checkpoints, de modo que el modelo puede usarse para replicar o refutar las hipótesis declaradas (TS2 y TS4).
- Análisis de estabilidad numérica de integradores físicos: el uso de BAOAB y potenciales gaussianos anisotrópicos permite estudiar el comportamiento de integradores simplécticos en modelos de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Corpus | Orden | Perplejidad (validación, bloque 512) | Diferencia frente a segundo orden |
|---|---|---:|---:|---:|
| PM2-TS (este modelo) | TinyStories, 315M tokens | Segundo | 4,99 (settled) | — |
| FO-b-PM2-TS | TinyStories, 315M tokens | Primero | 4,96 | −0,5% |
| SO-TS (sin pozos) | TinyStories, 315M tokens | Segundo | 5,16 | — |
| FO-TS (sin pozos) | TinyStories, 315M tokens | Primero | 5,13 | −0,6% |
| GPT-2 emparejado | TinyStories, mismos tokens y schedule | Transformer | 4,47 | +11,6% respecto a este modelo |

Notas del autor: el valor settled de 4,99 es la media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,06; 4,94; 4,96); el mejor valor fue 4,82 en el paso 16.500. La evaluación se hizo sobre los primeros 2M de tokens del split de validación de TinyStories, y el autor indica una jitter de aproximadamente ±0,06 entre evaluaciones consecutivas. Frente a SO-TS sin pozos, este modelo mejora un 3,4% (llamada TS4, acierto declarado); frente a su gemelo de primer orden queda dentro de ±2% (llamada TS2, acierto declarado). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,3 GB, lo que sugiere que el checkpoint en precisión de entrenamiento cabe holgadamente en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,3 GB), pero no hay confirmación del autor.
- Opciones de despliegue: no disponible; la librería declarada es `pytorch`, sin integración documentada con vLLM, llama.cpp, Ollama o TGI. Al no ser un transformer, el soporte en motores de inferencia estándar es improbable sin adaptación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PM2-TS (este modelo) | no disponible | no disponible (evaluado a 512) | 4,99 | CC-BY-4.0 | Hugging Face |
| SO-TS (sin pozos) | no disponible | no disponible | 5,16 | CC-BY-4.0 | Hugging Face |
| FO-b-PM2-TS (gemelo primer orden) | no disponible | no disponible | 4,96 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado (referencia transformer) | no disponible | no disponible | 4,47 | no disponible | Hugging Face |

La comparativa relevante es interna a la familia SemSimula (mismos tokens, mismo schedule y misma semilla). Frente a un transformer emparejado, el autor declara una brecha de +11,6% en perplejidad. No se dispone de comparación con modelos de propósito general de tamaño similar.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas de propósito general; su entrenamiento se limita a TinyStories (315M tokens).
- Solo inglés; no se declara soporte multilingüe.
- Perplejidad superior a la de un transformer emparejado (+11,6%), por lo que la calidad de generación es inferior a la de un GPT-2 entrenado con los mismos datos.
- Riesgo de alucinación y de texto incoherente fuera del dominio de historias cortas simples; no hay evaluación en tareas de razonamiento, código o matemáticas.
- Longitud de contexto no documentada; las evaluaciones se realizan en bloque 512, por lo que no hay evidencia de buen comportamiento en contextos largos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y el autor no ofrece garantías.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y provienen únicamente del autor.
- La jitter de evaluación (±0,06) es del mismo orden que algunas diferencias declaradas (por ejemplo, −0,5% frente al gemelo de primer orden), por lo que esas comparaciones deben interpretarse con cautela.
- No hay soporte documentado de tool calling, agentes ni integración con motores de inferencia estándar; al ser un modelo no transformer, el despliegue requiere código propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Variante OpenWebText PM2-PMX16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- SO-TS (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-b-PM2-TS (gemelo de primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- FO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
