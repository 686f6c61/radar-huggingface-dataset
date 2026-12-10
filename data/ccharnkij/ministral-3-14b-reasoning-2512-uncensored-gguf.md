# ccharnkij/Ministral-3-14B-Reasoning-2512-Uncensored-GGUF

## Resumen

Ministral-3-14B-Reasoning-2512-Uncensored-GGUF es una distribucion en formato GGUF de un ajuste fino no censurado del modelo Ministral-3-14B-Reasoning-2512 de Mistral AI. El autor del ajuste y de la cuantizacion es el usuario de Hugging Face ccharnkij, que publica tanto la version en precision completa (safetensors) como estas versiones cuantizadas orientadas a inferencia local. El modelo resuelve el problema de disponer de un modelo de razonamiento multimodal de ~13.500 millones de parametros ejecutable en hardware de consumo, con la particularidad de que se ha eliminado el alineamiento restrictivo del modelo original.

La relevancia actual del modelo radica en tres factores: es multimodal (acepta texto e imagen, pipeline image-text-to-text), incorpora capacidad de razonamiento explicito y se distribuye en GGUF, lo que permite desplegarlo con llama.cpp u Ollama sin GPU de datacenter. Al estar basado en Ministral-3-14B-Reasoning-2512, hereda la arquitectura y el entrenamiento de Mistral AI, mientras que el ajuste "uncensored" modifica el comportamiento de rechazo ante peticiones sensibles.

Conviene subrayar que se trata de un derivado de terceros, no de un modelo oficial de Mistral AI, y que el propio autor lo declara para uso exclusivamente de investigacion y educacion. La licencia declarada es Apache 2.0, aunque la model card incluye un descargo que restringe el uso a fines de investigacion, lo que genera una tension que el usuario en produccion debe evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Ministral-3-14B-Reasoning-2512; detalles no disponibles) |
| Parametros totales | 13.506.073.600 (~13,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion en el repo; niveles concretos no disponibles) |
| Idiomas soportados | en (ingles; segun metadatos de la model card) |
| Licencia | Apache 2.0 (con descargo de uso solo para investigacion y educacion) |
| Formato de pesos | GGUF (version safetensors disponible en el repo del ajuste completo) |
| Repositorio | 71,2 GB |
| Modelo base | mistralai/Ministral-3-14B-Reasoning-2512 |
| Vision | requiere cargar el fichero GGUF y el fichero `mmproj` conjuntamente |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Ministral-3-14B-Reasoning-2512 de Mistral AI, del que hereda la arquitectura transformer y el entrenamiento original. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. El ajuste "uncensored" realizado por ccharnkij modifica el comportamiento de rechazo del modelo original, presumiblemente mediante fine-tuning sobre datos que evitan las respuestas evasivas, aunque la model card no especifica la metodologia ni el volumen de datos empleados.

La innovacion tecnica destacable es la doble naturaleza del artefacto: por un lado, la capacidad multimodal que exige cargar en tadem el fichero GGUF del modelo y el fichero `mmproj` (proyector multimodal) para el procesamiento de imagenes; por otro, la cuantizacion GGUF que hace viable la inferencia en hardware modesto. No se dispone de informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones especificas del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito (el nombre del modelo base incluye "Reasoning"; se emplean etiquetas think para el modo de razonamiento, segun la nomenclatura habitual de este tipo de modelos).
- Comprension de imagenes (image-text-to-text) cuando se carga junto al fichero `mmproj`.
- Generacion de codigo y resolucion de tareas matematicas (capacidades esperables del modelo base, aunque no se detallan en la informacion disponible).
- Respuestas sin censura: el ajuste elimina los rechazos del modelo original ante peticiones sensibles.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Investigacion sobre alineamiento y censura: el modelo permite estudiar como varia el comportamiento de rechazo entre el modelo base y el ajuste, comparando respuestas ante el mismo conjunto de prompts sensibles. Es su uso declarado y el mas coherente con el descargo del autor.

- Analisis de documentos con imagenes en local: cargando el GGUF junto al `mmproj`, se pueden procesar capturas, diagramas o formularios escaneados y extraer texto o descripciones sin enviar datos a la nube, lo que resulta util en entornos con requisitos de privacidad.

- Prototipado de asistentes conversacionales en hardware de consumo: al ser un GGUF de ~13,5 mil millones de parametros, se puede ejecutar con llama.cpp u Ollama en equipos con GPU de gama alta o incluso solo CPU, sirviendo para validar flujos conversacionales antes de migrar a modelos mayores.

- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas que el modelo original rechazaria, en un contexto de investigacion creativa.

- Evaluacion comparativa de cuantizaciones: el repositorio incluye varios niveles GGUF, lo que permite medir la degradacion de calidad frente al modelo en safetensors en tareas de razonamiento y vision, un caso de uso metodologico para investigadores.

- Docencia sobre modelos multimodales: sirve para explicar en un aula o taller como se combinan un modelo de lenguaje y un proyector multimodal (`mmproj`) para tareas image-text-to-text, con un ejemplo ejecutable en local.

- Red teaming y auditoria de seguridad: util para probar la robustez de filtros y salvaguardas en pipelines que integren este modelo, identificando respuestas problematicas antes de un despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel de cuantizacion GGUF elegido. Para un modelo de ~13,5 mil millones de parametros, las cuantizaciones de 4 bits suelen requerir en torno a 8-10 GB de VRAM, mientras que las de 8 bits se acercan a 14-16 GB. Estas cifras son estimaciones generales por tamano, no datos publicados para este modelo concreto.

- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) deberian alojar comodamente las cuantizaciones de 4 y 8 bits; para cuantizaciones mayores o contexto largo se recomendarian GPUs de datacenter como A100 o H100.

- Cabe en GPU de consumo: si, previsiblemente en modelos con 12 GB o mas de VRAM para cuantizaciones de 4 bits; en equipos con menos VRAM puede recurrirse a offloading parcial a CPU o a ejecucion completa en CPU con llama.cpp.

- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar, aunque no se detalla cuales.

- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| ccharnkij/Ministral-3-14B-Reasoning-2512-Uncensored-GGUF | ~13,5 mil millones | no disponible | Si (texto + imagen) | Apache 2.0 (con descargo de investigacion) | GGUF |
| mistralai/Ministral-3-14B-Reasoning-2512 (base) | ~13,5 mil millones | no disponible | Si (texto + imagen) | Apache 2.0 | safetensors |
| ccharnkij/Ministral-3-14B-Reasoning-2512-Uncensored | ~13,5 mil millones | no disponible | Si (texto + imagen) | Apache 2.0 (con descargo de investigacion) | safetensors |

La comparativa se limita a las variantes del mismo linaje, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros desarrolladores. No se dispone de cifras de benchmarks que permitan una comparacion cuantitativa con modelos de tamano similar.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina los rechazos del modelo original, lo que incrementa el riesgo de generar contenido danino, ilegal o socialmente inaceptable. No es apto para aplicaciones de cara al publico sin filtros adicionales.

- El autor declara el modelo para uso exclusivamente de investigacion y educacion, lo que entra en conflicto con la licencia Apache 2.0 declarada. Antes de un uso comercial conviene aclarar esta ambiguedad, ya que el descargo podria interpretarse como una restriccion adicional.

- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, citas o datos, especialmente en el modo de razonamiento extendido. No se han publicado evaluaciones de fidelidad para este ajuste.

- Limitacion idiomatica: los metadatos solo declaran ingles (`language: en`). El rendimiento en castellano no esta garantizado y probablemente sea inferior.

- Longitud de contexto no documentada: se desconoce la ventana real del modelo, lo que dificulta planificar casos de uso con documentos largos.

- Sesgos: al derivar de un modelo entrenado con datos de internet y haber sido ajustado para reducir la censura, es probable que amplifique sesgos presentes en los datos de entrenamiento. No se han publicado analisis de sesgo especificos.

- La vision requiere cargar correctamente el fichero `mmproj` junto al GGUF; un error en este paso desactiva la comprension de imagenes sin aviso claro.

- Modelo de terceros: no cuenta con el respaldo ni las garantias de Mistral AI. La calidad del ajuste y de las cuantizaciones depende del autor individual.

- Fecha de creacion y actualizacion poco habituales (2026), lo que sugiere que los metadatos pueden no ser fiables; conviene verificar el estado real del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ccharnkij/Ministral-3-14B-Reasoning-2512-Uncensored-GGUF
- Version en safetensors del ajuste: https://huggingface.co/ccharnkij/Ministral-3-14B-Reasoning-2512-Uncensored
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://buymeacoffee.com/ccharnkij
