# estrema/sn92-r2-h

## Resumen

estrema/sn92-r2-h es un modelo de lenguaje de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) publicado en Hugging Face por el usuario estrema. Se trata de un fine-tune del modelo base MachinePulseAI/karpo-decision-31B, y sus metadatos lo asocian explicitamente al ecosistema de Bittensor (subred 92, segun los tags `bittensor` y `sn92`) y a la libreria de entrenamiento Reax. El repositorio esta marcado como restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

El modelo emplea la arquitectura Gemma 4, segun el tag `gemma4`, lo que lo situa en la familia de transformers densos de Google con las innovaciones propias de esa generacion. El repo ocupa 62,6 GB en formato safetensors, coherente con pesos en precision de 16 bits para 31,3 mil millones de parametros. La licencia declarada es Apache 2.0, lo que en principio permite uso comercial, aunque la condicion de acceso restringido anade una capa de aceptacion de terminos que conviene revisar.

La relevancia de este modelo es acotada: con solo 6 descargas y 0 likes en el momento de la consulta, y sin model card publica con detalles de entrenamiento, benchmarks ni idiomas soportados, se trata de un artefacto de un pipeline de fine-tuning orientado a la subred 92 de Bittensor mas que de un modelo de proposito general listo para produccion. Es util para quien participe en ese ecosistema o quiera experimentar con un fine-tune de karpo-decision-31B, pero la informacion tecnica disponible es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer denso, segun tag `gemma4`) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el tamano de 62,6 GB sugiere fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4, una familia de transformers densos decoder-only. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, atencion (si usa atencion local/global alternada como generaciones previas de Gemma), vocabulario ni mecanismos de normalizacion especificos, mas alla de la etiqueta de arquitectura. Tampoco se detalla la longitud de contexto nativa.

El entrenamiento corresponde a un fine-tune sobre MachinePulseAI/karpo-decision-31B, y los tags indican el uso de Reax como framework de entrenamiento y su vinculacion con la subred 92 de Bittensor (`sn92`, `bittensor`). No hay informacion publica sobre el dataset de ajuste, el numero de tokens, la composicion de los datos, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva propia de un transformer denso de 31B; el nivel concreto de calidad no esta documentado.
- Razonamiento y codigo: no hay evidencia publicada de rendimiento en estas tareas para este fine-tune concreto.
- Tool calling / function calling: no disponible; no se documenta soporte explicito.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declaran idiomas en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; los tags no indican modalidades adicionales a texto.
- Herencia del modelo base: al ser un fine-tune de karpo-decision-31B, es razonable esperar capacidades similares a ese modelo, pero no se aporta documentacion que lo confirme.

## Casos de uso

- Experimentacion en la subred 92 de Bittensor: el modelo esta etiquetado con `sn92` y `bittensor`, por lo que su uso previsto parece ser la participacion o evaluacion dentro de ese ecosistema de mineros y validadores; se usaria como modelo candidato en el pipeline de esa subred.
- Investigacion sobre fine-tuning de modelos de 31B: sirve como ejemplo practico de un ajuste sobre karpo-decision-31B con la libreria Reax, util para estudiar configuraciones de entrenamiento y formatos de publicacion en safetensors.
- Evaluacion comparativa de fine-tunes: al compartir base con karpo-decision-31B, permite medir el efecto del ajuste sobre tareas concretas frente al modelo original, siempre que se disponga de un conjunto de evaluacion propio.
- Generacion de texto en entornos controlados: con licencia Apache 2.0 y acceso gated, puede desplegarse en infraestructura propia para tareas de generacion de texto donde el equipo acepte la ausencia de benchmarks publicos y valide el comportamiento con sus propios datos.
- Base para nuevos ajustes: al ser un checkpoint de 31B en safetensors, puede servir como punto de partida para fine-tunes adicionales (LoRA, QLoRA) en dominios especificos, reutilizando la infraestructura de entrenamiento existente.
- Pruebas de integracion de despliegue: util para validar pipelines de serving (vLLM, TGI) con un modelo de 31B antes de comprometerse con un modelo mayor o con requisitos de licencia mas estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, los 31,3B parametros ocupan aproximadamente 62,6 GB solo en pesos, por lo que se necesitan al menos 2 GPU de 48 GB o una de 80 GB para inferencia comoda con cache KV. En cuantizacion de 8 bits, en torno a 32-35 GB; en 4 bits, en torno a 18-20 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con 2x A6000 48 GB / 2x L40S 48 GB para precision completa.
- Consumer GPU: en fp16 no cabe en ninguna consumer actual. Con cuantizacion a 4 bits podria intentarse en una RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen ajustado y dependiendo del soporte de la arquitectura Gemma 4 en las herramientas de cuantizacion.
- Opciones de despliegue: vLLM y TGI para serving en precision completa o FP8; llama.cpp y Ollama si se generan cuantizaciones GGUF, lo cual no esta confirmado para esta arquitectura concreta. No hay informacion sobre compatibilidad verificada con ninguna de estas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| estrema/sn92-r2-h | 31,3B | no disponible | Apache 2.0 | Gated en HF, 6 descargas | Fine-tune de karpo-decision-31B, sin benchmarks |
| MachinePulseAI/karpo-decision-31B | ~31B (por nombre) | no disponible | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| Gemma 3 27B (referencia de familia) | 27B | 128K (segun generacion) | Gemma license | Publico | Familia de la que desciende la arquitectura; datos de contexto y licencia pueden diferir en Gemma 4 |

La comparacion con alternativas de la misma categoria es limitada porque no se dispone de datos de rendimiento del modelo ni de su base. Cualquier eleccion frente a otros modelos de ~30B deberia hacerse con evaluacion propia.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre datos de entrenamiento, evaluaciones, sesgos ni comportamiento esperado.
- Riesgo de alucinacion no caracterizado: sin benchmarks ni evaluaciones publicadas, no puede estimarse la fiabilidad en tareas factuales.
- Idiomas no declarados: no se especifica que lenguas soporta el fine-tune, por lo que el rendimiento en castellano es desconocido.
- Contexto desconocido: no se documenta la ventana de contexto efectiva tras el ajuste.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; conviene leer esos terminos antes de un uso comercial, aunque la licencia declarada sea Apache 2.0.
- Trazabilidad limitada: con 6 descargas y 0 likes, no hay comunidad que haya validado el checkpoint; el riesgo de pesos corruptos o configuraciones incompletas es mayor que en modelos ampliamente usados.
- Vinculacion a Bittensor: el modelo parece orientado a un caso de uso especifico de subred; su comportamiento fuera de ese contexto no esta garantizado.
- Sin garantias de soporte en herramientas: la compatibilidad con vLLM, llama.cpp u Ollama para la arquitectura Gemma 4 de este checkpoint no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/estrema/sn92-r2-h
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
