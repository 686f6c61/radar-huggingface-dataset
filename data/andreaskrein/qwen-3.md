# andreaskrein/qwen-3

## Resumen

`andreaskrein/qwen-3` es un artefacto derivado de Qwen3-4B, el modelo de lenguaje denso de 4.000 millones de parametros desarrollado por el equipo Qwen de Alibaba. En concreto, se trata de una traza TorchScript del modelo original, empaquetada para su uso dentro de Nuke, el software de composicion digital de Foundry, a traves del nodo Inference y del formato de catalogo Cattery. No es por tanto un modelo nuevo entrenado desde cero, sino un adaptador de despliegue que expone las capacidades del Qwen3-4B base dentro de un entorno de postproduccion audiovisual.

El repositorio tiene un tamano de 6,2 GB, coherente con los pesos en precision de 16 bits del modelo de 4B, y declara la licencia Apache 2.0 heredada del modelo original. La relevancia de esta ficha es doble: por un lado documenta un caso practico de integracion de un LLM open source en una herramienta de VFX; por otro, advierte de que las etiquetas del repo (`TorchScript`, `Nuke`, `Cattery`, `feature-extraction`) describen un artefacto de inferencia empaquetado, no un checkpoint estandar de Hugging Face Transformers.

Conviene subrayar que la model card es minima: una sola linea que remite a la documentacion de trazas TorchScript de Nuke. Cualquier dato sobre entrenamiento, benchmarks o composicion del dataset debe referenciarse al modelo base Qwen3-4B, no a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); artefacto empaquetado como traza TorchScript |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en este repositorio (el Qwen3-4B base soporta contexto largo nativo, pero la traza puede fijar una longitud concreta) |
| Tipos de cuantizacion | no disponible; el repo de 6,2 GB sugiere pesos en fp16/bf16 |
| Idiomas soportados | no disponible en este repositorio (heredados del modelo base Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | TorchScript (traza para Nuke/Cattery); no se distribuyen safetensors ni GGUF |
| Modelo base | Qwen/Qwen3-4B (relacion: adapter) |
| Pipeline declarado | feature-extraction |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer decoder-only denso de 4.000 millones de parametros, desarrollado por el equipo Qwen de Alibaba y publicado bajo Apache 2.0. Este repositorio no contiene un entrenamiento propio ni un fine-tuning: la etiqueta `base_model_relation: adapter` y la descripcion de la model card indican que se trata de una traza TorchScript del modelo, es decir, una captura del grafo de computacion con entradas de ejemplo, exportada para ejecutarse sin dependencia del codigo Python original.

La traza se genera siguiendo la guia de creacion de ficheros de catalogo de Nuke 14.0 y se consume a traves del nodo Inference de Nuke. Esto implica que el grafo queda fijado en el momento de la exportacion: las formas de tensor, la longitud de secuencia y el esquema de tokenizacion quedan determinados por la traza, lo que limita la flexibilidad respecto al checkpoint original. No hay informacion publica sobre el proceso de exportacion, la version exacta de PyTorch empleada ni las entradas de ejemplo usadas para trazar.

Al no existir entrenamiento adicional en este repositorio, no procede hablar de RLHF, DPO ni composicion de dataset: esos detalles pertenecen a la model card de Qwen3-4B y no se reproducen aqui por no estar incluidos en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del Qwen3-4B base, incluyendo modo de razonamiento con etiquetas think en el modelo original (no confirmado en la traza).
- Procesamiento de lenguaje natural dentro de Nuke: el caso de uso declarado es la inferencia integrada en el flujo de composicion, no el servicio generico de chat.
- Extraccion de caracteristicas: el pipeline declarado es `feature-extraction`, lo que sugiere que la traza puede emplearse para obtener representaciones internas ademas de texto generado.
- Integracion en pipelines de VFX: el nodo Inference de Nuke permite encadenar el modelo con otras operaciones del comp.
- Tool calling / function calling: no disponible en este artefacto; depende de si la traza expone el formato de chat del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad empaquetada; el grafo trazado fija una unica pasada de inferencia.
- Capacidades multilingues: no disponibles en este repositorio; deben consultarse en la model card de Qwen3-4B.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en este artefacto.

## Casos de uso

- Asistencia en composicion digital dentro de Nuke: el modelo se carga mediante el nodo Inference y puede emplearse para generar descripciones, sugerencias de parametros o texto auxiliar directamente en el grafo de nodos, sin salir de la aplicacion.
- Generacion de subtitulos y metadatos en postproduccion: al estar integrado en Nuke, permite producir texto asociado a planos (descripciones de shot, notas de continuidad) dentro del mismo entorno donde se monta la secuencia.
- Extraccion de caracteristicas para busqueda de planos: el pipeline `feature-extraction` habilita usar las representaciones internas del modelo para indexar o comparar contenido textual asociado a clips.
- Prototipado de herramientas de estudio: un equipo de VFX puede validar flujos con LLM en Nuke antes de invertir en infraestructura de servidores de inferencia dedicados, gracias a que la traza se ejecuta localmente.
- Documentacion automatica de comps: generar resumenes o comentarios de nodos y grupos a partir de descripciones textuales, aprovechando que el modelo vive dentro del propio proyecto de Nuke.
- Educacion y demostraciones: al ser un artefacto pequeno (6,2 GB) y con licencia permisiva, sirve para mostrar como se integra un LLM open source en una herramienta de DCC (digital content creation) en charlas y talleres.
- Pruebas de concepto de asistentes creativos: generar variaciones de texto para briefs, guiones o descripciones de estilo dentro del pipeline de postproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas y los benchmarks del modelo base Qwen3-4B no se reproducen aqui por no formar parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en fp16 para los 4.000 millones de parametros, mas el overhead del runtime de Nuke y de la traza TorchScript.
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM para trabajar con margen (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); en el segmento profesional, A4000, A5000, A6000, L4, L40S, A100 y H100.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en tarjetas de 8 GB puede requerir cuantizacion adicional, no incluida en este repositorio.
- Opciones de despliegue: el artefacto esta pensado para el nodo Inference de Nuke mediante el formato Cattery; no se distribuyen pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables directamente a este repo (si lo serian al Qwen3-4B original).
- Latencia y throughput estimados: no disponibles. Dependen de la GPU, de la longitud de secuencia fijada en la traza y del resto de la carga del proyecto de Nuke.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andreaskrein/qwen-3 (este repo) | 4B (Qwen3-4B) | no disponible en la traza | TorchScript para Nuke | Apache 2.0 | Hugging Face, 26 descargas |
| Qwen/Qwen3-4B | 4B | contexto largo nativo del modelo base | safetensors | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3B | 128k tokens (modelo base) | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, ecosistema amplio |
| Phi-3.5-mini Instruct | 3,8B | 128k tokens (modelo base) | safetensors, GGUF | MIT | Hugging Face, ecosistema amplio |

La comparativa relevante no es de rendimiento sino de formato: este repositorio es un artefacto de integracion especifico de Nuke, mientras que los otros tres son checkpoints estandar consumibles por frameworks de inferencia genericos.

## Limitaciones y advertencias

- La model card es practicamente vacia: no documenta el proceso de trazado, las entradas de ejemplo, la version de PyTorch ni la longitud de secuencia fijada.
- Al ser una traza TorchScript, el grafo es estatico: no admite cambios de forma, de longitud de contexto ni de esquema de tokenizacion sin reexportar.
- El pipeline declarado (`feature-extraction`) no coincide necesariamente con el uso esperado (generacion de texto); conviene verificar el comportamiento real antes de integrarlo en produccion.
- No se distribuyen pesos en safetensors ni GGUF, lo que impide su uso con vLLM, llama.cpp, Ollama o TGI y limita la portabilidad fuera de Nuke.
- Riesgo de alucinacion: inherente al modelo base Qwen3-4B; no hay evaluaciones especificas en este repositorio.
- Sesgos conocidos: no documentados en este repositorio; deben consultarse en la model card de Qwen3-4B.
- Limitaciones de idioma: no declaradas; la ausencia de la lista de idiomas en el repo impide confirmar el soporte multilingue real de la traza.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones de uso de Nuke y de Cattery impuestas por Foundry, que son independientes de la licencia del modelo.
- Repositorio con 26 descargas y 0 likes: sin validacion comunitaria, sin issues publicos y sin garantias de mantenimiento.
- La fecha de creacion (2026-10-14) y de actualizacion (2026-12-01) son posteriores a la publicacion de Qwen3; conviene verificar que la traza corresponde a una version estable del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andreaskrein/qwen-3
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Guia de creacion de ficheros de catalogo de Nuke 14.0 (Cattery): https://learn.foundry.com/nuke/developers/14.0/catfilecreationreferenceguide/introduction.html
- Documentacion del nodo Inference de Nuke: https://learn.foundry.com/nuke/content/reference_guide/air_nodes/inference.html
