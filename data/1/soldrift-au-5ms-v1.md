# -1/SolDrift-AU-5MS-v1

## Resumen

SolDrift-AU-5MS-v1 es un modelo de prediccion probabilistica de generacion solar a corto plazo (nowcasting) para plantas fotovoltaicas de gran escala conectadas a la red, desarrollado por Trajectory Labs (Melbourne). Su ambito es el National Electricity Market (NEM) australiano, que cubre Queensland, Nueva Gales del Sur, Victoria y Australia Meridional. Para una planta y un intervalo de despacho de 5 minutos dado, el modelo produce previsiones a +10, +20, +30, +45 y +60 minutos de P10, P50 y P90 del factor de capacidad, una prediccion de media, la probabilidad de rampa pronunciada y, bajo peticion, trayectorias conjuntas muestreadas en todos los horizontes.

Tecnicamente es un ensamblado de 7 redes neuronales de 3 familias distintas (encoders convolucionales y de atencion, cabezas de cuantiles y de media, y una cabeza de trayectoria basada en rectified flow), con un total de 16.697.086 parametros en la configuracion completa y 12.086.924 en el subconjunto de 2 bandas. La entrada combina imagenes recientes del satelite Himawari-9 (bandas visible e infrarroja), el historial de salida de la planta en intervalos de 5 minutos y geometria solar. Los pesos se distribuyen en formato ONNX (67,25 MB mas 27,69 MB para la variante de despacho) y en state dicts de PyTorch, y la inferencia se ejecuta solo con `numpy` y `onnxruntime`, sin GPU.

Su relevancia actual radica en que aborda un problema operativo critico de los mercados electricos con alta penetracion solar: la variabilidad de la generacion fotovoltaica en horizontes de minutos, que afecta a los precios y a la seguridad del despacho. La version 1.1.0 anade una variante de despacho para el siguiente intervalo de 5 minutos y una evaluacion frente a las previsiones que utiliza AEMO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de 7 redes (3 familias: CNN residual con atencion y cabeza rectified flow, ConvNeXt-V2 con atencion, y split-window de 43 canales) mas 3 redes de despacho independientes |
| Parametros totales | 16.697.086 (ensamblado de 7 redes); 12.086.924 en el subconjunto de 2 bandas; 6.876.207 en el ensamblado de despacho |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de series temporales; ventana de entrada de 6 fotogramas satelitales de t-70 a t-20 min y 1 hora de historial SCADA) |
| Tipos de cuantizacion | No disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (documentacion y etiquetas); el modelo no procesa texto |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (67,25 MB el ensamblado principal, 27,69 MB el de despacho) y state dicts de PyTorch en `weights/` |

## Arquitectura y entrenamiento

El modelo es un ensamblado con peso igual de 7 redes pertenecientes a 3 familias. La familia Flow (3 miembros, semillas 42, 101 y 202, 2.587.070 parametros cada uno) usa un encoder CNN residual 3x3 con dos capas de self-attention sobre el mapa de 8x8, mas una red de velocidad de rectified flow. La familia ConvNeXt (2 miembros, semillas 303 y 404, 2.162.857 parametros cada uno) emplea bloques ConvNeXt-V2 con convolucion depthwise 7x7 y GRN, con una capa de self-attention sobre el mapa 8x8. La familia Split-window (2 miembros, semillas 505 y 606, 2.305.081 parametros cada uno) tiene la misma estructura que Flow pero sin la cabeza de flujo y con 43 canales de entrada en lugar de 19.

Todo el ensamblado comparte el resto del diseno: self-attention sobre las 64 celdas del mapa de caracteristicas de 8x8 (celdas de 16 km), lectura de caracteristicas a tres escalas cerca de la planta mas una rejilla sectorial de 4x4 sobre todo el parche, y modulacion FiLM del mapa de caracteristicas mas profundo mediante el embedding de geometria solar. Una cabeza dual predice la media y los cuantiles P10/P50/P90 como correcciones a la persistencia de cielo despejado, junto con un logit de rampa por horizonte. En los miembros Flow, una red de velocidad condicionada por la representacion de 256 dimensiones de la cabeza genera trayectorias conjuntas.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset; la model card solo indica que las tres familias se entrenaron con los mismos datos y que la entrada satelital se restringe a fotogramas de t-20 min o anteriores para garantizar disponibilidad en tiempo real. La version 1.1.0 incorpora una evaluacion frente a las previsiones de AEMO y una variante de despacho para +5 minutos.

## Capacidades

- Prediccion probabilistica de factor de capacidad a cinco horizontes (+10, +20, +30, +45 y +60 minutos) con cuantiles P10, P50 y P90 y media.
- Estimacion de la probabilidad de rampa pronunciada (variacion del factor de capacidad de 0,15 o mas respecto a la persistencia de cielo despejado) en cada horizonte.
- Muestreo de trayectorias conjuntas y coherentes a lo largo de los cinco horizontes mediante rectified flow, utiles para estimar el momento y la profundidad de una rampa.
- Modo `full` con 7 miembros y 5 bandas satelitales (B02, B13, B05, B07, B09).
- Modo `2band` con 5 miembros y solo las bandas B02 y B13, pensado para reducir requisitos de datos.
- Modo `dispatch` con 3 redes independientes para el siguiente intervalo de 5 minutos, orientado a usuarios con telemetria propia de planta.
- Inferencia en CPU con solo `numpy` y `onnxruntime`; no requiere GPU.
- No dispone de generacion de texto, codigo, vision general, tool calling ni capacidades de agente; es un modelo numerico de forecasting.

## Casos de uso

- Programacion diaria de despacho en el NEM: los operadores pueden usar los cuantiles P10/P50/P90 a 5 horizontes para construir intervalos de confianza de generacion solar en el mercado de energia y reservas, y ajustar ofertas con mayor margen de seguridad ante la variabilidad en minutos.
- Gestion de rampas y reservas de regulacion: la probabilidad de rampa por horizonte permite activar reservas de subida o bajada con antelacion, reduciendo el coste de desbalances y el riesgo de incumplimiento de rampas.
- Integracion en sistemas de gestion de plantas (EMS/SCADA): la variante `dispatch` ofrece una prevision a +5 minutos con telemetria propia, adecuada para control en lazo cerrado de inversores, limitacion de potencia o coordinacion con almacenamiento en baterias.
- Valoracion de activos y estudios de red: las trayectorias conjuntas muestreadas permiten simular escenarios coherentes de rampa para estudios de estabilidad, dimensionamiento de almacenamiento o analisis de precios en mercados de 5 minutos.
- Monitorizacion y deteccion de anomalias: comparar la prediccion con la generacion real puede senalar fallos de inversores, sombreado no modelado o problemas de disponibilidad, aprovechando la entrada de disponibilidad AEMO.
- Investigacion en nowcasting solar: el modelo, con licencia Apache-2.0 y pesos ONNX, sirve como linea base reproducible para comparar metodos de prediccion a muy corto plazo en plantas australianas.
- Planificacion de mantenimiento y curtailment: las previsiones probabilisticas ayudan a decidir ventanas de mantenimiento o de recorte de generacion con menor impacto economico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion frente a las previsiones que utiliza AEMO, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado; el modelo se ejecuta en CPU con `numpy` y `onnxruntime`. Los pesos ONNX ocupan 67,25 MB (ensamblado principal) y 27,69 MB (despacho).
- GPU recomendadas: no se especifican; el diseno prioriza ejecucion en CPU. Cualquier GPU con soporte de ONNX Runtime podria acelerar la inferencia, pero no hay datos publicados.
- Cabe en GPU de consumo: si, en principio cualquier GPU consumer puede cargar los pesos, aunque el modelo esta pensado para CPU.
- Opciones de despliegue: ONNX Runtime (documentado), con state dicts de PyTorch disponibles en `weights/` para reexportacion o inferencia en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona frente a las previsiones operativas de AEMO (mencionadas en la model card como base de evaluacion), pero no se aportan cifras que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolDrift-AU-5MS-v1 | 16,7 M (7 redes) | No disponible | Evaluacion frente a AEMO sin cifras publicadas | Apache-2.0 | Hugging Face, ONNX y PyTorch |
| Previsiones AEMO | No disponible | No disponible | Base de comparacion en la model card | No disponible | Servicio operativo |
| Otros modelos de nowcasting solar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ambito geografico restringido al NEM australiano (QLD, NSW, VIC, SA); no se garantiza su validez fuera de esa region.
- Las entradas satelitales se limitan a fotogramas de t-20 min o anteriores para asegurar disponibilidad en tiempo real, lo que introduce un retardo minimo de 20 minutos en la informacion de nubes.
- El modo `dispatch` requiere telemetria propia de la planta y no admite muestreo de trayectorias.
- El modelo no procesa texto ni imagenes generales; su uso esta limitado a forecasting numerico de generacion solar.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si existe riesgo de predicciones mal calibradas ante condiciones no vistas (eventos extremos, cambios de configuracion de la planta, fallos de sensores).
- La evaluacion frente a AEMO se menciona pero no se publican metricas en la informacion disponible, por lo que no es posible verificar su superioridad cuantitativa.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos completos antes de desplegar en produccion.
- No se documentan sesgos conocidos ni datos de entrenamiento detallados, lo que dificulta auditar la representatividad del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/-1/SolDrift-AU-5MS-v1
- Repositorio o paper: no disponible en la informacion proporcionada.
- Blog o demo: no disponible en la informacion proporcionada.
