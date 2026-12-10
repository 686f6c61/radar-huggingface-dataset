# draven123/sn92-gen-r2-k2

## Resumen

sn92-gen-r2-k2 es un modelo multimodal de tipo image-text-to-text publicado por el usuario draven123 en Hugging Face, con un total de 31.273.088.876 parametros en pesos safetensors y un tamano de repositorio de 62,6 GB, lo que corresponde a pesos en precision de 16 bits. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en la plataforma. Su pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto.

El modelo se presenta como un derivado o ajuste del checkpoint MachinePulseAI/karpo-decision-31B, segun el campo de modelo base de la model card. Los tags incluyen referencias a "gemma4" y a "reax", ademas de "bittensor-sn92", lo que sugiere que el modelo esta vinculado al subred 92 de la red Bittensor, un contexto de mineria y evaluacion descentralizada de modelos. No obstante, la informacion publica disponible no detalla el proceso de entrenamiento, la composicion del dataset ni las tecnicas de alineacion aplicadas.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de 31 000 millones de parametros con capacidad multimodal, publicado con muy poca documentacion y solo 13 descargas en el momento de la consulta. Resulta util para quienes siguen el ecosistema Bittensor y los modelos derivados de la familia Gemma, pero la ausencia de especificaciones tecnicas publicadas obliga a tratar cualquier dato no confirmado como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag "gemma4" sugiere familia Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16 por el tamano de 62,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo mas alla del tag "gemma4", que apunta a la familia Gemma de Google, y del pipeline image-text-to-text, que implica un codificador visual acoplado a un decoder de lenguaje. El numero de parametros (31 273 millones) y el tamano del repositorio (62,6 GB) son coherentes con un transformer denso en precision de 16 bits, sin que se pueda confirmar si incorpora componentes de mezcla de expertos.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato de procedencia es el modelo base declarado, MachinePulseAI/karpo-decision-31B, del que este checkpoint seria un ajuste o derivado; no se detalla el metodo de ajuste ni el objetivo del mismo.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline declarado image-text-to-text.
- Conversacion multi-turno, segun el tag "conversational".
- Compatibilidad con endpoints, segun el tag "endpoints_compatible", lo que facilita su despliegue mediante la infraestructura de inferencia de Hugging Face.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o modo thinking: no disponibles en la informacion publicada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en entornos de investigacion: el modelo puede recibir una imagen junto con una instruccion de texto y generar una descripcion o respuesta, lo que permite prototipar tareas de vision-lenguaje sin depender de APIs externas.
- Evaluacion en el contexto de Bittensor subred 92: el tag "bittensor-sn92" indica que el modelo esta pensado para participar en los mecanismos de mineria y validacion de esa subred, por lo que su uso principal seria la generacion de respuestas evaluadas por validadores.
- Experimentacion con modelos derivados de Gemma de 31 000 millones de parametros: util para investigadores que quieran comparar el comportamiento de un ajuste comunitario frente al modelo base MachinePulseAI/karpo-decision-31B.
- Prototipado de asistentes conversacionales multimodales: el tag "conversational" y el pipeline image-text-to-text permiten construir demos de chat que acepten capturas de pantalla o fotos como entrada.
- Integracion via endpoints de Hugging Face: el tag "endpoints_compatible" facilita desplegar el modelo como servicio gestionado para pruebas de concepto sin infraestructura propia.
- Fine-tuning posterior sobre dominios especificos: al publicarse en safetensors y con licencia Apache 2.0, el checkpoint puede servir como punto de partida para ajustes supervisados en tareas concretas, siempre que se acepten las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para los pesos, mas el espacio de activaciones y cache KV, lo que en la practica exige al menos 80 GB de VRAM para inferencia comoda.
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2 x A100 40 GB con tensor parallelism).
- Cuantizacion a 8 bits: reduce los pesos a unos 31 GB, lo que permite ejecucion en una unica A100 40 GB o en dos RTX 4090 de 24 GB.
- Cuantizacion a 4 bits: reduce los pesos a unos 16 GB, lo que hace viable la inferencia en una RTX 4090 o RTX 3090 de 24 GB, con perdida de calidad no cuantificada.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving de alto rendimiento, llama.cpp u Ollama para cuantizaciones GGUF si se generan a partir de los safetensors. No se confirma soporte oficial en ninguna de estas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| draven123/sn92-gen-r2-k2 | 31,27 B | no disponible | imagen-texto a texto | Apache 2.0 | gated en Hugging Face |
| MachinePulseAI/karpo-decision-31B (modelo base) | ~31 B (presumible) | no disponible | no disponible | no disponible | no disponible |
| Gemma 2 27B (referencia de familia) | 27 B | 8 192 tokens | texto | Gemma license | publico |
| Qwen2.5-VL 32B (referencia multimodal) | ~32 B | 128 000 tokens | imagen-texto a texto | Apache 2.0 | publico |

La comparativa con Gemma 2 27B y Qwen2.5-VL 32B se ofrece solo como referencia de categoria por tamano y modalidad; no se dispone de datos de rendimiento de sn92-gen-r2-k2 que permitan una comparacion cuantitativa. El modelo base MachinePulseAI/karpo-decision-31B no cuenta con especificaciones publicas verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia casi total de documentacion tecnica: no se publican arquitectura detallada, contexto, idiomas, datos de entrenamiento ni resultados de evaluacion, lo que impide valorar su calidad de forma rigurosa.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a cualquier evaluacion.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks ni evaluaciones publicadas, no es posible estimar la tasa de errores facticos.
- Sesgos desconocidos: la composicion del dataset de entrenamiento y ajuste no se detalla, por lo que no se pueden identificar sesgos de genero, idioma o dominio.
- Procedencia y trazabilidad limitadas: el autor es un usuario individual y el modelo esta vinculado a un contexto de subred de Bittensor, lo que no garantiza los mismos controles de calidad que un lanzamiento corporativo.
- Uso comercial: la licencia Apache 2.0 lo permite en principio, pero las condiciones adicionales de acceso gated deben revisarse antes de un despliegue en produccion.
- Idoneidad para produccion no demostrada: con 13 descargas y sin evaluaciones independientes, no se recomienda su uso en sistemas criticos sin una validacion propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/draven123/sn92-gen-r2-k2
- Modelo base declarado: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Red Bittensor (contexto del tag bittensor-sn92): https://bittensor.com
- Documentacion de transformers: https://huggingface.co/docs/transformers
