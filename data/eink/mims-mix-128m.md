# EINK/MiMS-Mix-128M

## Resumen

MiMS-Mix-128M es un modelo fundacional de series temporales de 128 M de parámetros desarrollado por EINK (vinculado al repositorio Taihuachen-cfair/MiMS), diseñado para forecasting cuantílico multivariante. Su tarea no es generar texto, sino predecir nueve cuantiles (0,1 a 0,9) por cada paso temporal, lo que permite obtener intervalos de predicción calibrados en una sola pasada en lugar de una única estimación puntual.

El modelo se preentrenó con Mismatch-Guided Mask Sampling (MiMS), enmascarado mixto y BulkCal, técnicas orientadas a reducir el desajuste entre las coordenadas enmascaradas y las del objetivo durante el preentrenamiento. Se distribuye en cinco checkpoints de una misma ejecución de entrenamiento (pasos 20.000 a 100.000), cada uno con 515 MB de pesos en FP32, y se publica bajo licencia Apache 2.0 con pesos en safetensors.

Su relevancia práctica está en que ofrece forecasting probabilístico cuantílico con un modelo de tamaño medio que puede ejecutarse en CPU, algo útil para pipelines de previsión de demanda, energía o tráfico donde los intervalos de confianza importan más que la predicción puntual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder para series temporales (detalles internos no disponibles) |
| Parametros totales | 128.773.952 (128 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de inferencia usa 512 observaciones diarias y predice 32 días) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 |
| Idiomas soportados | No aplica (modelo numérico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 515 MB por checkpoint) |

## Arquitectura y entrenamiento

MiMS-Mix-128M es un encoder de series temporales de 128 M de parámetros que produce, por cada paso temporal, nueve cuantiles (0,1, 0,2, …, 0,9). El preentrenamiento emplea tres componentes declarados por el autor: Mismatch-Guided Mask Sampling (MiMS), enmascarado mixto (mixed masking) y BulkCal. El trabajo asociado, "Before the Target Is Made: Reducing Mask-Induced Target-Coordinate Mismatch in Time-Series Pretraining" (Chen et al., AAAI 2027), apunta a un problema concreto: el desajuste de coordenadas del objetivo inducido por el enmascarado durante el preentrenamiento de modelos fundacionales de series temporales.

Los cinco checkpoints publicados (pasos 20.000, 40.000, 60.000, 80.000 y 100.000) provienen de una única ejecución de entrenamiento, lo que permite analizar la evolución del rendimiento por etapa. No se dispone de información sobre el número de tokens o series utilizadas, la composición del dataset, ni sobre si se aplicaron etapas de ajuste adicionales (RLHF/DPO no aplica en este dominio). Tampoco se detallan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Forecasting cuantílico: predice nueve cuantiles (0,1 a 0,9) por paso temporal, habilitando intervalos de predicción calibrados.
- Forecasting multivariante y univariante de series temporales numéricas (pipeline `time-series-forecasting`).
- Predicción a horizonte configurable: el ejemplo oficial pronostica 32 días a partir de 512 observaciones diarias sintéticas.
- Ejecución en CPU: el ejemplo de inferencia del repositorio corre sin GPU.
- No soporta generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso: es un modelo estrictamente numérico de series temporales.
- Capacidades multilingües: no aplica.

## Casos de uso

- Previsión de demanda minorista: el modelo genera cuantiles por día o semana, de modo que planificación de stock y logística pueden usar el cuantil 0,9 como escenario de alta demanda y el 0,1 como escenario conservador, en lugar de una media puntual.
- Gestión de energía y renovables: predecir la producción eólica o solar con intervalos calibrados permite dimensionar reservas y programar despacho con márgenes explícitos.
- Monitorización de infraestructuras: forecasting de métricas (latencia, uso de CPU, tráfico de red) con cuantiles altos para disparar alertas tempranas antes de superar umbrales de SLA.
- Planificación financiera y tesorería: proyección de flujos de caja o ventas con bandas de incertidumbre para escenarios de estrés, aprovechando la salida cuantílica nativa.
- Predicción de tráfico y movilidad: series horarias de aforos o tiempos de viaje con intervalos que alimenten sistemas de enrutamiento y control semafórico.
- Evaluación comparativa de checkpoints: al publicarse cinco pasos de entrenamiento del mismo run, es posible medir la ganancia marginal de entrenamiento adicional y elegir el checkpoint con mejor compromiso coste/precisión para producción.
- Prototipado en entornos sin GPU: el ejemplo oficial funciona en CPU, lo que facilita validar el pipeline de forecasting antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP32 (515 MB de pesos más activaciones y buffers); no se dispone de cifras oficiales de memoria pico.
- GPU recomendadas: no se especifican; cualquier GPU consumer con 2 GB o más de VRAM es suficiente por tamaño de pesos, aunque no hay datos de rendimiento por modelo.
- Cabe en GPU consumer: sí, con amplio margen (RTX 3060, RTX 4090, etc.), y también en CPU según el ejemplo oficial.
- Opciones de despliegue: el repositorio oficial proporciona un script de inferencia en PyTorch (`examples/inference.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada que permitan contrastar MiMS-Mix-128M con otros modelos fundacionales de series temporales (por ejemplo, de la familia TimesFM, Chronos o Moirai). Los datos objetivos disponibles son el tamaño (128 M de parámetros), la salida cuantílica de nueve niveles, la licencia Apache 2.0 y la disponibilidad pública en Hugging Face.

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMS-Mix-128M | 128 M | No disponible | 9 cuantiles | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un modelo preentrenado sobre datos no descritos, el sesgo hacia patrones de las series de entrenamiento es una incertidumbre abierta.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de extrapolaciones poco fiables fuera de la distribución de entrenamiento; los cuantiles pueden estar mal calibrados en dominios nuevos.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de entrada; el ejemplo usa 512 observaciones. No es un modelo lingüístico, por lo que el soporte de idiomas no aplica.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución y aviso de cambios; no hay restricciones adicionales declaradas.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y los checkpoints se publicaron en diciembre de 2026; conviene validar la calibración de los cuantiles sobre datos propios antes de desplegarlo. No hay benchmarks públicos que respalden su rendimiento frente a alternativas.
- La arquitectura interna (número de capas, dimensiones, mecanismo de atención) no está documentada en la model card; para integrarlo en producción habría que revisar el `config.json` y el código del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/EINK/MiMS-Mix-128M
- Repositorio GitHub: https://github.com/Taihuachen-cfair/MiMS
- Guía de instalación: https://github.com/Taihuachen-cfair/MiMS#quick-start
- Ejemplo de inferencia: https://github.com/Taihuachen-cfair/MiMS/blob/main/examples/inference.py
- Configuración: https://huggingface.co/EINK/MiMS-Mix-128M/resolve/main/config.json
- Pesos: https://huggingface.co/EINK/MiMS-Mix-128M/resolve/main/model.safetensors
- Checksums SHA-256: https://huggingface.co/EINK/MiMS-Mix-128M/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/EINK/MiMS-Mix-128M/blob/main/LICENSE
