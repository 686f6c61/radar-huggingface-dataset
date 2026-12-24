# HorizonRobotics/HWM-0-Bench2Dex

## Resumen

HWM-0-Bench2Dex es un checkpoint de pesos de la politica HWM-0 publicado por HorizonRobotics para evaluacion simulada del benchmark Bench2Dex en 12 morfologias de robot distintas. Se trata de un modelo orientado a robotica y control de politicas, distribuido con la libreria `hwm` y compatible con el ecosistema `diffusers`, lo que sugiere un pipeline de difusion para generacion de acciones o trayectorias.

El repositorio ocupa 27,4 GB e incluye el transformer HWM-0 en formato Safetensors, un codificador de texto congelado, un VAE de video congelado y los ajustes de scheduler y procesador. El archivo `model_index.json` enumera los componentes del pipeline HWM-0, por lo que la inferencia requiere cargar varios submodelos coordinados y no un unico fichero de pesos.

Su relevancia es acotada pero especifica: sirve como referencia reproducible para evaluar politicas de robotica en simulacion sobre un conjunto estandarizado de 12 embodimentos, con verificacion de integridad mediante `SHA256SUMS`. El checkpoint es muy reciente (creado el 16 de diciembre de 2026, actualizado el 23 de diciembre de 2026) y tiene un uso muy bajo (46 descargas, 0 likes), por lo que la documentacion y la validacion externa son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HWM-0 con pipeline de difusion (componentes: transformer, codificador de texto congelado, VAE de video congelado, scheduler y procesador) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en Safetensors sin cuantizar de forma explicita) |
| Idiomas soportados | no disponible (el codificador de texto es un componente congelado, pero no se detalla el conjunto de idiomas) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (verificables con `sha256sum --check SHA256SUMS`) |

## Arquitectura y entrenamiento

La model card describe un pipeline HWM-0 compuesto por un transformer, un codificador de texto congelado y un VAE de video congelado, junto con scheduler y procesador. La presencia de VAE de video y de un modulo de difusion indica un esquema de generacion condicionada por observaciones visuales y texto, habitual en politicas de robotica que producen secuencias de acciones o imagenes futuras. El repositorio declara la libreria `hwm` y la etiqueta `diffusers`, y `model_index.json` lista los componentes que deben instanciarse como pipeline.

No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Tampoco se detalla el proceso de congelacion del codificador de texto y del VAE, mas alla de que se distribuyen como componentes fijos del pipeline. El unico dato operativo de entrenamiento o evaluacion es que el checkpoint esta destinado a la evaluacion simulada de Bench2Dex sobre 12 embodimentos de robot.

## Capacidades

- Generacion de politicas de control para robotica en simulacion, con soporte declarado para 12 embodimentos de robot distintos.
- Condicionamiento multimodal por texto y video, dado que el pipeline incluye codificador de texto y VAE de video congelados.
- Evaluacion estandarizada en el benchmark Bench2Dex dentro de un entorno simulado.
- Inferencia mediante pipeline `diffusers` con scheduler y procesador configurables.
- Verificacion de integridad de los pesos mediante sumas SHA-256.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio fuera del pipeline de robotica: no disponible.

## Casos de uso

- Evaluacion reproducible de politicas en Bench2Dex: cargar el pipeline HWM-0 con los componentes de `model_index.json` y ejecutar los episodios simulados sobre los 12 embodimentos para obtener una linea base comparable entre equipos.
- Investigacion en transferencia entre morfologias: usar un mismo checkpoint con 12 embodimentos distintos para medir cuanto conocimiento de control se transfiere entre brazos, manos o bases moviles simuladas.
- Desarrollo de entornos de simulacion: integrar el checkpoint como politica de referencia mientras se construyen o validan simuladores y tareas de Bench2Dex.
- Control condicionado por lenguaje e imagen: explotar el codificador de texto y el VAE de video para generar acciones a partir de instrucciones textuales y observaciones visuales en tareas simuladas.
- Validacion de pipelines de inferencia robotica: comprobar la integracion de `hwm` con `diffusers`, el scheduler y el procesador antes de desplegar politicas propias en el mismo formato.
- Auditoria de artefactos y cadena de suministro de modelos: verificar los 27,4 GB del snapshot con `SHA256SUMS` antes de incorporar los pesos a un entorno de investigacion o a un registro interno.
- Comparacion de politicas base: usar HWM-0-Bench2Dex como punto de partida para medir mejoras de politicas entrenadas con refuerzo o imitacion en el mismo benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el checkpoint corresponde a la evaluacion simulada de Bench2Dex sobre 12 embodimentos, sin cifras de exito, recompensa ni comparaciones.

## Requisitos de hardware

- Tamano del repositorio: 27,4 GB, por lo que el almacenamiento debe contemplar el total del snapshot mas el espacio de cache de la libreria `hwm`.
- VRAM estimada para inferencia: no disponible; al cargar simultaneamente transformer, codificador de texto y VAE de video, el consumo sera sustancialmente mayor que el de los pesos en disco en precision completa y nunca inferior al tamano de los parametros activos mas las activaciones.
- GPU recomendadas: no disponibles. Por volumen del snapshot, solo GPU de clase centro de datos (A100 de 80 GB, H100 de 80 GB) o configuraciones multi-GPU ofrecen margen comodo; ninguna GPU de consumo puede asumirse apta sin datos de cuantizacion.
- Compatibilidad con GPU de consumo: no confirmada; no hay variantes GGUF ni cuantizaciones publicadas en la informacion disponible.
- Opciones de despliegue: pipeline `diffusers` con la libreria `hwm` y los ajustes de scheduler y procesador incluidos. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son adecuadas para este tipo de pipeline multimodal de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables dentro del material proporcionado. Las alternativas del mismo dominio (politicas de robotica para multiples embodimentos) no aparecen referenciadas en la model card ni en los metadatos del repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0-Bench2Dex | no disponible | no disponible | no disponible | no disponible | Hugging Face (46 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: sin terminos de uso publicados no es posible confirmar si se permite uso comercial, redistribucion o modificacion de los pesos.
- Sesgos conocidos: no disponibles; el modelo esta orientado a simulacion y no se documentan sesgos de datos de entrenamiento ni de dominio.
- Riesgo de alucinacion y de comportamiento fuera de distribucion: no evaluado en la model card; las politicas de robotica en simulacion pueden degradarse al transferirse a entornos reales o a tareas no vistas.
- Alcance restringido a simulacion: el checkpoint se presenta para evaluacion simulada de Bench2Dex, no para despliegue en robot fisico.
- Cobertura de idiomas no especificada, lo que limita el uso de instrucciones textuales en castellano u otros idiomas sin validacion previa.
- Documentacion muy escasa: no hay detalle de arquitectura interna, hiperparametros, datos de entrenamiento ni cifras de rendimiento, lo que dificulta comparar el modelo con alternativas.
- Adopcion incipiente: 46 descargas y 0 likes implican poca validacion externa del pipeline y mayor probabilidad de problemas no reportados en la integracion con `diffusers` y `hwm`.
- Requisitos de hardware elevados: sin cuantizaciones publicadas y con 27,4 GB de snapshot, el acceso se limita en la practica a GPU de centro de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Bench2Dex
- Organizacion HorizonRobotics en Hugging Face: https://huggingface.co/HorizonRobotics
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
