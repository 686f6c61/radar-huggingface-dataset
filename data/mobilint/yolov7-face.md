# mobilint/YOLOv7-face

## Resumen

YOLOv7-face es un modelo de deteccion de rostros derivado de la arquitectura YOLOv7, publicado por Mobilint en su repositorio de Hugging Face. Se trata de una version cuantizada y compilada del proyecto original `derronqi/yolov7-face`, orientada a su despliegue sobre el hardware propio de Mobilint (referido en la model card como Aries-RB) mediante el formato propietario MXQv7 y la libreria `mobilint`.

El modelo resuelve la tarea de deteccion de rostros en imagenes, evaluada sobre el conjunto de validacion completo de WIDER FACE (3226 muestras), donde alcanza un `hard_ap` de 0,87526 en la release check 1.5.1. Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de despliegue especifico para el ecosistema de aceleradores de Mobilint, con soporte para cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).

El repositorio ocupa 0,3 GB e incluye el fichero MXQ compilado de 41 878 043 bytes. La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7 (detector de una etapa basado en CNN), variante `asym` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | cuantizacion incluida en el artefacto MXQv7; no se detalla el esquema numerico |
| Idiomas soportados | no aplica (deteccion de rostros, independiente del idioma) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repositorio tambien se etiqueta como ONNX |

## Arquitectura y entrenamiento

El modelo parte de YOLOv7-face de `derronqi`, un detector de rostros de una sola etapa que extiende YOLOv7 con cabeceras y anclas adaptadas a la deteccion facial. La model card indica que la relacion con el modelo base es `quantized`, es decir, se trata de una version cuantizada y compilada del modelo original, no de un reentrenamiento desde cero.

No se proporcionan datos sobre el conjunto de entrenamiento, el numero de imagenes, el numero de parametros ni si se aplicaron tecnicas de destilacion o ajuste fino. La informacion disponible se limita al proceso de compilacion y evaluacion: la release check 1.5.1 (run `20261205T091501Z-ca94d821`, toolchain `2ce0bc8a4676`) compila el modelo con `inference_scheme: all` y lo evalua sobre WIDER FACE. La metrica de retencion respecto al modelo de referencia es del 99,7959 % en `hard_ap`, lo que sugiere una perdida de precision minima tras la cuantizacion.

## Capacidades

- Deteccion de rostros en imagenes, con salida de cajas delimitadoras y puntuaciones de confianza segun el pipeline `object-detection`.
- Evaluacion especifica en escenarios dificiles de WIDER FACE (`hard_ap`), lo que implica capacidad de detectar rostros pequenos, ocluidos o con pose extrema.
- Ejecucion en cuatro modos de nucleo soportados: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelizacion o reparto de carga en el acelerador.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.
- No se documentan capacidades de reconocimiento facial (identificacion), estimacion de puntos clave ni atributos faciales; solo deteccion.

## Casos de uso

- Control de acceso y presencia en sistemas de videovigilancia: el modelo detecta rostros en fotogramas y permite contar personas o activar alarmas cuando se detecta presencia humana, con un `hard_ap` de 0,875 en condiciones dificiles.
- Anonimizacion automatica de rostros en video: integrado en un pipeline de preprocesado, permite localizar rostros antes de aplicar desenfoque o pixelado, util en cumplimiento de proteccion de datos.
- Analisis de aforo en espacios publicos: combinado con un tracker, la deteccion por fotograma permite estimar ocupacion en tiempo real sobre hardware Aries-RB.
- Automatizacion de flujos de verificacion documental: deteccion de la region facial en imagenes de DNI o pasaporte como paso previo a un modulo de reconocimiento o comparacion.
- Etiquetado asistido de datasets: el modelo puede preanotar cajas de rostros en grandes colecciones de imagenes para acelerar la curación de datos de entrenamiento.
- Sistemas de fotografia y edicion: deteccion de rostros para aplicar enfoque, recorte inteligente o correccion de exposicion localizada en aplicaciones de procesamiento de imagen.
- Monitorizacion de fatiga o atencion en entornos industriales: deteccion de la presencia y posicion de la cara del operador como senal de entrada para modulos posteriores de analisis.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la release check 1.5.1 sobre WIDER FACE:

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| hard_ap | 0,87526 | WIDER FACE val (all) | 3226 |
| Retencion de hard_ap tras cuantizacion | 99,7959 % | WIDER FACE val (all) | 3226 |

No se han publicado resultados de easy_ap, medium_ap, latencia ni throughput en la informacion disponible. Tampoco se ofrecen comparaciones con otros detectores faciales.

## Requisitos de hardware

- El modelo esta compilado en formato MXQv7 para el hardware Aries-RB de Mobilint; no se indica si existe una version ejecutable en GPU generica.
- El artefacto MXQ ocupa 41 878 043 bytes (aproximadamente 40 MB), por lo que el requisito de memoria es bajo en comparacion con modelos de lenguaje.
- No se especifica VRAM ni memoria del acelerador necesaria para la inferencia.
- No hay datos sobre si el modelo cabe en GPU de consumo (RTX 4090, RTX 3090, etc.) ni sobre compatibilidad con CUDA.
- Opciones de despliegue: la libreria `mobilint` es la via documentada. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLOv7-face (Mobilint) | Detector facial de una etapa | Imagen | GPL-3.0 | Hugging Face, formato MXQv7 |
| YOLOv7-face (derronqi) | Detector facial de una etapa | Imagen | no disponible en esta ficha | GitHub |
| Alternativas de deteccion facial | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft: cualquier distribucion de software que integre el modelo puede verse obligada a liberar su codigo fuente, lo que supone una restriccion relevante para uso comercial propietario.
- El modelo esta compilado para el hardware Aries-RB de Mobilint; fuera de ese ecosistema su ejecucion no esta documentada, lo que limita la portabilidad.
- No se documentan sesgos demograficos ni el rendimiento desagregado por genero, edad o tono de piel; WIDER FACE no cubre todas las condiciones de iluminacion y diversidad demografica.
- Riesgo de falsos positivos y negativos en rostros muy ocluidos, de perfil extremo o de baja resolucion, coherente con un `hard_ap` de 0,875 y no de 1,0.
- No se proporcionan datos de entrenamiento, por lo que no se puede evaluar la procedencia de las imagenes ni posibles sesgos de recogida.
- El modelo solo detecta rostros; no identifica personas ni extrae atributos, pero su uso en vigilancia puede tener implicaciones legales segun la jurisdiccion (RGPD, AI Act).
- El numero de descargas (9) y de likes (0) es muy bajo, lo que sugiere un modelo poco validado por la comunidad.
- No hay informacion sobre el preprocesado esperado (resolucion de entrada, normalizacion) en la model card, lo que puede provocar errores de integracion si no se consulta el repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv7-face
- Repositorio original YOLOv7-face: https://github.com/derronqi/yolov7-face
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv7_face
