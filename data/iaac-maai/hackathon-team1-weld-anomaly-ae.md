# iaac-maai/hackathon-team1-weld-anomaly-ae

## Resumen

El modelo `iaac-maai/hackathon-team1-weld-anomaly-ae` es un autoencoder convolucional de pequeno tamano (718.369 parametros) disenado para detectar defectos en radiografias de soldaduras de acero (porosidad, grietas y falta de penetracion). Lo desarrolla el equipo Team 1 (Jerome, Kazuko, Amelia, Sahil) en el marco del hackathon de la asignatura *AI Methods I* del Master en IA para Arquitectura y Entorno Construido del IAAC (noviembre de 2026).

La aproximacion es de deteccion de anomalias no supervisada: el modelo se entrena exclusivamente con soldaduras sin defectos, de modo que un tile que no puede reconstruir correctamente se marca como anomalo. El error de reconstruccion por pixel actua como mapa de calor que localiza el defecto. Se distribuye en formato ONNX para inferencia con ONNX Runtime y como `state_dict` de PyTorch, con licencia MIT.

Su relevancia radica en que ofrece un pipeline de cribado ligero y desplegable en CPU para inspeccion radiografica industrial, pensado como ayuda de priorizacion para inspectores (no como sustituto de la decision de aceptacion/rechazo bajo normativa de soldadura). El modelo trabaja sobre tiles en escala de grises de 64x64 pixeles normalizados en el rango 0-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional (`ConvAE(64, 32)`) |
| Parametros totales | 718.369 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (`anomaly_ae.onnx`) y PyTorch `state_dict` (`anomaly_ae.pt`) |
| Entrada | Tensor float32 `(N, 1, 64, 64)` en rango 0-1, escala de grises |
| Salida | Tensor `reconstruction` de misma forma `(N, 1, 64, 64)` |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo es un autoencoder convolucional simetrico. El encoder aplica tres bloques de convolucion 3x3 con stride 2, BatchNorm y ReLU, reduciendo la imagen de 64 px a 8 px, seguidos de una capa lineal que comprime la representacion a un codigo latente de 32 numeros. El decoder replica la estructura con convoluciones transpuestas y una activacion sigmoide final. Se selecciono como la mejor de cuatro configuraciones evaluadas (Conv 128 px latent 32, Conv 128 px latent 128, Dense 128 px latent 32 y esta Conv 64 px latent 32) segun ROC AUC de validacion, siendo ademas la de menor numero de parametros.

El entrenamiento usa perdida MSE, optimizador Adam con learning rate 0.001, batch de 64, flips aleatorios y early stopping sobre el error de tiles de validacion sin defecto (mejor epoca: 21). El entrenamiento completo requirio 8 segundos en una GPU RTX 5080 Laptop. Los datos provienen del dataset RIAWELC (24.407 tiles de 227x227 px de 29 radiografias), tras eliminar 2.514 duplicados (21.893 tiles unicos) y realizar un split por soldadura (20 soldaduras de entrenamiento, 5 de validacion, 4 de test). Solo se usaron los 3.783 tiles sin defecto de las soldaduras de entrenamiento.

## Capacidades

- Deteccion de anomalias en imagenes de radiografia de soldaduras (porosidad, grietas, falta de penetracion).
- Reconstruccion de imagen y generacion de mapa de error por pixel `(input - rebuilt)^2`.
- Clasificacion en tres niveles de riesgo mediante umbrales configurables: low (<= 0.000255), check (0.000255 - 0.001442) y high (> 0.001442).
- Inferencia en CPU o GPU via ONNX Runtime; el modelo se carga como sesion ONNX estandar.
- Preprocesado definido en `anomaly_ae_config.json` (escala de grises, redimensionado a 64x64, normalizacion 0-1).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Cribado de radiografias en linea de inspeccion: el modelo puntua cada tile y ordena los resultados por riesgo, de modo que el inspector revisa primero los tiles con nivel `high` y reduce el tiempo de revision manual.
- Control de calidad en fabricacion de estructuras soldadas: integrado en un pipeline que procesa lotes de radiografias y genera un informe con el mapa de error por tile para cada soldadura.
- Priorizacion en auditorias de mantenimiento: al analizar radiografias historicas de activos en servicio, el modelo puede resaltar zonas sospechosas para inspeccion visual o ensayos adicionales.
- Prototipado de sistemas de inspeccion en entornos con recursos limitados: al ser un modelo de 718.369 parametros y exportable a ONNX, puede ejecutarse en CPU sin GPU dedicada.
- Investigacion en deteccion de anomalias no supervisada: sirve como baseline reproducible (codigo y notebook publicos) para comparar con tecnicas mas complejas sobre RIAWELC.
- Filtrado previo en pipelines de vision industrial: descarta tiles claramente sanos antes de pasar por modelos mas costosos o por revision humana.
- Educacion y formacion de inspectores: el mapa de error y la reconstruccion sin defecto permiten visualizar donde se concentra la anomalia en cada caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card menciona que el modelo fue el mejor de cuatro configuraciones segun ROC AUC de validacion y que las cuatro superaron una linea base basada solo en contraste, pero la tabla de resultados aparece truncada en la informacion proporcionada (solo se ve el encabezado "ROC AUC" sin cifras). No se dispone de valores numericos de ROC AUC, precision, recall ni F1 para validacion o test.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB (modelo de 718.369 parametros en float32, mas el overhead de ONNX Runtime); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta consumer moderna es suficiente (el entrenamiento se completo en 8 segundos en una RTX 5080 Laptop).
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: ONNX Runtime (formato principal), PyTorch (cargando el `state_dict` en la clase `ConvAE`), y cualquier runtime compatible con ONNX (ONNX Runtime Web, servidores de inferencia con soporte ONNX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la resolucion de entrada (64x64), se espera inferencia en milisegundos por tile en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo es un autoencoder convolucional especifico para inspeccion de soldaduras por rayos X; no se dispone de cifras de rendimiento de alternativas para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iaac-maai/hackathon-team1-weld-anomaly-ae` | 718.369 | no aplica | ROC AUC no disponible | MIT | Hugging Face (ONNX + PyTorch) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es una ayuda de cribado y no una decision de aceptacion/rechazo bajo normativa de soldadura; la model card lo indica explicitamente.
- Entrenado solo con 3.783 tiles sin defecto de 20 soldaduras; la generalizacion a otros materiales, espesores, equipos de rayos X o condiciones de adquisicion no esta garantizada.
- La resolucion de entrada es muy baja (64x64), lo que puede perder defectos pequenos o de bajo contraste.
- Los umbrales de riesgo (0.000255 y 0.001442) estan calibrados sobre el conjunto de validacion del dataset RIAWELC y pueden requerir recalibracion en otros dominios.
- Riesgo de falsos positivos y falsos negativos inherente a la deteccion de anomalias no supervisada; no se han publicado metricas de precision/recall en la informacion disponible.
- No se redistribuyen las imagenes del dataset RIAWELC; es necesario citar a los autores del dataset.
- Licencia MIT: permite uso comercial, pero no hay garantia de idoneidad para aplicaciones criticas de seguridad.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento; cualquier uso fuera de inspeccion de imagenes de soldadura queda fuera de su proposito.

## Enlaces

- Hugging Face: https://huggingface.co/iaac-maai/hackathon-team1-weld-anomaly-ae
- Repositorio de codigo, notebook y figuras: https://github.com/iaac-maai/hackathon-team1-weld-anomaly
- Dataset RIAWELC: https://github.com/stefyste/RIAWELC
- Archivo ONNX: https://huggingface.co/iaac-maai/hackathon-team1-weld-anomaly-ae/resolve/main/anomaly_ae.onnx
- Configuracion: https://huggingface.co/iaac-maai/hackathon-team1-weld-anomaly-ae/resolve/main/anomaly_ae_config.json
- Figura de ejemplo: https://huggingface.co/iaac-maai/hackathon-team1-weld-anomaly-ae/resolve/main/figures/how_it_works_crack.png
