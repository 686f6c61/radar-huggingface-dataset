# Anony-0x3f/opview-v2-mask25

## Resumen

OpView es un modelo fundacional de EEG (electroencefalografía) de tipo multi-vista, desarrollado por investigadores de la ShanghaiTech University y del Shanghai Advanced Research Institute (Chinese Academy of Sciences). Su propuesta principal es leer las señales de EEG en sus coordenadas nativas mediante operadores guiados por electrofisiología, en lugar de aplicar transformaciones genéricas. Está formado por cinco encoders independientes (Waveform, Dynamics, Frequency, Relation y Projective) que se entrenan con objetivos auto-supervisados propios y se combinan en inferencia mediante fusión calibrada de probabilidades (`R-cal`).

La variante publicada en este repositorio, `opview-v2-mask25`, corresponde al conjunto con enmascaramiento del 25 % de unidades del operador (`mask25_30k`): Frequency, Relation y Projective se entrenan como autoencoders enmascarados con un 25 % de unidades ocultas, bajo la misma arquitectura y el mismo corpus de 61 fuentes sin exposición previa que los autoencoders primarios, con un calendario de 30.000 pasos. Waveform y Dynamics se comparten con el conjunto primario `30k`.

El modelo está pensado como extractor de características de investigación y backbone preentrenado para decodificación de EEG (cognición, BCI, sueño y paradigmas clínicos), con probing lineal/ridge congelado, fusión multi-vista y ajuste fino extremo a extremo. No es un dispositivo médico ni está validado para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multi-vista con cinco encoders independientes (Waveform, Dynamics, Frequency, Relation, Projective); dimensión oculta 192 y 8 cabezas de atención por encoder |
| Parametros totales | 13.042.409 (checkpoints completos en este repositorio); 19,3 M de parámetros en inferencia sumando las cinco vistas; 21,83 M en checkpoints completos del conjunto primario |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje; ventana de entrada de EEG. Ventana compatible con las cinco vistas: 4 s (1.024 muestras a 256 Hz). Requisitos por vista: Waveform y Frequency múltiplos de 256 muestras; Dynamics múltiplos de 16 por encima de 128; Projective múltiplos de 16; Relation soportes de 1, 2 o 4 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

Desglose por vista de los encoders incluidos en este repositorio:

| Vista | Objetivo | Parametros | Ancho de caracteristica | Pesos |
|---|---|---|---|---|
| Frequency | masked channel_1hz, fracción 0,25 | 3.739.789 | 8.192 | 15,0 MB |
| Relation | masked chart_unit, fracción 0,25 | 5.015.494 | 24.576 | 20,1 MB |
| Projective | masked point_span2, fracción 0,25 | 4.287.126 | 8.192 | 17,2 MB |

## Arquitectura y entrenamiento

Cada encoder lee la señal de EEG a través de un operador fijo y sin parámetros guiado por electrofisiología que proyecta la grabación bruta a coordenadas nativas explícitas, y después se preentrena con su propio objetivo auto-supervisado. Las vistas no comparten parámetros ni funciones de pérdida entre vistas, de modo que los objetivos no compiten entre sí y pueden combinarse en el readout mediante fusión calibrada de probabilidades (`R-cal`) o extenderse de forma modular. Los espacios nativos declarados son: Waveform (ventana dividida por RMS visible, parches de 1 s con micro-tokens de 125 ms, invarianza a la escala de amplitud de ventana), Dynamics (nivel de señal más 8 diferencias de lag causales de 1 a 128 muestras, tokens de 62,5 ms, predicción de cambio futuro `x[t+h] − x[t]` en h = 62,5, 125 y 250 ms), Frequency (log-potencia estandarizada en bins de 1 Hz hasta 75 Hz, átomos de 1, 2 y 4 s, invarianza a fase por sensor), Relation (log-forma y log-escala de espectros cruzados de anclas sin referencia en 6 bandas, invarianza a referencia común y signo) y Projective (proyector espacial de armónicos esféricos de grado 1 a 3 y log RMS a 62,5 ms, invarianza a signo global y detalle de grado mayor que 3).

En esta variante `mask25_30k`, Frequency, Relation y Projective se entrenan como autoencoders enmascarados ocultando el 25 % de las unidades del operador, con la misma arquitectura, el mismo corpus de 61 fuentes sin exposición previa y un calendario de 30.000 pasos que los autoencoders primarios. Waveform y Dynamics se comparten con el conjunto primario `30k`. Waveform, Dynamics, Relation y Projective incluyen pequeñas cabezas auxiliares solo de entrenamiento (retención de potencia de banda y auxiliar de slot) almacenadas en los checkpoints pero excluidas de la inferencia downstream. El preentrenamiento se realizó sobre grabaciones filtradas en banda 0,1–75 Hz con notch de 50/60 Hz.

## Capacidades

- Extracción de características de EEG con cinco vistas especializadas: forma de onda temporal, dinámica causal, potencia espectral, relaciones de espectro cruzado entre canales y topografía espacial proyectada en armónicos esféricos.
- Probing congelado con clasificadores lineales o ridge sobre las características extraídas, para tareas de decodificación cognitiva, BCI, sueño y clínica.
- Fusión multi-vista calibrada de probabilidades (`R-cal`) y fusión uniforme, implementadas en `opview.eval.fusion`.
- Ajuste fino extremo a extremo de los encoders como backbone preentrenado.
- Manejo de montajes EEG estándar 10-20 / 10-05 mediante nombres de canal (direcciones MNE `standard_1005` escaladas a radio 0,085 m) o derivaciones bipolares pasando coordenadas `xyz` en metros sobre la esfera de 0,085 m.
- Remuestreo automático a 256 Hz mediante el remuestreador polifásico de preentrenamiento cuando se pasa otra frecuencia de muestreo.
- Requisitos de montaje por vista: Relation exige al menos 3 canales y tablas de estadísticas para sus pares `(support, anchors)` (por ejemplo `(1, 2)`, `(2, 4)`, `(4, 14)`); Projective exige al menos 4 direcciones de canal distintas.
- No incluye filtrado ni re-referenciado en `features`: el preprocesado debe aplicarse antes (el paquete ofrece `opview.data.preprocess.preprocess_recording`).

## Casos de uso

- Decodificación de paradigmas BCI: usar las características congeladas de las cinco vistas y un clasificador ridge para tareas de imaginación motora o P300, aprovechando la ventana de 4 s (1.024 muestras a 256 Hz) compatible con todas las vistas y la fusión `R-cal` para combinar evidencias de dominio temporal, espectral y espacial.
- Estadificación del sueño: extraer características de Frequency y Dynamics sobre épocas de 4 s y entrenar un cabezal ligero para clasificar fases del sueño, ya que las vistas capturan potencia por banda y cambios causales a escalas de 62,5 a 250 ms.
- Monitorización cognitiva en investigación: emplear la vista Projective para representar la topografía espacial en armónicos esféricos de grado 1 a 3 y estudiar patrones de carga cognitiva con probing lineal, sin necesidad de ajustar los encoders.
- Análisis de conectividad funcional: usar la vista Relation, que modela espectros cruzados entre anclas en 6 bandas con invarianza a referencia común, para construir grafos de conectividad entre electrodos y alimentar clasificadores downstream.
- Investigación clínica exploratoria (no diagnóstica): servir como backbone preentrenado para estudiar patrones asociados a epilepsia o encefalopatías en conjuntos de datos etiquetados, con ajuste fino extremo a extremo y validación externa obligatoria antes de cualquier uso clínico.
- Extracción de características para pipelines de neurociencia computacional: integrar `model.features("dynamics", x_uv, channel_names, sample_rate=256)` en flujos existentes para obtener vectores de 32.768 dimensiones por muestra (vista Dynamics) y alimentar modelos estadísticos o de machine learning clásico.
- Desarrollo de nuevos operadores y vistas: la arquitectura modular sin parámetros compartidos permite añadir vistas nuevas en el readout o sustituir objetivos de preentrenamiento sin reentrenar el resto, útil para experimentación metodológica en modelos fundacionales de EEG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en disco y los checkpoints completos suman 13.042.409 parámetros (19,3 M en inferencia sumando las cinco vistas), por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o más de VRAM, e incluso en CPU para lotes pequeños.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente. GPU de centro de datos (A100, H100) solo serían relevantes para entrenamiento o ajuste fino a gran escala.
- Cabe en GPU consumer: sí, con amplio margen; el cuello de botella será el preprocesado de señal y el tamaño de los lotes, no la memoria del modelo.
- Opciones de despliegue: paquete `opview` con dependencias `hub` instalado desde el repositorio de código (`pip install "opview[hub] @ git+https://github.com/RedForestLonvor/OpView.git"`); carga mediante `opview.hub.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de EEG).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos fundacionales de EEG en la información proporcionada. Como referencia estructural, el modelo se posiciona en la categoría de modelos fundacionales auto-supervisados de EEG de tamaño pequeño (decenas de millones de parámetros), con licencia MIT y pesos en safetensors; no se identifican en la documentación alternativas concretas con las que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un dispositivo médico: no ha sido validado ni aprobado para diagnóstico clínico, monitorización de pacientes ni decisiones de tratamiento. Cualquier uso clínico requiere validación regulatoria y estudios prospectivos.
- El modelo no filtra ni re-referencia las señales: si se le pasan grabaciones sin el preprocesado de preentrenamiento (band-pass 0,1–75 Hz con notch de 50/60 Hz), las características pueden degradarse.
- Restricciones de montaje: Relation requiere al menos 3 canales y tablas de estadísticas para sus pares `(support, anchors)`; Projective requiere al menos 4 direcciones de canal distintas. Montajes con pocos electrodos o fuera del estándar 10-20/10-05 pueden no ser compatibles sin ajustar las tablas.
- Requisitos de longitud de ventana por vista: Waveform y Frequency exigen múltiplos de 256 muestras; Dynamics múltiplos de 16 por encima de 128; Projective múltiplos de 16; Relation soportes de 1, 2 o 4 s. Ventanas incompatibles provocarán errores o truncamientos.
- Los checkpoints incluyen cabezas auxiliares solo de entrenamiento que deben excluirse en inferencia downstream; usar `model.features` o los encoders directamente para evitar resultados sesgados.
- Riesgo de sobreajuste en datasets pequeños: al ser un backbone congelado o ajustado, la calidad de las características depende de la proximidad entre el dominio de preentrenamiento (corpus de 61 fuentes sin exposición previa) y el dominio objetivo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el corpus de preentrenamiento no está descrito en detalle (composición demográfica, patologías, dispositivos), lo que limita la evaluación de sesgos.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no obstante, la licencia no exime de las responsabilidades regulatorias si se usa en contextos clínicos.
- El modelo está etiquetado con `iclr-2027` y el repositorio tiene pocas descargas (42) y 0 likes, lo que sugiere un artefacto de investigación reciente sin validación independiente extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Anony-0x3f/opview-v2-mask25
- Repositorio de código: https://github.com/RedForestLonvor/OpView
- Paper: no disponible como enlace directo en la información proporcionada (referencia en la model card: "Learning EEG Structure in Its Native Coordinates: Operator-Preconditioned Multi-View Pretraining", ICLR 2027)
