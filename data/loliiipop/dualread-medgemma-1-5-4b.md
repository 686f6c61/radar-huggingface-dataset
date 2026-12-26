# loliiipop/DualRead-MedGemma-1.5-4B

## Resumen

DualRead-MedGemma-1.5-4B es un ajuste fino (fine-tune) del modelo multimodal medico google/medgemma-1.5-4b-it, publicado por el usuario loliiipop en Hugging Face. El modelo esta orientado a visual question answering (VQA) en el ambito medico, es decir, responder preguntas sobre imagenes clinicas, con un enfoque particular en calibracion mediante una tecnica denominada dualread y un proceso de optimizacion por refuerzo con GRPO.

El modelo hereda la arquitectura multimodal de MedGemma 1.5 4B, con aproximadamente 4.000 millones de parametros, y se distribuye en formato safetensors con un tamano de repositorio de 29,9 GB. Su relevancia radica en la combinacion de un ajuste especifico para VQA medica con tecnicas de calibracion y RL, un nicho con pocas alternativas abiertas y con creciente demanda en herramientas de apoyo diagnostico.

La ficha se elabora con la informacion disponible en la model card de Hugging Face; no hay datos publicados de benchmarks ni de configuracion de entrenamiento detallada, por lo que multiples campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en MedGemma 1.5 4B (transformer con codificador visual y decodificador de lenguaje); detalles internos no disponibles |
| Parametros totales | Aproximadamente 4.000 millones (heredados del modelo base MedGemma 1.5 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo se distribuye en safetensors; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations) |
| Formato de pesos | safetensors |
| Pipeline | visual-question-answering |
| Tamano del repositorio | 29,9 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

DualRead-MedGemma-1.5-4B es un fine-tune sobre google/medgemma-1.5-4b-it, un modelo multimodal de aproximadamente 4.000 millones de parametros que procesa imagenes y texto para tareas medicas. Las etiquetas del repositorio indican que el ajuste se orienta a visual-question-answering con un componente de calibracion llamado dualread y un proceso de GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que ajusta las respuestas usando recompensas comparativas entre muestras generadas.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO adicional ni innovaciones tecnicas concretas en la decodificacion. Tampoco se especifica como se integra exactamente el mecanismo dualread en el pipeline de inferencia mas alla de las etiquetas del repositorio.

## Capacidades

- Visual question answering en imagenes medicas: responde preguntas sobre radiografias, fotografias clinicas u otras imagenes proporcionadas junto con texto.
- Calibracion de respuestas: el ajuste incorpora tecnicas de dualread y GRPO orientadas a mejorar la calibracion (es decir, la coherencia entre la confianza y la correccion de la respuesta).
- Razonamiento multimodal en un unico turno: procesa imagen y texto como entrada y genera una respuesta textual.
- Generacion de texto en ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Apoyo a la lectura de radiografias: el modelo puede recibir una radiografia y una pregunta abierta o cerrada del radiologo y devolver una respuesta textual, util como segunda opinion o herramienta de triaje preliminar.
- Formacion medica interactiva: permite a estudiantes de medicina plantear preguntas sobre casos con imagenes y obtener explicaciones textuales en ingles, aprovechando el ajuste especifico en VQA medica.
- Sistemas de ayuda al diagnostico en entornos de investigacion: puede integrarse en pipelines de evaluacion de modelos y analisis de errores gracias a su enfoque en calibracion.
- Generacion de informes preliminares a partir de imagenes: el modelo puede servir de base para un sistema que redacte descripciones estructuradas de hallazgos visuales, sujeto a validacion clinica.
- Evaluacion de la incertidumbre en VQA medica: las etiquetas de calibracion y dualread apuntan a escenarios donde es importante que el modelo no sobreconfie en respuestas erroneas, por ejemplo, en sistemas de alerta.
- Prototipado de asistentes clinicos con imagenes: como fine-tune abierto sobre MedGemma, permite experimentar y comparar con el modelo base en tareas de VQA sin reentrenar desde cero.
- Investigacion en aprendizaje por refuerzo aplicado a dominios medicos: el uso de GRPO en un modelo multimodal de 4B puede servir como referencia metodologica reproduciendo el ajuste con otros datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene aproximadamente 4.000 millones de parametros; en precision 16 bits (fp16/bf16) los pesos ocupan unos 8-8,5 GB, mas la sobrecarga del codificador visual y del cache de activaciones. En cuantizacion de 8 bits se estiman unos 4-5 GB; en 4 bits, unos 2,5-3,5 GB. Estas cifras son estimaciones tecnicas, ya que no se publican requisitos oficiales.
- GPU recomendadas: A100, H100, L40S y GPU con 16-24 GB de VRAM o mas para fp16. El modelo puede ejecutarse en RTX 4090, RTX 3090 y GPU consumer con 24 GB para precision completa en 16 bits; en consumer con 8-12 GB se necesitaria cuantizacion.
- Cabe en consumer GPU: si, con cuantizacion en GPU de 8-12 GB y en 16 bits en GPU de 24 GB.
- Opciones de despliegue: Transformers (requiere aceptar la licencia y la condicion de acceso restringido); vLLM, llama.cpp, Ollama y TGI solo si existen conversiones o soporte multimodal del modelo base MedGemma 1.5 4B; no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Acceso | Rendimiento |
|---|---|---|---|---|---|---|
| DualRead-MedGemma-1.5-4B | ~4B | No disponible | VQA medica, calibracion | Health AI Developer Foundations | Gated | No disponible |
| google/medgemma-1.5-4b-it (modelo base) | ~4B | No disponible | Multimodal medico general | Health AI Developer Foundations | Gated | No disponible |
| Otros fine-tunes de MedGemma | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa con informacion factual es con el modelo base google/medgemma-1.5-4b-it, del que hereda arquitectura, tamano y licencia. No se dispone de datos para comparar metricas de rendimiento.

## Limitaciones y advertencias

- No es un dispositivo medico ni debe utilizarse como unico medio de diagnostico o decision clinica; cualquier uso en produccion requiere validacion clinica y regulacion aplicable.
- Riesgo de alucinacion: como todo modelo multimodal de este tamano, puede generar hallazgos inexistentes o descripciones erroneas de imagenes, especialmente con imagenes fuera de distribucion.
- Sesgos conocidos: no documentados; el modelo base MedGemma puede heredar sesgos de datos medicos y de idioma.
- Limitacion de idioma: solo se declara ingles; no hay soporte documentado de castellano.
- Longitud de contexto no disponible, lo que limita el diseno de aplicaciones con conversaciones o informes extensos.
- Licencia Health AI Developer Foundations: acceso restringido y uso sujeto a condiciones de aceptacion; revisar restricciones especificas para uso comercial, despliegue sanitario y transferencia a terceros antes de adoptarlo.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, sin comunidad ni mantenimiento verificable; el autor (loliiipop) no presenta informacion de afiliacion en los datos disponibles.
- No se publican datos de entrenamiento, evaluacion ni evaluaciones de seguridad, lo que dificulta juzgar la calidad y reproducibilidad del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loliiipop/DualRead-MedGemma-1.5-4B
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Etiquetas de licencia Health AI Developer Foundations: no disponibles en forma de enlace en la informacion proporcionada.
