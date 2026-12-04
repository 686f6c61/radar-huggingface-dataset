# mark000071/ship-eqmotion

## Resumen

ship-eqmotion es un modelo de prediccion de trayectorias multimodales para trafico maritimo a partir de datos AIS (Automatic Identification System), publicado por el usuario mark000071. Se trata de un baseline de tipo EqMotion que forma parte del estudio MFPD (prediccion maritima multimodal) y se entrena y evalua sobre un benchmark de cuatro jurisdicciones: Dinamarca, Estados Unidos, Noruega y Grecia. El repositorio contiene los pesos, los datos preprocesados, las metricas por escena y los registros de entrenamiento; el codigo reside en un repositorio GitHub privado al que hay que solicitar acceso.

No es una reproduccion completa de EqMotion (Xu et al., CVPR 2023): toma prestada una unica idea de aquel trabajo, la prediccion en un marco de referencia alineado con el rumbo del buque objetivo, y por lo demas es un regresor compacto de tipo GRU + MLP con 20 hipotesis aprendidas y entrenamiento winner-take-all. El modelo tiene entre 0,90 y 1,82 millones de parametros segun la variante, lo que lo situa en un orden de magnitud muy alejado de los LLM y lo hace apto para despliegues de baja latencia en entornos embebidos o de borde.

Su relevancia actual radica en que la prediccion de trayectorias de buques es un componente critico para la seguridad maritima, la gestion del trafico y la deteccion de anomalias, y este modelo ofrece una alternativa ligera y rapida (14,8 ms de latencia frente a los 64 ms de MFPD) con resultados competitivos en minADE sobre tres benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas) + MLP con 20 hipotesis aprendidas y pooling de vecinos; prediccion en marco alineado al rumbo |
| Parametros totales | 1,82 M (Interact/Track A, d=384); 0,90 M (Track B, d=256) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de observacion obs_len, valor no especificado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state_dict, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo no linguistico; opera sobre series temporales AIS) |
| Licencia | mixed-source-terms (other) |
| Formato de pesos | PyTorch (.pt, state_dict) |

## Arquitectura y entrenamiento

El modelo procesa por escena la historia del buque objetivo (obs_len × 14 caracteristicas: posicion local, incrementos, SOG, seno/coseno de COG, rumbo, hora del dia, dia de la semana y bandera de interpolacion) y hasta 8 vecinos con 7 caracteristicas cada uno (posicion relativa, velocidad relativa, distancia, CPA y TCPA con mascara de validez). La historia pasa por una GRU de 2 capas que produce un estado final h; los vecinos se codifican con un MLP y se agregan mediante media enmascarada para obtener n. Para cada una de las 20 hipotesis, un MLP que recibe [h, n, m_i] genera los incrementos futuros normalizados en el marco alineado con el rumbo, que despues se rotan de vuelta e integran en posiciones absolutas.

El entrenamiento usa perdida winner-take-all sobre MSE: los incrementos reales se rotan al marco del rumbo, se calcula el MSE contra cada una de las 20 hipotesis y solo se retropropaga el minimo. El protocolo es Adam con lr 1e-3, batch 64, precision mixta y recorte de norma de gradiente 1.0; se valida con best-of-8 minFDE sobre los primeros 20 lotes de validacion diez veces por ejecucion y se conservan los mejores pesos. La innovacion tecnica destacable es precisamente la alineacion al rumbo y la generacion de multiples hipotesis con un coste computacional minimo.

## Capacidades

- Prediccion de trayectorias multimodales: genera 20 hipotesis de trayectoria futura por escena.
- Prediccion determinista en muestreo: las 20 hipotesis se devuelven como las 20 muestras (indice de modo fijo).
- Modelado de interaccion con vecinos: incorpora hasta 8 buques cercanos con geometria de encuentro (CPA/TCPA).
- Prediccion en marco alineado al rumbo del buque objetivo, lo que mejora la generalizacion entre rumbos.
- Metricas de evaluacion integradas: minADE, minFDE, NLL gaussiano, ECE y aproximacion cercana (close approach).
- Capacidad de transferencia entre regiones: variantes para DMA, NOAA, Noruega y Piraeus.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades linguisticas.

## Casos de uso

- Seguridad maritima y prevencion de colisiones: el modelo predice 20 trayectorias futuras por buque con geometria CPA/TCPA, lo que permite calcular el riesgo de aproximacion y emitir alertas tempranas en sistemas de vigilancia costera.
- Gestion del trafico maritimo (VTS): integrado en un pipeline que consume flujos AIS en tiempo real, puede anticipar la evolucion de buques en aguas congestionadas y apoyar la planificacion de rutas y la asignacion de practicos.
- Deteccion de anomalias de comportamiento: comparar la trayectoria observada con las 20 hipotesis predichas permite identificar desviaciones (buques fondeados fuera de zona, cambios de rumbo inexplicables) con umbrales sobre minADE o NLL.
- Planificacion de rutas y consumo: las hipotesis de trayectoria de otros buques alimentan algoritmos de evitacion y optimizacion de velocidad para buques propios o flotas.
- Investigacion academica en prediccion de trayectorias: el repositorio incluye datos preprocesados, configuraciones, metricas por escena y un script de verificacion que reproduce los resultados, lo que facilita la comparacion de nuevos metodos contra este baseline.
- Despliegue en borde o embarcado: con 0,90-1,82 M de parametros y 14,8 ms de latencia, puede ejecutarse en hardware modesto (CPU o GPU embebida) a bordo o en estaciones costeras sin infraestructura de centro de datos.
- Analisis forense y reconstruccion de incidentes: las predicciones multimodales y las metricas por escena permiten analizar retrospectivamente si una trayectoria observada era previsible o atipica.

## Benchmarks y rendimiento

La model card indica que en los tres benchmarks el minADE es claramente mejor que MFPD, con una latencia de 14,8 ms frente a 64 ms de MFPD, y que MFPD solo es mejor en la calibracion a 60 minutos de horizonte en Dinamarca y Noruega. Sin embargo, no se proporcionan los valores numericos concretos de minADE, minFDE, NLL ni ECE en la informacion disponible.

No se han publicado resultados de benchmarks numericos detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para los pesos (7,3 MB por checkpoint) mas el estado de la GRU y los tensores de entrada; en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha la capacidad de GPUs de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (state_dict), exportacion a TorchScript u ONNX no documentada pero viable; no hay soporte publicado para vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: 14,8 ms de latencia por inferencia segun la model card; el throughput no se especifica, pero con ese orden de latencia se pueden procesar decenas de escenas por segundo en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | minADE | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ship-eqmotion | 0,90-1,82 M | no disponible | mejor que MFPD en 3 benchmarks (valores no publicados) | 14,8 ms | mixed-source-terms | Pesos publicos; codigo privado bajo solicitud |
| MFPD | no disponible | no disponible | referencia base | 64 ms | no disponible | Estudio de referencia |
| EqMotion (Xu et al., CVPR 2023) | no disponible | no disponible | no disponible | no disponible | no disponible | Codigo publico del paper original |
| MID / LED / DiffuTraj / CV | no disponible | no disponible | incluidos en results/comparison_summary.json | no disponible | no disponible | Resultados en el repositorio |

La comparativa cuantitativa completa esta en `results/comparison_summary.json` del repositorio GitHub, no accesible desde la informacion proporcionada.

## Limitaciones y advertencias

- No es una reproduccion fiel de EqMotion: solo comparte la alineacion al rumbo; el resto de la arquitectura es distinta, por lo que las comparaciones con el paper original deben hacerse con cautela.
- El codigo necesario para cargar los checkpoints esta en un repositorio GitHub privado; sin acceso al propietario, los pesos no son utilizables directamente.
- La licencia `mixed-source-terms` es no estandar y puede imponer restricciones para uso comercial; es necesario revisar `LICENSE.md` antes de cualquier despliegue en produccion.
- Los datos AIS subyacentes pueden estar sujetos a terminos de las fuentes originales (DMA, NOAA, autoridades noruegas y griegas), lo que anade incertidumbre legal sobre la redistribucion y el uso comercial.
- El modelo solo se ha evaluado en cuatro jurisdicciones (Dinamarca, Estados Unidos, Noruega y Grecia); su generalizacion a otras aguas, tipos de buque o densidades de trafico no esta documentada.
- La calibracion a horizontes largos (60 minutos) es peor que la de MFPD en Dinamarca y Noruega, lo que limita su uso en planificacion a largo plazo en esas regiones.
- El muestreo es determinista y las 20 hipotesis no cubren necesariamente la incertidumbre real; el NLL y el ECE deben interpretarse con cautela.
- No se han publicado resultados numericos de benchmarks en la informacion disponible, lo que impide una evaluacion cuantitativa independiente.
- El modelo no procesa lenguaje natural ni datos multimodales fuera de las series AIS; no es un LLM y no debe presentarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/mark000071/ship-eqmotion
- Repositorio GitHub (privado, acceso bajo solicitud): mark000071/ship-eqmotion
- Paper de referencia EqMotion (Xu et al., CVPR 2023): no disponible en la informacion proporcionada
- Estudio MFPD: no disponible en la informacion proporcionada
