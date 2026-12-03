# nandakishorm/vega-U

## Resumen

vega-U es un motor de decisión no autorregresivo de 14,3 millones de parámetros desarrollado por Embedding Space (autor nandakishorm) que se publica bajo licencia Apache 2.0. No es un modelo de lenguaje generativo, sino un adaptador universal que se conecta a LLM congelados mediante un puerto lineal pequeño y devuelve decisiones tipadas (booleanas, ordinales, categóricas) con probabilidades calibradas. El motor es byte-idéntico detrás de todos los lectores soportados: solo cambian el puerto y la calibración por lector.

El modelo resuelve el problema de convertir un LLM generalista en un clasificador fiable y calibrado sin reentrenar el backbone ni el motor. Entrena en un espacio de características compartido de 1024 dimensiones, de modo que cualquier LLM congelado (Qwen3.5-0.8B, Qwen3.5-4B, Qwen3.8-27B y gemma-3-1b-it en este repositorio) puede conectarse mediante un ajuste de puerto en forma cerrada seguido de un refinamiento corto y una recalibración. Esto permite reutilizar el mismo motor con lectores de distinta capacidad y obtener métricas de calibración (ECE entre 0,007 y 0,021) muy por debajo de lo habitual en clasificadores basados en LLM.

Es relevante ahora porque propone una alternativa no generativa y de bajo coste computacional a los pipelines de clasificación con LLM: el motor ocupa 1,6 GB en el repositorio (incluyendo los cuatro lectores y los puertos), y la inferencia solo requiere ejecutar el lector congelado más una cabeza lineal. El trabajo se documenta en el preprint "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities" (2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de decisión no autorregresivo con adaptador universal sobre espacio de características compartido de 1024 dimensiones; puerto lineal por lector |
| Parámetros totales | 14,3 M (motor de decisión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 73.728 tokens en los registros de entrenamiento; evaluado hasta 70k tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 1,6 GB con motor, puertos, estadísticas de extracción y configuración con calibración por lector) |

## Arquitectura y entrenamiento

vega-U es un motor de decisión no autorregresivo: no genera texto token a token, sino que produce decisiones tipadas directamente a partir de representaciones extraídas de un LLM congelado. El motor vive en un espacio de características compartido de 1024 dimensiones y se conecta a cada lector mediante un puerto lineal pequeño. El entrenamiento se realizó conjuntamente sobre Qwen3.5-0.8B y Gemma 3 1B con 708.657 ítems emparejados por uid, registros de hasta 73.728 tokens y una pérdida de invariancia entre lectores (cross-reader invariance loss). Los lectores de 4B y 27B se acoplaron en frío (attached cold) posteriormente: ajuste de puerto en forma cerrada, refinamiento corto contra el motor congelado y recálculo de calibración.

La innovación principal es la separación estricta entre motor, puerto y calibración: los bytes del motor son idénticos detrás de todos los lectores (sha16 `78f96be7c6a06abb`, verificado en la subida), y añadir un nuevo lector no requiere reentrenar el motor ni hacer fine-tuning del LLM. La calibración nunca se transfiere entre lectores; cada directorio incluye la suya, ajustada sobre un split de calibración reservado. El paquete `vegaml` (versión 0.11 o superior) gestiona la carga y selecciona el puerto y la calibración correspondientes por nombre del lector.

## Capacidades

- Producción de decisiones tipadas: booleanas, ordinales y categóricas, definidas mediante esquemas en la llamada a `decide`.
- Clasificación de texto con contexto largo: evaluado hasta 70k tokens (0,941 de precisión con el lector de 27B).
- Clasificación de intenciones (CLINC150: 0,948 con el lector de 27B).
- Razonamiento de sentido común (CommonsenseQA: 0,792 con 27B; 0,490 con 0,8B).
- Inferencia de lenguaje natural (MNLI: 0,919 con 27B; 0,836 con 0,8B).
- Razonamiento científico (ARC: 0,922 con 27B; 0,647 con 0,8B).
- Detección de jailbreak (0,988 con el lector de 27B).
- Tareas de percepción saturadas (phishing, spam, intenciones) con ~0,99 estables entre lectores.
- Preguntas de tipo `score` ordinal con techo aproximado de 0,61 en todos los lectores.
- No soporta generación de texto libre, tool calling, agentes ni multimodalidad: es exclusivamente un motor de decisión.

## Casos de uso

- Moderación y detección de jailbreak en producción: el motor con lector de 27B alcanza 0,988 en detección de jailbreak con ECE de 0,021, lo que permite umbrales de decisión fiables sin revisión humana constante.
- Enrutamiento de tickets de soporte: clasificación de intenciones (CLINC150 a 0,948) con contexto largo para incluir el historial completo del cliente en una sola pasada.
- Análisis de sentimiento y churn en atención al cliente: el ejemplo de la model card decide si un cliente amenaza con marcharse a partir de un texto de queja, devolviendo un booleano con probabilidad calibrada.
- Filtrado de phishing y spam: tareas de percepción con ~0,99 de precisión estables entre lectores, adecuadas para preclasificación de correo antes de modelos más costosos.
- Evaluación de riesgo en documentos largos: con 70k tokens de contexto y 0,941 de precisión, permite clasificar contratos, informes o hilos completos sin truncar.
- Clasificación de reclamaciones con abstención: la curva AURC (0,053 con 27B) y la precisión al 50% de cobertura (0,976) permiten derivar a revisión humana solo los casos de baja confianza.
- Control de calidad de datasets: clasificación ordinal (`score`) para anotar pares de preferencia o calidad, con la advertencia de que el techo de esta tarea ronda 0,61 en todos los lectores.

## Benchmarks y rendimiento

Resultados medidos en octubre de 2026 según la model card:

| Lector | Modo | Precisión held-out | Precisión zero-shot | ECE | AURC | Precisión @ 50% cobertura |
|---|---|---|---|---|---|---|
| Qwen3.8-27B | Acoplado en frío | 0,811 | 0,629 | 0,021 | 0,053 | 0,976 |
| Qwen3.5-4B | Acoplado en frío | 0,791 | 0,568 | 0,017 | 0,063 | 0,965 |
| Qwen3.5-0.8B | Entrenado conjuntamente | 0,765 | 0,534 | 0,010 | 0,073 | 0,956 |
| gemma-3-1b-it | Entrenado conjuntamente | 0,738 | 0,504 | 0,007 | 0,093 | 0,927 |

Desglose por benchmark del lector de 27B (entre paréntesis, el lector de 0,8B):

| Benchmark | 27B | 0,8B |
|---|---|---|
| Contexto largo (hasta 70k tokens) | 0,941 | 0,831 |
| Contexto corto difícil | 0,972 | 0,875 |
| ARC | 0,922 | 0,647 |
| MNLI | 0,919 | 0,836 |
| CommonsenseQA | 0,792 | 0,490 |
| CLINC150 | 0,948 | No disponible |
| Jailbreak | 0,988 | No disponible |
| Tipo `score` ordinal | ~0,61 | ~0,61 |

El split held-out del lector de 27B está limitado a 400 registros por fuente (n=21.008); los lectores menores se evalúan sobre el split completo (n=50.676). El detalle por lector está en el `eval_report.json` de cada directorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del lector congelado (0,8B, 1B, 4B o 27B) más el motor de 14,3 M de parámetros, que es despreciable frente al lector.
- GPU recomendadas: no disponibles en la información proporcionada. El lector de 27B requerirá GPUs de gama alta (A100/H100 o equivalente) para contexto largo; los lectores de 0,8B y 1B caben en GPUs de consumo.
- Cabe en GPU de consumo: sí con los lectores Qwen3.5-0.8B y gemma-3-1b-it; el de 4B probablemente también en GPUs de 24 GB; el de 27B no está confirmado.
- Opciones de despliegue: paquete `vegaml` (>=0.11.0) con `vegaml.load()`; el lector se carga desde Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (motores de decisión no autorregresivos con adaptador universal). Como referencia interna, el propio repositorio compara sus cuatro lectores entre sí (tabla de benchmarks), pero no con modelos externos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- El techo del tipo de pregunta `score` ordinal está en ~0,61 para todos los lectores; la limitación parece residir en el motor o en las etiquetas, no en el lector.
- La calibración no se transfiere entre lectores: cada uno requiere su propio ajuste sobre un split reservado; usar una calibración ajena invalida las probabilidades.
- El lector gemma-3-1b-it está restringido (gated): requiere `HF_TOKEN` y aceptación de su licencia, que es independiente de la Apache 2.0 del motor.
- El aprendizaje continuo no forma parte del paquete `vegaml`.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación (el modelo no genera texto, por lo que la alucinación se manifestaría como clasificaciones erróneas con confianza alta, mitigable vía umbrales de calibración).
- Los resultados del lector de 27B se midieron sobre un split limitado a 400 registros por fuente (n=21.008), lo que reduce la potencia estadística frente a los lectores menores.
- Licencia Apache 2.0 para pesos y paquete, lo que permite uso comercial sin restricciones adicionales según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/nandakishorm/vega-U
- Preprint: https://doi.org/10.20944/preprints202611.0781.v1
- Laboratorio: https://embedding.in
- Paquete: `pip install "vegaml>=0.11.0"`
