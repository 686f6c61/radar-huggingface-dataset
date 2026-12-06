# DeathSurfing/laya-indian-law-offence

## Resumen

Laya Indian Law Offence es un checkpoint de clasificación de texto afinado sobre el modelo de decisión no autorregresivo Laya (convaiinnovations/laya), cuyo encoder es ModernBERT-large. Resuelve una única tarea: dada una descripción de hechos (fact pattern), devolver cuál de 85 títulos de delitos del derecho indio se configura, junto con una distribución de probabilidad sobre las 85 opciones, todo en un solo pase forward. No genera texto libre.

El modelo tiene 421.293.830 parámetros y una licencia Apache-2.0. Su relevancia es acotada: se trata de un checkpoint de investigación con particiones de evaluación muy pequeñas (93 filas de test y 105 de validación), y el propio autor advierte que no es un clasificador legal listo para producción. La puntuación de test del 75,27 % supera el umbral del 75 % por una sola fila, y la validación cae hasta el 60,95 %, lo que refleja una alta varianza por el tamaño reducido de las muestras.

La arquitectura sigue el paradigma "system-1" de Laya: decisión directa con probabilidades calibradas en lugar de generación autoregresiva, lo que permite latencias de decenas de milisegundos en GPU. El entrenamiento combinó 851 fact patterns reales con 2.809 filas generadas por un LLM (paráfrasis y hechos sintéticos), sin verificación legal humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de decisión no autorregresiva Laya (system-1) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (raíz), BF16 (`bf16/`), F32 (`f32/`), INT8 dinámica (`int8/`, solo CPU) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto, 85 opciones (offence-classification) |
| Modelo base | convaiinnovations/laya (commit `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`) |
| Encoder | answerdotai/ModernBERT-large |
| Runtime de entrenamiento | laya 0.5.12, torch 2.11.0 |
| Tamano del repo | 4,0 GB (pesos F32 1.685,2 MB; F16/BF16 842,6 MB; INT8 602,5 MB; ~3,6 MB tokenizer) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Laya, un modelo de decisión no autorregresivo que formula la tarea como una pregunta de opción múltiple con 85 opciones y devuelve logits por opción en un único pase forward. El encoder es ModernBERT-large; sobre él se monta una cabeza de clasificación que produce la distribución de 85 vías. El decodificador hace una llamada `predict` por fila y toma el argmax sobre los logits de las 85 opciones. El método se describe en M, N. y M, A., "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities", Preprints 2026, doi:10.20944/preprints202611.0781.v1.

El conjunto de entrenamiento tiene 3.660 filas, todas con la misma pregunta de 85 opciones: 851 fact patterns reales del corpus de derecho indio del proyecto, 2.140 paráfrasis (tres reescrituras por fila gold solicitadas a Qwen4-35B-A3B a temperatura 0,7; de 2.553 solicitadas sobrevivieron 2.140 tras filtros de longitud y casi-duplicados) y 669 hechos sintéticos (ocho nuevos hechos por etiqueta a temperatura 0,8, condicionados al título y a sus elementos ontológicos; de 680 solicitados sobrevivieron 669). Las 2.809 filas generadas por modelo no están verificadas legalmente y pueden contener errores fácticos o jurídicos. El entrenamiento usó 4 épocas con entropía cruzada suave, barajado de opciones, learning rate de encoder 2,5e-5 y de cabeza 1e-4, semilla 0, con 3.294 ítems de entrenamiento, 366 de calibración y 824 actualizaciones del optimizador. No se menciona RLHF ni DPO.

## Capacidades

- Clasificación de fact patterns en una de 85 categorías de delitos del derecho indio, con distribución de probabilidad sobre las 85 opciones.
- Decisión en un solo pase forward (paradigma system-1), sin generación de texto.
- Probabilidades calibradas sobre la opción top-1 (ECE de 0,217 en test y 0,297 en validación para F16).
- Top-5 accuracy del 100,00 % en test y 94,29 % en validación, útil para recuperación de candidatos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no razona ni genera pasos intermedios).
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: variantes de precisión F16, BF16, F32 e INT8; no dispone de visión, audio ni modo thinking.

## Casos de uso

- Triaje de consultas legales: dado un relato de hechos en inglés, obtener el título de delito más probable y el top-5 para que un operador jurídico priorice la revisión. Adecuado por la latencia baja (23,9 ms de mediana en RTX 4080 SUPER) y la distribución de probabilidad, aunque requiere validación humana.
- Enrutamiento dentro de un pipeline documental: clasificar automáticamente expedientes o resúmenes hacia el área de derecho penal correspondiente antes de asignarlos a un especialista, usando el top-1 como etiqueta preliminar y el top-5 como conjunto de candidatos.
- Anotación asistida de corpus jurídicos: preetiquetar grandes volúmenes de fact patterns para que anotadores humanos corrijan, aprovechando el throughput en GPU y el bajo coste por inferencia del modelo.
- Investigación académica sobre modelos de decisión no autorregresivos: servir como punto de comparación reproducible (mismo harness U15, mismas particiones) frente a baselines de clasificación legal.
- Filtrado de seguridad en aplicaciones de contenido: detectar si un texto describe hechos que encajan en alguna de las 85 categorías de delito, como señal de escalado a revisión humana.
- Demostración de calibración probabilística: emplear las probabilidades top-1 calibradas para umbralizar decisiones automáticas (por ejemplo, aceptar solo predicciones con probabilidad superior a un umbral) y derivar el resto a revisión.

## Benchmarks y rendimiento

Particiones: 93 filas de test (17 plantillas, disjuntas de entrenamiento) y 105 filas de validación (19 plantillas). Métricas del harness U15, directamente comparables con el baseline U15.

| Split | Filas | Plantillas | Row accuracy | Template accuracy | Cluster accuracy | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Test | 93 | 17 | 75,27 (70/93) | 77,45 | 70,59 | 100,00 |
| Validación | 105 | 19 | 60,95 (64/105) | 64,04 | 57,89 | 94,29 |

Variantes de precisión (mismas filas):

| Variante | Test row | Test template | Test cluster | Val row | Val template | Val cluster | ECE test | ECE val | Pesos | Dispositivo | Mediana en caliente | p95 en caliente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| F16 (raíz) | 75,27 | 77,45 | 70,59 | 60,95 | 64,04 | 57,89 | 0,217 | 0,297 | 842,6 MB | CUDA | 23,9 ms | 31,6 ms |
| BF16 (`bf16/`) | 74,19 | 76,47 | 70,59 | 60,00 | 63,16 | 52,63 | 0,205 | 0,301 | 842,6 MB | CUDA | 23,3 ms | 25,8 ms |
| F32 (`f32/`) | 75,27 | 77,45 | 70,59 | 60,00 | 63,16 | 52,63 | 0,203 | 0,303 | 1.685,2 MB | CUDA | 36,5 ms | 37,1 ms |
| INT8 (`int8/`, CPU) | 41,94 | 43,14 | 17,65 | 29,52 | 28,95 | 5,26 | 0,397 | 0,321 | 602,5 MB | CPU | 422,7 ms | 485,5 ms |

Notas de medición: hardware NVIDIA GeForce RTX 4080 SUPER (17.171 MB) para CUDA y AMD Ryzen 7 7700X (8 núcleos, 16 hilos) para INT8; latencia en caliente medida con 20 filas de warmup y 3 pasadas temporizadas sobre las 93 filas de test (279 llamadas), incluyendo tokenización, forward y decodificación; ECE con 10 bins de igual anchura sobre la probabilidad top-1. La variante INT8 pierde 33,3 puntos en test y 31,4 en validación, por lo que el autor la publica solo por completitud y no la considera una opción CPU usable.

## Requisitos de hardware

- VRAM estimada: F16 y BF16 ocupan 842,6 MB de pesos, pero `laya.load` construye parámetros en float32 en memoria, por lo que F16 y BF16 usan la misma memoria GPU residente; F32 ocupa 1.685,2 MB de pesos; INT8 reduce la memoria residente a 602,5 MB pero solo se ha probado en CPU.
- GPU recomendadas: cualquier GPU CUDA con al menos ~2 GB libres para F16/BF16/F32; el autor midió sobre una RTX 4080 SUPER. Para INT8, CPU (medido en Ryzen 7 7700X).
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) para las variantes F16/BF16/F32.
- Opciones de despliegue: runtime `laya` 0.5.12 con torch 2.11.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: F16 23,9 ms de mediana y 31,6 ms de p95 por llamada en RTX 4080 SUPER; BF16 23,3/25,8 ms; F32 36,5/37,1 ms; INT8 en CPU 422,7/485,5 ms.
- Nota de precisión: para F32 es necesario `LAYA_CUDA_AMP=fp32`, porque laya 0.5.12 mapea un `amp_dtype` de `fp32` a fp16.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros clasificadores legales. Como referencia interna, el propio autor cita el baseline U15 del mismo harness, pero no se proporcionan sus cifras en la model card.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya Indian Law Offence | 421.293.830 | no disponible | Clasificación 85 vías de delitos indios | Apache-2.0 | Hugging Face |
| convaiinnovations/laya (base) | no disponible | no disponible | Modelo de decisión system-1 | Apache-2.0 | Hugging Face |
| answerdotai/ModernBERT-large (encoder) | no disponible | no disponible | Encoder de texto | Apache-2.0 | Hugging Face |
| Baseline U15 | no disponible | no disponible | Clasificación legal (mismo harness) | no disponible | no disponible |

## Limitaciones y advertencias

- Márgenes de evaluación mínimos: el 75,27 % de test son 70 aciertos de 93; un solo error adicional lo deja en 74,19 %. La validación (60,95 %) está 14,3 puntos por debajo del test, lo que indica alta varianza y posible sobreajuste a las plantillas de test.
- Particiones muy pequeñas (93 y 105 filas) y solo 17 y 19 plantillas; las métricas no son estimaciones robustas.
- El 77 % de las filas de entrenamiento (2.140 paráfrasis y 669 sintéticas) son generadas por modelo y no están verificadas legalmente; pueden contener errores fácticos o jurídicos.
- El modelo no genera texto ni explica su decisión; solo devuelve etiqueta y distribución. No es apto para asesoramiento legal automatizado.
- Solo inglés; no cubre otros idiomas ni otras jurisdicciones distintas del derecho indio.
- La cuantización INT8 dinámica degrada gravemente la precisión (41,94 % en test) y no es una opción viable en CPU.
- Riesgo de alucinación de categoría: al ser un clasificador cerrado de 85 opciones, siempre asignará una de ellas aunque el fact pattern no encaje en ninguna; conviene umbralizar por probabilidad.
- Sesgos: no se documentan análisis de sesgo; el corpus de derecho indio y las generaciones del LLM pueden introducir sesgos de distribución y de redacción.
- Licencia Apache-2.0: permite uso comercial, pero el autor desaconseja explícitamente el uso en producción como clasificador legal.
- Dependencia del runtime `laya` 0.5.12 y de torch 2.11.0; no hay soporte documentado en otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeathSurfing/laya-indian-law-offence
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Encoder: https://huggingface.co/answerdotai/ModernBERT-large
- Paper: M, N. y M, A., "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities", Preprints 2026, doi:10.20944/preprints202611.0781.v1
