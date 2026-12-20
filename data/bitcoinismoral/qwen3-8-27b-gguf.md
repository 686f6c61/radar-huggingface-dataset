# bitcoinismoral/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, publicado por el usuario bitcoinismoral. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales a formatos GGUF para su uso en motores de inferencia locales como llama.cpp, Ollama y LM Studio. Incluye las cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0, ademas de un fichero mmproj en F16 que sugiere soporte de proyeccion multimodal.

El modelo base es Qwen3.8-27B, con 27.000 millones de parametros, pero la model card no proporciona detalles sobre arquitectura, longitud de contexto, datos de entrenamiento ni idiomas. La relevancia de este repositorio es acotada: facilita el despliegue local del modelo en hardware de consumo mediante cuantizacion, pero carece de documentacion tecnica propia y de resultados de evaluacion.

La conversion se realizo con llama.cpp v1.2.0 y los ficheros se distribuyen de forma peer-to-peer a traves de NostrFace, firmados con una clave publica de Nostr. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen/Qwen3.8-27B en la documentacion proporcionada. El nombre sugiere una familia Qwen de tercera generacion con 27.000 millones de parametros, pero no se confirma si emplea un transformer denso, una arquitectura MoE u otra variante, ni se detallan datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO.

La unica informacion tecnica disponible se refiere al proceso de conversion: los pesos se convirtieron a GGUF con llama.cpp v1.2.0. La presencia de un fichero mmproj F16 indica que el modelo base probablemente incorpora un componente multimodal (vision), aunque no se especifica que tipo de proyeccion ni que resolucion de imagen admite.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se documenta explicitamente.
- Multimodalidad: la inclusion de mmproj F16 sugiere soporte de entrada de imagenes, sin detalles sobre tareas concretas.
- Razonamiento y codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Despliegue local en estacion de trabajo: usar las cuantizaciones Q4_K_M o Q5_K_M con llama.cpp u Ollama para ejecutar un modelo de 27B en una GPU de consumo con 24 GB de VRAM, reduciendo el peso en memoria respecto a los pesos originales en precision completa.
- Prototipado offline sin conexion: integrar el GGUF en LM Studio para experimentar con el modelo en entornos air-gapped, aprovechando que los ficheros se distribuyen peer-to-peer via NostrFace.
- Evaluacion comparativa de cuantizaciones: cargar Q4_K_M, Q5_K_M, Q6_K y Q8_0 en el mismo pipeline para medir la perdida de calidad frente al modelo original y elegir el equilibrio tamano/precision adecuado.
- Inferencia multimodal en local: emplear el fichero mmproj F16 junto con una cuantizacion para tareas de descripcion de imagenes o preguntas visuales, siempre que el motor de inferencia soporte el proyector multimodal.
- Servidor de inferencia ligero: desplegar el GGUF con llama.cpp server o Ollama para exponer una API compatible con OpenAI en una red interna, con menor huella de memoria que una carga en FP16.
- Fine-tuning o destilacion sobre datos generados: usar el modelo cuantizado como generador de datos sinteticos en pipelines de bajo coste, validando previamente la calidad de la cuantizacion elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (27B parametros, aproximada segun cuantizacion):
  - Q4_K_M: en torno a 16-17 GB.
  - Q5_K_M: en torno a 19-20 GB.
  - Q6_K: en torno a 22-23 GB.
  - Q8_0: en torno a 28-29 GB.
  - El fichero mmproj F16 anade aproximadamente 1-2 GB adicionales si se usa la parte multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; A100 40/80 GB o H100 para Q8_0 y cargas en precision superior.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM para las cuantizaciones Q4_K_M a Q6_K; Q8_0 requiere mas de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (mencionados en la model card); vLLM y TGI no estan confirmados para este repositorio GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF (este) | 27B | no disponible | Apache 2.0 | GGUF | Hugging Face y NostrFace |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Apache 2.0 (segun este repo) | safetensors (presumible) | Hugging Face |
| Otras cuantizaciones GGUF de la familia Qwen3 | no disponible | no disponible | Apache 2.0 | GGUF | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento del modelo base; cualquier decision de produccion deberia contrastarse con la ficha oficial de Qwen/Qwen3.8-27B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Distribucion peer-to-peer via NostrFace: conviene verificar la integridad de los ficheros y la firma del publicador antes de usarlos en produccion.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- La licencia Apache 2.0 se declara en el repositorio, pero no se acompana de la licencia original del modelo base; verificar compatibilidad antes de uso comercial.
- El soporte multimodal depende de que el motor de inferencia (llama.cpp, Ollama, LM Studio) cargue correctamente el fichero mmproj F16; no todos los clientes lo soportan.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bitcoinismoral/Qwen3.8-27B-GGUF
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B
- Distribucion NostrFace: https://nostrface.co/bitcoinismoral/Qwen3.8-27B-GGUF
- Clave publica Nostr del publicador: npub1wuwke0kt4mf6gd87uuggea5escs4q70lccghgm2jqjhphguvztlqt2zu24
