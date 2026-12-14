# mobilint/Qwen3-VL-2B-Instruct-static-256x256-Batch16-aries-rb

## Resumen

Qwen3-VL-2B-Instruct static 256x256 Batch16 para ARIES-RB es un artefacto de despliegue publicado por Mobilint que empaqueta el modelo multimodal Qwen3-VL-2B-Instruct de Alibaba Qwen para su ejecucion sobre aceleradores NPU ARIES-RB. No se trata de un modelo nuevo ni de un reentrenamiento: es una compilacion estatica del modelo base con el encoder de vision fijado a una unica imagen de 256x256 y el decodificador de texto compilado para un tamano de lote de 16. El objetivo es ofrecer inferencia image-text-to-text de baja latencia sobre hardware NPU con un grafo estatico, sacrificando flexibilidad de entrada a cambio de previsibilidad en el despliegue.

El modelo base Qwen3-VL-2B-Instruct es un transformer multimodal de aproximadamente 2.000 millones de parametros que procesa imagenes y texto para tareas de descripcion, respuesta a preguntas visuales y conversacion. Este paquete concreto expone 311.164.928 parametros en sus pesos segun los metadatos del Hub, lo que refleja la parte efectivamente empaquetada en los ficheros MXQ compilados y no el total del modelo original. El repositorio ocupa 3,5 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es acotada pero clara: sirve para quien necesite desplegar un VLM pequeno sobre NPUs ARIES-RB con un layout de prompt estricto y lotes fijos. No es un modelo para uso general en GPU ni para prototipado rapido, ya que exige hardware Mobilint, runtime especifico y un formato de entrada muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) compilado en grafo estatico para NPU; encoder de vision fijo y decodificador de texto split-static |
| Parametros totales | 311.164.928 (pesos empaquetados en el Hub); modelo base Qwen3-VL-2B-Instruct de ~2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint); sin detalle de bits en la model card |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y MXQ compilado (custom_code, mobilint-qwen3_vl) |

## Arquitectura y entrenamiento

El paquete hereda la arquitectura del Qwen3-VL-2B-Instruct original: un transformer multimodal con encoder de vision y decodificador de lenguaje, con atencion y RoPE adaptados a la modalidad visual (M-RoPE). Sobre esa base, Mobilint aplica una compilacion estatica: el encoder de vision acepta exactamente una imagen de 256x256 por prompt y el decodificador de texto se compila para lote 16 con un layout de posiciones de imagen fijado en el grafo. El decodificador usa un layout split DeepStack y modo de nucleo automatico; el MXQ de vision soporta varios modos de nucleo y por defecto usa `multi` para maximizar throughput.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card tampoco documenta innovaciones de decodificacion especulativa ni atencion lineal propias de este artefacto. La unica innovacion tecnica documentada es la compilacion estatica con posiciones de imagen precalculadas: el placeholder de imagen ocupa 64 tokens a partir del offset 4 del prompt procesado, valores expuestos en `config.json` como `static_image_token_offset` y `static_image_token_length`. Esto obliga a que el prompt siga exactamente la plantilla de chat con la imagen primero y el texto despues; anadir un mensaje de sistema o texto antes de la imagen desplaza la posicion y produce resultados incorrectos.

## Capacidades

- Generacion de texto e image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal de un solo turno de imagen.
- Procesamiento de una unica imagen de 256x256 por prompt; no admite video ni multiples imagenes en el mismo prompt.
- Batching de hasta 16 peticiones independientes de una imagen cada una gracias al decodificador compilado para lote 16.
- Generacion determinista validada en modo greedy (do_sample=False) en las pruebas del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y etiquetado visual por lotes: con lote fijo de 16 y encoder de 256x256, encaja en pipelines que procesan thumbnails o imagenes redimensionadas en cadena, por ejemplo moderacion de contenido o categorizacion de catalogo, donde el throughput agregado importa mas que la resolucion.
- Descripcion automatica de imagenes en entornos edge con NPU: el despliegue sobre ARIES-RB permite generar pies de foto o alt-text en dispositivos sin GPU dedicada, usando el modelo con la plantilla de chat estandar.
- Respuesta a preguntas visuales en kioscos o terminales: un unico prompt imagen-primero es suficiente para consultas del tipo "que muestra esta imagen", adecuado para interfaces de atencion presencial con latencia predecible.
- Verificacion visual en control de calidad industrial: imagenes de 256x256 de piezas o etiquetas pueden evaluarse en lotes de 16 sobre NPU, integrando el resultado en un sistema de reglas externo.
- Extraccion de informacion de documentos escaneados a baja resolucion: para formularios simples o tickets donde el texto es legible tras redimensionar, el modelo puede responder preguntas concretas sobre el contenido.
- Servicio compatible con OpenAI sobre vllm-mblt: la integracion con el servidor HTTP compatible permite exponer el modelo como endpoint image-text-to-text en una infraestructura NPU existente, con las restricciones de layout documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validacion funcional: 16 generaciones greedy por lote coincidieron token a token con generaciones individuales en cuatro pares imagen/prompt repetidos a lo largo del lote, probado con `transformers-mblt` 0.7.1 sobre una NPU ARIES. El autor indica explicitamente que estas pruebas no establecen precision sobre ningun benchmark ni validan layouts de prompt arbitrarios.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint ARIES-RB con runtime compatible; no se documenta ejecucion en GPU convencional.
- Software: `transformers-mblt>=0.7.1` y `transformers>=4.57.0`; para servicio con vLLM se requiere una version de vllm-mblt que incluya el PR #62.
- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta sobre memoria de la NPU. Tamano del repositorio: 3,5 GB.
- GPU recomendadas: no disponible; el artefacto esta compilado para NPU ARIES-RB.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers-mblt` (via `AutoModelForImageTextToText` con `trust_remote_code=True`) y vllm-mblt (API offline y servidor HTTP compatible con OpenAI).
- Latencia y throughput: no disponibles; la model card senala que el modo de nucleo `multi` prioriza throughput y que latencia de imagen unica y throughput agregado pueden favorecer modos de nucleo distintos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-2B-Instruct-static-256x256-Batch16-aries-rb | 311.164.928 empaquetados (~2B base) | no disponible | imagen 256x256 + texto, lote 16 | apache-2.0 | solo NPU ARIES-RB |
| Qwen/Qwen3-VL-2B-Instruct (base) | ~2B | no disponible | imagen + texto, resolucion y lote flexibles | apache-2.0 | GPU/CPU via transformers |
| Otros VLM pequenos (p. ej. variantes de 2B de la familia Qwen-VL) | ~2B | no disponible | imagen + texto | variable | GPU/CPU |

La diferencia clave frente al modelo base no es de capacidad sino de despliegue: el artefacto de Mobilint fija resolucion, lote y layout de prompt para ganar previsibilidad en NPU, mientras que el modelo original ofrece flexibilidad de entrada a costa de no estar compilado para ese hardware.

## Limitaciones y advertencias

- Una sola imagen de 256x256 por prompt; no admite video ni multiples imagenes.
- El layout de prompt es estricto: la imagen debe ir primero, con el placeholder de 64 tokens en el offset 4. Un mensaje de sistema o texto previo a la imagen desplaza la posicion y produce resultados incorrectos.
- La ruta `transformers-mblt` no valida automaticamente la posicion compilada; la responsabilidad recae en quien integra.
- Solo ingles segun los metadatos del Hub.
- Requiere hardware Mobilint ARIES-RB y runtime propietario; no es portable a GPU sin usar el modelo base.
- La validacion publicada es funcional y limitada (cuatro pares imagen/prompt, modo greedy); no hay evidencia de precision en benchmarks.
- Riesgo de alucinacion inherente a un VLM de ~2B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue practico queda condicionado por el runtime y el hardware de Mobilint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-2B-Instruct-static-256x256-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- PR de vllm-mblt requerido: https://github.com/mobilint/vllm-mblt/pull/62
