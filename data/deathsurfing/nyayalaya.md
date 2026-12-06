# DeathSurfing/NyayaLaya

## Resumen

NyayaLaya es un ajuste fino (fine-tune) del modelo de decisión no autorregresivo Laya, desarrollado por el usuario DeathSurfing, orientado a la clasificación de delitos del ordenamiento jurídico indio. El modelo resuelve una tarea muy concreta: dado un patrón de hechos (fact pattern), determina cuál de los 85 títulos de delito tipificados en la ley india se configura, devolviendo un único título y una distribución de probabilidad sobre las 85 opciones en un solo pase forward. No genera texto libre.

El modelo parte del checkpoint base `convaiinnovations/laya` (Apache-2.0), que a su vez emplea el encoder `answerdotai/ModernBERT-large`. Con 421.293.830 parámetros totales y un repositorio de 4,0 GB, se distribuye en precisión F16, BF16, F32 e INT8. La librería de ejecución es `laya` 0.5.12 junto con torch 2.11.0.

Es relevante como ejemplo de modelo de decisión "system-1" aplicado a un dominio vertical regulado (derecho penal indio), con evaluación explícita de calibración (ECE) y latencias medidas. El propio autor advierte que se trata de un checkpoint de investigación estrecho y no de un clasificador legal listo para producción: la precisión en test es del 75,27% (70 de 93 filas), apenas una fila por encima del umbral del 75%, mientras que en validación cae al 60,95%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-large) con cabeza de clasificación de 85 opciones, paradigma no autorregresivo de decisión (Laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, BF16, F32, INT8 (cuantización dinámica) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NyayaLaya hereda la arquitectura del sistema Laya, un modelo de decisión no autorregresivo que, en lugar de generar tokens de texto, produce logits sobre un conjunto fijo de opciones y devuelve el argmax junto con la distribución de probabilidad calibrada. El encoder subyacente es ModernBERT-large (Apache-2.0). El modelo se entrenó durante 4 épocas con entropía cruzada suave (soft cross-entropy), barajado de opciones (option shuffling), learning rate de 2,5e-5 para el encoder y 1e-4 para la cabeza, con semilla 0. El proceso usó 3.294 elementos de entrenamiento, 366 de calibración y 824 actualizaciones del optimizador.

El conjunto de entrenamiento consta de 3.660 filas, todas con la misma pregunta de 85 opciones. Se compone de 851 patrones de hechos "gold" procedentes del corpus jurídico indio del proyecto, 2.140 paráfrasis generadas por Qwen4-35B-A3B a temperatura 0,7 (de 2.553 solicitadas, 2.140 superaron los filtros de longitud y casi-duplicados) y 669 hechos sintéticos generados por el mismo modelo a temperatura 0,8 condicionados por el título del delito y sus elementos ontológicos (de 680 solicitados, 669 superaron los filtros). Las filas sintéticas y parafraseadas son generadas por modelo, no verificadas por humanos ni por juristas, y pueden contener errores fácticos o legales. Los conjuntos de validación y test están reservados y no forman parte de los datos generados de entrenamiento.

## Capacidades

- Clasificación de delitos del derecho indio en 85 categorías a partir de un patrón de hechos.
- Salida de un único título de delito (argmax) más una distribución de probabilidad de 85 vías en un solo pase forward.
- Probabilidades calibradas (se reporta ECE), lo que permite umbralizar la confianza.
- No genera texto libre: es un modelo de decisión, no un LLM generativo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad monolingüe: solo inglés.
- Sin capacidades de visión, audio ni modo "thinking".

## Casos de uso

- Triaje de expedientes jurídicos: dado un resumen de hechos, el modelo propone el título de delito más probable entre 85, útil como primera pasada para priorizar revisión humana en un despacho o clínica jurídica.
- Enrutamiento de consultas legales: la distribución de 85 probabilidades permite dirigir un caso al departamento o especialista correspondiente según la categoría con mayor probabilidad.
- Herramienta docente de derecho penal indio: sirve para ilustrar la relación entre un patrón de hechos y la tipificación penal, siempre con supervisión de un docente.
- Investigación sobre modelos de decisión "system-1": su evaluación de calibración (ECE) y latencias lo hacen útil como referencia para estudiar clasificadores no autorregresivos en dominios verticales.
- Filtrado previo en pipelines de análisis documental: con latencias de ~24 ms en GPU (RTX 4080 SUPER), puede clasificar grandes volúmenes de fragmentos de texto antes de un análisis más costoso.
- Detección de ambigüedad: cuando la probabilidad top-1 es baja, el sistema puede marcar el caso para revisión humana, aprovechando la distribución calibrada.
- Benchmark de referencia para fine-tunes legales: por su documentación detallada de splits y métricas, sirve para comparar metodologías de ajuste en clasificación jurídica.

## Benchmarks y rendimiento

| Split | Filas | Plantillas | Precisión por fila | Precisión por plantilla | Precisión por clúster | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Test | 93 | 17 | 75,27 (70/93) | 77,45 | 70,59 | 100,00 |
| Validación | 105 | 19 | 60,95 (64/105) | 64,04 | 57,89 | 94,29 |

| Variante | Test fila | Test plantilla | Test clúster | Val fila | Val plantilla | Val clúster | ECE test | ECE val | Pesos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| F16 (raíz) | 75,27 | 77,45 | 70,59 | 60,95 | 64,04 | 57,89 | 0,217 | 0,297 | 842,6 MB |
| BF16 | 74,19 | 76,47 | 70,59 | 60,00 | 63,16 | 52,63 | 0,205 | 0,301 | 842,6 MB |
| F32 | 75,27 | 77,45 | 70,59 | 60,00 | 63,16 | 52,63 | 0,203 | 0,303 | 1.685,2 MB |
| INT8 (CPU) | 41,94 | 43,14 | 17,65 | 29,52 | 28,95 | 5,26 | 0,397 | 0,321 | 602,5 MB |

El margen del 75,27% es de una sola fila: 70 aciertos de 93; un error más lo llevaría al 74,19%. La validación queda 14,3 puntos por debajo del test. La variante INT8 pierde 33,3 puntos en test y 31,4 en validación, por lo que el autor la publica solo por completitud y no la considera una opción CPU usable.

## Requisitos de hardware

- VRAM estimada: los pesos F16/BF16 ocupan 842,6 MB en disco; F32, 1.685,2 MB. Todas las variantes construyen parámetros en float32 en memoria, por lo que F16 y BF16 usan la misma memoria GPU residente.
- GPU recomendadas: el autor midió sobre una NVIDIA GeForce RTX 4080 SUPER (17.171 MB). Cualquier GPU consumer con al menos ~4 GB libres debería poder alojar el modelo en F16/BF16.
- Cabe en GPU consumer: sí, en tarjetas tipo RTX 4080 SUPER y previsiblemente en gamas inferiores con VRAM suficiente.
- Opciones de despliegue: librería `laya` 0.5.12 con torch 2.11.0 (runtime usado en entrenamiento y evaluación). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia (RTX 4080 SUPER, CUDA, warm): F16 mediana 23,9 ms, p95 31,6 ms; BF16 mediana 23,3 ms, p95 25,8 ms; F32 mediana 36,5 ms, p95 37,1 ms. En CPU (Ryzen 7 7700X) con INT8: mediana 422,7 ms, p95 485,5 ms.
- Throughput: no disponible de forma explícita; a partir de la latencia mediana F16 (~24 ms por llamada) se puede estimar del orden de 40 llamadas por segundo en una sola RTX 4080 SUPER, sin paralelización por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaLaya | 421 M | No disponible | Clasificación de 85 delitos indios | Apache-2.0 | Hugging Face |
| convaiinnovations/laya (base) | No disponible | No disponible | Modelo de decisión no autorregresivo general | Apache-2.0 | Hugging Face |
| answerdotai/ModernBERT-large | No disponible | No disponible | Encoder generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Checkpoint de investigación estrecho, no un clasificador legal de producción; el propio autor lo advierte.
- Precisión en test del 75,27% con margen de una sola fila sobre el 75%; validación del 60,95%, 14,3 puntos por debajo.
- Splits pequeños: 93 filas de test y 105 de validación, lo que limita la significación estadística.
- El 76,7% de las filas de entrenamiento (2.140 paráfrasis + 669 sintéticas = 2.809 de 3.660) son generadas por modelo y no verificadas legalmente; pueden contener errores fácticos o jurídicos.
- La variante INT8 no es usable: pierde 33,3 puntos en test y 31,4 en validación.
- Calibración moderada: ECE de 0,217 en test y 0,297 en validación para F16, lo que implica que las probabilidades no son perfectamente fiables para umbralizar sin recalibración.
- Modelo monolingüe en inglés; no cubre otros idiomas ni otras jurisdicciones.
- No genera texto ni razona: solo clasifica entre 85 opciones fijas.
- Riesgo de alucinación estructural: al ser un clasificador forzado, siempre devolverá una de las 85 categorías aunque el patrón de hechos no encaje en ninguna.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza del dominio (derecho penal) exige supervisión humana y validación jurídica antes de cualquier aplicación real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeathSurfing/NyayaLaya
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Encoder: https://huggingface.co/answerdotai/ModernBERT-large
- Paper de referencia: M, N. y M, A., "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities", Preprints 2026, doi:10.20944/preprints202611.0781.v1
