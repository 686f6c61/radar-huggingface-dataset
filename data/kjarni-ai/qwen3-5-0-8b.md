# kjarni-ai/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es un modelo de lenguaje de 0,8 mil millones de parametros desarrollado por Qwen (Alibaba Cloud), entrenado para chat, razonamiento, codigo y uso de herramientas. Esta ficha corresponde a la republicacion de kjarni-ai, que aloja los pesos originales sin modificar para ejecutarlos localmente con Kjarni, una libreria nativa que no requiere runtime de Python, servidor ni servicio en la nube.

El modelo destaca por su arquitectura hibrida, que combina atencion lineal Gated DeltaNet con atencion completa en una proporcion de tres a uno, lo que abarata el coste de contextos largos. Su ventana de contexto alcanza los 262.144 tokens y Qwen declara soporte para 201 idiomas y dialectos. Al ser el miembro mas pequeno de la familia Qwen3.5, esta pensado para respuestas cortas, reescritura y tareas sencillas sobre CPU.

La relevancia de esta publicacion concreta es de despliegue: incluye tanto los pesos safetensors completos (1,7 GB) como una cuantizacion Q4_K_M en GGUF (530 MB) de Unsloth, y ofrece enlaces de integracion para Python, Rust, C#, C++23 y Go. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal Gated DeltaNet y atencion completa (proporcion 3:1) |
| Parametros totales | 0,8 mil millones (segun la model card; el recuento de parametros de Hugging Face no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos completos en safetensors y cuantizacion Q4_K_M en GGUF (Unsloth) |
| Idiomas soportados | 201 idiomas y dialectos (segun Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Qwen3.5-0.8B emplea una arquitectura transformer hibrida en la que las capas alternan atencion lineal Gated DeltaNet con atencion completa en una proporcion de tres a uno. Este diseno reduce el coste computacional y de memoria de los contextos largos, permitiendo una ventana de 262.144 tokens en un modelo de solo 0,8 mil millones de parametros. La model card de Qwen indica que el modelo fue entrenado para chat, razonamiento, codigo y uso de herramientas.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada y se remiten a la model card original de Qwen. Esta republicacion de kjarni-ai no modifica nada: los pesos safetensors, la configuracion, el tokenizador y la plantilla de chat son identicos byte a byte a los de Qwen/Qwen3.5-0.8B en la revision `2fc06364715b967f1860aea9cf38778875588b17`. La cuantizacion Q4_K_M es la de Unsloth, copiada sin cambios.

## Capacidades

- Generacion de texto conversacional y chat multi-turno.
- Razonamiento paso a paso: el modelo puede pensar antes de responder mediante etiquetas think; Kjarni las desactiva por defecto y se activan con `--think`.
- Generacion de codigo y tareas de programacion.
- Uso de herramientas (tool calling / function calling), segun la model card de Qwen.
- Capacidades multilingues: 201 idiomas y dialectos declarados por Qwen.
- Procesamiento de contextos largos de hasta 262.144 tokens gracias a la atencion lineal Gated DeltaNet.
- Capacidades de vision (imagenes y video) en el modelo original de Qwen; la integracion de Kjarni solo ejecuta la parte de texto y no las soporta todavia.

## Casos de uso

- Respuestas cortas y reescritura de texto en local: el modelo esta disenado para respuestas breves y tareas simples, y con 530 MB en Q4_K_M puede ejecutarse en cualquier CPU sin GPU, lo que lo hace adecuado para aplicaciones de escritorio o utilidades embebidas.
- Asistentes de chat integrados en aplicaciones nativas: las integraciones oficiales en Python, Rust, C#, C++23 y Go permiten incorporar un chat local sin servidor ni runtime de Python en herramientas de escritorio, CLIs o extensiones.
- Clasificacion y extraccion de informacion sobre documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o expedientes completos en una sola pasada sin troceado agresivo.
- Generacion de codigo asistida en editores y pipelines: el soporte de tool calling y su huella reducida permiten integrarlo en flujos de autocompletado, generacion de tests o revision de cambios en entornos con recursos limitados.
- Procesamiento por lotes en servidores sin GPU: al ser rapido en CPU y admitir cuantizacion de 4 bits, es viable para tareas de resumen, etiquetado o normalizacion de texto a gran escala en maquinas modestas.
- Agentes sencillos con razonamiento multi-paso: el modo de pensamiento (etiquetas think) y el uso de herramientas permiten construir agentes ligeros para tareas acotadas, como consulta de APIs o ejecucion de comandos, con coste minimo.
- Traduccion y atencion multilingue: con 201 idiomas declarados, puede emplearse para traduccion de textos cortos, normalizacion de consultas o respuestas en el idioma del usuario en aplicaciones internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta republicacion remite a la model card de Qwen/Qwen3.5-0.8B para benchmarks y ajustes recomendados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB con pesos completos en safetensors; alrededor de 530 MB con la cuantizacion Q4_K_M en GGUF (cifras de tamano de pesos indicadas en la model card; no se dispone de mediciones de VRAM en ejecucion).
- GPU recomendadas: no se especifican modelos concretos; la model card indica que se puede ejecutar en GPU con `--gpu` o `device="gpu"`, y que en CPU es rapido en cualquier equipo.
- Cabe en GPU de consumo: si, dado el tamano de los pesos (1,7 GB completos, 530 MB en 4 bits), cualquier GPU de consumo con al menos 2-4 GB de memoria disponible es suficiente en teoria; no se dispone de pruebas publicadas con modelos concretos.
- Opciones de despliegue: Kjarni (libreria nativa con bindings para Python, Rust, C#, C++23 y Go), con soporte de pesos safetensors y GGUF; el modelo tambien puede usarse con las herramientas habituales de Qwen3.5 y GGUF, aunque la informacion proporcionada solo detalla Kjarni.
- Latencia y throughput estimados: no disponibles. La model card senala que la cuantizacion de 4 bits genera mas rapido en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B (kjarni-ai) | 0,8 B | 262.144 tokens | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-0.8B (original) | 0,8 B | 262.144 tokens | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-0.8B-GGUF | 0,8 B | 262.144 tokens | Apache 2.0 | Hugging Face (solo GGUF cuantizado) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de otros modelos de la misma categoria en la informacion proporcionada. La diferencia entre esta republicacion y el original de Qwen es unicamente el empaquetado y la integracion con Kjarni; frente a la version de Unsloth, esta incluye ademas los pesos safetensors completos y la configuracion original.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de 0,8 mil millones de parametros, su fiabilidad factual es limitada; la model card lo orienta a respuestas cortas, reescritura y tareas simples, no a razonamiento complejo.
- Capacidad reducida por tamano: con 0,8 B de parametros, el rendimiento en tareas exigentes de codigo, matematicas o razonamiento multi-paso sera inferior al de modelos mayores de la misma familia.
- Sin vision en Kjarni: el modelo original de Qwen procesa imagenes y video, pero la integracion de Kjarni solo ejecuta la parte de texto y no soporta esas modalidades todavia.
- Modo de pensamiento desactivado por defecto en Kjarni: las etiquetas think solo se activan con `--think`; si se espera razonamiento paso a paso hay que habilitarlo explicitamente.
- Idiomas: Qwen declara 201 idiomas, pero no se proporcionan evaluaciones por idioma; el rendimiento en idiomas distintos del ingles y el chino puede variar.
- Licencia: Apache 2.0 permite uso comercial con atribucion; se incluye el archivo LICENSE original de Qwen.
- Afiliacion: Kjarni y esta republicacion no estan afiliados ni respaldados por Qwen ni por Alibaba Cloud.
- Recuento de parametros no verificado: Hugging Face advierte que el recuento de parametros del modelo no esta verificado; las cifras de tamano proceden de la model card.
- Cambios frente al original: los pesos, configuracion, tokenizador y plantilla de chat son identicos byte a byte a los de Qwen/Qwen3.5-0.8B en la revision indicada; cualquier problema de calidad es atribuible al modelo base.

## Enlaces

- Hugging Face (esta republicacion): https://huggingface.co/kjarni-ai/Qwen3.5-0.8B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Guia de Kjarni: https://kjarni.ai/blog/local-llm-python-without-ollama/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
