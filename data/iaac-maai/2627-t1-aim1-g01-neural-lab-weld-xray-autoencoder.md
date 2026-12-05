# iaac-maai/2627-t1-aim1-g01-neural-lab-weld-xray-autoencoder

## Resumen

El modelo `2627-t1-aim1-g01-neural-lab-weld-xray-autoencoder` es un autoencoder convolucional de deteccion de anomalias desarrollado por el equipo 1 (Jerome, Kazuko, Amelia, Sahil) del hackathon de la asignatura *AI Methods I* del Master in AI for Architecture & the Built Environment del IAAC, en noviembre de 2026. Su proposito es identificar defectos en radiografias de soldaduras de acero (porosidad, grietas y falta de penetracion) a partir de teselas de rayos X de 227 x 227 px.

La aproximacion es la clasica de autoencoder entrenado unicamente con muestras sanas: el modelo aprende a reconstruir soldaduras sin defecto y, en inferencia, una tesela que no puede reconstruir bien se considera anomalica. La magnitud del error de reconstruccion por pixel genera un mapa de calor que localiza el defecto, y el error medio produce una puntuacion con tres niveles de riesgo (bajo, revisar, alto).

Se distribuye en formato ONNX (y como `state_dict` de PyTorch) con 718.369 parametros, entrada monocanal de 64 x 64 px y un codigo latente de 32 dimensiones. Es un modelo pequeno, ligero y pensado como herramienta de triaje, no como sistema de decision de aceptacion o rechazo bajo normativa de soldadura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional (`ConvAE`), encoder 3 x (Conv 3x3 stride 2 + BatchNorm + ReLU) + capa lineal a latente de 32; decoder con convoluciones transpuestas y sigmoide |
| Parametros totales | 718.369 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 64 x 64 px) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y PyTorch sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | ONNX (`anomaly_ae.onnx`) y PyTorch `state_dict` (`anomaly_ae.pt`) |

## Arquitectura y entrenamiento

El modelo es un autoencoder convolucional simetrico. El encoder aplica tres bloques de convolucion 3x3 con stride 2, normalizacion por lotes y ReLU, reduciendo la entrada de 64 x 64 a 8 x 8, seguido de una capa lineal que comprime la representacion a un vector latente de 32 numeros. El decoder refleja esta estructura con convoluciones transpuestas y una activacion sigmoide final que devuelve una imagen de 64 x 64 en el rango 0-1. La puntuacion de anomalia es el error cuadratico medio entre la entrada y la reconstruccion, y el mapa de error es el cuadrado de la diferencia por pixel.

El entrenamiento se realizo sobre el dataset RIAWELC (24.407 teselas de rayos X en escala de grises de 227 x 227 px procedentes de 29 radiografias), tras eliminar 2.514 duplicados (quedan 21.893 teselas unicas) y rehacer la particion por soldadura para evitar fugas: 20 soldaduras para entrenamiento, 5 para validacion y 4 para test. Solo se usaron las 3.783 teselas sanas de las soldaduras de entrenamiento. Se empleo perdida MSE, optimizador Adam con lr 0.001, batch de 64, volteos aleatorios y early stopping sobre el error de las teselas sanas de validacion, con mejor epoca en la 21. El entrenamiento completo tardo 8 segundos en una GPU RTX 5080 Laptop. Se compararon cuatro configuraciones (Conv 128 px latente 32, Conv 128 px latente 128, Dense 128 px latente 32 y Conv 64 px latente 32), seleccionando la ultima por mejor ROC AUC de validacion y menor numero de parametros.

## Capacidades

- Deteccion de anomalias en teselas de radiografia de soldadura: porosidad, grietas y falta de penetracion.
- Reconstruccion de imagenes monocanal de 64 x 64 px en rango 0-1.
- Generacion de mapas de error por pixel que localizan espacialmente el defecto.
- Puntuacion escalar de anomalia con tres niveles de riesgo: bajo (<= 0.000255), revisar (0.000255-0.001442) y alto (> 0.001442).
- Inferencia via ONNX Runtime con entrada `image` (N, 1, 64, 64) float32 y salida `reconstruction` de la misma forma.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Triaje de radiografias en inspeccion de soldadura: el modelo ordena las teselas por puntuacion de anomalia para que el inspector revise primero las de riesgo alto, reduciendo el tiempo de revision en lotes grandes de radiografias.
- Control de calidad en fabricacion de estructuras metalicas: integrado en un pipeline de adquisicion de rayos X, cada tesela se evalua en milisegundos y las que superan el umbral alto se derivan a revision manual.
- Preprocesado en obra y entorno construido: al ser un modelo de 718.369 parametros y formato ONNX, puede ejecutarse en equipos modestos o en el borde (edge) junto al equipo de radiografia, sin necesidad de GPU dedicada.
- Investigacion en deteccion de anomalias no supervisada: sirve como linea base reproducible para comparar metodos de autoencoder sobre RIAWELC, dado que el repositorio incluye configuracion, umbrales y curvas de entrenamiento.
- Docencia y prototipado: el modelo y su notebook permiten demostrar el flujo completo (preprocesado, entrenamiento, umbralizado y mapa de error) en pocos segundos de computo.
- Monitorizacion de deriva en produccion: la distribucion de puntuaciones sobre lotes de soldaduras puede compararse con los umbrales calibrados para detectar cambios en el proceso de soldeo o en el equipo de rayos X.

## Benchmarks y rendimiento

La informacion disponible solo incluye resultados parciales de validacion y test; la tabla de la model card aparece truncada en el apartado de ROC AUC, por lo que no se dispone de los valores numericos completos.

| Metrica | Validacion (5 soldaduras) | Test (4 soldaduras no vistas) |
|---|---|---|
| ROC AUC | no disponible (dato truncado en la model card) | no disponible (dato truncado en la model card) |

La model card indica que esta configuracion (Conv 64 px latente 32) fue la mejor de las cuatro evaluadas y la de menor tamano, y que las cuatro superaron una linea base basada solo en contraste. No se han publicado resultados completos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 718.369 parametros y una entrada de 64 x 64 px, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA o incluso CPU; el entrenamiento de referencia se completo en 8 segundos en una RTX 5080 Laptop.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (formato principal), PyTorch (cargando el `state_dict` en la clase `ConvAE`), y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponible de forma explicita; por el tamano del modelo y la entrada, se espera latencia de milisegundos por tesela en CPU y sub-milisegundo en GPU, aunque no se han publicado medidas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card unicamente compara internamente cuatro configuraciones del propio autoencoder (Conv 128 px latente 32, Conv 128 px latente 128, Dense 128 px latente 32 y Conv 64 px latente 32) y una linea base de contraste, sin referenciar modelos externos de deteccion de anomalias en soldadura.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Conv 64 px latente 32) | 718.369 | 64 x 64 px monocanal | MIT | ONNX y PyTorch en Hugging Face |
| Conv 128 px latente 32 | no disponible | 128 x 128 px monocanal | MIT (mismo repo) | no disponible como artefacto separado |
| Conv 128 px latente 128 | no disponible | 128 x 128 px monocanal | MIT (mismo repo) | no disponible como artefacto separado |
| Dense 128 px latente 32 | no disponible | 128 x 128 px monocanal | MIT (mismo repo) | no disponible como artefacto separado |

## Limitaciones y advertencias

- No es un sistema de aceptacion o rechazo bajo normativa de soldadura; la model card lo define explicitamente como ayuda de triaje.
- Entrenado solo con teselas sanas de 20 soldaduras; la generalizacion a otros procesos de soldeo, materiales o equipos de rayos X no esta validada.
- La entrada debe ser una tesela monocanal de 64 x 64 px en rango 0-1; el servidor debe replicar exactamente el preprocesado del `anomaly_ae_config.json` (escala de grises, redimensionado bilineal y normalizacion).
- Los umbrales (0.000255 y 0.001442) estan calibrados sobre la validacion de este dataset concreto; su traslado a otros dominios requiere recalibracion.
- Riesgo de falsos positivos y negativos no cuantificado en la informacion disponible; la tabla de resultados aparece truncada.
- No se han publicado analisis de sesgos, robustez frente a ruido, variaciones de contraste o artefactos de imagen.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que las metricas de la plataforma no reflejan el contenido real.
- Licencia MIT permite uso comercial, pero el dataset RIAWELC no se redistribuye y debe citarse a sus autores; conviene revisar los terminos del dataset para uso en produccion.
- El modelo no procesa texto ni lenguaje natural, por lo que no aplican consideraciones de idioma, alucinacion textual ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g01-neural-lab-weld-xray-autoencoder
- Repositorio de codigo, notebook y figuras: https://github.com/iaac-maai/hackathon-team1-weld-anomaly
- Dataset RIAWELC: https://github.com/stefyste/RIAWELC
- Figura de funcionamiento (grieta): https://huggingface.co/iaac-maai/hackathon-team1-weld-anomaly-ae/resolve/main/figures/how_it_works_crack.png
- Figura de pipeline: https://huggingface.co/iaac-maai/hackathon-team1-weld-anomaly-ae/resolve/main/figures/pipeline_overview.png
- Figura de curvas de entrenamiento: https://huggingface.co/iaac-maai/hackathon-team1-weld-anomaly-ae/resolve/main/figures/training_curves.png
- Figura de comparacion de configuraciones: https://huggingface.co/iaac-maai/hackathon-team1-weld-anomaly-ae/resolve/main/figures/setups_comparison.png
