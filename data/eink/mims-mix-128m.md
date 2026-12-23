# EINK/MiMS-Mix-128M

## Resumen

MiMS-Mix-128M es un modelo fundacional de series temporales desarrollado por EINK (Taihuachen-cfair) y presentado en AAAI 2027. Se trata de un encoder de 128,8 millones de parametros entrenado para forecasting cuantilico: predice nueve cuantiles (0,1 a 0,9) por cada paso temporal, lo que permite obtener intervalos de prediccion calibrados en lugar de una unica estimacion puntual.

El modelo se preentreno con una metodologia propia denominada Mismatch-Guided Mask Sampling (MiMS), combinada con enmascaramiento mixto (mixed masking) y un procedimiento llamado BulkCal. El articulo asociado (arXiv 2612.30136) aborda el problema del desajuste de coordenadas objetivo inducido por el enmascaramiento en el preentrenamiento de series temporales, un sesgo que degrada la calidad de las representaciones aprendidas.

Es relevante porque los modelos fundacionales de series temporales con salida cuantilica siguen siendo escasos en abierto, y este se distribuye con licencia Apache 2.0 y pesos en FP32 (515 MB por checkpoint), lo que facilita su inspeccion, ajuste fino y despliegue en entornos de produccion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de series temporales (detalles internos no disponibles) |
| Parametros totales | 128.773.952 (128,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de inferencia usa 512 observaciones diarias) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No aplica (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 515 MB por checkpoint) |

## Arquitectura y entrenamiento

El modelo es un encoder de 128,8 M de parametros especializado en series temporales, con cabeza de salida cuantilica que emite nueve cuantiles (0,1, 0,2, ..., 0,9) por paso temporal. La model card no detalla la arquitectura interna (tipo de bloques, atencion, normalizacion ni dimensiones de capa), por lo que esos datos deben consultarse en el articulo o en el repositorio de GitHub.

El preentrenamiento se realizo con Mismatch-Guided Mask Sampling (MiMS), una estrategia de enmascaramiento que busca reducir el desajuste entre las coordenadas enmascaradas y el objetivo de prediccion durante el preentrenamiento autorregresivo de series temporales. Se complementa con enmascaramiento mixto y con BulkCal. El entrenamiento alcanza los 100.000 pasos, y se publican cinco checkpoints intermedios (20.000, 40.000, 60.000, 80.000 y 100.000 pasos) procedentes de una unica ejecucion, lo que permite estudiar la evolucion del modelo. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO (poco habitual en este tipo de modelos).

## Capacidades

- Forecasting cuantilico de series temporales: predice nueve cuantiles por paso, habilitando intervalos de prediccion y estimacion de riesgo.
- Forecasting multi-horizonte: el ejemplo oficial genera 32 dias de prediccion a partir de 512 observaciones diarias sinteticas.
- Ejecucion en CPU: el ejemplo de inferencia del repositorio corre sin GPU.
- Modelo fundacional: al estar preentrenado de forma generica, esta pensado para ajuste fino o uso zero-shot sobre dominios diversos.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades de agente; es un modelo puramente numerico.
- No se documentan capacidades multilingues (no aplica).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Prediccion de demanda minorista: usar los nueve cuantiles para planificar stock con niveles de servicio (por ejemplo, el cuantil 0,9 como escenario pesimista de demanda) y reducir roturas y exceso de inventario.
- Gestion de energia y carga electrica: forecasting horario con intervalos de prediccion para programar despacho de generacion y reservas de capacidad, aprovechando la salida cuantilica para cuantificar incertidumbre.
- Monitorizacion de infraestructura: predecir metricas de CPU, memoria o latencia con bandas de confianza y disparar alertas cuando la observacion real cae fuera del intervalo previsto.
- Planificacion financiera y tesoreria: proyectar flujos de caja o ingresos con escenarios optimista y pesimista derivados de los cuantiles 0,1 y 0,9.
- Mantenimiento predictivo: estimar la evolucion de variables de sensores (vibracion, temperatura) y detectar desviaciones respecto al intervalo esperado antes de un fallo.
- Investigacion en modelos fundacionales de series temporales: los cinco checkpoints intermedios permiten reproducir curvas de aprendizaje y comparar estrategias de enmascaramiento (MiMS frente a alternativas) con una unica ejecucion de entrenamiento.
- Prototipado en entornos sin GPU: el ejemplo oficial en CPU facilita validar pipelines de forecasting en portatiles o contenedores ligeros antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas con conjuntos estandar (ETT, Electricity, Traffic, Weather, M4, etc.) ni metricas como MAE, MSE o cobertura de intervalos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB para los pesos, mas el estado de activaciones y el buffer de la serie de entrada; en la practica, menos de 1-2 GB para lotes pequenos.
- El ejemplo oficial de inferencia se ejecuta en CPU, por lo que no se requiere GPU para uso basico.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; para lotes grandes o ajuste fino, A100 o H100 aportan margen.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM, incluso en FP32.
- Opciones de despliegue: el repositorio oficial de GitHub (Taihuachen-cfair/MiMS) con PyTorch y el script `examples/inference.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. Al ser un encoder de 128 M en FP32, se espera inferencia del orden de milisegundos por serie en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de MiMS-Mix-128M ni de comparativas publicadas en la informacion proporcionada. Como referencia de categoria (modelos fundacionales de series temporales en abierto), las alternativas habituales serian Chronos (Amazon), TimesFM (Google) y Moirai (Salesforce), pero no se han encontrado en la informacion disponible los datos necesarios (parametros, contexto, benchmarks, licencia) para construir una comparativa rigurosa.

| Modelo | Parametros | Contexto | Salida cuantilica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMS-Mix-128M | 128,8 M | No disponible | Si (9 cuantiles) | Apache 2.0 | Hugging Face |
| Chronos (Amazon) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| TimesFM (Google) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| Moirai (Salesforce) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni analisis de robustez frente a dominios fuera de distribucion.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de predicciones mal calibradas si la serie de entrada difiere de la distribucion de preentrenamiento.
- La longitud de contexto no esta documentada; el ejemplo usa 512 observaciones, pero se desconoce el maximo soportado.
- No se especifican los datasets de entrenamiento, lo que dificulta evaluar cobertura de dominios (finanzas, energia, salud, etc.).
- Los pesos se publican solo en FP32 (515 MB por checkpoint); no hay versiones cuantizadas oficiales, lo que incrementa el almacenamiento si se despliegan varios checkpoints.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar el articulo y el repositorio por si existen terminos especificos de atribucion.
- El modelo tiene pocas descargas (38) y cero likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Requiere clonar el repositorio de GitHub para la inferencia; no hay integracion directa con librerias estandar como `transformers`.
- El identificador arXiv (2612.30136) y el ano de publicacion (AAAI 2027) corresponden a fechas futuras respecto a la creacion del repositorio; verificar la disponibilidad real del articulo antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/EINK/MiMS-Mix-128M
- Repositorio GitHub: https://github.com/Taihuachen-cfair/MiMS
- Guia de instalacion: https://github.com/Taihuachen-cfair/MiMS#quick-start
- Ejemplo de inferencia: https://github.com/Taihuachen-cfair/MiMS/blob/main/examples/inference.py
- Articulo arXiv: https://arxiv.org/abs/2612.30136
- Configuracion: https://huggingface.co/EINK/MiMS-Mix-128M/resolve/main/config.json
- Pesos: https://huggingface.co/EINK/MiMS-Mix-128M/resolve/main/model.safetensors
- Checkpoints intermedios: https://huggingface.co/EINK/MiMS-Mix-128M/tree/main/checkpoints
- Checksums SHA-256: https://huggingface.co/EINK/MiMS-Mix-128M/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/EINK/MiMS-Mix-128M/blob/main/LICENSE
