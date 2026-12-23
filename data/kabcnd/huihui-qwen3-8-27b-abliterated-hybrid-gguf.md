# kabcnd/Huihui-Qwen3.8-27B-Abliterated-Hybrid-GGUF

## Resumen

Huihui-Qwen3.8-27B-Abliterated-Hybrid-GGUF es una cuantizacion en formato GGUF de un modelo derivado de la familia Qwen3.8 de 27B, publicado por el usuario kabcnd. El modelo parte de `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una variante "abliterated" (con las direcciones de rechazo suprimidas mediante edicion de pesos) del Qwen3.8-27B, y anade una cuantizacion hibrida de tipo ternario etiquetada como "kenzan".

El repositorio pesa 14,3 GB y contiene 26.895.998.464 parametros en los metadatos del Hub. Esta orientado a generacion de texto conversacional en ingles, chino y ruso, y se distribuye bajo una licencia propia (`mitnc-1.0`) con acceso restringido que exige aceptar condiciones en Hugging Face.

Su relevancia es acotada: se trata de un derivado de nicho con muy poca traccion (3 descargas, 2 likes), pensado para usuarios que necesitan un modelo sin filtros de rechazo y con un formato de cuantizacion agresivo para reducir huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8); detalles de atencion y capas no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF hibrido ternario ("kenzan"); niveles concretos no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | mitnc-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3.8 en su variante de 27B, un transformer denso segun los metadatos disponibles (no hay indicios de mezcla de expertos). Sobre ese modelo, huihui-ai aplico una tecnica de "abliteration": una edicion de pesos que identifica y suprime las direcciones de activacion asociadas al rechazo, de modo que el modelo deja de negarse a responder ciertas peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La capa anadida por kabcnd es una cuantizacion hibrida de tipo ternario denominada "kenzan" en las etiquetas del repositorio. Se desconoce la implementacion exacta (proporcion de pesos ternarios frente a pesos de mayor precision, esquema de escalado o metodo de calibracion). Tampoco hay datos sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B, aunque no se documentan evaluaciones que lo confirmen.
- Capacidad multilingue limitada a ingles, chino y ruso segun los metadatos.
- Comportamiento "uncensored": la abliteration reduce los rechazos ante peticiones sensibles.
- Etiqueta "redirect" en el repositorio, cuyo significado concreto no se documenta.
- Soporte de tool calling, function calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de como la abliteration altera las tasas de rechazo y la utilidad percibida, comparandolo con el Qwen3.8-27B original en un banco de prompts controlado.
- Generacion creativa sin filtros: escritura de ficcion, dialogos o guiones donde los modelos alineados suelen rechazar tematicas adultas o violentas, aprovechando la supresion de rechazos.
- Despliegue en equipos con VRAM limitada: el formato GGUF hibrido ternario reduce el peso del modelo respecto a un checkpoint en bfloat16, lo que permite ejecutarlo con llama.cpp en GPU de consumo o incluso en CPU.
- Evaluacion de cuantizaciones ternarias: util para medir la degradacion de perplejidad y calidad conversacional que introduce el esquema "kenzan" frente a cuantizaciones GGUF estandar (Q4_K_M, Q5_K_M).
- Procesamiento de documentos en chino y ruso: tareas de resumen, extraccion o traduccion en esos idiomas aprovechando el soporte multilingue declarado.
- Prototipado de chatbots internos sin restricciones de contenido: entornos de pruebas donde se necesita un asistente que no bloquee consultas tecnicas o sensibles, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 14,3 GB, por lo que la inferencia completa requiere al menos ~15-16 GB de VRAM si se carga todo en GPU; con offload parcial a CPU puede ejecutarse con menos.
- GPU recomendadas para carga completa: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB).
- GPU de consumo: cabe en tarjetas de 16 GB o superiores (RTX 4080, RTX 4060 Ti 16 GB) y, con offload, en tarjetas de 8-12 GB a costa de latencia.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| kabcnd/Huihui-Qwen3.8-27B-Abliterated-Hybrid-GGUF | ~26,9B | no disponible | GGUF ternario hibrido | mitnc-1.0 | Restringido (gated) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27B | no disponible | safetensors (base) | no disponible | no disponible |
| Qwen3.8-27B (original) | ~27B | no disponible | safetensors | no disponible | no disponible |

La comparativa se limita a la relacion de linaje, ya que no hay datos publicados de rendimiento ni de contexto para ninguno de los tres.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; no es apto para productos orientados al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no evaluado; la cuantizacion ternaria puede degradar la precision respecto al modelo base.
- Cobertura idiomatica limitada a ingles, chino y ruso; el espanol no esta declarado.
- La licencia `mitnc-1.0` es una licencia propia no estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial, y el acceso esta restringido (gated) con aceptacion de condiciones.
- El modelo tiene un historial minimo (3 descargas, 2 likes) y no hay documentacion tecnica sobre el esquema de cuantizacion "kenzan", lo que dificulta reproducir o auditar el proceso.
- La etiqueta "redirect" no esta explicada en la model card; su efecto sobre el comportamiento no es verificable.
- Longitud de contexto desconocida: no se debe asumir la ventana nativa de Qwen3.8 sin comprobarla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Huihui-Qwen3.8-27B-Abliterated-Hybrid-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
