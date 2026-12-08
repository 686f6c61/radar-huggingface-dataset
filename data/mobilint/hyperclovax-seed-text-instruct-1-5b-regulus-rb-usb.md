# mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-regulus-rb-usb

## Resumen

HyperCLOVAX-SEED-Text-Instruct-1.5B-regulus-rb-usb es una compilacion del modelo HyperCLOVAX-SEED-Text-Instruct-1.5B de Naver, publicada por Mobilint para su ejecucion sobre aceleradores NPU propios. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto derivado (relacion `quantized` respecto al modelo base) empaquetado con la pila de compilacion de Mobilint y orientado exclusivamente a despliegues en su hardware. La libreria declarada es `mobilint` y el repositorio incluye codigo personalizado (`custom_code`), lo que implica que la carga del modelo requiere ese entorno especifico.

El modelo base pertenece a la familia HyperCLOVAX-SEED de Naver, una saga de modelos de lenguaje orientada a generacion de texto conversacional, con especial enfasis en coreano e ingles. La variante Instruct indica un ajuste posterior al preentrenamiento para seguir instrucciones y mantener dialogos multi-turno. El tamano nominal de 1.5B lo situa en la categoria de modelos pequenos, aptos para inferencia de baja latencia y despliegue en entornos con recursos limitados.

La relevancia de esta publicacion es acotada pero concreta: demuestra el flujo de portabilidad de un modelo transformer denso de ~1.5B a un stack NPU propietario, con pesos en safetensors y un contenedor de 3.3 GB. Para el publico general de desarrolladores resulta poco util fuera del ecosistema Mobilint, pero sirve como referencia de como se empaquetan modelos para aceleradores no GPU. El numero de parametros reportado en safetensors (226.492.416) no coincide con el tamano nominal de 1.5B del modelo base, lo que sugiere que el checkpoint publicado contiene solo una parte de los tensores o una representacion comprimida; este dato debe verificarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base HyperCLOVAX-SEED-Text-Instruct-1.5B); empaquetado para NPU Mobilint |
| Parametros totales | 226.492.416 segun safetensors del repo; el modelo base declara 1.5B (discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se describe como modelo compilado/optimizado, sin detallar esquema de cuantizacion) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base esta orientado a coreano e ingles) |
| Licencia | hyperclovax-seed (licencia propia de Naver, catalogada como `other`) |
| Formato de pesos | safetensors, con `custom_code` y libreria `mobilint` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base HyperCLOVAX-SEED-Text-Instruct-1.5B: un transformer denso decoder-only de aproximadamente 1.5B parametros, ajustado para instrucciones y conversacion. La informacion disponible no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la composicion del dataset de entrenamiento del modelo base, por lo que estos datos deben consultarse en la model card de Naver. Tampoco se especifica si hubo RLHF, DPO u otras tecnicas de alineacion posteriores al preentrenamiento.

La contribucion de esta publicacion es de ingenieria de despliegue, no de entrenamiento. Mobilint compila y optimiza el modelo para su NPU, generando un artefacto con codigo personalizado que depende de su stack de aceleracion. El repositorio no documenta el proceso de conversion, el esquema de cuantizacion aplicado ni las transformaciones de grafo realizadas. La discrepancia entre el conteo de parametros en safetensors (226M) y el tamano nominal del modelo base (1.5B) es el dato tecnico mas relevante a investigar: podria indicar un subconjunto de pesos, un formato de empaquetado especifico del NPU o un error de publicacion.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del ajuste Instruct del modelo base.
- Razonamiento basico y respuesta a preguntas en dominios generales, limitado por el tamano de 1.5B.
- Soporte multilingue orientado a coreano e ingles segun el modelo base; el resto de idiomas no esta confirmado en la informacion disponible.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, function calling ni razonamiento agente multi-paso.
- No hay evidencia de capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).
- La ejecucion esta restringida al stack NPU de Mobilint; las capacidades funcionales solo son accesibles a traves de ese entorno.

## Casos de uso

- Despliegue en dispositivos con NPU Mobilint: el caso de uso principal y practicamente exclusivo es ejecutar el modelo sobre aceleradores de Mobilint, aprovechando la compilacion especifica para reducir latencia y consumo energetico frente a una GPU generica.
- Asistentes conversacionales embebidos: por su tamano de 1.5B, el modelo base es adecuado para chatbots de dominio acotado en dispositivos edge; la version compilada permitiria integrarlos en hardware con NPU Mobilint.
- Clasificacion y extraccion de informacion en texto: tareas de etiquetado, resumen corto o extraccion de entidades que no requieren contexto largo ni razonamiento complejo.
- Generacion de respuestas en coreano e ingles: util para productos dirigidos a esos mercados, siempre que se valide el comportamiento real del checkpoint compilado.
- Prototipado de pipelines de inferencia en hardware no GPU: sirve como referencia tecnica para equipos que evaluan portar modelos transformer a aceleradores propietarios.
- Filtrado y moderacion de contenido a baja escala: con un modelo de 1.5B se pueden construir clasificadores de toxicidad o relevancia en tiempo real si la latencia del NPU es competitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint; el modelo no esta pensado para ejecucion estandar en GPU ni CPU sin el stack propietario.
- VRAM estimada para inferencia: no aplicable en su forma compilada; para el modelo base de 1.5B en FP16 se requieren aproximadamente 3 GB de memoria, y en cuantizacion de 8 bits alrededor de 1.5-2 GB, aunque estos calculos no estan confirmados para este artefacto.
- GPU recomendadas: no disponible para esta version; el modelo base podria ejecutarse en RTX 3060/4060 o superiores con suficiente memoria, pero la compilacion de Mobilint no garantiza compatibilidad con CUDA.
- Cabe en GPU consumer: el modelo base si, en GPUs con 4 GB o mas de VRAM; la version compilada depende del NPU de destino.
- Opciones de despliegue: exclusivamente la pila de Mobilint (libreria `mobilint`, `custom_code`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperCLOVAX-SEED-Text-Instruct-1.5B-regulus-rb-usb (este) | 226M en safetensors (base 1.5B) | no disponible | hyperclovax-seed | Solo NPU Mobilint |
| HyperCLOVAX-SEED-Text-Instruct-1.5B (base) | 1.5B | no disponible | hyperclovax-seed | Hugging Face, GPU/CPU estandar |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face, amplio soporte de runtimes |
| Llama 3.2 1B Instruct | 1.2B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, amplio soporte de runtimes |

La comparativa con Qwen2.5-1.5B-Instruct y Llama 3.2 1B es pertinente por tamano y categoria de uso, pero este artefacto no ofrece ventajas de portabilidad frente a ellos fuera del ecosistema Mobilint. No se dispone de datos de rendimiento comparado para establecer diferencias de calidad.

## Limitaciones y advertencias

- Dependencia total del stack propietario de Mobilint: sin ese entorno, el modelo no es utilizable; no hay soporte documentado para vLLM, llama.cpp u otros runtimes.
- Discrepancia de parametros: el checkpoint safetensors declara 226M frente a los 1.5B del modelo base; es imprescindible verificar la integridad y completitud de los pesos antes de usarlo.
- Licencia `hyperclovax-seed` con terminos propios de Naver: es necesario revisar las restricciones de uso comercial y redistribucion en el enlace de licencia del modelo base.
- Riesgo de alucinacion inherente a un modelo de 1.5B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Idiomas y contexto no documentados en este repositorio; no se debe asumir el comportamiento del modelo base sin validacion empirica del artefacto compilado.
- Sin senales de adopcion (0 likes, 56 descargas) ni benchmarks publicados, lo que limita la confianza para produccion.
- Posibles sesgos heredados del corpus de entrenamiento del modelo base, no evaluados en esta publicacion.
- Ausencia de soporte documentado de tool calling o agentes, lo que descarta su uso en pipelines que requieran function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-regulus-rb-usb
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B
- Licencia del modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B/blob/main/LICENSE
- Sitio de Mobilint: https://mobilint.com
