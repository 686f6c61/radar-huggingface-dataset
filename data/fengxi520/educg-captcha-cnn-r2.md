# FengXi520/Educg-CAPTCHA-CNN-R2

## Resumen

Educg CAPTCHA CNN R2 es un modelo de red neuronal convolucional (CNN) orientado al reconocimiento optico de caracteres (OCR) aplicado a CAPTCHAs, publicado por el usuario FengXi520 en Hugging Face. El modelo cuenta con 379.719 parametros entrenados sobre 3.000 imagenes durante 8 epocas, y se distribuye tanto en pesos PyTorch (`final.pt`) como en formato Core ML FP32 (`EducgCaptchaR2.mlpackage`) para su despliegue en dispositivos Apple.

El modelo resuelve un problema muy concreto: la lectura automatica de cadenas de cinco caracteres en imagenes RGB de 130x48 pixeles, proporcionando puntuaciones sobre 31 clases posibles en cada una de las cinco posiciones. Su relevancia es limitada y especifica: se trata de un artefacto de investigacion local, no de un modelo de proposito general, distribuido para investigacion y revision sin conexion con autorizacion expresa.

No se dispone de informacion sobre arquitectura interna detallada, licencia, idiomas soportados ni benchmarks publicos mas alla de los datos de evaluacion incluidos por el autor en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional; definicion en `train.py`, no disponible en detalle) |
| Parametros totales | 379.719 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de imagen) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; exportacion Core ML en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final.pt`), Core ML (`EducgCaptchaR2.mlpackage`, FP32) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional con 379.719 parametros. La definicion exacta de la arquitectura (numero de capas, canales, kernel, etc.) se encuentra en el archivo `train.py` del repositorio, pero no esta reproducida en la model card, por lo que el detalle de capas no esta disponible en la informacion proporcionada.

El entrenamiento se realizo sobre 3.000 imagenes de entrenamiento durante 8 epocas. La entrada es una imagen RGB de 130x48 pixeles en formato NCHW, float32, con normalizacion `(255 - x) / 255`. La salida consiste en puntuaciones para 5 posiciones, cada una con 31 clases, cuyo orden de caracteres se especifica en `config.json`. La configuracion completa de entrenamiento se almacena en `config.json`. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo OCR discriminativo. La exportacion a Core ML usa tamano de lote 1.

Segun la model card, en la evaluacion original tanto la version PyTorch como la version Core ML obtuvieron 500 coincidencias exactas sobre 500 imagenes de test. El propio autor advierte que ese conjunto de test se uso para revisar predicciones, por lo que el resultado sirve para verificar la consistencia de la conversion a Core ML, no para inferir la precision sobre datos nuevos.

## Capacidades

- Reconocimiento de caracteres en imagenes RGB de 130x48 pixeles (formato NCHW, float32).
- Prediccion de 5 posiciones, cada una con 31 clases posibles, para formar una cadena de 5 caracteres.
- Clasificacion por posicion (no es un modelo generativo de texto).
- Exportacion a Core ML en FP32 con tamano de lote 1 para inferencia en dispositivos Apple.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni vision general: el modelo esta especializado en OCR de CAPTCHAs concretos.
- No se documenta modo de razonamiento ni capacidades de audio.

## Casos de uso

- Investigacion academica sobre robustez de CAPTCHAs: permite estudiar la vulnerabilidad de esquemas de CAPTCHA de 5 caracteres bajo condiciones controladas, usando los pesos para experimentacion reproducible en laboratorio.
- Revision offline de pipelines de OCR propios: el modelo puede emplearse como componente de referencia para comparar la salida de otros sistemas OCR sobre el mismo conjunto de imagenes sinteticas.
- Validacion de conversiones a Core ML: sirve para verificar que el grafo exportado reproduce la salida FP32 del modelo PyTorch original en dispositivos Apple.
- Pruebas de integracion en aplicaciones iOS/macOS: el paquete Core ML con lote 1 se puede integrar en prototipos que necesiten clasificar imagenes de 130x48 en local, sin conexion.
- Experimentacion con modelos de tamano reducido (menos de 400.000 parametros): util como caso de estudio de CNN compactas en tareas de clasificacion de baja resolucion.
- Auditoria de seguridad de sistemas propios: evaluar en entorno controlado si un CAPTCHA propio es vulnerable a este tipo de ataque, siempre con autorizacion escrita del proveedor.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Coincidencias exactas en test (PyTorch) | 500/500 | Segun la model card; conjunto de test usado para revision de predicciones, no independiente |
| Coincidencias exactas en test (Core ML FP32) | 500/500 | Verifica consistencia de la conversion |

El autor advierte explicitamente que estos resultados no deben interpretarse como estimacion de precision sobre datos nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 379.719 parametros en FP32 el modelo ocupa aproximadamente 1,5 MB en memoria de pesos (137.719 x 4 bytes), por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no aplica estrictamente; el modelo es lo bastante pequeno para ejecutarse en CPU. En Apple Silicon puede ejecutarse via Core ML (`EducgCaptchaR2.mlpackage`).
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas, dado el tamano reducido.
- Opciones de despliegue: PyTorch (`final.pt`), Core ML (Apple), y cualquier framework que cargue pesos PyTorch. No se han documentado integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo CNN de vision de estas caracteristicas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Core ML con lote 1 sugiere inferencia por imagen individual, sin procesamiento en lote.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencias de la misma categoria (OCR de CAPTCHAs) podrian considerarse modelos comerciales o academicos especificos, pero no se han aportado datos verificables en la busqueda.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Educg CAPTCHA CNN R2 | 379.719 | Imagen 130x48 RGB | no disponible | Hugging Face (0 descargas) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de test se uso para revisar predicciones; los 500/500 reportados no son una estimacion valida de generalizacion a datos nuevos.
- El modelo esta pensado exclusivamente para investigacion y revision offline con autorizacion; su uso contra CAPTCHAs de terceros sin permiso puede incumplir terminos de servicio y normativa.
- No se especifica licencia, por lo que el uso comercial no esta permitido de forma explicita y requiere consulta con el autor.
- Entrada fija (130x48 RGB, NCHW, float32) y normalizacion concreta `(255-x)/255`: cualquier imagen fuera de esa distribucion requerira preprocesado especifico.
- Salida limitada a 5 posiciones y 31 clases por posicion; no acepta cadenas de otra longitud ni alfabetos mas amplios.
- No se documenta arquitectura interna ni composicion del dataset; el sesgo y el comportamiento fuera de dominio son desconocidos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y errores sistematicos en imagenes fuera del dominio de entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FengXi520/Educg-CAPTCHA-CNN-R2
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
