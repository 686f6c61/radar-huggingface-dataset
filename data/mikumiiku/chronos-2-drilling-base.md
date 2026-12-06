# mikumiiku/chronos-2-drilling-base

## Resumen

Chronos-2 Drilling Base es un modelo de series temporales especializado en la previsión de telemetría de perforación petrolífera. Se trata de un ajuste fino (fine-tuning) del modelo fundacional amazon/chronos-2, desarrollado por el usuario mikumiiku, que parte de la arquitectura T5 y ha sido entrenado sobre datos reales de cinco pozos de petróleo y gas. El modelo conserva la estructura nativa de Chronos-2 (config.json y model.safetensors estándar), lo que permite usarlo como reemplazo directo mediante Chronos2Pipeline.from_pretrained.

El modelo resuelve el problema de la predicción multivariante de señales de perforación como presión de tubería (standpipe pressure), volumen de balsa (pit volume), profundidad de trépano (bit depth), posición del bloque, RPM rotacional, carga del gancho (hook load) y caudales de entrada y salida. Incorpora una innovación denominada Mirror-Quantile Soft-PINN, que impone una restricción física de acoplamiento cinemático entre la profundidad del trépano y la posición del bloque, mejorando la coherencia física de las predicciones.

Con 119.477.664 parámetros y un tamaño de repositorio de 0,5 GB, es un modelo compacto orientado a un dominio vertical muy específico. Su relevancia radica en la combinación de un modelo fundacional de series temporales con conocimiento físico del dominio de perforación, lo que se traduce en mejoras medibles en generalización entre pozos y en la precisión direccional de las predicciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (Chronos-2, transformer encoder-decoder para series temporales) |
| Parametros totales | 119.477.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura T5 que sustenta Chronos-2 de Amazon, un modelo fundacional para pronóstico de series temporales. El ajuste fino se realizó mediante LoRA y posteriormente se fusionó con `peft.merge_and_unload`, dando como resultado un checkpoint nativo sin cambios en la arquitectura. El entrenamiento se llevó a cabo sobre cinco pozos reales de perforación de petróleo y gas, con un total de 1.605 ventanas y un muestreo equilibrado entre pozos.

La innovación técnica principal es la función de pérdida: se combina la pérdida pinball nativa de 21 cuantiles con transformación `arcsinh` y una restricción física denominada Mirror-Quantile Soft-PINN. Esta restricción impone el acoplamiento cinemático entre la variación cuantílica de la profundidad del trépano y la posición del bloque (ΔQ_k(BitDepth) + ΔQ_{20-k}(BlockPos) ≈ 0), con una zona muerta de Huber insensible a épsilon para los periodos en que se transporta continuamente la sarta de perforación. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Pronóstico multivariante de telemetría de perforación: presión de tubería, volumen de balsa, profundidad de trépano, posición del bloque, RPM rotacional, carga del gancho, caudal de entrada y caudal de salida.
- Pronóstico probabilístico mediante 21 cuantiles, lo que permite obtener intervalos de predicción y calcular CRPS.
- Generalización entre pozos (zero-shot cross-well): el modelo mantiene su rendimiento en pozos no vistos durante el entrenamiento.
- Acoplamiento cinemático físico entre señales de profundidad de trépano y posición del bloque gracias a la restricción Soft-PINN.
- Compatibilidad directa con Chronos2Pipeline y posibilidad de aplicar ajuste fino LoRA adicional por pozo.
- Predicción direccional de la tendencia de las señales (signed direction accuracy).
- No se dispone de información sobre soporte de tool calling, capacidades de agente, multilingüismo ni modos de razonamiento.

## Casos de uso

- Monitorización en tiempo real de perforación: el modelo predice la evolución de presión de tubería y volumen de balsa a corto plazo, lo que permite detectar anomalías como kicks o pérdidas de circulación antes de que se agraven.
- Detección temprana de atascos de sarta: la predicción acoplada de profundidad de trépano y posición de bloque permite identificar desviaciones del comportamiento cinemático esperado durante el transporte de la sarta.
- Optimización de parámetros de perforación: al pronosticar RPM, carga del gancho y caudales, el equipo de perforación puede ajustar parámetros operativos para maximizar la tasa de penetración sin comprometer la seguridad.
- Planificación de operaciones de viaje (tripping): la capacidad de predecir la posición del bloque y la carga del gancho ayuda a anticipar la dinámica de la sarta durante la extracción e introducción.
- Sistemas de alerta temprana en centros de control: el modelo puede integrarse en plataformas de supervisión que consumen telemetría en tiempo real y generan alertas basadas en las predicciones cuantílicas.
- Investigación y desarrollo de modelos físicos: la restricción Soft-PINN y el enfoque de cuantiles espejo sirven como base para experimentos de integración de conocimiento físico en modelos fundacionales de series temporales.
- Ajuste fino por pozo: al ser un checkpoint nativo de Chronos-2, permite aplicar LoRA específico para cada nuevo pozo con pocos datos, reutilizando el conocimiento adquirido en los cinco pozos de entrenamiento.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones internas sobre pozos retenidos, comparando el modelo ajustado frente al Chronos-2 base:

| Metrica | Base | Ajustado | Variacion |
|---|---|---|---|
| nMAE global (pozo TZ26-H9, zero-shot) | 0,03229 | 0,03163 (0,03092 con RobustNorm+SteadyBand) | -4,2% |
| nMAE 0-3 min (TZ26-H9) | 0,02158 | 0,02056 | -4,7% |
| CRPS 21 cuantiles (TZ26-H9) | 0,02386 | 0,02217 | -7,1% |
| Signed direction accuracy (TZ26-H9) | 61,2% | 70,6% | +9,4 pp |
| Correlacion cinematica bit-bloque (TZ26-H9) | 0,722 | 0,942 | — |
| nMAE global (ZG301H Gate, same-well) | 0,06688 | 0,06488 (0,06454 con RobustNorm+SteadyBand) | -3,5% |
| nMAE 0-3 min (ZG301H Gate) | 0,03686 | 0,03426 | -7,1% |
| Correlacion cinematica bit-bloque (ZG301H Gate) | 0,862 | 0,952 | — |

No se han publicado resultados en benchmarks estandar de series temporales (como M4, ETTh1 o similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 119,5 millones de parámetros en precisión fp32, el modelo ocupa aproximadamente 0,48 GB de pesos; en fp16 alrededor de 0,24 GB. La VRAM total dependerá del tamaño de lote y la longitud de las ventanas de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp32, incluyendo GTX 1660, RTX 3060, RTX 4090, A100 o H100.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: Chronos2Pipeline con `device_map="cuda"` o CPU; al ser un checkpoint nativo de Chronos-2, es compatible con el ecosistema de la librería chronos. No se dispone de información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mikumiiku/chronos-2-drilling-base | 119,5 M | no disponible | Perforacion oil & gas | Apache 2.0 | Hugging Face |
| amazon/chronos-2 (base) | no disponible | no disponible | Series temporales general | Apache 2.0 | Hugging Face |
| Chronos (versiones previas de Amazon) | no disponible | no disponible | Series temporales general | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de información sobre otros modelos especializados en telemetría de perforación con los que contrastarlo.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre cinco pozos de petróleo y gas; su comportamiento fuera de ese dominio (otras industrias, otras regiones geológicas o configuraciones de perforación muy distintas) es incierto.
- No se dispone de información sobre sesgos, pero al ser un modelo de dominio vertical, los sesgos estarán ligados a las condiciones operativas de los pozos de entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos de series temporales: las predicciones pueden divergir de la realidad en regímenes operativos no representados en el entrenamiento.
- La longitud de contexto no está documentada, lo que limita la planificación de ventanas de entrada sin consultar la configuración del modelo base.
- No se dispone de información sobre los idiomas soportados ni sobre capacidades de texto general.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base amazon/chronos-2 y citar adecuadamente.
- El repositorio tiene cero descargas y cero likes, y fue creado en diciembre de 2026; no hay evidencia de validación externa por parte de la comunidad.
- Para producción en entornos críticos de perforación, las predicciones deben tratarse como señales de apoyo y no como sustituto de los sistemas de control y seguridad certificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikumiiku/chronos-2-drilling-base
- Modelo base: https://huggingface.co/amazon/chronos-2
