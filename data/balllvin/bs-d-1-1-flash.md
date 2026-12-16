# balllvin/BS-D-1.1-Flash

## Resumen

BS-D-1.1-Flash es un modelo de decisión multimodal y verificador ("verifier") de 4.000 millones de parámetros, desarrollado por el usuario balllvin y publicado bajo licencia Apache 2.0. Se obtiene mediante un ajuste fino (fine-tuning) del modelo BS-D-1.0-Flash, que a su vez deriva de `perplexity-ai/pplx-decider-flash-v1.3` y de `Qwen/Qwen3.5-4B`. Su propósito no es generar texto libre, sino emitir juicios estructurados y calibrados sobre texto o imágenes: probabilidades sí/no, selección multi-clase, puntuación ordenada por rúbrica y extracción de fragmentos por desplazamiento de caracteres.

La propuesta técnica es relevante porque sustituye la generación autoregresiva de explicaciones (lenta y mal calibrada para estimar probabilidades) por una única pasada forward con atención no causal completa y capas de atención lineal causal, seguida de una lectura directa de probabilidades desde una cabeza de salida BF16 de 255 filas (`readout.safetensors`). El resultado se obtiene en decenas de milisegundos. La versión 1.1 fusiona un LoRA de rango 16 en el backbone de lenguaje (248 tensores actualizados) y actualizaciones de readout acotadas esféricamente, entrenadas sobre 13.057 ejemplos de decisión multidominio con funciones de pérdida propias (Brier, ranked probability score y consistencia KL en intercambio A/B).

El modelo está pensado para entornos de producción donde se necesita velocidad, calibración y simetría de orden, como el modelado de recompensa de proceso (PRM) a nivel de turno, la evaluación de trayectorias de agentes o el juicio comparativo A/B. La versión 1.2 del mismo autor mejora la precisión global y la calibración, por lo que se recomienda para proyectos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención no causal completa y capas de atención lineal causal; cabeza de readout BF16 de 255 filas |
| Parametros totales | 4B (según model card; el recuento de parámetros de Hugging Face no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,6 GB); requiere código personalizado (`custom-code`) |
| Modelo base | balllvin/BS-D-1.0-Flash (fine-tune); ascendencia Qwen/Qwen3.5-4B y perplexity-ai/pplx-decider-flash-v1.3 |
| Pipeline | text-classification |
| Libreria | pytorch |

## Arquitectura y entrenamiento

El modelo parte de un backbone de 4B parámetros con arquitectura híbrida: capas de atención no causal completa combinadas con capas de atención lineal causal. Sobre ese backbone se aplica una cabeza de decisión (`readout.safetensors`) de 255 filas en BF16 que produce directamente logits y probabilidades calibradas, evitando la generación token a token. El ajuste de la versión 1.1 consistió en fusionar un LoRA de rango 16 en el backbone de lenguaje (248 tensores actualizados) junto con actualizaciones de readout acotadas esféricamente. Los 297 tensores del codificador de visión permanecen idénticos bit a bit respecto al modelo base, de modo que las capacidades de evaluación visual se conservan sin regresión.

El entrenamiento se realizó sobre 13.057 ejemplos de decisión multidominio con funciones de pérdida de puntuación propias (*proper scoring losses*): Brier score, ranked probability score y consistencia KL simétrica ante intercambio A/B. Además, el checkpoint incluye temperaturas por tipo de pregunta en `calibration.json` (`noul: 1.8376`, `score: 1.7929`, `choice: 1.4314`) que la librería `pplx_decider` aplica automáticamente cuando `temperature=None`. La innovación principal es el paradigma de "una pasada, lectura directa de probabilidad": en lugar de muestrear texto, el modelo devuelve distribuciones calibradas listas para umbralizar, enrutar o usar en objetivos de ranking.

## Capacidades

- Cuatro tipos de pregunta en una sola API: probabilidades sí/no (`noul`), selección multi-clase (`choice`), puntuación ordenada por rúbrica (`score`) y extracción de fragmentos por desplazamiento de caracteres (`locate`).
- Evaluación multimodal: soporta imágenes adjuntas (capturas de pantalla, escenas) mediante el codificador de visión heredado del modelo base.
- Evaluación de pares A/B con consistencia de intercambio del 95,89%, lo que permite eliminar sesgo de posición promediando `(A, B)` y `(B, A)`.
- Modo `isolated` para pasar varias preguntas sobre el mismo `state` en una sola petición, codificando el contexto una vez y evaluando cada pregunta de forma independiente.
- Salida de logits sin escalar mediante `decider.logits(...)` para cálculo de ventajas en RL o ranking de candidatos.
- Calibración por tipo de pregunta integrada en el checkpoint.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- No es un modelo generativo de texto libre; no se le debe pedir prosa ni razonamiento en cadena.

## Casos de uso

- Modelado de recompensa de proceso (PRM) a nivel de turno para entrenamiento con RL: el modelo evalúa cada turno de una trayectoria de agente y devuelve probabilidades calibradas que se usan directamente como señal de recompensa, con 92,50% de precisión y Brier de 0,1208 en el dominio `swe_turn_prm`.
- Juicio comparativo A/B de respuestas de modelos: se puntúan ambos órdenes `(A, B)` y `(B, A)` y se promedian las probabilidades; la consistencia de intercambio del 95,89% reduce el sesgo posicional, adecuado para pipelines de evaluación automática.
- Clasificación de intención de usuario y enrutado: con `choice` se obtienen distribuciones multi-clase calibradas (68,52% de precisión en `intentbench_cpio`) que permiten umbralizar la confianza y derivar casos inciertos a un modelo mayor.
- Detección de texto humano frente a texto generado por IA: el dominio `human_voice_tweet` alcanza 87,27% de precisión y Brier de 0,1902 sobre 1.265 etiquetas, útil en moderación de contenido.
- Inspección de interfaz de usuario y escenas con capturas de pantalla: el codificador de visión evalúa calidad de interacción UI (97,32% en `ux_interact_judge`) y crítica de escenas 3D (66,00% en `threejs_craft_judge`), con 84,38% de precisión media en 16 tareas visuales Argus.
- Puntuación por rúbrica de trayectorias de agentes en evaluación offline: el tipo `score` produce puntuaciones ordenadas con temperaturas calibradas, aptas para comparar políticas o versiones de prompts.
- Extracción de fragmentos relevantes (`locate`) en pipelines de anotación o verificación documental, devolviendo desplazamientos de caracteres en lugar de texto generado.

## Benchmarks y rendimiento

Evaluación pareada sobre 2.017 etiquetas (mismo conjunto para los tres checkpoints):

| Modelo | Accuracy | Macro F1 | Brier | NLL | ECE | Errores con p > 0,9 | Consistencia swap | Accuracy consistente swap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BS-D-1.0-Flash | 65,34% | 0,6499 | 0,4948 | 0,8673 | 0,1581 | 148 | 53,27% | 46,36% |
| **BS-D-1.1-Flash** | **79,77%** | **0,8470** | **0,2962** | **0,5148** | **0,0534** | **53** | **95,89%** | **82,43%** |
| BS-D-1.2-Flash | 82,10% | 0,8573 | 0,2576 | 0,4376 | 0,0251 | 17 | 96,45% | 85,61% |

Desglose por suite (1.0 / 1.1 / 1.2):

| Suite | Etiquetas | 1.0 Acc / Brier | 1.1 Acc / Brier | 1.2 Acc / Brier | Swap 1.0 -> 1.1 -> 1.2 |
|---|---:|---:|---:|---:|---:|
| `sealed_external_bsd` | 1.300 | 61,46% / 0,5421 | 76,08% / 0,3487 | 79,08% / 0,2952 | 42,0% -> 94,3% -> 98,3% |
| `val_bsd_1_1` | 455 | 69,67% / 0,4368 | 88,13% / 0,1748 | 90,99% / 0,1485 | 67,1% -> 97,9% -> 97,9% |
| `x_sentiment_gold_72` | 216 | 81,02% / 0,3086 | 82,87% / 0,2656 | 82,41% / 0,2461 | 84,7% -> 100,0% -> 98,6% |
| `arete_heldout_swap` | 46 | 58,70% / 0,6084 | 86,96% / 0,1594 | 78,26% / 0,3287 | 17,4% -> 91,3% -> 56,5% |

Dominios sellados Wave 3 (n = 2.314) y visión Argus (n = 160):

| Suite / Dominio | Etiquetas | 1.1 Acc / Brier | 1.2 Acc / Brier | Swap 1.1 -> 1.2 |
|---|---:|---:|---:|---:|
| `swe_turn_prm` | 360 | 92,50% / 0,1208 | 96,11% / 0,0672 | 99,3% -> 99,3% |
| `human_voice_tweet` | 1.265 | 87,27% / 0,1902 | 90,28% / 0,1447 | 97,0% -> 97,4% |
| `intentbench_cpio` | 427 | 68,52% / 0,4295 | 75,18% / 0,3691 | 89,9% -> 96,6% |
| `threejs_craft_judge` | 150 | 66,00% / 0,4432 | 100,00% / 0,0015 | 77,3% -> 100,0% |
| `ux_interact_judge` | 112 | 97,32% / 0,0308 | 100,00% / 0,0060 | 100,0% -> 100,0% |
| Argus visión (16 tareas) | 160 | 84,38% / 0,2741 | 83,75% / 0,3216 | N/A |

La versión 1.1 mejora 14,43 puntos porcentuales de accuracy sobre 1.0 y reduce el ECE casi 3 veces (0,1581 a 0,0534). En el slice pequeño `arete_heldout_swap` (46 etiquetas), 1.1 supera a 1.2 (86,96% frente a 78,26%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo pesa 9,6 GB en safetensors, lo que sugiere pesos en BF16 de aproximadamente 8 GB más overhead, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible (no se especifica).
- Opciones de despliegue: la model card menciona la librería `pplx_decider` como interfaz de inferencia; no se indican vLLM, llama.cpp, Ollama ni TGI. El modelo requiere `custom-code` y `trust_remote_code` en Hugging Face.
- Latencia y throughput: la model card afirma "decenas de milisegundos" por pasada forward, sin cifras concretas de hardware ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (bench pareado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-D-1.1-Flash | 4B | no disponible | 79,77% | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| BS-D-1.0-Flash | 4B | no disponible | 65,34% | Apache 2.0 | Hugging Face (modelo base) |
| BS-D-1.2-Flash | 4B | no disponible | 82,10% | Apache 2.0 | Hugging Face (versión recomendada para nuevos proyectos) |

No se dispone de comparativas con modelos de terceros (por ejemplo, verificadores o reward models de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto libre, explicaciones ni cadenas de razonamiento.
- Riesgo de alucinación en el sentido clásico bajo, pero sí hay errores de calibración: 53 casos con p > 0,9 resultaron incorrectos en el benchmark pareado de 1.1.
- Sesgo de posición residual en comparaciones A/B: aunque la consistencia de intercambio es del 95,89%, la model card recomienda promediar `(A, B)` y `(B, A)` para eliminarlo.
- Idiomas soportados no especificados; no hay garantía de rendimiento multilingüe fuera del inglés.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta.
- Requiere código personalizado (`custom-code`) y la librería `pplx_decider`; la integración en stacks estándar (vLLM, TGI) no está documentada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- El recuento de parámetros de Hugging Face no está verificado; el tamaño de 4B proviene únicamente de la model card.
- El autor recomienda usar BS-D-1.2-Flash para proyectos nuevos, ya que 1.1 queda por detrás en precisión global, calibración y dominios sellados Wave 3, salvo en el slice `arete_heldout_swap`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `perplexity-ai/pplx-decider-flash-v1.3` y `Qwen/Qwen3.5-4B` también son Apache 2.0 según la model card, sin restricciones adicionales documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/BS-D-1.1-Flash
- Modelo base BS-D-1.0-Flash: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Versión recomendada BS-D-1.2-Flash: https://huggingface.co/balllvin/BS-D-1.2-Flash
- Modelo de referencia pplx-decider-flash-v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
