# DeathSurfing/laya-indian-law-offence

## Resumen

NyayaLaya es un ajuste fino (fine-tune) del modelo de decisión no autorregresivo Laya, especializado en clasificación de delitos del ordenamiento jurídico indio. Desarrollado por el usuario DeathSurfing sobre el checkpoint base `convaiinnovations/laya`, resuelve una tarea acotada: dado un supuesto de hecho, identificar cuál de los 85 títulos de delito tipificados resulta aplicable. Devuelve un único título y una distribución de probabilidad sobre las 85 opciones en un solo paso hacia delante, sin generar texto libre.

Se trata de un modelo de clasificación de texto de aproximadamente 421 millones de parámetros, construido sobre el encoder ModernBERT-large (Apache-2.0) y empaquetado con la librería `laya` (versión 0.5.12). Su relevancia es fundamentalmente metodológica: demuestra el uso de modelos de decisión no autorregresivos con probabilidades calibradas aplicados a un dominio vertical como el jurídico, donde la salida estructurada (una etiqueta entre 85) es más útil que la generación de prosa.

No obstante, el propio autor advierte de que se trata de un checkpoint de investigación estrecho, no de un clasificador legal listo para producción. La puntuación de test del 75,27% supera el umbral del 75% por un solo acierto, y la validación cae hasta el 60,95%, con conjuntos de evaluación de solo 93 y 105 filas respectivamente. Es un modelo de nicho, con 43 descargas y un like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de decisión no autorregresiva sobre 85 opciones |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (raíz), BF16, F32, INT8 (cuantización dinámica, solo CPU) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya` (commit `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`), un modelo de decisión no autorregresivo descrito en el preprint "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities" (Preprints 2026, doi:10.20944/preprints202611.0781.v1). El encoder subyacente es `answerdotai/ModernBERT-large`. La tarea se formula como una pregunta única con 85 opciones de etiqueta; el decoder realiza una llamada `predict` por fila y toma el argmax sobre los 85 logits de opción. No hay generación de texto ni decodificación autoregresiva.

El entrenamiento se realizó sobre 3.660 filas: 851 supuestos de hecho dorados del corpus jurídico indio del proyecto, 2.140 paráfrasis generadas con Qwen4-35B-A3B a temperatura 0,7 (de 2.553 solicitadas) y 669 hechos sintéticos generados con el mismo modelo a temperatura 0,8 condicionados al título de la etiqueta y sus elementos ontológicos (de 680 solicitados). Se descartaron dos filas casi idénticas. El entrenamiento usó entropía cruzada suave, barajado de opciones, learning rate de 2,5e-5 para el encoder y 1e-4 para la cabeza, semilla 0, 4 épocas, 3.294 ítems de entrenamiento, 366 de calibración y 824 actualizaciones del optimizador. Las filas de paráfrasis y sintéticas son generadas por modelo, no verificadas legalmente ni escritas por humanos.

## Capacidades

- Clasificación de supuestos de hecho en una de 85 categorías de delito del ordenamiento indio.
- Salida de una distribución de probabilidad calibrada sobre las 85 opciones (top-1 y top-5).
- Decisión en un solo paso hacia delante, sin generación de texto.
- Evaluación por fila, por plantilla y por clúster (plantillas respondidas perfectamente).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multimodales (visión, audio) ni multilingües más allá del inglés.
- No es un modelo conversacional ni de agentes.

## Casos de uso

- Triaje preliminar de expedientes: dado un supuesto de hecho redactado en inglés, obtener una sugerencia de tipificación entre 85 delitos para que un jurista humano la revise después. Adecuado por su salida estructurada y su latencia baja (23,9 ms de mediana en F16 sobre RTX 4080 SUPER), pero solo como apoyo, nunca como decisión final.
- Investigación académica sobre modelos de decisión no autorregresivos: sirve como caso de estudio reproducible de aplicación de Laya a un dominio vertical con 85 clases y probabilidades calibradas, con variantes F16/BF16/F32/INT8 publicadas y métricas comparables.
- Etiquetado asistido de corpus jurídicos: para preetiquetar grandes volúmenes de supuestos y priorizar la revisión humana, aprovechando el top-5 del 100% en test (aunque el top-5 de validación es del 94,29%).
- Prototipado de pipelines de clasificación legal: integrable en scripts Python mediante la librería `laya` 0.5.12, con un solo paso hacia delante por documento y sin necesidad de infraestructura de generación.
- Evaluación comparativa de calibración: útil para estudiar el error de calibración esperado (ECE de 0,217 en test y 0,297 en validación con F16) en clasificadores jurídicos de muchas clases.
- Demostración de ajuste fino sobre ModernBERT-large: referencia para equipos que quieran replicar el pipeline de datos (supuestos dorados + paráfrasis + sintéticos) en otros ordenamientos, siempre con validación legal humana.

## Benchmarks y rendimiento

Datos de la model card, sobre los mismos 93 filas de test y 105 de validación:

| Split | Filas | Plantillas | Precisión por fila | Precisión por plantilla | Precisión por clúster | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Test | 93 | 17 | 75,27 (70/93) | 77,45 | 70,59 | 100,00 |
| Validación | 105 | 19 | 60,95 (64/105) | 64,04 | 57,89 | 94,29 |

Variantes de precisión y latencia:

| Variante | Test fila | Test plantilla | Test clúster | Val fila | Val plantilla | Val clúster | ECE test | ECE val | Pesos | Dispositivo | Mediana en caliente | p95 en caliente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| F16 (raíz) | 75,27 | 77,45 | 70,59 | 60,95 | 64,04 | 57,89 | 0,217 | 0,297 | 842,6 MB | CUDA | 23,9 ms | 31,6 ms |
| BF16 | 74,19 | 76,47 | 70,59 | 60,00 | 63,16 | 52,63 | 0,205 | 0,301 | 842,6 MB | CUDA | 23,3 ms | 25,8 ms |
| F32 | 75,27 | 77,45 | 70,59 | 60,00 | 63,16 | 52,63 | 0,203 | 0,303 | 1.685,2 MB | CUDA | 36,5 ms | 37,1 ms |
| INT8 (CPU) | 41,94 | 43,14 | 17,65 | 29,52 | 28,95 | 5,26 | 0,397 | 0,321 | 602,5 MB | CPU | 422,7 ms | 485,5 ms |

Medición realizada sobre NVIDIA GeForce RTX 4080 SUPER (17.171 MB) para CUDA y AMD Ryzen 7 7700X (8 núcleos, 16 hilos) para INT8. La latencia en caliente se midió con 20 filas de calentamiento y 3 pasadas cronometradas sobre las 93 filas de test (279 llamadas), incluyendo tokenización, forward y decodificación.

## Requisitos de hardware

- VRAM estimada: las variantes F16 y BF16 ocupan ambos 842,6 MB de pesos en disco, pero `laya.load` construye parámetros en float32 en memoria, por lo que el consumo residente en GPU es el mismo para F16 y BF16 (del orden de 1,7 GB en parámetros, más overhead). F32 ocupa 1.685,2 MB de pesos.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM libre; la medición de referencia se hizo en una RTX 4080 SUPER. A100 y H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) con holgura.
- Opciones de despliegue: librería `laya` 0.5.12 con torch 2.11.0 (runtime oficial usado en entrenamiento y evaluación). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23,9 ms de mediana y 31,6 ms de p95 por llamada en F16 sobre CUDA; 36,5 ms de mediana en F32. La variante INT8 en CPU (422,7 ms de mediana) no es una opción usable: pierde 33,3 puntos de test y 31,4 de validación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `convaiinnovations/laya` (Apache-2.0) es el punto de partida directo, y el encoder `answerdotai/ModernBERT-large` (Apache-2.0) es el componente subyacente. No se han publicado comparaciones con otros clasificadores jurídicos en la información disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaLaya (este) | 421,3 M | no disponible | Clasificación de 85 delitos indios | apache-2.0 | Hugging Face |
| convaiinnovations/laya | no disponible | no disponible | Decisión no autorregresiva general | apache-2.0 | Hugging Face |
| answerdotai/ModernBERT-large | no disponible | no disponible | Encoder de texto general | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El resultado de test del 75,27% supera el 75% por un solo acierto: un error más lo sitúa en 74,19%. La validación cae al 60,95%, 14,3 puntos por debajo del test.
- Los conjuntos de evaluación son muy pequeños (93 filas de test, 105 de validación) y no permiten conclusiones robustas.
- El 76,8% de las filas de entrenamiento (2.140 paráfrasis y 669 sintéticas sobre 3.660) son generadas por modelo y no verificadas legalmente; pueden contener errores fácticos o jurídicos.
- El modelo solo procesa inglés y solo cubre el ordenamiento jurídico indio; no es extrapolable a otras jurisdicciones sin reentrenamiento.
- No genera texto: no sirve para redactar dictámenes, explicar la tipificación ni mantener conversaciones.
- Riesgo de alucinación estructural: al ser un clasificador de 85 clases, siempre devuelve una etiqueta aunque el supuesto no encaje en ninguna, sin mecanismo de abstención documentado.
- El ECE es alto (0,217 en test, 0,297 en validación), lo que indica que las probabilidades no están bien calibradas pese a la formulación del modelo.
- La variante INT8 no es usable (pierde más de 30 puntos); no debe desplegarse en CPU con cuantización dinámica.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso en producción legal.
- Solo 43 descargas y 1 like: ecosistema mínimo, sin garantías de mantenimiento ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeathSurfing/laya-indian-law-offence
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Encoder: https://huggingface.co/answerdotai/ModernBERT-large
- Preprint de referencia: M, N. y M, A., "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities", Preprints 2026, doi:10.20944/preprints202611.0781.v1
