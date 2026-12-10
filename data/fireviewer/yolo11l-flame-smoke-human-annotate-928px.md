# fireviewer/yolo11l-flame-smoke-human-annotate-928px

## Resumen

YOLO11L Flame Smoke Human Annotate es un detector de objetos basado en la arquitectura YOLO11-Large de Ultralytics, publicado por el usuario fireviewer bajo el identificador `fireviewer/yolo11l-flame-smoke-human-annotate-928px`. El modelo resuelve un problema muy concreto: la deteccion de llama visible y humo en imagenes RGB, devolviendo etiquetas de clase, puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen original. Se trata de un fine-tuning historico de YOLO11l sobre un corpus estrecho y revisado manualmente (corpus Cadryl), con 566 imagenes elegibles procedentes de siete exportaciones y un split de validacion documentado de 85 imagenes y 106 cajas.

El modelo se evalua a una resolucion de entrada de 928 px con letterbox de Ultralytics, y define dos clases de salida: `0 = flame` y `1 = smoke`. El checkpoint publico corresponde a la epoca 157 y esta fijado a una revision concreta del Hub (`fba01dbc61b00519ccb9bc6ea949f180ddaae770`), con SHA-256 documentado. Es relevante ahora porque el autor lo presenta explicitamente como un comparador historico, no como detector por defecto: en el test filtrado de FASDD_CV V9 obtuvo un mAP50-95 nativo de 15,28%, muy por debajo de los valores almacenados en su validacion original (34,60%), y disparo sobre el 39,11% de las imagenes negativas del test.

La ficha resulta util para desarrolladores e investigadores que necesiten contextualizar modelos de deteccion temprana de incendios, comparar el rendimiento real frente a la validacion declarada y entender los riesgos de generalizacion de los fine-tunings sobre corpus pequenos y no independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-Large (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 928 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en FP32 para la evaluacion documentada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11-Large de Ultralytics, una arquitectura CNN de deteccion de objetos de una sola etapa que predice cajas y clases directamente sobre una piramide de caracteristicas. La entrada se procesa con letterbox a `imgsz=928` y la salida se filtra con NMS consciente de clase (IoU 0,70) y un maximo de 300 detecciones. El checkpoint evaluado se ejecuto con Ultralytics 8.4.210 en FP32 sobre una NVIDIA L4 con batch de 16.

El entrenamiento se realizo sobre un corpus estrecho y revisado manualmente (corpus Cadryl) con 566 imagenes elegibles procedentes de siete exportaciones. El split de validacion documentado contiene 85 imagenes y 106 cajas. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion detallada del dataset ni si hubo tecnicas de aumento o regularizacion especificas mas alla del pipeline estandar de Ultralytics. Los valores de validacion almacenados en el checkpoint son precision 56,09%, recall 66,49%, mAP50 61,95% y mAP50-95 34,60%, que el autor advierte explicitamente que no son resultados del test FASDD_CV.

## Capacidades

- Deteccion de llama visible y humo en imagenes RGB, con dos clases de salida (`flame` y `smoke`).
- Devolucion de cajas delimitadoras en coordenadas de pixel de la imagen original, junto con etiqueta de clase y confianza.
- Inferencia sobre imagenes individuales a resolucion fija de 928 px con letterbox de Ultralytics.
- Evaluacion con NMS consciente de clase (IoU 0,70) y limite de 300 detecciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues, de vision general, audio ni modo thinking.

## Casos de uso

- Revision offline de imagenes aereas o de vigilancia: el modelo permite etiquetar y priorizar visualmente capturas historicas para auditoria humana, dado su caracter de comparador historico y no de detector en produccion.
- Evaluacion comparativa de detectores de incendios: sirve como linea base frente a modelos mas recientes (como el Human V2 mencionado por el autor) en el mismo benchmark FASDD_CV filtrado, con metricas reproducibles a 928 px.
- Investigacion academica sobre deteccion temprana de incendios: util para analizar la brecha entre validacion y test en fine-tunings sobre corpus pequenos y no independientes.
- Prototipado de pipelines de vision con Ultralytics: su integracion directa con `ultralytics==8.4.210` y `huggingface_hub` facilita montar demos y pruebas de concepto rapidas.
- Analisis de falsos positivos en escenas con glare, nube, niebla o vapor: el modelo dispara sobre el 39,11% de las imagenes negativas del test, lo que lo hace util para estudiar y calibrar umbrales de confianza en condiciones adversas.
- Docencia y formacion en deteccion de objetos: ejemplo realista de fine-tuning de YOLO11l con metricas documentadas y limitaciones explicitas, adecuado para explicar la diferencia entre validacion y generalizacion.

## Benchmarks y rendimiento

Resultados en el test FASDD_CV V9 filtrado (13.789 imagenes, 16.787 cajas de llama/humo, 4.863 imagenes negativas, 2.095 IDs solapados excluidos):

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa de Ultralytics | 15,28% |
| mAP50-95, verificacion cruzada COCOeval (maxDets=100) | 15,62% |
| Recall nativo en el mejor F1 medio del test | 36,53% |
| Recall nativo menos recall de validacion del checkpoint | -29,96 pp |
| Recall de cajas a confianza 0,25 e IoU 0,50 | 40,81% |
| Imagenes negativas con al menos una deteccion a confianza 0,25 | 1.902 / 4.863 (39,11%) |

Valores almacenados en la validacion original del checkpoint (no son resultados del test FASDD_CV):

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 56,09% | 66,49% | 61,95% | 34,60% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la evaluacion documentada se ejecuto en una NVIDIA L4 en FP32 con batch de 16 a 928 px.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion), asi como A100, H100 o RTX 4090 para lotes mayores o mayor throughput.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 y gamas altas, dado el tamano de un YOLO11-Large, aunque no se documenta la VRAM exacta.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.210`) con `huggingface_hub` para descarga del checkpoint; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11l-flame-smoke-human-annotate-928px | no disponible | imagen 928 px | mAP50-95 15,28% en FASDD_CV filtrado | AGPL-3.0 | Hugging Face |
| Human V2 (mismo autor) | no disponible | no disponible | "sustancialmente mejor" en el mismo benchmark, sin cifras publicadas en la informacion disponible | no disponible | mencionado por el autor, sin enlace |
| YOLO11-Large base (Ultralytics) | no disponible | imagen configurable | no disponible para deteccion de llama/humo | AGPL-3.0 | Ultralytics |

No se dispone de cifras publicadas de Human V2 ni de otros detectores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que el checkpoint debe conservarse como comparador historico, no como detector por defecto.
- Brecha severa entre validacion y test: el recall cae 29,96 puntos porcentuales respecto a la validacion almacenada.
- Elevada tasa de falsos positivos: el 39,11% de las imagenes negativas del test disparan al menos una deteccion a confianza 0,25.
- Riesgo de fallos en humo tenue o lejano, incendios pequenos, glare, nubes, niebla, vapor y camaras no familiares.
- El benchmark no establece fiabilidad de alerta en vivo, tasas reales de falsa alarma ni origen geografico de los eventos.
- No debe usarse como unico sistema para decisiones de emergencia.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- El repositorio ocupa 39,9 GB, lo que puede complicar la descarga y el almacenamiento en entornos limitados.
- El modelo no procesa texto ni soporta interaccion conversacional; su unico dominio es la deteccion visual de llama y humo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-annotate-928px
- Fuente oficial del dataset FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Ultralytics (libreria y documentacion): https://github.com/ultralytics/ultralytics
- No se han encontrado en la informacion proporcionada papers, blogs, repos adicionales ni demos del autor.
