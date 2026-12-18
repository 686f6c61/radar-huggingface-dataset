# ayahkacimi/tp4-pubmedqa

## Resumen

`ayahkacimi/tp4-pubmedqa` es un adaptador de politica personalizado (no un modelo completo) construido sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct` de Hugging Face. Lo desarrolla el usuario `ayahkacimi` como experimento academico de ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el conjunto de datos `qiaojin/PubMedQA`, orientado a la clasificacion de preguntas biomedicas con respuesta cerrada yes/no/maybe.

El adaptador consiste en una capa residual de bajo rango ("rank-limited residual") aplicada sobre los logits de salida del modelo base para las tres clases. El entrenamiento utilizo 120 abstracts de entrenamiento, 40 de validacion y 40 de test, con recompensa binaria (1 si la respuesta es correcta, 0 en caso contrario), actualizaciones recortadas con epsilon 0.2, grupos de G respuestas y semilla 42.

Es relevante principalmente como ejemplo documentado de un resultado negativo en ajuste fino con RL: las cuatro configuraciones evaluadas empataron en validacion (exactitud 0.550, macro F1 0.237) y la decodificacion voraz produjo "yes" en las 40 muestras de validacion y las 40 de test, comportandose como una regla de clase mayoritaria. El propio autor lo reconoce explicitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base SmolLM2-135M-Instruct (transformer decoder-only) mas adaptador residual de bajo rango sobre logits de clasificacion |
| Parametros totales | No disponible (el adaptador es de rango limitado; el modelo base tiene 135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, archivo `policy.pt`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica "educational use only") |
| Formato de pesos | PyTorch (`policy.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se define como una capa residual de rango limitado superpuesta a los logits yes/no/maybe de `SmolLM2-135M-Instruct`. No se modifica el transformer base: se entrena una politica que reordena o ajusta las tres salidas de clasificacion. El proceso de inferencia requiere cargar `policy.pt` bajo `adapter/` y ejecutar `predict(Encoder(), reload_policy(), question, abstract)` desde `src.inference` del proyecto, es decir, no es un checkpoint autocontenido en formato estandar de Hugging Face.

El entrenamiento emplea GRPO con recompensa binaria (1 por acierto, 0 en cualquier otro caso), grupos de G respuestas, dos actualizaciones recortadas por lote de ocho, epsilon 0.2 y semilla 42. Se probaron cuatro configuraciones (R1 a R4) variando tasa de aprendizaje (0.001 frente a 0.004), rango (2 en todas), tamano de grupo (8 o 16) y epocas (2 o 4). Todas obtuvieron exactitud 0.550 y macro F1 0.237 en validacion; se selecciono R1 por orden estable ante el empate. La extraccion de caracteristicas compartida tardo 141.68 segundos en CPU con PyTorch 2.8.0+cpu.

## Capacidades

- Clasificacion de preguntas biomedicas de PubMedQA en tres clases: yes, no, maybe.
- Decodificacion restringida que garantiza cero salidas invalidas (invalid = 0.000 en todas las evaluaciones).
- Salida determinista bajo decodificacion voraz: en la practica predice siempre "yes" en las muestras evaluadas.
- No se documentan capacidades de generacion abierta, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso mas alla del modelo base.
- Capacidades multilingues: no disponibles (la model card no las documenta).
- Modo thinking: no disponible.

## Casos de uso

- Docencia e investigacion sobre RL aplicado a modelos pequenos: el repositorio sirve como ejemplo reproducible de GRPO con recompensa binaria y de como diagnosticar colapso a clase mayoritaria.
- Analisis de fallos en ajuste fino: las tablas de experimentos R1-R4 permiten estudiar por que cuatro configuraciones distintas convergen al mismo resultado (0.550 de exactitud, 0.237 de macro F1).
- Referencia metodologica para evaluacion con clases desbalanceadas: el caso ilustra el problema de medir solo exactitud cuando la clase mayoritaria domina y las clases no/maybe tienen recall cero.
- Prototipado de pipelines de clasificacion restringida: el mecanismo de decodificacion restringida puede reutilizarse en tareas donde la salida debe pertenecer a un conjunto cerrado de etiquetas.
- Estudio de adaptadores de bajo rango sobre logits: util para comparar tecnicas de ajuste eficiente en modelos de 135M parametros en CPU.
- Base para experimentos de seguimiento: el propio autor sugiere ampliar el subconjunto de entrenamiento e inspeccionar las probabilidades de accion manteniendo la recompensa binaria.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre PubMedQA:

| Evaluacion | Exactitud | Macro F1 | Invalidos | Media ms |
|---|---:|---:|---:|---:|
| Baseline validacion | 0.550 | 0.237 | 0.000 | 774.4 |
| Entrenado validacion | 0.550 | 0.237 | 0.000 | 774.3 |
| Test final | 0.550 | 0.237 | 0.000 | 1497.1 |

Experimentos de validacion:

| Run | LR | Rango | G | Epocas | Recompensa media | Exactitud | Macro F1 | Segundos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | 0.001 | 2 | 8 | 2 | 0.541 | 0.550 | 0.237 | 0.230 |
| R2 | 0.004 | 2 | 8 | 2 | 0.544 | 0.550 | 0.237 | 0.212 |
| R3 | 0.004 | 2 | 16 | 2 | 0.541 | 0.550 | 0.237 | 0.232 |
| R4 | 0.004 | 2 | 16 | 4 | 0.545 | 0.550 | 0.237 | 0.436 |

Cinco predicciones de test documentadas: en 21593045 (gold "no") predice "yes"; en 12790890 (gold "maybe") predice "yes"; en 25043083, 22644412 y 19406119 (gold "yes") predice "yes". El autor senala que el adaptador cambio de pesos pero la decodificacion voraz produjo "yes" en las 40 muestras de validacion y las 40 de test, con recall cero para no y maybe, y que el 55% de exactitud no aporta evidencia de mejora en la tarea.

## Requisitos de hardware

- VRAM estimada: no medida (la model card indica "GPU memory is unmeasured"). El entrenamiento y la evaluacion corrieron en CPU con PyTorch 2.8.0+cpu.
- GPU recomendadas: no disponibles. Por el tamano del modelo base (135M parametros) y el adaptador de rango 2, cabe en cualquier GPU consumer moderna e incluso en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier RTX o equivalente, aunque no hay mediciones publicadas.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El despliegue previsto es via PyTorch: colocar `policy.pt` en `adapter/` y llamar a `predict(Encoder(), reload_policy(), question, abstract)` desde `src.inference`.
- Latencia y throughput: media de 774.4 ms (baseline validacion), 774.3 ms (entrenado validacion) y 1497.1 ms (test final), medidas en CPU. No hay datos de throughput ni de latencia en GPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico punto de referencia documentado es el propio modelo base `HuggingFaceTB/SmolLM2-135M-Instruct`, sobre el que el adaptador no mejora las metricas (0.550 de exactitud tanto en baseline como tras entrenamiento).

| Modelo | Parametros | Contexto | Exactitud PubMedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayahkacimi/tp4-pubmedqa | No disponible (base 135M) | No disponible | 0.550 (test) | No disponible ("educational use only") | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135M | No disponible | 0.550 (baseline validacion) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Colapso a clase mayoritaria: la decodificacion voraz predice "yes" en las 40 muestras de validacion y las 40 de test; el recall para no y maybe es cero.
- Sin evidencia de mejora: exactitud 0.550 y macro F1 0.237 identicos antes y despues del entrenamiento.
- Conjunto de seleccion minimo: solo 40 ejemplos de validacion, lo que limita la fiabilidad de la seleccion de configuracion.
- Desbalance de clases: solo cuatro casos de test eran "maybe", segun la model card.
- Truncacion y encoder congelado: el autor senala ambos factores como limitantes de la generalizacion.
- Riesgo de alucinacion: no aplica en sentido generativo porque la salida esta restringida a tres etiquetas, pero el modelo no aporta justificacion ni evidencia.
- Restricciones de licencia: la model card indica "Educational use only. Unsuitable for clinical decisions". No se declara una licencia formal en los metadatos de Hugging Face.
- Uso clinico prohibido explicitamente: no debe emplearse para decisiones medicas.
- Despliegue no estandar: no es un checkpoint autocontenido; requiere el codigo del proyecto (`src.inference`) y el archivo `policy.pt`.
- Repositorio sin actividad: 0 descargas, 0 likes y tamano de 0.0 GB en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ayahkacimi/tp4-pubmedqa
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset: https://huggingface.co/datasets/qiaojin/PubMedQA
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
