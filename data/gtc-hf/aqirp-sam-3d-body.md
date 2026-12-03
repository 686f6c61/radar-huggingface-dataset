# gtc-hf/aqirp-sam-3d-body

## Resumen

AQIRP SAM 3D Body es un ajuste fino (fine-tune) del modelo facebook/sam-3d-body-dinov3, desarrollado por el usuario gtc-hf, especializado en estimacion de pose humana 3D multivista. El modelo parte de la arquitectura SAM 3D Body con backbone DINOv3 y se ha reentrenado sobre el dataset propio AQIRP de movimiento multivista, compuesto por grabaciones sincronizadas de 8 camaras en dos salas con tareas clinicas y deportivas. El objetivo es mejorar la precision de la estimacion de keypoints 2D y de la reconstruccion 3D en ese dominio concreto, manteniendo la misma interfaz de carga que el modelo base.

La relevancia de este modelo radica en que es un reemplazo directo (drop-in replacement) del modelo base: conserva la misma arquitectura, el mismo formato de ficheros y la misma funcion `load_sam_3d_body`. Esto permite a los equipos que ya usan SAM 3D Body adoptarlo sin cambios en el codigo, obteniendo mejoras notables en las metricas reportadas sobre el conjunto de test (AP de 86,9 a 94,7, EPE de 10,09 a 5,49 px y MPJPE multivista de 31,4 a 18,5 mm).

El modelo se distribuye bajo la SAM License, la misma que el modelo base, y esta pensado para tareas de captura de movimiento, analisis biomecanico y evaluacion clinica o deportiva con configuraciones multicamara. El checkpoint publicado corresponde a la iteracion 36000 de 40000, seleccionada por su rendimiento en el subconjunto de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3D Body con backbone DINOv3 (transformer de vision); misma arquitectura que facebook/sam-3d-body-dinov3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en fp32; el loader castea el backbone a bf16) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | SAM License (license_name: sam-license, license: other) |
| Formato de pesos | model.ckpt (state_dict, fp32), model_config.yaml, assets/mhr_model.pt (modelo corporal MHR) |
| Tamano del repositorio | 4,5 GB |
| Pipeline | keypoint-detection |
| Modelo base | facebook/sam-3d-body-dinov3 (fine-tune) |
| Iteracion del checkpoint | 36000 (mejor de 40000 sobre validacion) |
| Joints etiquetados | 23 (COCO-WholeBody cuerpo 17 + 6 puntos de pie) |
| Puntos MHR70 | 70 (23 etiquetados + 47 destilados) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del SAM 3D Body original: un backbone DINOv3 de 32 bloques que extrae caracteristicas visuales y cabezas de decodificacion para keypoints 2D, reconstruccion 3D y parametros del modelo corporal MHR. En el ajuste fino se entrena la rama del cuerpo sobre los 23 joints etiquetados (tanto en 2D como en 3D), con todos los bloques DINOv3 activos y un layer decay de 0,85. Los otros 47 puntos MHR70, los coeficientes de forma y escala y las cajas de manos se destilan hacia el modelo base congelado; el decodificador de manos y los codificadores de prompt permanecen congelados.

Los datos de entrenamiento proceden de grabaciones sincronizadas con 8 camaras de tareas de movimiento clinico y deportivo en dos salas. Las etiquetas son 3D multivista verificadas (23 joints) y sus proyecciones. El split se hace por persona: 21 personas en entrenamiento (644.349 crops), 3 en validacion (25.411 crops) y 26 en test (117.588 crops), sin solapamiento de personas entre conjuntos. El entrenamiento uso AdamW con learning rate de 1e-5 para el backbone y 1e-4 para las cabezas, 40.000 iteraciones con batch 24, scheduler coseno y una unica GPU H100.

## Capacidades

- Estimacion de pose humana 3D multivista a partir de configuraciones multicamara sincronizadas.
- Deteccion de keypoints 2D (23 joints: 17 del cuerpo COCO-WholeBody mas 6 puntos de pie).
- Reconstruccion 3D de 70 puntos del modelo corporal MHR70 (23 etiquetados y 47 destilados del modelo base).
- Estimacion de coeficientes de forma y escala del cuerpo.
- Prediccion de cajas de manos mediante destilacion del modelo base.
- Compatibilidad directa con la API `load_sam_3d_body` del repositorio sam-3d-body.
- Inferencia en modo `full` con cajas ground-truth para las metricas reportadas.
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes ni procesamiento de lenguaje, al ser un modelo puramente de vision.

## Casos de uso

- Captura de movimiento clinico: el modelo permite reconstruir la pose 3D de pacientes en tareas de rehabilitacion grabadas con 8 camaras, con un error MPJPE multivista de 18,5 mm en test, adecuado para medir rangos de movimiento y comparar sesiones.
- Analisis biomecanico deportivo: en entornos con configuracion multicamara, se puede usar para extraer trayectorias articulares 3D de atletas y calcular angulos y velocidades articulares con precision subcentimetrica en las salas de entrenamiento del dataset.
- Evaluacion de marcha y postura: los 6 puntos de pie etiquetados permiten analizar el contacto y la orientacion del pie, util en estudios de marcha o deteccion de alteraciones posturales.
- Digitalizacion de movimiento para animacion: la reconstruccion de 70 puntos MHR70 y los coeficientes de forma permiten generar esqueletos y mallas corporales para produccion de animacion o videojuegos a partir de video multicamara.
- Investigacion en vision por computador: sirve como modelo de referencia ajustado a un dominio concreto para comparar tecnicas de estimacion 3D multivista y de destilacion de puntos no etiquetados.
- Despliegue como sustituto del modelo base: cualquier pipeline existente que use `load_sam_3d_body` puede cambiar al checkpoint de gtc-hf sin modificar el codigo, obteniendo mejoras de AP y EPE en dominios similares al dataset AQIRP.
- Control de calidad en fabricacion o ergonomia: con camaras calibradas se puede estimar la postura de trabajadores en puestos de trabajo para analisis ergonomicos, siempre que el dominio se parezca al de entrenamiento.

## Benchmarks y rendimiento

Resultados sobre las 26 personas de test (117.588 crops), con cajas ground-truth e inferencia en modo `full`:

| Metrica | Modelo base | Este modelo |
|---|---|---|
| AP (COCO OKS, 23 joints) | 86,9 | 94,7 |
| EPE (error 2D medio, px) | 10,09 | 5,49 |
| MPJPE multivista (mm) | 31,4 | 18,5 |
| MPJPE (mm) | 75,7 | 47,9 |
| N-MPJPE (mm) | 67,9 | 39,8 |
| PA-MPJPE (mm) | 40,6 | 26,4 |

Desglose por sala (test):

| Grupo | AP base -> este | EPE base -> este (px) | MPJPE multivista base -> este (mm) | MPJPE base -> este (mm) |
|---|---|---|---|---|
| Sala pequena | 82,3 -> 93,6 | 14,40 -> 7,09 | 43,4 -> 20,9 | 89,6 -> 52,3 |
| Sala grande | 94,3 -> 96,4 | 3,32 -> 2,98 | 13,5 -> 14,8 | 54,0 -> 40,9 |

Resultados sobre las 3 personas de validacion (25.411 crops):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| AP | 82,9 | 92,3 |
| EPE (px) | 12,66 | 5,38 |
| MPJPE multivista (mm) | 41,0 | 21,5 |
| MPJPE / N-MPJPE / PA-MPJPE (mm) | 87,5 / 77,4 / 49,2 | 69,2 / 41,4 / 29,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,5 GB y el checkpoint se distribuye en fp32, por lo que se requiere al menos una GPU con memoria suficiente para cargar el modelo completo (el loader castea el backbone a bf16, lo que reduce el consumo).
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA H100. Para inferencia se recomienda H100, A100 o GPUs de gama alta con suficiente VRAM.
- Cabe en GPU de consumo: no disponible; no se especifica si el modelo cabe en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: el modelo esta pensado para usarse con el repositorio oficial sam-3d-body mediante `load_sam_3d_body`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AP (test) | EPE (px) | MPJPE multivista (mm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| gtc-hf/aqirp-sam-3d-body | no disponible | 8 camaras sincronizadas | 94,7 | 5,49 | 18,5 | SAM License | Hugging Face |
| facebook/sam-3d-body-dinov3 | no disponible | 8 camaras sincronizadas | 86,9 | 10,09 | 31,4 | SAM License | Hugging Face |
| Otros modelos de pose 3D multivista | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el modelo base, ya que no se han proporcionado datos de otros estimadores de pose 3D multivista en la informacion disponible.

## Limitaciones y advertencias

- En la sala grande, el error multivista empeora respecto al modelo base (test 13,5 -> 14,8 mm; validacion 13,6 -> 16,5 mm), probablemente porque las etiquetas de esa sala se triangularon a partir del 2D del propio modelo base, lo que lo favorece.
- 9 de las 156 comparaciones de AP/EPE sobre los 78 grupos de test empeoraron respecto al modelo base, todas en la sala grande (mayor EPE 3,27 -> 3,75 px).
- En validacion, los tobillos quedan aproximadamente 1 cm altos y, para una persona, el cuerpo se dibuja un 13 % mas pequeno (MPJPE monovista 63,6 -> 89,0 mm; el N-MPJPE normalizado por escala mejora). 6 de 138 comparaciones por grupo empeoraron.
- El modelo esta especializado en el dominio del dataset AQIRP (dos salas, tareas clinicas y deportivas, 8 camaras); su rendimiento fuera de ese dominio no esta garantizado.
- Requiere configuraciones multicamara calibradas y sincronizadas para aprovechar la reconstruccion 3D multivista.
- No dispone de capacidades de texto, codigo ni agentes; no es adecuado para tareas de lenguaje.
- La SAM License incluye restricciones de uso y clausulas de control de exportacion; cualquier redistribucion debe mantener la licencia, incluido `assets/mhr_model.pt`.
- Las publicaciones que usen el modelo deben reconocer SAM 3D Body.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la reconstruccion 3D puede producir poses plausibles pero incorrectas en oclusiones o dominios no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtc-hf/aqirp-sam-3d-body
- Modelo base: https://huggingface.co/facebook/sam-3d-body-dinov3
- Repositorio oficial sam-3d-body: https://github.com/facebookresearch/sam-3d-body
