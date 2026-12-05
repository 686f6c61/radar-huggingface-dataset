# GeneLab/sokudan-ja-310m

## Resumen

sokudan-ja-310m es un modelo de clasificación y decisión en japonés desarrollado por GeneLab. No es un modelo generativo: recibe un texto (state) junto con preguntas tipadas (`choice`, `score`, `bool`) y devuelve en un único forward pass una respuesta tipada con su probabilidad asociada, sin generar texto. Está construido sobre el backbone ModernBERT japonés de SB Intuitions (`sbintuitions/modernbert-ja-310m`, licencia MIT) y suma una cabeza scorer y una cabeza ordinal, hasta un total de 314.614.274 parámetros.

La versión v0.2.1 (septiembre de 2026) mantiene los pesos de v0.2, que a su vez es un model soup: la media simple de ocho entrenamientos con la misma configuración (seeds 0 a 7) sobre el mismo esquema que v0.1. La única diferencia de v0.2.1 respecto a v0.2 es que la calibración de temperatura para las preguntas de tipo `bool` viene activada por defecto; los tipos `score` y `choice` no se calibran.

El modelo está pensado para "system one": decisiones rápidas y calibradas dentro de pipelines de enrutamiento, triaje o clasificación, donde no se necesita texto libre sino una etiqueta con probabilidad. Es relevante por su coste de inferencia (una sola pasada, decenas de milisegundos en Apple Silicon) y por publicar métricas de calibración (ECE, RPS, AUROC) en un benchmark propio de 300 casos en japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT japonés) con cabeza scorer y cabeza ordinal |
| Parámetros totales | 314.614.274 (backbone 314.611.968 + scorer 768 + cabeza ordinal 1.538) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float32 y float16 en MLX; 8 bits y 4 bits descartados por no cumplir el criterio de coincidencia con torch |
| Idiomas soportados | japonés (ja); existe benchmark descriptivo en inglés pero no se entrenó en inglés |
| Licencia | Apache-2.0 (modelo y código); datos de evaluación `bench_ja` / `bench_en` bajo CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), cargable también por MLX sin conversión |

## Arquitectura y entrenamiento

El modelo parte del encoder `sbintuitions/modernbert-ja-310m` y añade dos cabezas ligeras: una scorer (768 parámetros) y una ordinal (1.538 parámetros). La tarea no es generativa: el modelo produce, en un único forward pass, respuestas tipadas a preguntas estructuradas, con tres tipos de salida: `choice` (selección entre criterios con etiqueta), `score` (puntuación ordinal con criterios ordenados) y `bool` (verdadero/falso). El state se pasa como cadena de texto y se recomienda no pasarlo como diccionario, ya que el formateo `key: value` altera la distribución de entrada respecto al entrenamiento.

v0.2 se construyó mediante model soup: media simple de los pesos de ocho entrenamientos idénticos (seeds 0 a 7) con la misma configuración que v0.1. No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta un proceso de calibración de temperatura ajustado sobre `val_v2`, aplicado por defecto solo a `bool` en v0.2.1, y una regla de release comprometida antes de medir `bench_ja` (AUROC +0,01 o más, RPS −0,005 o más, y ninguna accuracy con caída superior a 0,01).

## Capacidades

- Clasificación de texto japonés en categorías definidas por el usuario mediante preguntas de tipo `choice`.
- Puntuación ordinal de un texto según criterios ordenados (`score`), con salida de probabilidad calibrable.
- Decisión booleana (`bool`) con probabilidad, calibrada por defecto en v0.2.1.
- Enrutamiento y triaje: asignación de departamento, urgencia o intención a partir de un texto de entrada.
- Detección de señales como riesgo de cancelación (churn) o urgencia operativa.
- Inferencia en un solo forward pass, sin generación de texto ni decodificación autoregresiva.
- Ejecución en CPU, CUDA, MPS y MLX (Apple Silicon), con backend seleccionable.
- Servidor compatible con `/v1/systemone` mediante el extra `sokudan[serve]`.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Triaje de atención al cliente: clasificar consultas entrantes por departamento (`choice`) y urgencia (`score`) en una sola pasada, con umbrales de probabilidad para escalar a un humano.
- Enrutamiento de tickets en mesas de soporte: asignar cada mensaje a facturación, técnico, ventas u otros, usando criterios definidos en la propia pregunta y sin entrenamiento adicional.
- Detección de riesgo de cancelación: pregunta `bool` sobre si el texto sugiere intención de baja, con temperatura calibrada por defecto para que P(true) sea interpretable.
- Moderación y filtrado de contenido: clasificación booleana de mensajes según políticas internas, con AUROC de 0,844 en el benchmark japonés.
- Priorización de colas operativas: puntuación ordinal de urgencia para ordenar incidencias antes de que lleguen a un operador humano.
- Enriquecimiento de datos y etiquetado a escala: procesar grandes volúmenes de texto japonés con coste de inferencia bajo (una pasada por petición), generando etiquetas y probabilidades para análisis posterior.
- Puerta de decisión en pipelines RAG o agentes: usar el modelo como clasificador previo que decide si una consulta requiere recuperación, escalado o respuesta directa, antes de invocar un modelo generativo más caro.

## Benchmarks y rendimiento

Resultados en `bench_ja` (300 casos, sin calibración):

| Modelo | choice acc | choice ECE↓ | score RPS↓ | score acc | score MAE↓ | bool acc | bool ECE↓ | bool AUROC | bool mean P(true) |
|---|---|---|---|---|---|---|---|---|---|
| v0.2 | 0,880 | 0,099 | 0,075 | 0,817 | 0,210 | 0,780 | 0,181 | 0,844 | 0,133 |
| v0.1 | 0,847 ± 0,009 | 0,147 ± 0,003 | 0,090 ± 0,023 | 0,763 ± 0,088 | 0,258 ± 0,086 | 0,788 ± 0,010 | 0,202 ± 0,013 | 0,789 ± 0,043 | 0,125 ± 0,012 |
| Clase mayoritaria | 0,380 | 0,000 | 0,197 | 0,460 | 0,540 | 0,703 | 0,000 | 0,500 | 0,297 |
| Aleatorio | 0,253 | 0,003 | 0,201 | 0,403 | 0,777 | 0,513 | 0,013 | 0,489 | 0,500 |

Notas: v0.2 se midió una sola vez (sin intervalo de confianza); su `bool acc` es 0,0078 inferior a la media de v0.1, mientras que el resto de métricas mejoran. La regla de release se cumplió (AUROC +0,055, RPS −0,016, choice +0,033, bool acc −0,008, score acc +0,053). Tras calibración de temperatura: choice ECE 0,075, score RPS 0,132, bool ECE 0,119; la calibración empeora el RPS de `score`, por lo que el valor por defecto es sin calibrar.

Resultados en `bench_en` (290 casos, solo descriptivo; v0.2 entrenado únicamente en japonés):

| Modelo | choice acc | score RPS↓ | score acc | bool acc | bool AUROC |
|---|---|---|---|---|---|
| v0.2 | 0,872 | 0,114 | 0,652 | 0,690 | 0,621 |
| v0.1 | no medido | no medido | no medido | no medido | no medido |

Comparación de backend en `bench_ja` (una ejecución por configuración, sin calibración):

| Configuración | choice acc | score RPS↓ | bool acc | bool AUROC |
|---|---|---|---|---|
| torch CPU float32 | 0,880 | 0,0745 | 0,780 | 0,8439 |
| MLX float32 | 0,880 | 0,0745 | 0,780 | 0,8439 |
| MLX float16 | 0,880 | 0,0745 | 0,780 | 0,8445 |

Latencia por `predict` (M1 Max, mediana, con carga de otros procesos): MLX float16 10,2–10,4 ms; torch MPS 20,2–20,6 ms; torch CPU 85,2–88,7 ms.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 314,6 M de parámetros; en float32 ocupa aproximadamente 1,26 GB y en float16 aproximadamente 0,63 GB, más overhead de activaciones y del runtime.
- Cabe en cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema de memoria.
- Funciona en CPU sin GPU; en el benchmark del autor, torch CPU ronda los 85–89 ms por predicción en un M1 Max.
- En Apple Silicon se recomienda el backend MLX (float16 por defecto, cabezas en float32), con latencias de unos 10 ms por predicción.
- Despliegue: paquete `sokudan` (PyPI), backend torch o MLX, y servidor compatible con `/v1/systemone` vía `sokudan[serve]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Cuantización 8 bits y 4 bits no disponible en MLX por no cumplir el criterio de coincidencia con torch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sokudan-ja-310m v0.2.1 | 314,6 M | no disponible | Clasificación y decisión tipada no generativa, japonés | Apache-2.0 | Hugging Face, PyPI, GitHub |
| sbintuitions/modernbert-ja-310m | 314,6 M | no disponible | Encoder base japonés | MIT | Hugging Face |
| Modelos generativos japoneses de tamaño pequeño | no disponible | no disponible | Generación de texto | variable | Hugging Face |

La información disponible no incluye comparaciones directas con clasificadores alternativos de la misma categoría ni con modelos generativos usados para enrutamiento, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Solo entrenado en japonés; los resultados en `bench_en` son descriptivos y notablemente inferiores (bool AUROC 0,621 frente a 0,844 en japonés).
- No es un modelo generativo: no produce texto libre, no soporta tool calling, agentes multi-paso, visión ni audio.
- El state debe pasarse como cadena; si se pasa como diccionario se reformatea a `key: value` y la salida cambia (ejemplo documentado: P(true) de 0,318 a 0,145 en un caso held-out, medición puntual no sistemática).
- La calibración de temperatura solo se aplica a `bool` por defecto; calibrar `score` empeora su RPS, por lo que las probabilidades de `score` no deben interpretarse como calibradas.
- v0.2 se evaluó con una sola ejecución del soup, sin intervalo de confianza; la variabilidad entre seeds solo está caracterizada para v0.1.
- El `bool acc` de v0.2 es ligeramente inferior al de v0.1 (0,780 frente a 0,788 ± 0,010), aunque el resto de métricas mejora.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento; no se documentan análisis de sesgos.
- Licencia Apache-2.0 permite uso comercial del modelo y del código; los datos de evaluación `bench_ja` y `bench_en` están bajo CC BY 4.0 y requieren atribución.
- La longitud máxima de contexto no está documentada, lo que limita la planificación para textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GeneLab/sokudan-ja-310m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Repositorio de código: https://github.com/hiroki-abe-58/sokudan
- Paquete en PyPI: https://pypi.org/project/sokudan/
- Documentación MLX: https://github.com/hiroki-abe-58/sokudan/blob/main/docs/mlx_ja.md
- Notebook de inicio rápido: https://colab.research.google.com/github/hiroki-abe-58/sokudan/blob/main/notebooks/sokudan_quickstart.ipynb
