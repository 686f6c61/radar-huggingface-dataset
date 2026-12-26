# asymmetricOps/ksa-gdl-pointnet-facility

## Resumen

ksa-gdl-pointnet-facility es un conjunto de redes neuronales de aprendizaje profundo geométrico orientadas a la segmentación semántica de nubes de puntos procedentes de escaneos láser terrestres (TLS) de plantas de proceso industriales. Lo desarrolla el usuario asymmetricOps y se publica en Hugging Face bajo licencia Apache-2.0. El modelo resuelve dos tareas simultáneas: clasificar cada punto en ocho categorías (ground, steel, pipe, elbow, flange, valve, vessel, other) y regresar parámetros de tubería «as-built» (radio de tubería, dirección del eje y desplazamiento respecto al eje) por punto.

La relevancia principal es metodológica: el repositorio incluye el generador procedural de escenas sintéticas dentro de `train.py` (180 escenas de entrenamiento, 30 de validación y 40 de test, con 51,4 M, 8,2 M y 11,1 M puntos respectivamente) y un protocolo de evaluación reproducible con métrica mIoU, MAE de radio, ángulo de eje y precisión de tamaño nominal, además de una evaluación de robustez ante rotaciones SO(3). El autor advierte explícitamente de que todos los datos son sintéticos y que ninguna métrica refleja rendimiento de campo.

El modelo destacado, `pnpp_cyl` (981 423 parámetros), es una variante de PointNet++ con cuatro niveles de agrupamiento kNN y una cabeza conjunta as-built; obtiene 0,814 de mIoU en test frente a 0,324 de la referencia MLP (`mlp_ref`, 167 567 parámetros). Sin embargo, la robustez a rotaciones se desploma (mIoU rotado de 0,112), ya que se entrenó solo con aumentación de yaw. El pipeline no está declarado y el repositorio todavía no registra descargas ni likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PointNet++ (SSG, agrupamiento kNN, 4 niveles) con cabeza conjunta de clasificación y regresión as-built; incluye variante de referencia MLP por punto |
| Parámetros totales | 981 423 (`pnpp_cyl`); 167 567 (`mlp_ref`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa bloques de 4096 puntos; sin ventana de contexto textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo geométrico sobre nubes de puntos; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`<variante>/model.safetensors` + `<variante>/config.json`) |

## Arquitectura y entrenamiento

La variante principal, `pnpp_cyl`, es una PointNet++ con agrupamiento SSG (set abstraction con muestreo references) mediante kNN en cuatro niveles. Sobre las características extraídas aplica una cabeza multi-tarea que predice por punto: clase semántica entre 8 categorías, logaritmo del radio de tubería, dirección del eje (con pérdida libre de signo) y vector de desplazamiento al eje. La entrada son coordenadas xyz relativas al centro de la tesela de 2,0 m en xy y con altura absoluta z sobre el suelo, más normales unitarias orientadas hacia el escáner (`pos` [B, 4096, 3] en metros, `nrm` [B, 4096, 3]). La variante de referencia `mlp_ref` aplica un MLP por punto sobre (x, y, z_abs, normal) sin agregación de vecindad, con las mismas cabezas y funciones de pérdida.

Los datos son completamente sintéticos: escenas procedurales de racks de tuberías con equipos (bombas, recipientes, clutter) escaneadas con un simulador de TLS con oclusión y ruido de rango, generadas dentro de `train.py` con semillas numpy derivadas de 20261124*1000+i. El reparto es a nivel de escena (escenas 0-179 train, 180-209 validación, 210-249 test), sin fuga de puntos entre splits. El entrenamiento se realizó en una Tesla T4 (3696 s de reloj de pared, semilla 20261124). `pnpp_cyl` se entrenó con aumentación de yaw únicamente; `mlp_ref` sirve como control. La selección de mejor época usa mIoU de validación sobre un subconjunto fijo de bloques.

## Capacidades

- Segmentación semántica por punto en 8 clases: ground, steel, pipe, elbow, flange, valve, vessel, other.
- Regresión por punto del radio de tubería (en escala logarítmica), con MAE de 13,7 mm en test sobre puntos de tubería/codo de ground truth.
- Estimación de dirección del eje de tubería (ángulo mediano de 2,42° en test) y vector de desplazamiento al eje.
- Clasificación de tamaño nominal NPS por segmento a partir del radio predicho (precisión de 0,692).
- Evaluación de invarianza a rotaciones SO(3) mediante protocolo de test con rotación aleatoria por bloque.
- Procesamiento de bloques de 4096 puntos con coordenadas en metros y normales orientadas hacia el escáner.
- No soporta texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Digital twin de plantas industriales: procesar escaneos TLS de racks de tuberías para etiquetar automáticamente cada punto como tubería, codo, brida o válvula y reconstruir la geometría de tuberías con su radio y eje, alimentando modelos CAD o gemelos digitales del activo.
- Verificación as-built frente a diseño: comparar el radio y la dirección del eje regresados por punto con los valores de diseño para detectar desviaciones de montaje o modificaciones no documentadas en campo.
- Clasificación de tamaño nominal (NPS): agrupar puntos predichos como tubería o codo por segmento, tomar la mediana del radio predicho y comprobar la clase NPS coincidente para inventariar componentes sin intervención manual.
- Limpieza y priorización de nubes de puntos: separar suelo, estructura de acero y clutter (clase «other») para aislar la componente de tubería antes de tareas de medición, registro o detección de interferencias.
- Pipeline de investigación en aprendizaje profundo geométrico: usar el generador procedural de `train.py` y las variantes `mlp_ref`/`pnpp_cyl` como baseline reproducible para probar nuevas arquitecturas o funciones de pérdida antes de exponerlas a datos reales de escáner.
- Detección de activos en entornos de petróleo y gas: identificar recipientes (vessel, IoU 0,986) y válvulas (IoU 0,333) en escenas industriales como primer paso de un inventario semiautomático de planta.

## Benchmarks y rendimiento

| Modelo | Tipo | Parámetros | mIoU (test) | mIoU rotado | MAE radio por punto (mm) | MAE radio por segmento (mm) | Precisión tamaño nominal | Ángulo de eje mediano (°) | MAE radio por segmento rotado (mm) |
|---|---|---|---|---|---|---|---|---|---|
| trivial_majority_meanradius | Trivial | 0 | 0,052 | n/a | 66,5 | 68,6 | 0,085 | 52,49 | n/a |
| mlp_ref | Referencia | 167 567 | 0,324 | 0,054 | 65,3 | 61,5 | 0,130 | 2,79 | 61,3 |
| pnpp_cyl | Propuesto | 981 423 | 0,814 | 0,112 | 13,7 | 13,1 | 0,692 | 2,42 | 36,2 |

IoU por clase (test sin rotación):

| Modelo | ground | steel | pipe | elbow | flange | valve | vessel | other |
|---|---|---|---|---|---|---|---|---|
| mlp_ref | 0,999 | 0,443 | 0,511 | 0,012 | 0,002 | 0,000 | 0,356 | 0,270 |
| pnpp_cyl | 0,999 | 0,981 | 0,944 | 0,607 | 0,717 | 0,333 | 0,986 | 0,948 |

## Requisitos de hardware

- Con 981 423 parámetros (menos de 1 M), el modelo cabe holgadamente en cualquier GPU de consumo, incluso en CPU, con miles de bloques de 4096 puntos por minuto en tarjetas modernas; el autor no reporta latencias ni throughput de inferencia.
- VRAM de inferencia estimada (no reportada por el autor, cálculo orientativo): inferior a 1 GB en fp32 para `pnpp_cyl`, incluyendo activaciones de bloques de 4096 puntos con kNN en 4 niveles.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es sobrada; la propia comprobación de apuntes del autor se ejecutó en una Tesla T4 (entrenamiento completo en 3696 s). RTX 4090, L4, A100 y H100 son válidas sin restricción.
- Opciones de despliegue: los pesos están en safetensors y requieren el código de `train.py` (`build_model`, `config.json`) para reconstruir la arquitectura; no se publican conversiones a ONNX, TorchScript ni formatos compatibles con vLLM, Ollama o llama.cpp (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el autor solo publica el tiempo de entrenamiento.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible. El propio autor documenta que los modelos de nubes de puntos industriales que intentó usar como referencia no estaban accesibles: S3DIS (formulario de solicitud y sin clase de tubería), Industrial3D (datos no publicados aún), PSNet5 / ResPointNet++ (enlace OneDrive sin descarga anónima), Pipework (SharePoint con inicio de sesión), 3DSES (CC-BY-SA, elementos de edificio, sin tubería) y CLOI (sin descarga pública). Por tanto, la única comparativa disponible es contra los baselines internos del propio repositorio (`trivial_majority_meanradius` y `mlp_ref`).

## Limitaciones y advertencias

- Todos los datos son sintéticos: la geometría procedural y el modelo de escáner no simulan intensidad, píxeles mixtos, multitrayecto, dropout por reflectancia, aislamiento térmico, soportes ni accesorios de pequeño diámetro. El rendimiento en escaneos reales será distinto.
- La métrica de radio por segmento usa la pertenencia de segmento del ground truth para agrupar puntos, por lo que mide estimación de radio y no segmentación de instancias.
- Robustez a rotaciones muy baja: la mIoU cae de 0,814 a 0,112 con rotación SO(3) aleatoria por bloque (`pnpp_cyl`), y el MAE de radio por segmento rotado empeora de 13,1 mm a 36,2 mm. El modelo depende de la alineación de la escena y solo se entrenó con aumentación de yaw.
- Clases con IoU bajo en `pnpp_cyl`: valve (0,333) y elbow (0,607); en `mlp_ref`, flange (0,002) y valve (0,000) son prácticamente no detectadas.
- Repositorio recién publicado (creado el 2026-11-24, sin descargas ni likes) y tamaño de repositorio 0,0 GB según la API, por lo que conviene verificar la integridad de los artefactos antes de usarlo en producción.
- No hay pipeline declarado ni idiomas disponibles; el modelo no procesa texto, por lo que no es aplicable a tareas de lenguaje.
- Licencia Apache-2.0 de código y pesos, compatible con uso comercial, siempre que se respeten las cláusulas habituales; los datos de terceros que eventualmente se integren mantienen sus propios términos.
- El repositorio no incluye intensidad ni reflectancia como señales de entrada, lo que limita la discriminación entre materiales en escaneos reales.

## Enlaces

- Ficha y pesos en Hugging Face: https://huggingface.co/asymmetricOps/ksa-gdl-pointnet-facility
- Generador de datos sintéticos y código de entrenamiento (`train.py`): https://huggingface.co/asymmetricOps/ksa-gdl-pointnet-facility/blob/main/train.py
