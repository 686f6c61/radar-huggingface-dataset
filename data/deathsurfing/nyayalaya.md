# DeathSurfing/NyayaLaya

## Resumen

NyayaLaya es un ajuste fino (fine-tune) del modelo de decisión no autorregresivo Laya, desarrollado por el usuario DeathSurfing, orientado a la clasificación de delitos del ordenamiento jurídico indio. El modelo responde a una única pregunta: dado un supuesto de hecho, ¿cuál de los 85 títulos de delito del derecho indio se configura? Devuelve un título y una distribución de probabilidad sobre 85 opciones en un solo paso hacia delante. No genera texto.

Técnicamente, NyayaLaya parte del checkpoint `convaiinnovations/laya` (licencia Apache-2.0), que a su vez emplea el encoder `answerdotai/ModernBERT-large`. Cuenta con 421 millones de parámetros totales y un tamaño de repositorio de 4,0 GB. El modelo está entrenado sobre 3.660 filas, de las cuales una parte importante son generadas por un modelo de lenguaje (Qwen4-35B-A3B), no verificadas jurídicamente por humanos.

La relevancia de esta ficha es doble: por un lado, ilustra el paradigma de los llamados "modelos de decisión system-1" no autorregresivos con probabilidades calibradas; por otro, es un ejemplo explícito de checkpoint de investigación con métricas frágiles. El propio autor advierte que el 75,27 % de acierto en test equivale a 70 filas correctas de 93, y que una sola fila más de error lo dejaría en 74,19 %. No es un clasificador jurídico listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva de decisión (system-1) sobre encoder ModernBERT-large; cabeza de clasificación de 85 opciones |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (raíz), BF16, F32, INT8 (cuantización dinámica, solo CPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |
| Modelo base | convaiinnovations/laya (commit `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`) |
| Encoder | answerdotai/ModernBERT-large |
| Runtime de entrenamiento y evaluación | laya 0.5.12 con torch 2.11.0 |
| Pipeline | text-classification |
| Tarea | Clasificación de delitos (85 vías) en derecho indio |
| Descargas / likes | 43 / 1 |

## Arquitectura y entrenamiento

NyayaLaya no es un transformer generativo al uso. Se apoya en el sistema Laya, un modelo de decisión no autorregresivo que, en una sola pasada, produce logits sobre un conjunto fijo de opciones (en este caso, 85 títulos de delito) y una distribución de probabilidad calibrada. El encoder subyacente es ModernBERT-large, sobre el que se añade una cabeza de clasificación. El modelo no emite texto libre: la salida es un argmax sobre las 85 opciones y las probabilidades asociadas. El método se describe en el preprint "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities" (Preprints 2026, doi:10.20944/preprints202611.0781.v1).

El entrenamiento se realizó sobre 3.660 filas, todas con la misma pregunta de 85 opciones. La composición es: 851 supuestos de hecho "gold" procedentes del corpus jurídico indio del proyecto; 2.140 paráfrasis (tres reescrituras por fila gold solicitadas a Qwen4-35B-A3B a temperatura 0,7, de las que 2.553 se solicitaron y 2.140 superaron los filtros de longitud y duplicados cercanos); y 669 hechos sintéticos (ocho nuevos por etiqueta, solicitados a temperatura 0,8 condicionados por el título y sus elementos ontológicos, de los que 680 se pidieron y 669 pasaron los filtros). Se descartaron dos filas por casi idénticas. Las filas de validación y test están reservadas y no forman parte de las generadas. El entrenamiento usó entropía cruzada suave, barajado de opciones, learning rate de 2,5e-5 para el encoder y 1e-4 para la cabeza, semilla 0, 4 épocas, 3.294 ítems de entrenamiento, 366 de calibración y 824 actualizaciones del optimizador.

## Capacidades

- Clasificación de supuestos de hecho en una de 85 categorías de delito del derecho indio.
- Salida de una distribución de probabilidad de 85 vías en un solo paso hacia delante (no autorregresiva).
- Capacidad de calibración de probabilidades (aunque con ECE elevado; ver benchmarks).
- Funcionamiento en modo "system-1": una sola llamada `predict` por fila, sin razonamiento multi-paso ni cadena de pensamiento.
- No genera texto libre, no responde preguntas abiertas, no resume ni traduce.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüismo: únicamente inglés (en); no se declaran capacidades en otros idiomas.
- No dispone de visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Etiquetado asistido de expedientes jurídicos en fase de triaje: el modelo puede clasificar un supuesto de hecho en una de las 85 categorías para priorizar la revisión humana, siempre que se trate de un entorno de investigación y no de asesoramiento jurídico real.
- Investigación académica sobre modelos de decisión no autorregresivos: sirve como checkpoint de referencia para reproducir experimentos del sistema Laya y comparar calibración de probabilidades frente a clasificadores generativos.
- Generación de datasets etiquetados de derecho indio: el modelo puede preetiquetar grandes volúmenes de texto para su posterior revisión manual, reduciendo el coste inicial de anotación.
- Evaluación de robustez ante paráfrasis: al haberse entrenado con paráfrasis sintéticas, permite estudiar cómo varía la precisión entre redacciones alternativas de un mismo supuesto.
- Prototipado de asistentes jurídicos de "primera pasada": en un pipeline con revisión humana obligatoria, el modelo puede sugerir una categoría y una distribución de probabilidad que el operador valide.
- Análisis de calibración en dominios de alto riesgo: útil para investigar el desajuste entre confianza declarada y acierto real (ECE de 0,217 en test y 0,297 en validación) en clasificación jurídica.
- Benchmark de cuantización: los artefactos F16, BF16, F32 e INT8 permiten medir el impacto de la precisión numérica en tareas de clasificación legal, con la advertencia de que INT8 degrada gravemente el rendimiento.

## Benchmarks y rendimiento

Todas las variantes se evalúan sobre las mismas 93 filas de test (17 plantillas) y 105 filas de validación (19 plantillas), con la misma pregunta y el mismo decodificador (argmax sobre los 85 logits). Las métricas provienen del mismo harness y son directamente comparables entre variantes.

| Split | Filas | Plantillas | Precisión por fila | Precisión por plantilla | Precisión por clúster | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Test | 93 | 17 | 75,27 (70/93) | 77,45 | 70,59 | 100,00 |
| Validación | 105 | 19 | 60,95 (64/105) | 64,04 | 57,89 | 94,29 |

Variantes de precisión (mismas filas):

| Variante | Test fila | Test plantilla | Test clúster | Val fila | Val plantilla | Val clúster |
|---|---:|---:|---:|---:|---:|---:|
| F16 (raíz) | 75,27 | 77,45 | 70,59 | 60,95 | 64,04 | 57,89 |
| BF16 (`bf16/`) | 74,19 | 76,47 | 70,59 | 60,00 | 63,16 | 52,63 |
| F32 (`f32/`) | 75,27 | 77,45 | 70,59 | 60,00 | 63,16 | 52,63 |
| INT8 (`int8/`, CPU) | 41,94 | 43,14 | 17,65 | 29,52 | 28,95 | 5,26 |

Calibración, tamaño y latencia:

| Variante | ECE test | ECE val | Pesos | Dispositivo | Mediana en caliente | p95 en caliente |
|---|---:|---:|---:|---|---:|---:|
| F16 (raíz) | 0,217 | 0,297 | 842,6 MB | CUDA | 23,9 ms | 31,6 ms |
| BF16 (`bf16/`) | 0,205 | 0,301 | 842,6 MB | CUDA | 23,3 ms | 25,8 ms |
| F32 (`f32/`) | 0,203 | 0,303 | 1.685,2 MB | CUDA | 36,5 ms | 37,1 ms |
| INT8 (`int8/`, CPU) | 0,397 | 0,321 | 602,5 MB | CPU | 422,7 ms | 485,5 ms |

Detalles de medición: hardware NVIDIA GeForce RTX 4080 SUPER (17.171 MB) para CUDA y AMD Ryzen 7 7700X (8 núcleos, 16 hilos) para INT8. Latencia en caliente: 20 filas de calentamiento y 3 pasadas cronometradas sobre las 93 filas de test (279 llamadas); mediana y p95 agrupadas. El ECE usa 10 bins de igual anchura sobre la probabilidad top-1. El tamaño de pesos es el fichero en MB decimales; la descarga del repositorio añade unos 3,6 MB de ficheros de tokenizer. Las predicciones F16 coinciden con las del base almacenado en las 105 filas de validación y las 93 de test, con cero ids cambiados. F32 se ejecutó con `LAYA_CUDA_AMP=fp32` porque laya 0.5.12 mapea `amp_dtype` de `fp32` a fp16. Todas las variantes de `laya.load` construyen parámetros float32 en memoria, por lo que F16 y BF16 ocupan la misma memoria residente en GPU; INT8 es el único artefacto que reduce el consumo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos F16/BF16 ocupan 842,6 MB en disco, pero `laya.load` construye parámetros float32 en memoria, por lo que la huella residente es mayor que el tamaño del fichero; el dato exacto de VRAM residente no está disponible.
- F32: fichero de pesos de 1.685,2 MB; requiere más memoria que F16/BF16.
- INT8: 602,5 MB de pesos y ejecución en CPU; no obstante, su precisión cae 33,3 puntos en test, por lo que no es una opción utilizable.
- GPU recomendadas: el autor midió sobre una NVIDIA GeForce RTX 4080 SUPER (17.171 MB); no se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 4080 SUPER; no se especifican otros modelos.
- Opciones de despliegue: runtime `laya` 0.5.12 con torch 2.11.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 23,9 ms y p95 de 31,6 ms en F16 sobre CUDA (RTX 4080 SUPER), incluyendo tokenización, forward y decodificación. En INT8 sobre CPU, mediana de 422,7 ms y p95 de 485,5 ms.
- Throughput: no disponible de forma explícita; a partir de la latencia mediana en F16 se puede estimar en torno a 40 llamadas por segundo en una sola RTX 4080 SUPER, si bien esta cifra es una derivación y no un dato publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación se limita a variantes del propio modelo y a su base:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaLaya (este) | 421 M | No disponible | Clasificación de 85 delitos indios | Apache-2.0 | Hugging Face |
| convaiinnovations/laya (base) | No disponible | No disponible | Modelo de decisión system-1 | Apache-2.0 | Hugging Face |
| answerdotai/ModernBERT-large (encoder) | No disponible | No disponible | Encoder de texto | Apache-2.0 | Hugging Face |

No se han identificado en la información proporcionada otros clasificadores jurídicos de derecho indio con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El propio autor califica el checkpoint como "investigación estrecha, no un clasificador jurídico de producción".
- Margen mínimo: el 75,27 % de test son exactamente 70 aciertos de 93; un error más lo dejaría en 74,19 %.
- Brecha train/test: la validación cae a 60,95 %, 14,3 puntos por debajo del test.
- Muestras pequeñas: 93 filas de test y 105 de validación, con 17 y 19 plantillas respectivamente.
- Datos de entrenamiento mayoritariamente sintéticos: 2.140 paráfrasis y 669 hechos generados por Qwen4-35B-A3B, no verificados jurídicamente; pueden contener errores fácticos o legales.
- Calibración deficiente: ECE de 0,217 en test y 0,297 en validación, valores altos para un uso de alto riesgo.
- INT8 inutilizable: pierde 33,3 puntos en test y 31,4 en validación; se publica solo por completitud.
- Idioma: solo inglés; no se declara soporte de otros idiomas, incluido el hindi u otras lenguas oficiales de la India.
- No genera texto: no puede explicar la clasificación ni justificar la decisión, lo que limita su auditabilidad.
- Riesgo de alucinación: al ser un clasificador, el riesgo se manifiesta como asignación segura de una categoría incorrecta, no como texto inventado.
- Sesgos: no se documentan análisis de sesgo por género, casta, religión u otras variables sensibles, relevantes en el dominio jurídico indio.
- Licencia Apache-2.0: permite uso comercial, pero la naturaleza del modelo y sus métricas desaconsejan cualquier despliegue sin revisión humana.
- Fecha de creación del repositorio: 2026-12-06; verificar la vigencia del checkpoint y de sus dependencias (laya 0.5.12, torch 2.11.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeathSurfing/NyayaLaya
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Encoder: https://huggingface.co/answerdotai/ModernBERT-large
- Preprint de referencia: M, N. y M, A., "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities", Preprints 2026, doi:10.20944/preprints202611.0781.v1
