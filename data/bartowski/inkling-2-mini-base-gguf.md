# bartowski/Inkling-2-Mini-Base-GGUF

## Resumen

Inkling-2-Mini-Base es un modelo base multimodal (texto e imagen) de tipo transformer con mezcla de expertos dispersa (MoE), desarrollado por Thinking Machines Lab dentro de la familia Inkling 2 Mini. Se publica como checkpoint crudo, sin ningun tipo de post-entrenamiento (ni instruccion, ni RLHF, ni DPO), con el objetivo declarado de servir como base para investigacion y ajuste fino, incluyendo entrenamiento de persona y trabajos de interpretabilidad. El dato real de parametros en safetensors es de 26.070.385.152 (aproximadamente 26 mil millones), lo que lo situa en la gama media-alta de modelos abiertos.

Esta ficha cubre concretamente la version cuantizada en GGUF publicada por bartowski, que permite ejecutar el modelo en llama.cpp y herramientas compatibles sin necesidad de GPU de gran memoria. La relevancia practica es doble: por un lado, ofrece un checkpoint multimodal MoE con licencia Apache 2.0, algo poco frecuente en esta categoria; por otro, la disponibilidad de cuantizaciones desde Q2_K hasta bf16 facilita su despliegue en hardware de consumo y su evaluacion rapida por parte de desarrolladores e investigadores.

Conviene subrayar que, al tratarse de un modelo base sin alineacion, no esta pensado para uso directo en produccion conversacional: responde como continuador de texto y requiere ajuste fino o tecnicas de prompting especificas para tareas de instrucciones. La informacion publica disponible sobre contexto, idiomas y datos de entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos dispersa (MoE), multimodal texto-imagen |
| Parametros totales | 26.070.385.152 (aprox. 26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, IQ4_NL, Q4_1, IQ4_XS, Q4_0, Q3_K_L, IQ3_M, Q3_K_M, IQ3_XS, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp, release b13119) |
| Tamano del repo | 440,1 GB (incluye todas las cuantizaciones) |
| Cuantizacion imatrix | Si |
| Decodificacion especulativa | No |
| Modelo base | thinkingmachines/Inkling-2-Mini-Base |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos dispersa que procesa entradas de texto e imagen. La naturaleza MoE implica que, aunque el checkpoint contiene unos 26B parametros totales, solo una fraccion de los expertos se activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El autor de la cuantizacion no desglosa el numero de expertos, el numero de parametros activos ni la dimension de las capas, por lo que esos detalles no estan disponibles en la informacion consultada.

Se trata de un checkpoint preentrenado sin post-entrenamiento: no ha pasado por RLHF, DPO ni ajuste de instrucciones. La model card original lo describe como material para investigacion y fine-tuning, en particular para entrenamiento de persona y estudios de interpretabilidad. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como decodificacion especulativa (de hecho, se indica explicitamente que no la soporta). La cuantizacion se realizo con llama.cpp (release b13119) aplicando una matriz de importancia (imatrix), lo que mejora la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto autoregresiva como modelo base, sin alineacion conversacional.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), requiriendo el fichero mmproj para la torre visual.
- Ajuste fino y entrenamiento de persona sobre el checkpoint crudo.
- Trabajo de interpretabilidad sobre un modelo MoE multimodal.
- Capacidades multilingues: no disponibles en la informacion consultada.
- Tool calling / function calling: no disponible (no es un modelo post-entrenado para ello).
- Razonamiento multi-paso orientado a agentes: no disponible como capacidad nativa.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en interpretabilidad de MoE multimodales: el checkpoint crudo permite analizar el enrutamiento de expertos y las representaciones internas sin la interferencia de capas de alineacion, lo que es adecuado para estudios academicos.
- Entrenamiento de persona (persona training): al ser un modelo base, se puede ajustar con datasets propios para obtener un asistente con estilo o dominio especifico, aprovechando que la licencia Apache 2.0 no impone restricciones de uso comercial.
- Fine-tuning multimodal para dominios verticales: por ejemplo, clasificacion o descripcion de imagenes tecnicas (radiologia, inspeccion industrial) partiendo de un modelo que ya integra texto e imagen.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de veinte variantes GGUF permite medir el impacto de la precision en tareas concretas y elegir el punto de equilibrio entre tamano y calidad.
- Despliegue en hardware de consumo para prototipado: con Q4_K_M (18,31 GB) cabe en GPUs de 24 GB y permite experimentar con un MoE de 26B en estaciones de trabajo locales.
- Generacion de datos sinteticos y aumentacion de corpus: un modelo base puede emplearse para continuar textos o generar variaciones sobre corpus existentes antes de un ajuste supervisado.
- Base para pipelines de investigacion en llama.cpp: integracion en entornos de experimentacion con llama.cpp u Ollama para pruebas de inferencia local sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: bf16 ~52,23 GB; Q8_0 ~27,82 GB; Q6_K ~24,70 GB; Q5_K_M ~20,62 GB; Q4_K_M ~18,31 GB; IQ4_XS ~15,09 GB; Q3_K_M ~14,03 GB; Q2_K ~12,25 GB.
- Para bf16 y Q8_0 se recomienda A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Q6_K y Q5_K_M encajan en una RTX 4090 (24 GB) o A6000 (48 GB) con margen variable.
- Q4_K_M (18,31 GB) cabe en RTX 4090 (24 GB) y en GPUs de 24 GB en general; IQ4_XS y Q3_K_M caben en GPUs de 16 GB.
- Q2_K (12,25 GB) puede ejecutarse en GPUs de 12-16 GB, con perdida de calidad notable.
- Despliegue: llama.cpp (release b13119 o superior), Ollama y cualquier runtime compatible con GGUF; para la parte visual es necesario cargar el fichero mmproj.
- vLLM y TGI no estan confirmados para este checkpoint GGUF en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Base (esta ficha) | 26B (MoE) | no disponible | Apache 2.0 | GGUF | Base multimodal sin post-entrenamiento |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion consultada |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria sin inventar datos.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o inapropiadas en uso conversacional directo.
- Riesgo elevado de alucinacion y de contenido no filtrado, al no haber pasado por RLHF ni por filtros de seguridad.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que no se pueden caracterizar los sesgos.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo con garantias.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de post-entrenamiento hace imprescindible un ajuste y una evaluacion propios antes de produccion.
- El repo completo ocupa 440,1 GB; conviene descargar solo la cuantizacion necesaria mediante la CLI de Hugging Face.
- La parte visual requiere el fichero mmproj; sin el, el modelo funciona solo con texto.
- No soporta decodificacion especulativa, lo que limita las optimizaciones de latencia disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Inkling-2-Mini-Base-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13119: https://github.com/ggml-org/llama.cpp/releases/tag/b13119
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
