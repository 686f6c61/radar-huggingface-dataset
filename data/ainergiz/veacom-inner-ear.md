# ainergiz/veacom-inner-ear

## Resumen

VEAcom research inner-ear model (f0s0) es un par de grafos ONNX desarrollados por el proyecto VEAcom para la localización y segmentación del oído interno (cóclea y laberinto) en tomografías computarizadas (TC) de hueso temporal. No es un modelo de lenguaje: es un modelo de segmentación 3D orientado a imagen médica, empaquetado en formato ONNX para ejecutarse localmente, incluso en el navegador mediante onnxruntime-web, sin que la imagen del paciente abandone el dispositivo.

El modelo se compone de dos etapas: un localizador (`f0s0_loc.onnx`) que identifica la cóclea sobre un lienzo de 64³ vóxeles con resolución de 0,8 mm, y un medidor (`f0s0_fine.onnx`) que delinea la cóclea y el resto del laberinto sobre una rejilla de 96³ vóxeles a 0,2 mm, localizando además la ventana redonda y el ápex. Ambos grafos reciben una única entrada float32 de forma `[1, 1, n, n, n]` y devuelven `logits`.

Es relevante por su enfoque de privacidad (inferencia local), su licencia permisiva CC BY 4.0 y su orientación a la medición anatómica reproductible (parámetros A, B y longitud del primer giro). No obstante, es un modelo estrictamente de investigación, no validado para uso clínico, y con código de entrenamiento no publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal 3D para segmentación de imagen médica (detalles de capas no disponibles); dos grafos ONNX secuenciales (localizador y medidor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada volumétrica de 64³ vóxeles (localizador, 0,8 mm) y 96³ vóxeles (medidor, 0,2 mm) |
| Tipos de cuantizacion | no disponible (pesos en ONNX float32 como entrada; cuantizaciones publicadas no especificadas) |
| Idiomas soportados | no aplica (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 (etiquetado además como research-only) |
| Formato de pesos | ONNX (`f0s0_loc.onnx`, `f0s0_fine.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, tipo de bloques, funciones de activación ni estrategia de agregación de características). Se sabe que son dos grafos ONNX independientes que operan en cascada: el localizador trabaja sobre un volumen de 64³ vóxeles a 0,8 mm para encontrar la cóclea, y el medidor refina la segmentación sobre una rejilla de 96³ vóxeles a 0,2 mm (un cubo de 19,2 mm), delineando cóclea, laberinto, ventana redonda y ápex. Ambos reciben una entrada float32 `[1, 1, n, n, n]` y producen `logits`.

El entrenamiento se realizó exclusivamente con TC simuladas de estilo clínico, renderizadas a partir de los especímenes de micro-CT de Stebani et al. 2023 (Zenodo 8277159, CC BY 4.0). De los 43 huesos temporales de ese conjunto, 30 se usaron para entrenamiento y 4 para monitorización. La evaluación se hizo con los 9 especímenes restantes de Stebani y con TC clínicas reales de Wimmer et al. 2019. El código de entrenamiento no está publicado, por lo que no se pueden verificar detalles como la función de pérdida, el número de épocas o si hubo aumento de datos.

## Capacidades

- Localización automática de la cóclea en TC de hueso temporal (grafo localizador).
- Segmentación del laberinto membranoso: cóclea y resto del oído interno (grafo medidor).
- Detección de puntos anatómicos concretos: ventana redonda y ápex coclear.
- Medición de parámetros anatómicos (A, B y longitud del primer giro) a través del motor de VEAcom sobre el contorno generado.
- Inferencia local en el dispositivo del usuario o en el navegador mediante onnxruntime-web, sin envío de datos a servidores.
- Verificación de integridad: VEAcom fija los archivos exactos que utiliza y rechaza cualquier otro.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Planificación preoperatoria de implante coclear: el modelo delinea la cóclea y localiza el ápex y la ventana redonda sobre la TC del paciente, proporcionando la geometría necesaria para estimar la trayectoria del electrodo antes de la cirugía.
- Medición anatómica reproducible en investigación audiológica: el motor de VEAcom calcula los parámetros A, B y la longitud del primer giro sobre el contorno segmentado, lo que permite comparar cohortes de forma estandarizada.
- Visor 3D de oído interno en el navegador: al ejecutarse con onnxruntime-web, permite a un investigador cargar una TC y visualizar la segmentación sin instalar software ni transferir datos clínicos.
- Docencia y formación en anatomía radiológica: la segmentación automática del laberinto sirve como material interactivo para mostrar la anatomía del oído interno sobre casos reales anonimizados.
- Validación de pipelines de segmentación: al ser un modelo de referencia con pesos ONNX y datos de entrenamiento documentados, se puede usar como línea base para comparar nuevos métodos de segmentación coclear.
- Procesamiento con privacidad reforzada: en entornos donde la TC no puede salir del hospital, la inferencia local elimina la necesidad de subir imágenes a la nube, facilitando el cumplimiento normativo.
- Prototipado de herramientas de análisis de hueso temporal: el par de grafos ofrece una cadena completa (localizar y medir) reutilizable en aplicaciones de investigación que necesiten identificar la región coclear en volúmenes de TC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere grafos ligeros, pero no se especifica el número de parámetros ni el consumo real.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecutarse en el equipo del lector o en el navegador, lo que implica que puede funcionar en CPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el diseño para onnxruntime-web sugiere que es viable en hardware modesto.
- Opciones de despliegue: ONNX Runtime (incluida la variante web, onnxruntime-web) y el visor VEAcom, que fija los archivos exactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación coclear en TC ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el propio autor indica "Research only. Not for clinical use."; no debe emplearse para decisiones diagnósticas o terapéuticas.
- Entrenado solo con TC simuladas: los datos de entrenamiento son renderizados a partir de micro-CT, no TC clínicas reales; las TC clínicas de Wimmer et al. 2019 se usaron solo para evaluación.
- Dominio restringido: diseñado para una TC de un único hueso temporal de hasta unos 51 mm; no fue entrenado ni probado con TC de cráneo completo, por lo que VEAcom exige recortar alrededor de un oído antes de la inferencia.
- Código de entrenamiento no publicado: impide auditar el proceso, reproducir el modelo o adaptarlo a otros dominios.
- Arquitectura y número de parámetros no documentados: dificulta estimar requisitos de cómputo y comparar con alternativas.
- Riesgo de fallo fuera de distribución: al depender de TC simuladas, el rendimiento puede degradarse con protocolos de adquisición, niveles de ruido o artefactos distintos de los vistos en entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero la etiqueta research-only y la ausencia de validación clínica desaconsejan cualquier aplicación médica directa; además, la atribución debe incluir al proyecto VEAcom y a Stebani et al. 2023 por los datos de entrenamiento.
- Sin información sobre sesgos demográficos ni sobre el rendimiento por subgrupos de pacientes.

## Enlaces

- Hugging Face: https://huggingface.co/ainergiz/veacom-inner-ear
- Repositorio VEAcom: https://github.com/veacom-viewer/veacom
- Datos de entrenamiento (Stebani et al. 2023): https://zenodo.org/records/8277159
- Referencia de evaluación (Wimmer et al. 2019): no disponible como enlace en la información proporcionada.
