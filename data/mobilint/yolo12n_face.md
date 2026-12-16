# mobilint/YOLO12n_face

## Resumen

YOLO12n_face es un modelo de deteccion de rostros basado en la arquitectura YOLO12 en su variante nano (n), derivado del proyecto yolo-face de akanametov y empaquetado por mobilint para su acelerador ARIES-RB. El modelo se distribuye en formato MXQv7, un formato compilado propietario de mobilint, y esta optimizado para ejecutarse en el hardware de dicha compania con distintos modos de ejecucion (single, multi, global4, global8).

El modelo resuelve la tarea de deteccion de caras en imagenes, con un rendimiento reportado de hard_ap 0.78557 sobre el conjunto de validacion de WIDER FACE (3226 muestras). Su relevancia radica en que es un ejemplo de modelo de vision compacto (6,59 MB) compilado para inferencia en hardware especializado, con una retencion del 99,12 % respecto al modelo de referencia.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica a un detector) ni los idiomas soportados, ya que se trata de un modelo de vision por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO12 (variante nano), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato compilado de mobilint); el repositorio incluye tambien referencias a ONNX en las etiquetas |

## Arquitectura y entrenamiento

YOLO12n_face se basa en YOLO12 en su variante nano, una arquitectura de deteccion de objetos de una etapa disenada para inferencia en tiempo real. El modelo original proviene del proyecto yolo-face de akanametov, especializado en deteccion de rostros. La version distribuida por mobilint ha sido compilada al formato MXQv7 mediante su toolchain (hash 2ce0bc8a4676) y evaluada en el release check 1.5.1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un detector). Tampoco se detallan innovaciones tecnicas especificas de la arquitectura YOLO12 en la informacion proporcionada. El modelo soporta cuatro modos de ejecucion en el acelerador ARIES-RB: single, multi, global4 y global8, que probablemente corresponden a distintas configuraciones de paralelismo o lotes de inferencia.

## Capacidades

- Deteccion de rostros en imagenes (tarea principal, pipeline object-detection).
- Deteccion de objetos de una etapa con salida de cajas delimitadoras y puntuaciones de confianza.
- Ejecucion en hardware especializado ARIES-RB de mobilint en cuatro modos: single, multi, global4 y global8.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision general mas alla de la deteccion de caras.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo de vision).
- No dispone de modo de pensamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Control de acceso biometrico: el modelo puede detectar rostros en imagenes capturadas por camaras de seguridad para activar procesos de verificacion de identidad, gracias a su tamano reducido (6,59 MB) y su capacidad de ejecucion en hardware dedicado.
- Moderacion de contenido en plataformas: deteccion automatica de caras en imagenes subidas por usuarios para aplicar politicas de privacidad o anonimizacion (desenfoque de rostros) antes de su publicacion.
- Analisis de aforo en espacios publicos: conteo de personas mediante deteccion de rostros en flujos de video, aprovechando los modos multi y global del acelerador ARIES-RB para procesar multiples imagenes.
- Sistemas de videovigilancia inteligente: integracion en pipelines de vision por computador que requieran deteccion de caras en tiempo real con baja latencia, al estar compilado para hardware especifico.
- Preprocesamiento para reconocimiento facial: el detector actua como etapa previa que localiza y recorta rostros antes de pasarlos a un modelo de reconocimiento o verificacion de identidad.
- Investigacion en deteccion de rostros: uso como modelo de referencia o baseline en experimentos academicos sobre WIDER FACE, dado que se reporta hard_ap 0.78557 sobre el conjunto de validacion.
- Aplicaciones de fotografia y edicion: deteccion automatica de caras para aplicar efectos, etiquetado o recorte inteligente en herramientas de edicion de imagen.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| WIDER FACE | hard_ap | 0.78557 | widerface/val/all-3226 | 3226 |
| WIDER FACE | retention_percent (hard_ap) | 99.12 % | widerface/val/all-3226 | 3226 |

Los resultados provienen del release check 1.5.1 (run 20261205T091459Z-c0336ad5, toolchain 2ce0bc8a4676) sobre el protocolo widerface/widerface-hard-ap@1. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo pesa 6,59 MB en formato MXQv7, por lo que el requisito de memoria es muy reducido, pero no se especifica la VRAM exacta.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de mobilint; no se indica compatibilidad con GPUs convencionales (A100, H100, RTX 4090, etc.).
- Cabe en consumer GPU: no disponible. Al estar en formato MXQv7 propietario, no se confirma su ejecucion en GPUs de consumo.
- Opciones de despliegue: libreria mobilint y toolchain propietario; se menciona ONNX en las etiquetas del repositorio, pero no se detallan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO12n_face (mobilint) | no disponible | no aplica | hard_ap 0.78557 en WIDER FACE | GPL-3.0 | Hugging Face (mobilint/YOLO12n_face) |
| YOLO-face (akanametov) | no disponible | no aplica | no disponible | no disponible | GitHub (akanametov/yolo-face) |
| Alternativas de deteccion de rostros (RetinaFace, MTCNN, etc.) | no disponible | no aplica | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el proyecto origen yolo-face de akanametov, del que deriva este modelo. No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un detector de rostros entrenado sobre WIDER FACE, podria heredar sesgos de dicho dataset en cuanto a diversidad etnica, de genero o de condiciones de iluminacion, pero no se documenta en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; como detector, puede producir falsos positivos o falsos negativos en condiciones dificiles (caras pequenas, oclusiones, angulos extremos), reflejados en el hard_ap de 0.78557.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin capacidades linguisticas).
- Restricciones de licencia: GPL-3.0. Esta licencia copyleft exige que las obras derivadas se distribuyan bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario. Es importante revisar las implicaciones antes de integrarlo en productos cerrados.
- Caveats para produccion: el modelo esta compilado en formato MXQv7 propietario y optimizado para el acelerador ARIES-RB de mobilint; su despliegue fuera de ese hardware no esta documentado. El repositorio tiene 0 descargas y 1 like, lo que indica una adopcion muy limitada. La fecha de creacion (2026-12-16) y el tamano del repo (0,0 GB) sugieren un paquete minimo centrado en el artefacto compilado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO12n_face
- Proyecto origen yolo-face: https://github.com/akanametov/yolo-face
- Repositorio de modelos mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLO12n_face
