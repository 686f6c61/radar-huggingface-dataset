# chenguanqiao55/Effyic-Bora-1.0

## Resumen

Effyic-Bora 1.0 es una familia de modelos fundacionales preentrenados para prediccion probabilistica de series temporales multivariantes, publicada por Guanqiao Chen bajo el identificador `chenguanqiao55/Effyic-Bora-1.0`. Se distribuye en cuatro tamanos (18M, 50M, 135M y 316M parametros) con un unico modelo por tamano, sin ensembles ni ajuste por dataset. El problema que resuelve es el forecasting de series temporales en modo zero-shot: el modelo recibe un historial (con valores faltantes admitidos sin imputacion) y devuelve deciles 0.1-0.9 para el horizonte solicitado.

La relevancia actual del modelo radica en su posicionamiento en GIFT-Eval, el benchmark de referencia de prediccion de series temporales: el autor reporta un MASE de 0.6523 para la variante de 316M y de 0.6666 para la de 18M sobre las 97 configuraciones del benchmark, con una submission pendiente de verificacion en la leaderboard. El modelo escala de forma monotona en rendimiento con el numero de parametros, lo que permite desplegar variantes ligeras en entornos con recursos limitados.

El repositorio ocupa 3,4 GB, usa pesos en formato safetensors con verificacion SHA-256 por shard y se distribuye con licencia Apache 2.0, lo que permite uso comercial. La arquitectura concreta (transformer, SSM u otra) no se detalla en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no especifica el tipo de red; describe lectura en patches de 8, 16 y 32 pasos hasta 16.384 pasos de historial) |
| Parametros totales | 18.862.609 (18M) / 52.750.961 (50M) / 135.101.521 (135M) / 315.760.625 (316M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16.384 pasos de historial (ventana de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json y SHA-256 por shard) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna (transformer, SSM o hibrida), por lo que este dato queda como no disponible. Si detalla el mecanismo de procesamiento: la red lee cada historial en patches de 8, 16 y 32 pasos, con hasta 16.384 pasos hacia atras, y combina las tres predicciones ponderando por incertidumbre (una resolucion menos segura cuenta menos). Ademas de su prediccion propia, la red puede copiar del historial el ultimo ciclo, medias sobre varios ciclos y la misma posicion de calendario en semanas y anos anteriores, aprendiendo cuanto confiar en cada fuente.

El modelo procesa conjuntamente las series de un mismo grupo, de modo que se informan entre si, y aplica reglas de tratamiento (series con tendencia, sub-horarias, no negativas y enteras) detectadas a partir de los valores y la frecuencia de muestreo, nunca del nombre del dataset. La salida son deciles 0.1 a 0.9 que no se cruzan, y los valores faltantes no requieren imputacion. No se informa del numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; si se indica que las ventanas de test de GIFT-Eval fueron excluidas del entrenamiento y que la categoria de evaluacion es `pretrained`.

## Capacidades

- Prediccion probabilistica de series temporales: devuelve deciles 0.1-0.9 por paso y por variate.
- Forecasting multivariante: las series de un grupo se predicen conjuntamente y se informan entre si.
- Multi-resolucion: lectura en patches de 8, 16 y 32 pasos con combinacion ponderada por incertidumbre.
- Manejo nativo de valores faltantes (NaN) sin imputacion.
- Memoria de ciclo: copia del ultimo ciclo, medias de varios ciclos y posiciones de calendario de semanas y anos anteriores.
- Soporte de frecuencias sub-horarias y de horizontes configurables (`horizon` y `freq` en la API).
- Tratamiento automatico de series con tendencia, no negativas y enteras a partir de los valores y la frecuencia.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades de agentes.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede generar deciles de demanda por tienda y producto a partir de historiales de hasta 16.384 pasos, lo que permite planificar inventario con intervalos de confianza en lugar de una unica estimacion puntual.
- Planificacion de capacidad en infraestructura: con series sub-horarias (por ejemplo, `freq="h"`) y horizontes de 48 pasos, se obtienen previsiones de carga con cuantiles utiles para dimensionar recursos y definir umbrales de escalado.
- Gestion de energia y produccion renovable: el soporte de series con tendencia y de memoria de ciclo (misma posicion de calendario en semanas y anos anteriores) encaja con patrones estacionales diarios y anuales de generacion y consumo.
- Monitorizacion industrial y mantenimiento predictivo: la capacidad de tratar valores faltantes sin imputacion permite usar sensores con huecos de lectura, y la salida por deciles ayuda a fijar alertas con umbrales de riesgo.
- Prevision financiera y de tesoreria: series multivariantes relacionadas se predicen conjuntamente, de modo que indicadores correlacionados (por ejemplo, flujos de caja de distintas cuentas) se informan entre si en la misma llamada.
- Evaluacion comparativa de modelos de forecasting: el repositorio incluye `evaluate.py` para reproducir las 97 configuraciones de GIFT-Eval y comparar con los resultados publicados mediante `--verify`, lo que sirve como banco de pruebas para investigacion.
- Rellenado y analisis de series con datos incompletos: al admitir NaN y devolver distribuciones, el modelo puede usarse para cuantificar la incertidumbre en tramos con lecturas ausentes.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre GIFT-Eval (97 configuraciones, categoria `pretrained`). MASE y CRPS son medias geometricas relativas a Seasonal Naive; el mean rank es la posicion media en MASE calculada con el codigo de la leaderboard el 28 de diciembre de 2026, con cada tamano entrado por separado. Las entradas no estaban aun en la leaderboard (submission pendiente).

| Modelo | Parametros | MASE ↓ | CRPS ↓ | Mean rank ↓ |
|---|---:|---:|---:|---:|
| Effyic-Bora-1.0-316M | 315.760.625 | 0.6523 | 0.4434 | 48.04 |
| Effyic-Bora-1.0-135M | 135.101.521 | 0.6565 | 0.4472 | 53.34 |
| Effyic-Bora-1.0-50M | 52.750.961 | 0.6597 | 0.4492 | 55.09 |
| Effyic-Bora-1.0-18M | 18.862.609 | 0.6666 | 0.4526 | 63.60 |

La model card indica que 17 modelos de la vista por defecto de la leaderboard con recuento de parametros publicado tienen un MASE superior a 0.712 y quedan fuera del grafico de escalado. No se proporcionan resultados de benchmarks de texto (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, el repositorio completo ocupa 3,4 GB en safetensors, por lo que la variante de 316M en precision nativa cabe en GPU consumer de 8-16 GB; las variantes de 18M a 135M son aun mas ligeras.
- GPU recomendadas: el autor recomienda una GPU de centro de datos para ejecutar la evaluacion completa, ya que se leen conjuntamente hasta 128 series con historiales largos. Para inferencia individual, cualquier GPU con CUDA es suficiente.
- GPU consumer: si cabe, previsiblemente en RTX 3060/4060 (8-12 GB) y superiores, dado el tamano del modelo; no se publican cifras exactas de VRAM por variante.
- Opciones de despliegue: paquete Python propio (`bora`, con `load` y `forecast`), PyTorch 2.11, pesos safetensors descargados de Hugging Face o de GitHub Releases. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Se indica que `--verify` funciona tambien con `--device cpu` para una comprobacion rapida de dos configuraciones.

## Comparativa con modelos similares

La model card no incluye una comparativa nominal con modelos concretos; solo indica que 17 modelos de la leaderboard de GIFT-Eval con recuento de parametros publicado tienen un MASE superior a 0.712. Con los datos disponibles, la comparativa se limita a los propios tamanos de la familia:

| Modelo | Parametros | MASE ↓ | CRPS ↓ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Effyic-Bora-1.0-316M | 315.760.625 | 0.6523 | 0.4434 | Apache 2.0 | Hugging Face + GitHub Releases |
| Effyic-Bora-1.0-135M | 135.101.521 | 0.6565 | 0.4472 | Apache 2.0 | Hugging Face + GitHub Releases |
| Effyic-Bora-1.0-50M | 52.750.961 | 0.6597 | 0.4492 | Apache 2.0 | Hugging Face + GitHub Releases |
| Effyic-Bora-1.0-18M | 18.862.609 | 0.6666 | 0.4526 | Apache 2.0 | Hugging Face + GitHub Releases |

Comparativa con modelos de terceros: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de GIFT-Eval son autoinformados y la submission esta pendiente en la leaderboard; el mean rank se calculo con cada tamano entrado por separado y a fecha de 28 de diciembre de 2026.
- La arquitectura interna no se documenta en la model card, lo que dificulta evaluar riesgos tecnicos y reproducibilidad a nivel de red.
- No se informa del volumen ni la composicion de los datos de entrenamiento, por lo que no se puede evaluar el sesgo de dominio ni la cobertura de frecuencias y sectores.
- Todas las series de una misma llamada se leen conjuntamente, por lo que deben terminar en el mismo instante; mezclar series desalineadas temporalmente no es posible en una sola llamada.
- La evaluacion completa requiere hasta 128 series con historiales largos leidas a la vez, lo que exige una GPU de centro de datos.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y fue creado el 27 de diciembre de 2026: es un lanzamiento muy reciente sin validacion independiente conocida.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribucion.
- No se publican datos de cuantizacion ni de despliegue en entornos de produccion de baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/chenguanqiao55/Effyic-Bora-1.0
- Pesos 316M: https://huggingface.co/chenguanqiao55/Effyic-Bora-1.0/tree/main/316m
- Pesos 135M: https://huggingface.co/chenguanqiao55/Effyic-Bora-1.0/tree/main/135m
- Pesos 50M: https://huggingface.co/chenguanqiao55/Effyic-Bora-1.0/tree/main/50m
- Pesos 18M: https://huggingface.co/chenguanqiao55/Effyic-Bora-1.0/tree/main/18m
- Repositorio GitHub: https://github.com/GuanqiaoChen/Effyic-Bora
- Release v1.0: https://github.com/GuanqiaoChen/Effyic-Bora/releases/tag/v1.0
- Metricas por configuracion: https://github.com/GuanqiaoChen/Effyic-Bora/tree/main/reference
- Licencia: https://github.com/GuanqiaoChen/Effyic-Bora/blob/main/LICENSE
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
