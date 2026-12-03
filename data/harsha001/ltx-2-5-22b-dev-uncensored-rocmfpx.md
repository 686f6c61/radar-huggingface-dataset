# Harsha001/LTX-2.5-22B-dev-uncensored-ROCmFPX

## Resumen

LTX-2.5-22B-dev-uncensored-ROCmFPX es una cuantizacion en formato GGUF del modelo de generacion de video Lightricks/LTX-2.5, publicada por el usuario Harsha001. Se trata de una variante "uncensored" (tambien etiquetada como "heretic" y "abliterated"), lo que implica que se han eliminado o atenuado los mecanismos de rechazo y filtrado del modelo original, orientandola a generar contenido sin las restricciones de seguridad del checkpoint base. El pipeline declarado es text-to-video.

La nomenclatura "ROCmFPX" hace referencia a un formato de cuantizacion especifico orientado a hardware AMD con ROCm (con variantes mencionadas como rocmfp4), y el repositorio se distribuye como GGUF para su uso con stable-diffusion.cpp. El autor reporta un total de 13.115.791.408 parametros reales en safetensors, pese a que el nombre comercial del modelo incluye "22B", lo que sugiere que la cifra del nombre no coincide con el recuento efectivo de parametros del checkpoint.

El modelo base es Lightricks/LTX-2.5, un modelo de difusion para generacion de video. Esta variante concreta se publica bajo la licencia ltx-2.x-community-license-agreement y con acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga. Es relevante para quienes trabajan con generacion de video en GPUs AMD y necesitan un checkpoint sin filtrado, aunque con las cautelas legales y eticas que implica una variante abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (base: Lightricks/LTX-2.5); detalles internos no disponibles |
| Parametros totales | 13.115.791.408 (segun safetensors); el nombre indica "22B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; variantes ROCmFPX y rocmfp4 orientadas a AMD ROCm |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (acceso restringido/gated) |
| Formato de pesos | GGUF (repo de 29,4 GB); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Lightricks/LTX-2.5 es un modelo de generacion de video texto-a-video, presumiblemente basado en difusion, aunque la informacion proporcionada no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion, uso de VAE o tokenizer de video, etc.). Esta publicacion es una cuantizacion del checkpoint base, no un reentrenamiento desde cero: el autor aplica cuantizacion en formato GGUF con un esquema denominado ROCmFPX/rocmfp4 optimizado para ROCm en hardware AMD.

La modificacion "uncensored/abliterated/heretic" indica que se ha intervenido sobre el modelo para reducir sus comportamientos de rechazo, tipicamente mediante tecnicas de abliteration (supresion de direcciones de rechazo en el espacio de activaciones) o fine-tuning orientado a eliminar el filtrado. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion para ROCm.

## Capacidades

- Generacion de video a partir de texto (text-to-video) como tarea principal del pipeline.
- Generacion de contenido sin los filtros de seguridad del modelo original (variante uncensored/abliterated).
- Ejecucion en hardware AMD mediante ROCm, gracias a las cuantizaciones ROCmFPX y rocmfp4.
- Compatibilidad con stable-diffusion.cpp segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de video).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de clips de video para prototipado creativo: el modelo permite convertir descripciones textuales en secuencias de video, util para equipos de diseno que necesitan iterar rapidamente sobre conceptos visuales antes de producir.
- Produccion de material audiovisual en estaciones de trabajo AMD: al estar cuantizado para ROCm, encaja en entornos con GPUs AMD donde otras variantes del modelo base no estarian optimizadas.
- Investigacion sobre seguridad y alineacion de modelos generativos: la variante abliterated sirve para estudiar el comportamiento de modelos de video sin filtros y analizar riesgos de generacion de contenido sensible en entornos controlados.
- Creacion de storyboards y previsionados: generar secuencias de referencia a partir de guiones para equipos de cine o publicidad.
- Generacion de contenido para videojuegos y entornos simulados: producir clips de referencia o texturas animadas a partir de prompts.
- Experimentacion en pipelines de bajo nivel con stable-diffusion.cpp: integracion del modelo en flujos de trabajo ligeros basados en GGUF para pruebas de inferencia en hardware modesto o heterogeneo.
- Pruebas de rendimiento y comparativas de cuantizacion: evaluar el impacto de ROCmFPX/rocmfp4 frente a otras cuantizaciones en calidad y velocidad de generacion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 29,4 GB en GGUF, por lo que se requiere al menos esa cantidad de memoria (o descarga por capas) para cargar los pesos completos.
- GPU recomendadas: no disponible; el modelo esta orientado a GPUs AMD con soporte ROCm (la propia etiqueta indica AMD/ROCm).
- Cabe en GPU de consumo: no disponible; depende de la variante de cuantizacion (rocmfp4 reduciria el peso, pero no se especifican cifras).
- Opciones de despliegue: stable-diffusion.cpp (segun etiquetas); otras opciones no disponibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harsha001/LTX-2.5-22B-dev-uncensored-ROCmFPX | 13.115.791.408 (safetensors) | no disponible | text-to-video | ltx-2.x-community-license-agreement | Gated |
| Lightricks/LTX-2.5 (base) | no disponible | no disponible | text-to-video | ltx-2.x-community-license-agreement | no disponible |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | text-to-video | segun autor | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Variante "uncensored/abliterated": se han eliminado o reducido los filtros de seguridad, lo que incrementa el riesgo de generar contenido sensible, difamatorio o inapropiado; no es apta para aplicaciones de produccion orientadas al publico sin moderacion adicional.
- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face, lo que limita la automatizacion de descargas en pipelines.
- Licencia ltx-2.x-community-license-agreement: conviene revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Discrepancia entre el nombre ("22B") y los parametros reales reportados (13,1 mil millones): puede inducir a error al planificar requisitos de hardware.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion de video; no se documentan tasas de error.
- Idiomas soportados no documentados.
- Informacion tecnica muy limitada: no hay datos sobre arquitectura interna, datos de entrenamiento ni benchmarks, lo que dificulta una evaluacion rigurosa.
- La cuantizacion puede degradar la calidad respecto al modelo base; no se aportan metricas comparativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/LTX-2.5-22B-dev-uncensored-ROCmFPX
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- stable-diffusion.cpp: no disponible en la informacion proporcionada
- Documentacion de ROCm: no disponible en la informacion proporcionada
- Papers, blogs o demos adicionales: no disponible en la informacion proporcionada
