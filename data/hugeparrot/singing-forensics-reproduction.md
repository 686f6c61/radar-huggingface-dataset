# hugeparrot/singing-forensics-reproduction

## Resumen

Singing Forensics es un repositorio de artefactos de reproducibilidad publicado por el usuario hugeparrot en Hugging Face, asociado a un articulo cientifico sobre deteccion de deepfakes en audio cantado y localizacion temporal de los segmentos manipulados. No se trata de un modelo generativo al uso, sino de un paquete de pesos de inferencia finales, caracteristicas de evaluacion precalculadas y utilidades de descarga que permiten reproducir las configuraciones reportadas en el paper. El repositorio ocupa 31,8 GB y complementa unos 20,66 GB reutilizados de cinco repositorios publicos de modelos y datos fijados a revisiones concretas, con un total de 233 archivos requeridos y aproximadamente 52,5 GB en el manifiesto completo.

El contenido incluye cuatro sistemas principales, 63 configuraciones de semillas, controles y ablaciones, seis configuraciones de calibracion de calidad de eventos, particiones de evaluacion publicas y caracteristicas de evaluacion. La documentacion esta en chino e ingles, y la licencia remite a terminos de investigacion y condiciones de terceros recogidas en un archivo THIRD_PARTY_TERMS.md. Es relevante ahora porque ofrece un punto de entrada reproducible para investigadores que quieran auditar o extender resultados de forensia de voz cantada sin reentrenar.

El repositorio no incluye conjuntos de entrenamiento, checkpoints intermedios, estados de optimizador o RNG, registros de ejecucion, entornos Python ni claves. Se distribuye unicamente lo necesario para la inferencia final y la evaluacion, con un script de descarga que consolida las fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de evaluacion, no se detalla la arquitectura de los sistemas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en el formato original del paper; se menciona conversion FP16 a FP32 en caracteristicas SSL) |
| Idiomas soportados | zh, en |
| Licencia | other (research-and-third-party-terms) |
| Formato de pesos | no disponible (se citan archivos .npy para caracteristicas y pesos de inferencia finales; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los cuatro sistemas principales. El repositorio se limita a distribuir los pesos de inferencia finales, un decoder congelado, formas de onda de evaluacion, etiquetas y referencias, junto con caracteristicas de entrada restringidas a las filas de evaluacion. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ya que el foco es la reproducibilidad de la evaluacion y no el proceso de entrenamiento.

Como innovacion tecnica destacable, el paquete incluye caracteristicas de localizacion temporal en 15 archivos que suman 5.465.858.267 bytes, correspondientes a 1392 identificadores de evaluacion y 624 identificadores editados. Las caracteristicas SSL y acusticas diferenciales mantienen la conversion original de FP16 a FP32 y la regla de entradas negativas exact-zero. El archivo de caracteristicas mayor, `ssl_delta.npy`, de 4,70 GB, se distribuye en 18 fragmentos binarios secuenciales de menos de 256 MiB que el script de descarga reensambla preservando valores, precision, forma y orden de identificadores.

## Capacidades

- Deteccion de deepfakes en audio cantado: los sistemas principales permiten clasificar si una grabacion cantada ha sido manipulada.
- Localizacion temporal de eventos: las caracteristicas y etiquetas de evaluacion soportan la identificacion de los segmentos editados dentro de una pista (624 identificadores editados sobre 1392 de evaluacion).
- Reproduccion de configuraciones cientificas: 63 configuraciones de semillas, controles y ablaciones, ademas de seis configuraciones de calibracion de calidad de eventos.
- Evaluacion con particiones publicas: se incluyen particiones de evaluacion y caracteristicas precalculadas para comparar resultados.
- Descarga unificada: manifiesto JSON, CSV por archivo y script `download_full_evaluation.py` con soporte para multiples workers.
- Idiomas de documentacion y metadatos: chino e ingles.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Auditoria de resultados de investigacion: un equipo puede descargar el manifiesto completo y reproducir las metricas reportadas en el paper sin reentrenar, usando los pesos finales y las caracteristicas de evaluacion incluidas.
- Evaluacion de sistemas de deteccion de deepfake musical: los cuatro sistemas principales permiten comparar detecciones sobre las mismas formas de onda y etiquetas, facilitando comparaciones controladas entre metodos.
- Localizacion temporal de ediciones en canciones: las caracteristicas de localizacion (1392 IDs de evaluacion, 624 editados) permiten entrenar o validar modulos que senalen que fragmentos de una pista han sido manipulados.
- Estudios de calibracion de calidad de eventos: las seis configuraciones de calibracion permiten analizar como varia el rendimiento segun la calidad de los eventos detectados.
- Reproduccion en entornos Windows: el script de descarga y la guia estan pensados para ejecutarse en Windows con Python y huggingface_hub, lo que facilita la puesta en marcha en estaciones de trabajo de investigacion.
- Docencia y formacion: el paquete sirve como material de referencia para cursos sobre forensia de audio, ya que incluye datos, etiquetas y utilidades de descarga en un unico lugar.
- Verificacion de artefactos de terceros: los archivos SOURCES, TERMS y ATTRIBUTION del repositorio de evaluacion original permiten rastrear la procedencia y las condiciones de uso de los datos reutilizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 31,8 GB; el manifiesto completo con las fuentes reutilizadas ronda los 52,5 GB, por lo que se recomienda reservar al menos 60 GB libres.
- VRAM estimada para inferencia: no disponible, ya que no se especifican parametros ni arquitectura de los sistemas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el repositorio proporciona un script de descarga en Python (`download_full_evaluation.py`) y un paquete de codigo en `bundles/WRITING_BUNDLE.zip`.
- Latencia y throughput: no disponibles. La model card indica que los tiempos de CPU en Windows y los resultados en servidor deben medirse por separado.
- Nota de plataforma: el ejemplo de descarga usa PowerShell en Windows con `huggingface_hub>=0.36,<1` y cuatro workers.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (repositorios de reproducibilidad para forensia de audio cantado) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: es un repositorio de artefactos de evaluacion; no debe esperarse generacion de texto, codigo ni respuestas conversacionales.
- Licencia restrictiva: la licencia es "other" con nombre "research-and-third-party-terms"; el uso comercial requiere revisar el archivo THIRD_PARTY_TERMS.md, y el repositorio no relicencia activos de terceros.
- Cobertura incompleta de configuraciones: la model card indica que la entrada de lotes portatiles para las 63 configuraciones cientificas y la entrada de representacion fija para localizacion aun requieren vinculacion; no se afirma que todas las configuraciones se hayan reejecutado en Windows.
- Ausencia de datos de entrenamiento: no se incluyen conjuntos de entrenamiento, checkpoints intermedios, estados de optimizador o RNG, registros ni entornos, lo que limita la reproduccion del proceso de entrenamiento.
- Predicciones no incluidas: no se sube la cache de predicciones de aproximadamente 10 GB, que debe regenerarse.
- Fragmentacion de archivos: `ssl_delta.npy` llega en 18 fragmentos; usar el JSON de fragmentos como si fuera un NPY produciria errores.
- Idiomas limitados a zh y en en la documentacion y metadatos; no se documenta soporte para otras lenguas.
- Riesgo de alucinacion y sesgos: no aplica de forma directa al no ser un modelo de lenguaje, pero los sistemas de deteccion pueden presentar falsos positivos y falsos negativos no cuantificados en la informacion disponible.
- Dependencia de revisiones fijas: los 20,66 GB reutilizados dependen de revisiones concretas de cinco repositorios publicos, por lo que la disponibilidad futura de esos activos afecta a la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-reproduction
- Terminos de terceros: https://huggingface.co/hugeparrot/singing-forensics-reproduction/blob/full-evaluation-20261205-v1/THIRD_PARTY_TERMS.md
- Guia de descarga: downloads/HUGGINGFACE_DOWNLOAD_GUIDE.md (dentro del repositorio)
- Manifiesto de descarga: downloads/HUGGINGFACE_DOWNLOAD_MANIFEST.json (dentro del repositorio)
- Script de descarga: downloads/download_full_evaluation.py (dentro del repositorio)
- Lista CSV por archivo: Singing_Forensics/docs/paper_handoff/FULL_EVALUATION_DOWNLOAD_LIST.csv (dentro del repositorio)
- Alcance de la evaluacion completa: Singing_Forensics/docs/FULL_EVALUATION_DOWNLOAD_LIST.md (dentro del repositorio)
- Paquete de escritura, codigo y sesiones: bundles/WRITING_BUNDLE.zip (dentro del repositorio)
