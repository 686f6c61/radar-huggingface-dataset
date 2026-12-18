# ayumurephael/MR-TRACE-19k

## Resumen

MR-TRACE-19k es un modelo de deteccion de anomalias en series temporales multivariantes desarrollado por el usuario ayumurephael y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un checkpoint del paso 19.000 de entrenamiento de un modelo denominado MR-TRACE (Multi-Resolution TRACE), entrenado sobre ventanas sinteticas y orientado a producir una puntuacion de anomalia por marca temporal.

El modelo emplea tres resoluciones temporales internas, intercambia informacion entre sensores y genera un logit de anomalia a resolucion fina para cada timestamp. Ademas, incorpora una cabeza de localizacion de raiz y una cabeza de reconstruccion utilizadas durante el entrenamiento. Con 33.161.345 parametros totales y un tamano de repositorio de aproximadamente 0,1 GB, es un modelo compacto pensado para analisis retrospectivo de series temporales.

Su relevancia radica en que aborda un problema clasico de monitorizacion industrial y de sistemas (deteccion de anomalias multivariantes) con una arquitectura multi-resolucion que captura dependencias entre sensores a distintas escalas temporales, un enfoque poco comun frente a los detectores clasicos de una sola resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de series temporales multi-resolucion con intercambio de informacion entre sensores (tres resoluciones temporales internas); no se especifica si es transformer, SSM o hibrida |
| Parametros totales | 33.161.345 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de serie temporal; longitud no especificada) |
| Tipos de cuantizacion | No disponible (pesos exportados en precision de entrenamiento, float32) |
| Idiomas soportados | Ingles (etiqueta de idioma del modelo; el modelo procesa series numericas, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dictionary (`MR-TRACE-19k.pt`), 379 tensores |

## Arquitectura y entrenamiento

MR-TRACE es un modelo para series temporales multivariantes que opera con tres resoluciones temporales internas. La informacion se intercambia entre sensores (canales) y el modelo produce un logit de anomalia a resolucion fina para cada marca temporal. Incluye dos cabezas adicionales: una de localizacion de raiz (root localization) y otra de reconstruccion, ambas usadas durante el entrenamiento. El detector de anomalias propiamente dicho utiliza 23.176.951 de los 33.161.345 parametros totales.

El entrenamiento se realizo sobre ventanas sinteticas. No se dispone de informacion sobre el numero de tokens, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables directamente a un modelo de series temporales). El checkpoint publicado corresponde al paso 19.000 de entrenamiento y se exporta en precision de entrenamiento, excluyendo estado del optimizador, datos y metadatos de entrenamiento. El repositorio enlazado apunta a la rama `Gain-Weighted-Anti-Redundancy-SRSA` del proyecto Multi-resolution-TRACE, lo que sugiere el uso de mecanismos de atencion con ponderacion de ganancia y anti-redundancia.

## Capacidades

- Deteccion de anomalias en series temporales multivariantes: genera una puntuacion continua por cada marca temporal de la serie de entrada.
- Procesamiento multi-resolucion: combina tres escalas temporales internas para capturar patrones a corto y largo plazo.
- Intercambio de informacion entre sensores: modela dependencias entre canales de la serie multivariante.
- Localizacion de raiz: cabeza dedicada a identificar el origen de la anomalia.
- Reconstruccion: cabeza de reconstruccion empleada en el entrenamiento.
- Entrada en formato de array `float32` finito de forma `[time, channels]`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Monitorizacion industrial de sensores: el modelo recibe series multivariantes de sensores de planta (temperatura, presion, vibracion) y produce una puntuacion de anomalia por timestamp, permitiendo detectar desviaciones en analisis retrospectivo de turnos o dias completos.
- Deteccion de fraude en transacciones: aplicado a series temporales de metricas de transacciones por canal, el modelo puede puntuar cada instante y senalar patrones anomalos en el flujo de operaciones.
- Monitorizacion de infraestructura IT: analisis de metricas de servidores (CPU, memoria, latencia, trafico) en multiples resoluciones para identificar picos o caidas anomalas en registros historicos.
- Mantenimiento predictivo: analisis de series de telemetria de maquinaria para localizar el sensor o la raiz de una anomalia gracias a la cabeza de localizacion de raiz.
- Analisis retrospectivo de incidentes: dado que el modelo puede depender de observaciones futuras de la misma serie, es adecuado para revision posterior de incidentes y no para alerta en tiempo real estricto.
- Investigacion en deteccion de anomalias: el modelo se integra con el benchmark TSB-AD (TheDatumOrg), lo que facilita su evaluacion comparativa frente a otros detectores en entornos de investigacion.
- Puntuacion de series financieras: analisis de series multivariantes de indicadores de mercado para identificar regimenes anomalos en datos historicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 130 MB para los pesos en float32 (33,16 M de parametros), mas el consumo de activaciones y memoria de la ventana de entrada, que depende de la longitud de la serie y del numero de canales (no especificados).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para los pesos; el cuello de botella sera la longitud de la ventana de entrada. GPU de clase consumer como RTX 3060, RTX 4060 o superiores son mas que suficientes.
- Cabe en GPU consumer: si, con amplio margen, dado el reducido tamano del modelo (0,1 GB en repositorio).
- Opciones de despliegue: inferencia via PyTorch usando la funcion `score` del paquete `shifted_attention.evaluation.mr_trace` del repositorio del autor. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo). Se puede configurar la variable de entorno `MR_TRACE_WEIGHTS` para uso offline.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia contextual, el modelo se enmarca en el ecosistema de evaluacion TSB-AD, pero no se ofrecen resultados comparativos con otros detectores de anomalias en series temporales.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-TRACE-19k | 33,16 M | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de deteccion de anomalias en series temporales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento sobre ventanas sinteticas puede no reflejar la distribucion de datos reales de produccion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las puntuaciones continuas no son probabilidades calibradas y un score alto puede extenderse a regiones normales adyacentes.
- Limitaciones de contexto: el modelo esta disenado para analisis retrospectivo; las predicciones pueden depender de observaciones futuras de la misma serie, por lo que no es adecuado para deteccion en tiempo real con causalidad estricta.
- Limitaciones de idioma: la etiqueta de idioma es ingles, aunque el modelo procesa series numericas y no texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar los terminos completos de la licencia.
- Caveat para produccion: el benchmark multivariante publico ha informado la seleccion del modelo y de la configuracion de inferencia, por lo que el rendimiento en despliegues independientes esta por medir. Es necesario elegir umbrales sobre datos de desarrollo separados antes del despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ayumurephael/MR-TRACE-19k
- Repositorio del proyecto (rama Gain-Weighted-Anti-Redundancy-SRSA): https://github.com/ayumurephael/Multi-resolution-TRACE/tree/Gain-Weighted-Anti-Redundancy-SRSA
- Benchmark TSB-AD: https://github.com/TheDatumOrg/TSB-AD
