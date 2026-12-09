# itsalissonsilva/WikiTraffic-TSFM

## Resumen

WikiTraffic-TSFM es un adaptador LoRA publicado por itsalissonsilva sobre el modelo base google/timesfm-2.5-200m-transformers, un modelo de series temporales de 200 millones de parametros desarrollado por Google. El adaptador esta especializado en una tarea muy concreta: predecir los 28 dias siguientes de visitas diarias a articulos de Wikipedia a partir del historial observado de recuentos numericos. No procesa texto de articulos ni informacion externa; trabaja exclusivamente sobre la serie temporal de pageviews.

El modelo resuelve el problema de establecer una linea base reproducible de prevision de trafico editorial. Segun la model card, en una cohorte de 531 ventanas de articulos cientificos en ingles y portugues alcanza un SMAPE de 15,114 frente al 18,432 de una mediana semanal estacional de ocho semanas, aunque la mejora sobre el TimesFM 2.5 congelado es marginal (15,153) y TimesFM 3 congelado obtiene mejor resultado global (14,991). El autor es explicito al senalar que se trata de un experimento de especializacion util, no de una mejora general de modelos fundacionales.

La relevancia actual es acotada: el repositorio tiene 15 descargas y ningun "like", el tamano del repo es de 0,0 GB (solo pesos del adaptador) y la fecha de creacion indicada es 2026-10-31. Es un artefacto de investigacion reproducible con codigo de entrenamiento, evaluacion y auditoria incluidos, util para quien necesite una referencia de forecasting de trafico web con contexto de 352 observaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8, alpha 16) sobre transformer de series temporales TimesFM 2.5 |
| Parametros totales | No disponible (modelo base de 200M; el adaptador LoRA no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 352 observaciones diarias (se truncan a multiplo de 32; minimo 32) |
| Tipos de cuantizacion | No disponible (resultados registrados en bfloat16; el helper admite CPU float32) |
| Idiomas soportados | Ingles y portugues (segun la cohorte de evaluacion; no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre TimesFM 2.5 en su variante de 200 millones de parametros para Transformers (revision 5a9806b9b291fad9233b5249d88263f1846304d3). Se aplica LoRA de rango 8 y alpha 16 sobre todos los modulos lineales, con dropout de 0,05. El entrenamiento usa la perdida nativa de TimesFM sobre recuentos transformados con log1p, learning rate de 5e-5, weight decay de 0,01, batch de 16 y tres epocas con una sola semilla. El checkpoint se selecciona unicamente por SMAPE de validacion.

Los datos provienen del dataset itsalissonsilva/wikimedia-pageviews-forecasting en la revision congelada 99190529f3ee6d7a2c29fc38c9924f8355ba275a. Las ventanas de entrenamiento terminan en diciembre de 2024, la validacion cubre 2025 y el test va del 24 de enero al 2 de octubre de 2026, con origenes separados 28 dias. Los titulos se repiten entre particiones y se eligieron como cohorte de conveniencia de articulos cientificos, por lo que no constituye un holdout de articulos. Las observaciones faltantes se excluyeron en lugar de imputarse. El adaptador genera pronosticos puntuales; sus intervalos de incertidumbre no estan calibrados.

## Capacidades

- Prevision de series temporales univariantes: devuelve 28 valores puntuales de pageviews diarios a partir de hasta 352 observaciones consecutivas.
- Transformacion log1p de los recuentos de entrada, segun la configuracion publicada.
- Manejo de estacionalidad semanal implicita en el modelo base, sin ingenieria de caracteristicas explicita.
- Entrada estrictamente numerica: no consume texto de articulos, caracteristicas de eventos ni recuperacion web.
- Inferencia en GPU en bfloat16 con atencion SDPA; el helper permite CPU en float32 aunque no es la configuracion de paridad reportada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Planificacion editorial de trafico: exportar 352 recuentos diarios consecutivos de un articulo cientifico en ingles o portugues, ejecutar el helper y representar los 28 dias previstos junto a la mediana semanal para inspeccionar estacionalidad y desviaciones.
- Linea base reproducible en investigacion: usar el adaptador como referencia congelada en experimentos de forecasting de pageviews, dado que el repositorio incluye codigo de entrenamiento, evaluacion y predicciones emparejadas.
- Deteccion de cambios de nivel: comparar la prediccion con el historial reciente para senalar posibles cambios estructurales de trafico, teniendo en cuenta que el SMAPE en la capa de cambio de nivel realizado es 33,230 frente a 13,717 en niveles estables.
- Monitorizacion de articulos con historial largo: aplicar el modelo a titulos recurrentes con al menos 32 observaciones, donde el error se reduce de 16,621 (32 dias de contexto) a 15,114 (352 dias).
- Evaluacion comparativa de metodos estacionales: contrastar el adaptador con la mediana semanal de ocho semanas (SMAPE 18,432) o con la ultima semana repetida (19,991) para justificar o descartar tecnicas mas complejas.
- Auditoria de pipelines de forecasting: reutilizar audit_wikitraffic.py para recomputar todas las metricas y verificar la reproducibilidad de las predicciones del checkpoint.

## Benchmarks y rendimiento

Resultados congelados sobre 531 ventanas moviles, 59 grupos de idioma/page-ID, 28 dias por pronostico. Menor es mejor.

| Condicion | SMAPE | MAE | MASE |
|---|---:|---:|---:|
| TimesFM 3 congelado, recuentos brutos | 14,991 | 270,959 | 0,945 |
| Este adaptador, recuentos log1p | 15,114 | 270,752 | 0,950 |
| TimesFM 2.5 congelado, recuentos log1p | 15,153 | 271,371 | 0,953 |
| TimesFM 2.5 congelado, recuentos brutos | 15,167 | 270,900 | 0,953 |
| Mediana semanal de ocho semanas | 18,432 | Ver auditoria | Ver auditoria |
| Ultima semana observada, repetida | 19,991 | 382,868 | 1,317 |

Bootstrap emparejado por cluster de articulo con 2.000 remuestreos: diferencia del adaptador frente a la mediana estacional de -3,318 en SMAPE, intervalo percentil del 95% [-4,330, -2,446]. Frente a TimesFM 2.5 congelado con log1p, la diferencia es de -0,039 con intervalo [-0,153, +0,075], lo que indica incertidumbre y una ganancia no concluyente.

Subconjunto de 59 ventanas con origenes posteriores al 1 de septiembre de 2026: 15,074 para el adaptador, 15,479 para TimesFM 2.5 congelado y 14,943 para TimesFM 3 congelado. Cortes diagnosticos: ingles 12,016 (351 ventanas), portugues 21,155 (180), cambio de nivel realizado 33,230 (38), nivel estable 13,717 (493). Pruebas de contexto corto: 16,621 con 32 dias, 16,486 con 64, 15,712 con 128 y 15,114 con 352.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 200M de parametros y el adaptador LoRA es de rango 8, por lo que la huella es reducida, pero no se publica una cifra.
- GPU recomendadas: los resultados registrados usan GPU con bfloat16 y SDPA; no se especifica el modelo concreto.
- GPU de consumo: no se confirma compatibilidad, aunque el tamano del modelo base sugiere que cabria en GPUs de consumo; el helper tambien admite CPU en float32.
- Despliegue: PEFT con Transformers; el repositorio incluye forecast.py como helper de inferencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno de reproduccion: PyTorch 2.10.0, Transformers 5.22.1, PEFT 0.21.2, Accelerate 1.15.0, Safetensors 0.8.0; torchvision 0.25.0 y torchaudio 2.10.0 si se instalan paquetes de vision o audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SMAPE (misma cohorte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WikiTraffic-TSFM (este adaptador) | Base 200M + LoRA r8 | 352 observaciones | 15,114 | Apache-2.0 | Hugging Face, 15 descargas |
| google/timesfm-2.5-200m-transformers (congelado) | 200M | 352 observaciones | 15,153 (log1p) | Apache-2.0 | Hugging Face |
| TimesFM 3 (congelado, comparador) | No disponible | No disponible | 14,991 | Terminos no comerciales/no produccion | No redistribuido en este repo |
| Mediana semanal de ocho semanas (referencia estadistica) | No aplica | 56 dias | 18,432 | No aplica | Metodo trivial reproducible |

## Limitaciones y advertencias

- La mejora sobre TimesFM 2.5 congelado es pequena e incierta: el intervalo de confianza de la diferencia incluye el cero.
- TimesFM 3 congelado supera al adaptador en el conjunto global (14,991 frente a 15,114), por lo que no debe presentarse como mejora de modelo fundacional.
- El adaptador solo produce pronosticos puntuales; sus intervalos de incertidumbre no estan calibrados.
- El rendimiento cae en portugues (SMAPE 21,155) frente a ingles (12,016) y en cambios de nivel (33,230 frente a 13,717 en niveles estables).
- No explica por que cambia el trafico; picos de noticias de ultima hora y articulos nuevos requieren evaluacion separada.
- La cohorte es una seleccion de conveniencia de articulos cientificos con titulos recurrentes entre particiones; no es un holdout de articulos ni un benchmark de arranque en frio para titulos no vistos.
- Las fechas de test anteriores a la publicacion de TimesFM 3 presentan mayor riesgo de contaminacion por preentrenamiento; el corte por fecha de publicacion no garantiza el corte real de preentrenamiento.
- Requiere al menos 32 observaciones diarias finitas y no negativas; usa como maximo las ultimas 352, redondeadas a multiplo de 32.
- Los pesos de TimesFM 3 no se redistribuyen y su uso esta sujeto a terminos no comerciales; los pesos del adaptador derivan de TimesFM 2.5 con licencia Apache-2.0 y los datos de Wikimedia son CC0.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsalissonsilva/WikiTraffic-TSFM
- Modelo base: https://huggingface.co/google/timesfm-2.5-200m-transformers
- Dataset de entrenamiento: https://huggingface.co/datasets/itsalissonsilva/wikimedia-pageviews-forecasting
- Codigo de entrenamiento y evaluacion: carpeta wikimedia_pilot/ del repositorio
- Auditoria independiente: carpeta wikimedia_audit/ del repositorio
- Script de reproduccion de metricas: audit_wikitraffic.py
- Helper de inferencia: forecast.py
