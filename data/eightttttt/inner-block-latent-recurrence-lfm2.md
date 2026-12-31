# eightttttt/inner-block-latent-recurrence-lfm2

## Resumen

`eightttttt/inner-block-latent-recurrence-lfm2` es un experimento de investigacion independiente, no revisado por pares, que documenta y libera un checkpoint de recurrencia latente dentro del bloque en LiquidAI LFM2-350M, un modelo hibrido conv-attention de 350 millones de parametros. La idea central es obtener computo adicional dentro de los estados ocultos sin emitir tokens de cadena de pensamiento: tras una pasada estandar del prompt, la secuencia de estados ocultos se itera K=10 veces por las capas intermedias 8-15, sin re-embebido de tokens ni tokens latentes anadidos, y congelando todo el modelo salvo ese bloque.

El trabajo evalua el efecto en una unica tarea, ProsQA hard de 10 saltos (profundidad 10, 6 distractores), con evaluacion balanceada de orden de respuesta y decodificacion greedy. Los resultados principales muestran una mejora de precision frente a la misma comprobacion en una sola pasada, con controles causales que colapsan la exactitud a cero al anular el estado del bucle. No obstante, el margen es modesto y de alta varianza, y el propio autor lo enmarca explicitamente como prueba de concepto conductual, no como una afirmacion general sobre razonamiento.

Su relevancia ahora es metodologica: ofrece codigo, resultados congelados, figuras y un checkpoint de referencia para replicar una hipotesis concreta sobre test-time compute en modelos pequenos, con una licencia Apache 2.0 permisiva. El repositorio ocupa 1,4 GB y no debe considerarse una version de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido conv-attention (LiquidAI LFM2-350M) con recurrencia latente en bloque en capas 8-15 |
| Parametros totales | 350 millones (modelo base LFM2-350M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pt`); repo de 1,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2-350M`, una arquitectura hibrida de convolucion y atencion de 350 millones de parametros. Sobre ella se introduce recurrencia latente interna: despues de una pasada normal del prompt, la secuencia de estados ocultos se itera K=10 veces a traves de las capas 8 a 15, sin volver a embeber tokens ni anadir tokens latentes. Durante el entrenamiento solo se descongela el bloque que contiene el bucle; el resto de los pesos permanece congelado.

El entrenamiento y la evaluacion se realizan sobre ProsQA hard de 10 saltos (profundidad 10, 6 distractores), con orden de respuesta original e intercambiado balanceado, decodificacion greedy con `max_new=32`, una puerta de n100 y una confirmacion de n500 con tres semillas. Se emplean controles y ablaciones: `noloop` (misma comprobacion en una sola pasada), `zero` (estado del bucle anulado), `mean_ablation` (estado sustituido por su media global) y `direct_finetuned` (modelo entrenado por separado sin bucle). Tambien se prueba a eliminar la perdida auxiliar de lectura por nodos, que conserva la ganancia (+0,135 en n100). Una sonda lineal por nodos permanece cerca del azar, lo que deja abierta la legibilidad paso a paso de los nodos.

## Capacidades

- Generacion de texto con el pipeline `text-generation` en la libreria `transformers`.
- Razonamiento multi-salto en el dominio especifico de ProsQA hard de 10 saltos, con refinamiento latente en K=10 iteraciones.
- Test-time compute sin tokens de cadena de pensamiento visibles.
- Evaluacion reproducible con decodificacion greedy y controles causales (`noloop`, `zero`, `mean_ablation`, `direct_finetuned`).
- Idiomas: unicamente ingles.
- No disponible: soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Replicacion de investigacion sobre test-time compute: ejecutar la puerta rapida con `python repro/reproduce_n100_gate.py --out_dir ./artifacts --n 100` para verificar la ganancia de precision frente a la pasada unica.
- Estudio de ablaciones causales: comparar `full`, `noloop`, `zero`, `mean_ablation` y `direct_finetuned` para medir cuanto aporta el estado latente iterado en lugar de solo el ajuste fino.
- Analisis de latencia y coste: el bucle fijo k=10 incurre en aproximadamente 16,7 veces la latencia de una sola pasada, dato util para estudiar la curva precision-coste y la saturacion en k=4-6.
- Docencia y formacion en arquitecturas recurrentes: el repositorio incluye LaTeX, figuras e informe PDF para explicar recurrencia latente en bloque con un modelo de 350 millones de parametros.
- Punto de partida para extender la tecnica: el codigo y el checkpoint `checkpoints/seed123_selfix_k10_step0200.pt` permiten cambiar el rango de capas, el valor de k o la familia de tareas.
- Evaluacion de robustez estadistica: con tres semillas y un intervalo t del 95% para la diferencia media de aproximadamente [-0,09, +0,31] en n500, sirve como ejemplo de diseno experimental con varianza alta.

## Benchmarks y rendimiento

| Condicion | n100 (3 semillas, 200 filas/semilla) | n500 (3 semillas, 1000 filas/semilla) |
|---|---:|---:|
| `full` (bucle k=10, capas 8-15) | 0,643 +/- 0,030 | 0,581 +/- 0,015 |
| `noloop` (misma comprobacion, pasada unica) | 0,487 +/- 0,063 | 0,474 +/- 0,066 |
| `zero` (estado del bucle anulado) | 0,000 +/- 0,000 | 0,000 (confirmado) |

- Diferencia media `full - noloop`: +0,157 +/- 0,038 en n100 y +0,107 +/- 0,081 en n500, con direccion consistente en 3 de 3 semillas.
- Controles de computo y causalidad en n500: `mean_ablation = 0,000` y `direct_finetuned = 0,266`.
- La semilla 456 arroja solo +0,045 en n500; el intervalo t del 95% entre semillas para la diferencia media es aproximadamente [-0,09, +0,31].
- La NLL de respuesta cae bruscamente en k=2, la precision satura cerca de k=4-6 y k=10 fijo cuesta aproximadamente 16,7 veces la latencia de una sola pasada.
- No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 1,4 GB y el modelo base tiene 350 millones de parametros, por lo que cabe en GPU de consumo en precision reducida.
- GPU recomendadas: no disponible en la documentacion; al ser un modelo de 350 millones, cualquier GPU consumer con memoria suficiente para el checkpoint y el estado iterado es candidata.
- Cabe en GPU consumer: si, segun el tamano del checkpoint (1,4 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: la carga requiere el codigo del repositorio de GitHub y el modelo base `LiquidAI/LFM2-350M`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: k=10 fijo cuesta aproximadamente 16,7 veces la latencia de una sola pasada; no se publican valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eightttttt/inner-block-latent-recurrence-lfm2` | 350 M (base LFM2-350M) | no disponible | ProsQA hard 10 saltos n500: 0,581 +/- 0,015 con bucle; 0,474 +/- 0,066 sin bucle | Apache 2.0 | Hugging Face + GitHub |
| `LiquidAI/LFM2-350M` (base) | 350 M | no disponible | no disponible | licencia upstream (no detallada) | Hugging Face |
| `direct_finetuned` (control del mismo estudio) | 350 M | no disponible | 0,266 en n500 | Apache 2.0 (derivado) | incluido en el estudio |

No se dispone de comparativas con otros modelos de la misma categoria fuera del propio estudio.

## Limitaciones y advertencias

- Evidencia estrecha: una tarea (ProsQA hard de 10 saltos), un modelo (LFM2-350M) y tres semillas.
- No es una afirmacion general sobre razonamiento ni un resultado revisado por pares; se presenta como prueba de concepto conductual.
- El margen en n500 es modesto y de alta varianza (una semilla da +0,045 y el intervalo t del 95% cruza cero).
- La legibilidad por nodos paso a paso sigue abierta: una sonda lineal por nodos permanece cerca del azar en la posicion medida.
- El checkpoint es un artefacto de investigacion y reproduccion: su carga exige el codigo del repositorio de GitHub y el modelo base `LiquidAI/LFM2-350M`, sujeto a la licencia upstream.
- Solo soporta ingles.
- No es apto para produccion: no hay datos de cuantizacion, contexto, despliegue estandar ni evaluaciones fuera de la tarea.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- La licencia Apache 2.0 del repositorio no elimina las condiciones de la licencia del modelo base upstream.

## Enlaces

- Hugging Face: https://huggingface.co/eightttttt/inner-block-latent-recurrence-lfm2
- Codigo, paper y resultados congelados: https://github.com/IkramRamadhan08/-inner-block-latent-recurrence-lfm2
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25704641
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M
- Informe completo (PDF en el repo): `paper/lfm2_looped_latent_hard10_v5b2.pdf`
- Guia de reproduccion: `REPRODUCE.md` y etiqueta `v0.1-poc`
