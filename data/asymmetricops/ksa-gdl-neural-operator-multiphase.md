# asymmetricOps/ksa-gdl-neural-operator-multiphase

## Resumen

ksa-gdl-neural-operator-multiphase es un conjunto de operadores neuronales (neural operators) desarrollados por asymmetricOps para aproximar la simulación de flujo bifásico de Darcy CO2-salmuera en un dominio 2D heterogéneo de 64 x 64 celdas. El modelo recibe como entrada campos estáticos de permeabilidad, porosidad, posición del inyector y propiedades del fluido, y predice la saturación de CO2 y el incremento de presión en 24 instantes logarítmicamente espaciados. Resuelve el cuello de botella computacional de los solvers numéricos IMPES empleados en estudios de almacenamiento geológico de CO2, donde cada simulación puede requerir minutos u horas de CPU.

El repositorio incluye cuatro variantes con arquitecturas distintas: una U-Net 2D de referencia (7,86 M de parámetros), un FNO 2D estándar (16,81 M), un U-FNO con cabeza monótona de volumen de pluma y proyección dura de conservación (17,47 M) y un FNO con decodificador de consulta temporal mediante FiLM (21,02 M). La variante ufno_mc destaca por un error relativo L2 de saturación de 0,1436 y un error de volumen de pluma de 0,0085, mientras que fno_timequery_mr logra generalización a rejillas más gruesas y a tiempos no vistos durante el entrenamiento.

Es relevante ahora porque los modelos sustitutivos (surrogate models) basados en operadores neuronales están desplazando a los solvers tradicionales en tareas de inversión, optimización de emplazamientos de inyección y asimilación de datos, donde se necesitan miles de evaluaciones rápidas. El modelo se distribuye bajo licencia Apache-2.0 con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural operator (FNO / U-FNO / U-Net 2D; 4 variantes) |
| Parametros totales | Entre 7,86 M (unet2d_ref) y 21,02 M (fno_timequery_mr) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (dominio espacial fijo 64 x 64, 24 instantes temporales) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante estándar) |
| Idiomas soportados | No disponible (modelo numérico, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un operador neuronal que aproxima el operador solución de la ecuación de Darcy bifásica incompresible. Las cuatro variantes implementadas comparten la estructura de entrada (campos estáticos de permeabilidad log-normal, porosidad, posición del inyector y propiedades de fluido) y salida (24 marcos de saturación de CO2 y 24 marcos de incremento de presión). La variante ufno_mc introduce una cabeza monótona para el volumen de pluma y una proyección dura de conservación que reescala la saturación para que su integral de cuadratura sobre el volumen poroso coincida exactamente con el volumen de CO2 predicho, usando gradiente por función implícita. La variante fno_timequery_mr emplea un codificador FNO con decodificador FiLM de consulta temporal y se entrena con rejilla completa y reducida a la mitad, en 20 de los 24 pasos temporales (índices [3, 9, 15, 21] reservados para evaluar generalización temporal).

Los datos de entrenamiento son simulaciones sintéticas propias generadas con un solver IMPES bifásico incompresible sobre campos de permeabilidad log-normal aleatorios (64 x 64, cuadrado unitario, 24 tiempos log-espaciados). El conjunto se divide en 4000 muestras de entrenamiento, 500 de validación y 500 de test, generadas con semillas disjuntas (10000+i, 20000+i, 30000+i). El entrenamiento se ejecutó en una Tesla T4 con 16971,1 s de reloj de pared por script y semilla 1234. No se menciona el uso de RLHF, DPO ni datos externos; el dataset público U-FNO no se pudo descargar por cuota de Google Drive.

## Capacidades

- Predicción de saturación de CO2 (sg) y incremento de presión (dP) en 24 instantes temporales sobre dominios 2D de 64 x 64 celdas.
- Aproximación de flujo de Darcy bifásico CO2-salmuera en medios porosos heterogéneos.
- Conservación exacta del volumen de pluma en la variante ufno_mc mediante proyección dura.
- Generalización a rejillas más gruesas (48 x 48) en la variante fno_timequery_mr.
- Consulta temporal a tiempos no vistos durante el entrenamiento (hasta 4 índices reservados).
- Entrada condicionada por propiedades del fluido, permeabilidad y porosidad, lo que permite barrer escenarios sin reentrenar.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, visión, audio, tool calling ni razonamiento multietapa.

## Casos de uso

- Simulación de escenarios de inyección de CO2: dado un campo de permeabilidad y porosidad, el modelo predice saturación y presión en 24 instantes en milisegundos, permitiendo barrer decenas de miles de escenarios de inyección para estudios de sensibilidad.
- Optimización de la posición del inyector: la entrada incluye la posición del inyector, de modo que se puede evaluar el impacto de moverlo mediante búsqueda sobre el operador neuronal en lugar de ejecutar un solver IMPES por cada configuración.
- Asimilación de datos y caracterización de yacimientos: el modelo sustituto se puede acoplar a algoritmos de inversión (por ejemplo, MCMC) para inferir campos de permeabilidad a partir de observaciones de presión, con coste por evaluación mucho menor que el solver numérico.
- Estimación rápida de la huella de la pluma (plume footprint): la variante ufno_mc con conservación exacta de volumen es adecuada para monitorización de almacenamiento, donde el volumen de CO2 inyectado es una magnitud crítica.
- Evaluación de estrategias de inyección controlada: la consulta temporal de la variante fno_timequery_mr permite predecir estados en tiempos no entrenados y simular planes de inyección con horizontes temporales variables.
- Prototipado docente e investigación en operadores neuronales: el repositorio incluye una U-Net de referencia, un FNO estándar y dos variantes novelas, lo que facilita reproducir comparativas y extender el pipeline a otros dominios o rejillas.
- Pre-filtrado en pipelines de ingeniería de reservas: se puede usar el sustituto para descartar configuraciones de baja probabilidad antes de lanzar simulaciones de alta fidelidad con el solver IMPES.

## Benchmarks y rendimiento

Métricas sobre los 500 casos de test sintéticos. Error L2 relativo sobre todas las celdas y los 24 instantes (menor es mejor). plume_vol_rel_err es el error relativo del volumen de CO2 en el volumen poroso. half_sg_rel_l2 es el error en rejilla reducida a la mitad; unseen_48x48_sg_rel_l2 es el error en rejilla de 48 x 48; sg_rel_l2_heldout_t es el error en tiempos reservados.

| Variante | Novel | Params | sg_rel_l2 | dp_rel_l2 | plume_vol_rel_err | half_sg_rel_l2 | unseen_48x48_sg_rel_l2 | sg_rel_l2_heldout_t | train_s |
|---|---|---|---|---|---|---|---|---|---|
| predict-the-mean | No | 0 | 0,8207 | 0,7726 | 0,4059 | - | - | 0,8219 | 0 |
| unet2d_ref | No | 7 856 688 | 0,0753 | 0,0434 | 0,0278 | 0,3925 | 0,2112 | 0,0730 | 1879,0 |
| fno2d | No | 16 809 200 | 0,1528 | 0,0971 | 0,0459 | 0,2200 | 0,1946 | 0,1515 | 2688,9 |
| ufno_mc | Sí | 17 466 281 | 0,1436 | 0,0916 | 0,0085 | 0,2887 | 0,2331 | 0,1421 | 3734,4 |
| fno_timequery_mr | Sí | 21 020 546 | 0,1188 | 0,0820 | 0,0357 | 0,1173 | 0,1714 | 0,1205 | 5024,7 |

Observaciones: ufno_mc logra el mejor error de volumen de pluma (0,0085) gracias a la proyección dura de conservación. fno_timequery_mr obtiene el mejor error de saturación entre las variantes FNO y la mejor generalización a rejilla reducida (0,1173), así como el mejor resultado en la rejilla 48 x 48 no vista (0,1714). La U-Net de referencia obtiene el mejor error L2 bruto (0,0753) a costa de peor generalización a rejilla reducida (0,3925). No se han publicado resultados de benchmarks en la información disponible fuera de estos.

## Requisitos de hardware

- VRAM estimada para inferencia: dado el tamaño (entre 7,86 M y 21,02 M de parámetros), el modelo cabe holgadamente en cualquier GPU consumer; con pesos en punto flotante estándar ocupa del orden de decenas de MB en memoria de parámetros, y la mayor parte del consumo proviene de los tensores de activación de los 24 marcos de salida (24 x 64 x 64 x 2 canales).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; para entrenamiento, la model card reporta una Tesla T4 (16 GB) como hardware de referencia.
- GPU consumer: sí, cabe en RTX 3060, RTX 4070, RTX 4090 y tarjetas similares; el entrenamiento completo en T4 requirió 16971 s por script.
- Opciones de despliegue: carga directa con safetensors y PyTorch (el código de carga se muestra en la model card); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles explícitamente; dado el tamaño reducido, se espera inferencia del orden de milisegundos por muestra en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Variante | Params | sg_rel_l2 | dp_rel_l2 | plume_vol_rel_err | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| unet2d_ref | Referencia en este repo | 7,86 M | 0,0753 | 0,0434 | 0,0278 | Apache-2.0 | Hugging Face |
| fno2d | Baseline en este repo | 16,81 M | 0,1528 | 0,0971 | 0,0459 | Apache-2.0 | Hugging Face |
| ufno_mc | Novel en este repo | 17,47 M | 0,1436 | 0,0916 | 0,0085 | Apache-2.0 | Hugging Face |
| fno_timequery_mr | Novel en este repo | 21,02 M | 0,1188 | 0,0820 | 0,0357 | Apache-2.0 | Hugging Face |

No se dispone de información sobre modelos externos comparables (los trabajos originales de FNO y U-FNO para almacenamiento de CO2 no aparecen en la información proporcionada). La comparativa se limita a las cuatro variantes publicadas en este repositorio.

## Limitaciones y advertencias

- Los resultados se han obtenido sobre simulaciones sintéticas generadas por el propio proyecto (train.py) y no sobre datos de campo; la model card lo advierte explícitamente.
- El dominio está restringido a 64 x 64 celdas 2D; la generalización a otras resoluciones es parcial (la rejilla 48 x 48 muestra errores entre 0,17 y 0,23 en saturación).
- El flujo bifásico se aproxima con un solver IMPES incompresible; no se modelan efectos como disolución, histéresis de permeabilidad relativa o acoplamiento geomecánico.
- No hay datos sobre sesgos ni sobre comportamiento fuera del rango de distribuciones de permeabilidad y porosidad usadas en el generador.
- La licencia Apache-2.0 permite uso comercial y modificación con atribución; los datos de terceros mantienen sus propios términos (aunque en este caso los datos son generados por el proyecto).
- No se han publicado métricas de incertidumbre ni intervalos de confianza; el error es puntual y agregado.
- Los tiempos de entrenamiento reportados (16971,1 s en T4) indican que la reproducción completa es asequible, pero no se detalla el coste energético ni el tamaño de los checkpoints por variante.
- El modelo no es de propósito general: no genera texto ni código, y no debe evaluarse con benchmarks lingüísticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/asymmetricOps/ksa-gdl-neural-operator-multiphase
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
