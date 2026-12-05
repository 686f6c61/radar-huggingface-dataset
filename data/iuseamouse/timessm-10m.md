# IUseAMouse/timessm-10m

## Resumen

TimeSSM-10M es un modelo de predicción de series temporales en modo zero-shot desarrollado por un autor independiente bajo el seudónimo IUseAMouse. Con 9.982.512 parámetros, se posiciona como una alternativa de peso ultraligero que compite con modelos notablemente más grandes en el benchmark GIFT-Eval, manteniendo licencia Apache-2.0 y pesos abiertos. El modelo resuelve el problema de pronóstico multi-horizonte y multi-frecuencia sin necesidad de reentrenamiento por serie, algo crítico en entornos donde los datos históricos son escasos o cambian de escala temporal constantemente.

La arquitectura combina capas de espacio de estados lineal diagonal (S4D) con atención sobre parches de 16 pasos, leyendo hasta 4096 pasos de contexto y emitiendo nueve cuantiles en una sola pasada. Su innovación principal es el tratamiento explícito de la tasa de muestreo: un escalar indica al tronco qué frecuencia está leyendo, y la capa RateIN, sin pesos aprendidos, selecciona en inferencia las tasas relevantes del pasado de la serie. Esto permite al mismo modelo manejar series de 10 segundos, horarias, diarias o anuales sin configuración manual.

El modelo fue entrenado desde cero en 31 horas sobre una única A100 por una sola persona, fuera de cualquier laboratorio o empresa. Es relevante ahora porque demuestra que un modelo de menos de 10 millones de parámetros puede situarse en la parte alta de la tabla de GIFT-Eval en su rango de tamaño, con licencia permisiva y pesos descargables, frente a competidores con restricciones de API o licencias modificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas de espacio de estados lineal diagonal (S4D) intercaladas con atención sobre parches de 16 pasos; capa RateIN sin pesos para selección de tasa de muestreo |
| Parametros totales | 9.982.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 pasos de serie temporal |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tronco del modelo intercala capas S4D (diagonal linear state space) con mecanismos de atención aplicados sobre parches de 16 pasos temporales. Esta combinación busca capturar dependencias de largo alcance mediante el componente de espacio de estados, mientras la atención sobre parches modela interacciones locales entre segmentos contiguos. La entrada admite hasta 4096 pasos y la salida es un conjunto de nueve cuantiles para cualquier horizonte en una única pasada, lo que evita bucles autoregresivos y reduce la latencia de inferencia.

La innovación diferencial es el tratamiento de la tasa de muestreo como parte del modelo. Un escalar de tasa alimenta al tronco, y la capa RateIN, que no tiene pesos aprendidos, decide en tiempo de inferencia qué tasas del pasado de la serie merecen ser leídas. Esto permite que un único checkpoint aborde frecuencias que van de segundos a años sin reentrenamiento. El entrenamiento se realizó desde cero en 31 horas sobre una A100, y el autor declara que todas las series presentes en GIFT-Eval fueron eliminadas del corpus de entrenamiento tanto por nombre como por valor, y que la selección de modelo y ajustes se hizo sobre subconjuntos reservados del corpus, nunca sobre GIFT-Eval.

## Capacidades

- Pronóstico zero-shot de series temporales univariadas y multivariadas sin ajuste por serie.
- Predicción multi-horizonte en una sola pasada con salida de nueve cuantiles, lo que permite intervalos de predicción calibrados.
- Manejo nativo de múltiples tasas de muestreo (desde 10 segundos hasta frecuencia anual) mediante el escalar de tasa y la capa RateIN.
- Contexto de hasta 4096 pasos, adecuado para series con estacionalidades largas o dependencias extendidas.
- Evaluación estandarizada en GIFT-Eval con 97 configuraciones, incluyendo dominios de energía, tráfico, clima, finanzas y demografía.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje; es un modelo numérico especializado.
- No dispone de capacidades multilingües ni de visión o audio.

## Casos de uso

- Pronóstico de demanda energética: el modelo puede predecir consumo eléctrico a partir de series horarias o de 15 minutos con hasta 4096 pasos de contexto, usando los nueve cuantiles para dimensionar reservas operativas y gestionar picos con intervalos de confianza.
- Planificación de capacidad en centros de datos: con series de métricas de servidores (por ejemplo, bitbrains) muestreadas cada 5 minutos, el modelo genera pronósticos multi-horizonte para escalado proactivo de recursos sin reentrenar por máquina.
- Predicción de tráfico y movilidad: series como loop_seattle o sz_taxi se benefician del contexto largo y de la capacidad de manejar tasas de 5 a 15 minutos, permitiendo estimaciones de flujo vehicular con antelación de horas.
- Gestión de inventario y series de negocio: series mensuales como car_parts o m4_weekly pueden pronosticarse con el mismo checkpoint, aunque el rendimiento relativo es peor en frecuencias mensuales y semanales según el propio autor.
- Monitorización medioambiental: series diarias de temperatura y lluvia (temperature_rain) o de mortalidad (covid_deaths) se pueden pronosticar con cuantiles para alertas tempranas y planificación de recursos sanitarios.
- Pronóstico demográfico y de natalidad: series anuales o diarias como us_births, donde el modelo logra un MASE de 0,196 y un CRPS de 0,159, adecuado para planificación de servicios públicos a largo plazo.
- Investigación en series temporales: al ser Apache-2.0 y con pesos safetensors, sirve como línea base reproducible para comparar arquitecturas híbridas SSM-atención en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en GIFT-Eval (97 configuraciones, zero-shot). MASE y CRPS son medias geométricas de la ratio frente al seasonal naive oficial; menor es mejor.

| Modelo | Parametros | CRPS | MASE | Disponibilidad |
|---|---|---|---|---|
| PDM-Femto | 6M | 0,4676 | 0,6843 | Solo API |
| TimeSSM-10M | 9,98M | 0,4763 | 0,6948 | Apache-2.0 |
| Timestral-5M | 5M | 0,4789 | 0,7049 | Pesos, MIT modificada |
| FlowState-9.1M | 9,1M | 0,5019 | 0,7262 | Pesos abiertos |
| TimeSSM-2.5M | 2,5M | 0,5128 | 0,7544 | Apache-2.0 |
| TTM-R3 | 1,4M | 0,5195 | 0,7240 | Pesos abiertos |
| Toto-2.0-4m | 4M | 0,5242 | 0,7565 | Pesos abiertos |

Comparación con modelos de mayor tamaño (mismos datos del autor):

| Modelo | Parametros | CRPS | MASE |
|---|---|---|---|
| Timestral-28M | 28M | 0,4610 | 0,6780 |
| t0-beta | 256M | 0,4738 | 0,6865 |
| Toto-2.0-2.5B | 2,5B | 0,4759 | 0,6956 |
| TiRex-2-Zeroshot | 82,5M | 0,4781 | 0,6973 |
| Chronos-2 | 120M | 0,4854 | 0,6978 |
| TimesFM-2.5 | 200M | 0,4903 | 0,7050 |

Rendimiento por tasa de muestreo (ratio frente a seasonal naive, CRPS):

| Tasa | Configuraciones | CRPS |
|---|---|---|
| 10 segundos | 6 | 0,547 |
| 5 a 15 minutos | 30 | 0,468 |
| Horaria | 31 | 0,426 |
| Diaria | 15 | 0,422 |
| Semanal | 8 | 0,620 |
| Mensual | 5 | 0,699 |
| Trimestral | 1 | 0,736 |
| Anual | 1 | 0,788 |

El intervalo del 80 % cubre el 79,3 % de los objetivos, lo que indica una calibración razonable de los cuantiles. El autor señala que el modelo rinde mejor en series diarias y horarias y peor en mensuales, trimestrales y anuales, y que frente a modelos de su tamaño está a la par de los mejores en series de 5 a 15 minutos pero por detrás en diarias y semanales.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 9,98M de parámetros, los pesos en FP32 ocupan aproximadamente 40 MB; en FP16 unos 20 MB; en cuantizaciones de 8 bits o 4 bits, por debajo de 15 MB. El cuello de botella es el contexto de hasta 4096 pasos y los estados intermedios, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en FP32 con contexto completo; una A100 fue usada para el entrenamiento, pero no es necesaria para servir el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, e incluso iGPU con suficiente memoria compartida), dado el reducido tamaño de pesos.
- Opciones de despliegue: la librería `timessm` referenciada en la model card; el código está disponible en el repositorio de GitHub del autor. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño de una sola pasada con salida de nueve cuantiles sugiere baja latencia comparado con enfoques autoregresivos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CRPS (GIFT-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeSSM-10M | 9,98M | 4096 pasos | 0,4763 | Apache-2.0 | Pesos abiertos (safetensors) |
| Timestral-5M | 5M | No disponible | 0,4789 | MIT modificada | Pesos abiertos |
| FlowState-9.1M | 9,1M | No disponible | 0,5019 | No disponible | Pesos abiertos |
| TTM-R3 | 1,4M | No disponible | 0,5195 | No disponible | Pesos abiertos |
| Chronos-2 | 120M | No disponible | 0,4854 | No disponible | Pesos abiertos |
| TimesFM-2.5 | 200M | No disponible | 0,4903 | No disponible | Pesos abiertos |

TimeSSM-10M ofrece el mejor CRPS entre los modelos de menos de 10M con pesos abiertos y licencia permisiva, solo superado por PDM-Femto (6M, CRPS 0,4676), que es de solo API. Frente a modelos mucho mayores como Chronos-2 (120M) o TimesFM-2.5 (200M), mantiene un CRPS competitivo con dos órdenes de magnitud menos parámetros.

## Limitaciones y advertencias

- Rendimiento desigual por frecuencia: el propio autor reporta peor comportamiento relativo en series mensuales (CRPS 0,699), trimestrales (0,736) y anuales (0,788) frente a diarias (0,422) y horarias (0,426). No es adecuado como solución única para frecuencias bajas sin validación previa.
- Los resultados de GIFT-Eval están declarados por el autor y marcados como no verificados (`verified: false`) en el model-index. No han pasado por una revisión independiente.
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo entrenado sobre un corpus no descrito en detalle, puede heredar sesgos de las series de entrenamiento (por ejemplo, sobrerrepresentación de dominios energéticos o de tráfico).
- Riesgo de alucinación: en el contexto de series temporales, se traduce en pronósticos plausibles pero incorrectos en regímenes no vistos, especialmente en series con cambios estructurales o eventos extremos.
- Limitaciones de contexto: la ventana máxima es de 4096 pasos; series con estacionalidades más largas que esa ventana no se capturan directamente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican cláusulas adicionales en la información disponible.
- Madurez: modelo creado por un autor individual, con 216 descargas y 2 likes en el momento de la consulta; no hay evidencia de soporte a largo plazo ni de mantenimiento activo más allá de la actualización de noviembre de 2026.
- No es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling ni agentes; su uso está limitado a pronóstico numérico de series temporales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IUseAMouse/timessm-10m
- Modelo menor TimeSSM-2.5M: https://huggingface.co/IUseAMouse/timessm-2.5m
- Demo en vivo: https://huggingface.co/spaces/IUseAMouse/timessm-2-5m
- Código en GitHub: https://github.com/IUseAMouse/TimeSSM
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24202829
- Artículo sobre RateIN (DOI): https://doi.org/10.5281/zenodo.23868904
- Benchmark GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
