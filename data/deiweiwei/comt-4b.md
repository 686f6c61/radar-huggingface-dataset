# Deiweiwei/CoMT-4B

## Resumen

CoMT-4B es un modelo multimodal de tipo image-text-to-text desarrollado por Deiweiwei (Bomin Wei y colaboradores), construido como un ajuste fino del modelo base Qwen/Qwen3-VL-4B-Instruct. Su propuesta central es el "Chain-of-Multimodal-Thought" (CoMT), un paradigma de razonamiento que intercala texto y tokens latentes visuales en lugar de limitarse a razonar solo en lenguaje natural. El modelo genera tokens de instancia, globales y de profundidad que se alinean con los espacios de representacion de SAM3, DINOv2 y Depth Anything V2, y las cabezas de grounding que decodifican esos tokens se distribuyen en el directorio `heads/` del repositorio.

El modelo resuelve el problema de que los modelos vision-language convencionales comprimen toda la informacion visual en el prompt inicial y razonan unicamente mediante texto, lo que limita tareas que requieren localizacion espacial precisa, segmentacion o comprension de profundidad. Al emitir tokens latentes alineados con modelos especializados de vision, CoMT-4B puede razonar de forma intercalada sobre regiones concretas, objetos globales y estructura tridimensional de la escena.

Con 4.826.771.968 parametros totales y un tamano de repositorio de 9,8 GB, es un modelo de escala media disenado para investigacion en razonamiento multimodal. Esta asociado al preprint arXiv:2612.04778 y se publica bajo licencia Apache 2.0, lo que facilita su uso y modificacion. Su relevancia actual reside en explorar el razonamiento latente multimodal como alternativa al razonamiento puramente textual en modelos de vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3-VL; arquitectura `qwen3_vl` en transformers |
| Parametros totales | 4.826.771.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CoMT-4B parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal que procesa entradas de imagen y texto. Sobre esa base, el ajuste introduce un mecanismo de razonamiento intercalado que emite tres tipos de tokens latentes: tokens de instancia (alineados con SAM3 para segmentacion y localizacion de objetos), tokens globales (alineados con DINOv2 para representacion semantica global de la imagen) y tokens de profundidad (alineados con Depth Anything V2 para estructura tridimensional). Estos tokens se decodifican mediante cabezas de grounding separadas incluidas en el directorio `heads/` del repositorio.

La innovacion principal es el esquema Chain-of-Multimodal-Thought, que permite al modelo alternar entre razonamiento textual y razonamiento latente visual dentro de una misma secuencia generativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Razonamiento multimodal intercalado: genera texto y tokens latentes visuales de forma alternada dentro de la misma respuesta.
- Localizacion y segmentacion de instancias: emite tokens de instancia alineados con SAM3, decodificables mediante las cabezas de grounding.
- Comprension semantica global de la imagen: tokens globales alineados con DINOv2.
- Estimacion de profundidad: tokens de profundidad alineados con Depth Anything V2.
- Generacion de texto conversacional: heredada del modelo base Qwen3-VL-4B-Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base Qwen3-VL lo soporta, pero no se confirma en este ajuste).
- Capacidades de agente y razonamiento multi-paso: parcialmente, mediante el esquema de razonamiento intercalado, aunque no se documenta explicitamente un modo agente.
- Capacidades multilingues: no disponible.
- Capacidades especiales: razonamiento latente visual con tokens de instancia, globales y de profundidad.

## Casos de uso

- Investigacion en razonamiento multimodal latente: el modelo sirve como banco de pruebas para estudiar como el razonamiento intercalado texto-latente afecta al rendimiento en tareas visuales complejas, comparandolo con el razonamiento puramente textual del modelo base.
- Segmentacion guiada por lenguaje: dado un prompt textual que describa un objeto, el modelo emite tokens de instancia que, decodificados con las cabezas de grounding, permiten obtener mascaras de segmentacion sin un pipeline externo de deteccion.
- Analisis de escenas con profundidad: en robotica o conduccion asistida, los tokens de profundidad permiten estimar la estructura tridimensional de la escena mientras el modelo razona sobre ella en texto.
- Anotacion automatica de datasets visuales: el modelo puede generar descripciones, localizaciones y mapas de profundidad de forma conjunta, acelerando el etiquetado de imagenes para entrenamiento de otros sistemas.
- Asistencia en inspeccion visual industrial: combinando tokens globales (deteccion semantica de anomalias) e tokens de instancia (localizacion precisa del defecto) sobre imagenes de linea de produccion.
- Prototipado de asistentes visuales conversacionales: al heredar la naturaleza conversacional de Qwen3-VL, puede integrarse en interfaces de chat que ademas devuelvan informacion espacial estructurada.
- Evaluacion comparativa de alineamiento con modelos de vision: util para investigar como se comporta un LLM al razonar en el espacio latente de SAM3, DINOv2 y Depth Anything V2 frente a describir esos mismos conceptos en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.826 millones de parametros en safetensors (probablemente bf16/fp16), se requieren aproximadamente 9,7 GB solo para los pesos. Sumando cabezas de grounding, cache KV y overhead de activaciones, se estima un minimo de 12-16 GB de VRAM en precision completa.
- En cuantizacion de 8 bits: aproximadamente 5-6 GB de pesos, con un total estimado de 8-10 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 2,5-3 GB de pesos, con un total estimado de 5-7 GB de VRAM (aunque no se confirma que existan pesos cuantizados publicados).
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) para precision completa o 8 bits; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o GPUs con 16 GB o mas en cuantizacion, siempre que se generen los pesos cuantizados.
- Opciones de despliegue: transformers (libreria indicada en la model card), con posible uso de vLLM o TGI si se anade soporte para la arquitectura `qwen3_vl` y las cabezas de grounding. llama.cpp/Ollama requeririan conversion a GGUF no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoMT-4B | 4.826 M | no disponible | Razonamiento multimodal intercalado con tokens latentes (SAM3, DINOv2, Depth Anything V2) | Apache 2.0 | Hugging Face (Deiweiwei/CoMT-4B) |
| Qwen3-VL-4B-Instruct | ~4.000 M (no confirmado) | no disponible | Vision-language conversacional estandar | Apache 2.0 (segun modelo base) | Hugging Face (Qwen) |
| Modelos VLM de ~4B de la familia Qwen2.5-VL | ~3.000-4.000 M (no confirmado) | no disponible | Vision-language con grounding y video | Apache 2.0 (segun variante) | Hugging Face (Qwen) |

La comparativa detallada de rendimiento no esta disponible, ya que no se han publicado resultados de benchmarks para CoMT-4B en la informacion proporcionada. La diferencia principal frente a los VLM convencionales es el mecanismo de razonamiento latente intercalado, que no esta presente en el modelo base ni en las alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint asociado a un preprint, con solo 33 descargas y 0 likes en el momento de la ficha, lo que sugiere poca validacion externa y escasa comunidad.
- Dependencia de cabezas externas: las cabezas de grounding en `heads/` son necesarias para decodificar los tokens de instancia, globales y profundidad; sin ellas, la salida latente no es interpretable.
- Alineamiento con SAM3, DINOv2 y Depth Anything V2: el modelo depende de la calidad y las limitaciones de esos modelos de referencia para las tareas de segmentacion y profundidad.
- Riesgo de alucinacion: al heredar la generacion de texto de Qwen3-VL, mantiene el riesgo de alucinacion en descripciones y razonamientos, que puede amplificarse al mezclar texto y latentes.
- Idiomas soportados no documentados: no se especifica que lenguas cubre el ajuste, por lo que el comportamiento multilingue es incierto.
- Longitud de contexto no documentada: no se indica la ventana de contexto del ajuste, un dato critico para produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de SAM3, DINOv2 y Depth Anything V2 si se redistribuyen las cabezas o se usan sus pesos derivados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- Fecha de creacion futura (2026-12-04): la ficha refleja los metadatos del repositorio tal como se publicaron; verificar la vigencia de los enlaces.
- No se documenta soporte de tool calling, agentes ni cuantizaciones oficiales, lo que limita su despliegue directo en produccion sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deiweiwei/CoMT-4B
- Paper (arXiv): https://huggingface.co/papers/2612.04778
- Codigo en GitHub: https://github.com/David-BominWei/CoMT
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
