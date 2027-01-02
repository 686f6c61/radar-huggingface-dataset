# Jimmiejames/VisionPsy2-850M-Abliterated-LowKL

## Resumen

VisionPsy2-850M-Abliterated-LowKL es una variante abliterada del modelo VisionPsy2-850M desarrollado por Tether AI Research, distribuida por el usuario Jimmiejames en Hugging Face. Se trata de un modelo de lenguaje y vision (VLM) de aproximadamente 752 millones de parametros que conserva la arquitectura original pero con las capas de rechazo (refusals) parcialmente eliminadas, ofreciendo respuestas mas cercanas al modelo base. La variante concreta corresponde al "Heretic trial 22", con una divergencia KL de 0.2255 respecto al original, lo que la convierte en una version mas conservadora que otras ablations mas agresivas.

La relevancia de esta ficha radica en que documenta un caso de post-procesado de alineacion sobre un modelo pequeno de vision-lenguaje, empaquetado en formato GGUF para inferencia local. El modelo esta pensado para ejecutarse en hardware de consumo, aunque requiere emparejarse con el proyector multimodal (`mmproj-VisionPsy2-850M-q8.gguf`) para funcionar correctamente.

La model card es deliberadamente breve: no documenta datos de entrenamiento, capacidades detalladas ni resultados de benchmarks. Los datos disponibles en el Hub apenas cubren arquitectura de cuantizacion, licencia y origen del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia VisionPsy2); detalles internos no disponibles |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con proyector multimodal `mmproj-VisionPsy2-850M-q8.gguf`) |

## Arquitectura y entrenamiento

El modelo base `qvac/VisionPsy2-850M` es un modelo de vision-lenguaje de aproximadamente 750 millones de parametros, desarrollado por Tether AI Research y publicado bajo licencia Apache-2.0. La model card no describe la arquitectura con detalle (tipo de decoder, atencion, tokenizador, preprocesado de vision ni resolucion de imagen soportada). La distribucion GGUF de esta variante se ha empaquetado para su uso con llama.cpp y similares, y requiere el archivo `mmproj-VisionPsy2-850M-q8.gguf` como proyector multimodal para el codigo de vision.

Esta variante concreta ha sido producida mediante un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) ejecutado con la herramienta Heretic. Se identifica como "trial 22" con una KL de 0.2255 frente al modelo base, lo que indica una modificacion relativamente suave: la model card advierte que pueden permanecer algunos rechazos y que las respuestas son mas cercanas al original que en otras variantes abliteradas mas agresivas. No se documentan cambios en el dataset de preentrenamiento ni en el training pipeline: los pesos originales de VisionPsy2-850M son el punto de partida.

El release tambien esta publicado en GitHub bajo `repkillers/VisionPsy2-850M-Abliterated` (tag v1.0), y la model card indica que el espejo en Hugging Face no altera los pesos.

## Capacidades

- Generacion de texto conversacional en espanol e ingles segun la etiqueta `conversational`; idiomas exactos no disponibles.
- Comprension de imagenes: al estar emparejado con el proyector `mmproj-VisionPsy2-850M-q8.gguf`, el modelo procesa entradas visuales junto con texto (capacidades concretas de OCR, descripcion o VQA no documentadas).
- Razonamiento y respuesta multi-turno: aplicable a dialogos con historial, si bien no se especifica longitud de contexto.
- Posiblemente soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de agente: no documentadas en la model card.
- Modo de razonamiento extendido (etiquetas think): no documentado en la model card.
- Audio: no disponible.
- Vision: si, como VLM, sujeto al proyector multimodal.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones locales: el modelo puede generar texto explicativo a partir de fotos o capturas, empaquetado en GGUF para ejecucion en portatil o estacion de trabajo sin GPU dedicada.
- Asistente de accesibilidad en tiempo real: combinando captura de camara o pantalla con el VLM, se pueden producir descripciones breves para personas con discapacidad visual, siempre que el uso no requiera contenido sensible.
- Moderacion ligera de contenido visual: analisis rapido de imagenes en pipelines internos (clasificacion aproximada de escenas, alerta ante objetos) aprovechando el reducido tamano del modelo (752 M) y su cuantizacion.
- Analisis de documentos escaneados y capturas: extraccion conversacional de informacion a partir de imagenes en herramientas de escritorio, con la advertencia de que no hay garantia de OCR fiable sin benchmark.
- Prototipado de agentes multimodales en investigacion: como base para experimentos sobre abliteration, evaluando como afecta la eliminacion de rechazos a tareas de vision-lenguaje y comparando con el modelo original sin modificar.
- Chatbot multimodal en dispositivos de borde (edge): combinando GGUF con `llama.cpp` en Raspberry Pi 4/5 o mini-PC con GPU integrada, donde el peso de 0.6 GB del repo permite carga rapida y consumo de memoria controlado.
- Evaluacion de riesgos de alineacion: caso de estudio para equipos que estudian como afecta la abliteration a las tasas de rechazo, util como referencia frente a variantes con mayor KL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada. Como referencia basada en el tamano de parametros (752 M), la inferencia en cuantizacion Q4_K_M se situa en el rango de 0.5-0.7 GB para los pesos, mas overhead de contexto y del proyector multimodal (`mmproj-q8.gguf`).
- GPU recomendadas: no documentadas. Por tamano, cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090) puede alojar el modelo holgadamente en cuantizaciones bajas.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU consumer con 4 GB o mas, y tambien en CPU (con llama.cpp) para inferencia a baja velocidad.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), LM Studio, Ollama (tras conversion a su formato), servidores GGUF compatibles. La etiqueta `endpoints_compatible` del Hub sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jimmiejames/VisionPsy2-850M-Abliterated-LowKL | 752 M | no disponible | Apache-2.0 | GGUF | Variante abliterada (KL 0.2255) de VisionPsy2-850M |
| qvac/VisionPsy2-850M | ~850 M (por nombre) | no disponible | Apache-2.0 | No disponible | Modelo base sin abliteration; referencias tecnicas heredadas |
| Tether AI Research VisionPsy2-850M | ~850 M (por nombre) | no disponible | Apache-2.0 | No disponible | Modelo original VLM citado en la model card |

No se dispone de datos publicados de rendimiento ni de contexto para estos modelos, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La abliteration elimina parcialmente los mecanismos de rechazo; aunque esta variante es de bajo KL (0.2255), la model card advierte explicitamente de que pueden permanecer algunos rechazos y que el comportamiento puede variar respecto al modelo base.
- Riesgo incrementado de generar contenido inapropiado o peligroso frente al modelo original como consecuencia directa de la abliteration; no se ha publicado una evaluacion de seguridad.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks ni evaluaciones publicadas, no se puede estimar la fiabilidad factual en tareas de VQA, OCR o generacion.
- Contexto, idiomas y capacidades exactas no documentados en la model card; cualquier uso en produccion requiere validacion propia.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base (`qvac/VisionPsy2-850M`, presumiblemente Apache-2.0) y del release de GitHub para confirmar compatibilidad.
- Modelo base de terceros sobre el que se aplica un post-procesado de alineacion; los autores del original podrian no respaldar la variante.
- La cuantizacion GGUF conlleva perdida adicional de precision respecto al modelo original; no se han publicado estudios de degradacion.
- La ausencia de informacion sobre el proyector multimodal obliga a verificar manualmente la compatibilidad de `mmproj-VisionPsy2-850M-q8.gguf` con la version de `llama.cpp` o de cualquier runtime que se utilice.

## Enlaces

- Hugging Face: https://huggingface.co/Jimmiejames/VisionPsy2-850M-Abliterated-LowKL
- Modelo base: qvac/VisionPsy2-850M (referenciado en la model card; enlace al Hub no incluido en los datos)
- Repositorio GitHub del release: https://github.com/repkillers/VisionPsy2-850M-Abliterated (tag v1.0)
- Proyector multimodal requerido: `mmproj-VisionPsy2-850M-q8.gguf` (archivo indicado en la model card; origen del fichero no disponible)
- Paper / blog / demo: no disponibles.
