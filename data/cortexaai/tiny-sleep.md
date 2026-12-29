# CortexaAI/tiny-sleep

## Resumen

tiny-sleep es una familia de modelos compactos de clasificación del sueño en cuatro etapas (0 = despierto, 1 = sueño ligero/core, 2 = sueño profundo, 3 = REM) desarrollada por Cortexa AI para su ejecución offline en dispositivos vestibles de muñeca. Cada modelo asigna una etapa a cada minuto de una grabación a partir de arrays alineados de frecuencia cardiaca, actigrafía y derivados, con tamaños que van de 522 bytes a 19,3 KB.

La familia combina dos enfoques: clasificadores lineales regularizados con decodificación de Viterbi (B_F, B_T, M_H) y redes convolucionales temporales dilatadas (TCN) con decodificación de Viterbi o forward-backward marginal (BC_F, BG_T, AL_H). El objetivo es habilitar el análisis de sueño en TinyML, sin nube y con presupuestos de memoria y cómputo mínimos, lo que resulta relevante para desarrolladores de wearables y proyectos de investigación en señales fisiológicas.

El entrenamiento y la evaluación se realizaron sobre PhysioNet SleepAccel v1.0.0 (31 sujetos, licencia ODC-By v1.0), con validación cruzada por sujeto en 5 particiones. El repositorio de Hugging Face figura con 0 descargas y 0 likes, y el tamaño declarado es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN dilatada (BC_F, BG_T, AL_H) o clasificador lineal regularizado con decodificación de Viterbi (B_F, B_T, M_H) |
| Parametros totales | Entre 254 (modelos B_* / M_H) y 9.772 (BC_F); 7.914 en BG_T y 7.032 en AL_H |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (series temporales; requiere la ventana completa de la grabación por normalización y filtros bidireccionales) |
| Tipos de cuantizacion | FP16 (`SLP1`) e int8 con escalas de canal FP16 (`SLQ1`) |
| Idiomas soportados | no disponible (modelo de series temporales, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` con contenedores `SLP1` (FP16) y `SLQ1` (int8); manifiesto en `models/manifest.json` |

## Arquitectura y entrenamiento

Los modelos `BC_F`, `BG_T` y `AL_H` emplean redes convolucionales temporales dilatadas (TCN) que operan sobre transformadas de señal fijas calculadas por minuto, seguidas de decodificación de Viterbi o de marginalización forward-backward. Los modelos `B_F`, `B_T` y `M_H` usan un clasificador lineal con regularización ridge y decodificación de Viterbi, con solo 254 parámetros y 522 bytes en disco. El modelo de referencia `SleepTCN` es una TCN en FP16 de 35.108 parámetros (70.216 bytes).

El entrenamiento se realizó con el dataset PhysioNet SleepAccel v1.0.0 (31 sujetos, licencia ODC-By v1.0), que combina movimiento y frecuencia cardiaca de un wearable de muñeca con etiquetado de sueño procedente de polisomnografía. Las métricas reportadas corresponden a validación cruzada por sujeto en 5 particiones. No se indica en la model card el uso de RLHF, DPO ni número exacto de tokens o muestras de entrenamiento; tampoco se detalla la composición interna del dataset más allá de los 31 sujetos.

## Capacidades

- Clasificación de sueño en cuatro etapas por minuto: despierto (0), core (1), profundo (2) y REM (3).
- Inferencia completamente offline sobre dispositivos vestibles, con modelos desde 522 bytes hasta 19,3 KB.
- Entradas multimodales de sensores: `hr_spot` (BPM por minuto), `mad_u8` (MAD de movimiento), `spike` (pico de movimiento, `peak_mg >= 150`) e `ibi_proxy` (dispersión de IBI).
- Manejo explícito de valores ausentes (HR < 30 o >= 250, MAD = 255, IBI proxy = 255).
- Decodificación temporal estructurada (Viterbi o forward-backward) para mantener coherencia entre minutos consecutivos.
- Runtimes de referencia en Python (`numpy`/`scipy`), Swift (`Foundation`) y Kotlin JVM (solo stdlib).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Seguimiento del sueño en smartwatches y pulseras de bajo consumo: los modelos `B_F` y `B_T` (522 bytes, 2,3-2,5 ms de CPU por grabación) permiten etiquetar una noche completa en el propio dispositivo sin conexión a la nube.
- Investigación clínica preliminar con cohortes pequeñas: la TCN `BC_F` (19,3 KB) ofrece un kappa de 0,549 y recall de sueño profundo del 69,13% en validación cruzada por sujeto, adecuada para estudios exploratorios con datos de actigrafía y frecuencia cardiaca.
- Aplicaciones de salud del sueño en móviles y wearables con memoria muy restringida: los modelos con cuantización int8 `SLQ1` (por ejemplo `BG_T`, 8.847 bytes) reducen el peso a kilobytes manteniendo un kappa de 0,538.
- Análisis retrospectivo de grabaciones almacenadas: la ventana completa de la grabación se procesa en una sola pasada con Python y `numpy`/`scipy`, lo que encaja en pipelines de investigación offline.
- Integración en firmware de dispositivos con SDK Swift o Kotlin JVM: los runtimes de referencia solo usan `Foundation` o la biblioteca estándar, lo que simplifica el despliegue en plataformas Apple y Android.
- Monitorización de la calidad del sueño en estudios de comportamiento a largo plazo: el bajo coste por grabación (3,4-10,3 ms por noche en M1 Max) permite procesar series de muchos días sin infraestructura adicional.
- Escenarios con solo frecuencia cardiaca (sin canal de movimiento): el modelo `AL_H` (14,2 KB, kappa 0,500) está pensado para dispositivos que únicamente registran HR, aunque con recall de vigilia bajo (14,84%).

## Benchmarks y rendimiento

Métricas de validación cruzada por sujeto en 5 particiones sobre PhysioNet SleepAccel (31 sujetos). Los tiempos corresponden a la mediana de tiempo de pared en CPU Python monohilo por grabación en un Apple M1 Max.

| Tarea | Modelo | Arquitectura | Bytes | Params | Kappa | Accuracy | Recall vigilia | Recall profundo | Recall REM | CPU mediana (ms) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Noche completa 4 ejes | SleepTCN baseline | TCN (FP16) | 70.216 | 35.108 | 0,486 | 68,75% | 42,77% | 59,25% | 67,69% | no disponible |
| Noche completa 4 ejes | B_F | Simbólico + Viterbi | 522 | 254 | 0,492 | 68,76% | 47,67% | 60,66% | 65,51% | 2,5 |
| Noche completa 4 ejes | BC_F | TCN + compuerta de sesión | 19.732 | 9.772 | 0,549 | 71,73% | 55,14% | 69,13% | 71,25% | 10,3 |
| Sesión 4 ejes | SleepTCN baseline | TCN (FP16) | 70.216 | 35.108 | 0,485 | 70,06% | 21,44% | 60,39% | 68,23% | no disponible |
| Sesión 4 ejes | B_T | Simbólico + Viterbi | 522 | 254 | 0,489 | 69,89% | 32,68% | 62,29% | 66,46% | 2,4 |
| Sesión 4 ejes | BG_T | TCN int8 con fusión | 8.847 | 7.914 | 0,538 | 72,20% | 34,33% | 71,30% | 72,14% | 5,8 |
| Sesión HR 1-min | SleepTCN baseline | TCN (FP16) | 67.656 | 33.828 | 0,396 | 65,48% | 9,90% | 52,63% | 57,63% | no disponible |
| Sesión HR 1-min | M_H | Simbólico + Viterbi | 522 | 254 | 0,464 | 68,46% | 14,99% | 57,62% | 69,22% | 2,3 |
| Sesión HR 1-min | AL_H | TCN 2 semillas + Viterbi | 14.183 | 7.032 | 0,500 | 70,14% | 14,84% | 69,34% | 71,19% | 3,4 |

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos son de 522 bytes a 19,3 KB y no requieren GPU.
- GPU recomendadas: ninguna; la inferencia de referencia es 100% CPU en Python, Swift o Kotlin JVM.
- Compatibilidad con GPU de consumo: no aplica (modelos diseñados para CPU y microcontroladores).
- Opciones de despliegue: runtimes de referencia en Python (`numpy`/`scipy`), Swift (`Foundation`) y Kotlin JVM (stdlib); no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 2,3-10,3 ms por grabación completa en Apple M1 Max con Python monohilo. No hay datos de throughput en microcontroladores en la información disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Params | Bytes | Kappa (noche completa) | Accuracy | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| tiny-sleep B_F | Lineal + Viterbi | 254 | 522 | 0,492 | 68,76% | Apache 2.0 | Hugging Face (0 descargas) |
| tiny-sleep BC_F | TCN + compuerta | 9.772 | 19.732 | 0,549 | 71,73% | Apache 2.0 | Hugging Face |
| SleepTCN (baseline del propio repo) | TCN FP16 | 35.108 | 70.216 | 0,486 | 68,75% | Apache 2.0 | Hugging Face |
| Modelos de sleep staging externos (p. ej. DREAMT) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de otros modelos comparables en la información proporcionada. El autor menciona el conjunto DREAMT como candidato a validación externa, sin cifras publicadas en la model card.

## Limitaciones y advertencias

- Sesgo de selección: la exploración de 91 configuraciones sobre 31 sujetos introduce optimismo de selección; se requiere validación externa con polisomnografía (por ejemplo DREAMT) antes de generalizar las métricas.
- Los modelos basados solo en frecuencia cardiaca (`AL_H` y `M_H`) tienen recall de vigilia muy bajo (14,84% y 14,99%) cuando faltan los canales de movimiento.
- La inferencia exige la ventana completa de la grabación: la normalización por rango, la interpolación y los filtros de suavizado son bidireccionales, lo que impide el procesamiento estrictamente en tiempo real minuto a minuto.
- No es un dispositivo médico: los modelos son software de investigación e ingeniería y no están validados para diagnóstico clínico.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; el dataset subyacente PhysioNet SleepAccel tiene licencia ODC-By v1.0, con sus propias obligaciones de atribución.
- No hay datos de idiomas ni de salida textual: cualquier aplicación de usuario final debe mapear las etapas 0-3 a etiquetas propias.
- El repositorio figura con 0 descargas y 0 likes y con tamaño declarado de 0,0 GB, lo que sugiere un proyecto recién publicado sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CortexaAI/tiny-sleep
- Repositorio de código, runtimes y tests de paridad: https://github.com/Cortexa-AI/tiny-sleep
- Quickstart del repositorio: https://github.com/Cortexa-AI/tiny-sleep#quickstart
- Manifiesto de modelos (digests SHA-256 y formas de tensores): `models/manifest.json` en el repositorio
- Sitio de eQisfit: https://eqisfit.com/?utm_source=huggingface&utm_medium=model_card&utm_campaign=tiny-sleep
- Dataset PhysioNet SleepAccel v1.0.0: https://doi.org/10.13026/hmhs-py35
