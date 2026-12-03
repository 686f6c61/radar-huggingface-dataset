# lyber-ai/Ergo-UNCENSORED-BF16

## Resumen

Ergo-UNCENSORED-BF16 es un modelo de lenguaje de gran escala publicado por lyber-ai como un fine-tune del modelo base Amazon-FMR/Ergo-bf16. Se trata de una variante "uncensored" (sin los filtros de alineamiento habituales) del Ergo original de Amazon, orientada a generacion de texto, razonamiento, codigo, tool calling y flujos agenticos. El modelo esta distribuido en formato BF16 (16 bits de coma flotante) y cuenta con aproximadamente 1,1 billones de parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos frontier de gran escala.

La arquitectura es de tipo Mixture of Experts (MoE), segun las etiquetas del repositorio, e incorpora soporte para decodificacion especulativa (speculative-decoding) mediante el mecanismo denominado "dspark" en las etiquetas del modelo. El modelo esta pensado para uso conversacional y agentico, con capacidad declarada de tool calling y razonamiento multi-paso. Su licencia es la Amazon Ergo Open Weight License, una licencia propia de Amazon que no es de codigo abierto estandar y que impone condiciones especificas de uso.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. El modelo solo declara soporte para ingles (en) y el tamano del repositorio es de aproximadamente 2222 GB, lo que refleja la magnitud de los pesos en BF16. Es relevante ahora por su tamano, su orientacion agentica y por ser una variante sin censura de un modelo de Amazon, lo que interesa a investigadores que necesitan evaluar el comportamiento del modelo base sin capas de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun etiquetas del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (~1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en bf16); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Amazon-FMR/Ergo-bf16, que a su vez es un modelo de Amazon. Las etiquetas indican arquitectura MoE (Mixture of Experts) y soporte de decodificacion especulativa mediante un componente etiquetado como "dspark". No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la longitud de contexto nativa ni la composicion del dataset de entrenamiento en la informacion proporcionada.

Respecto al proceso de alineamiento, la variante "UNCENSORED" sugiere que se han eliminado o reducido los mecanismos de rechazo y las capas de RLHF/DPO orientadas a seguridad del modelo base, aunque no se detalla la metodologia exacta de este fine-tune (si fue SFT, DPO, abliteration u otra tecnica). Tampoco se especifica el volumen de tokens de entrenamiento ni si hubo etapas de RLHF adicionales. Toda esta informacion figura como no disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (reasoning) segun las etiquetas del modelo.
- Generacion de codigo (coding).
- Tool calling / function calling.
- Flujos agenticos y razonamiento multi-paso (agentic).
- Decodificacion especulativa para acelerar la inferencia (speculative-decoding).
- Variante sin censura: ausencia o reduccion de filtros de rechazo respecto al modelo base.
- Capacidades multilingues limitadas al ingles segun la metadata.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar el comportamiento del modelo base Ergo frente a esta variante sin censura para estudiar como afecta la eliminacion de filtros a las respuestas en dominios sensibles.
- Generacion de codigo en pipelines internos: el soporte de tool calling y las etiquetas de coding permiten integrarlo en asistentes de desarrollo que invocan funciones y APIs, siempre que se acepte la licencia de Amazon.
- Agentes autonomos multi-paso: su orientacion agentica y tool calling lo hacen adecuado para prototipos de agentes que planifican y ejecutan tareas encadenadas en entornos controlados.
- Atencion al cliente automatizada en ingles: modelo conversacional para gestionar dialogos multi-turno, aunque la longitud de contexto no esta confirmada y debe validarse antes de produccion.
- Analisis de texto y resumen en ingles: generacion de resumenes y extraccion de informacion sobre documentos en ingles, dado el soporte linguistico declarado.
- Evaluacion comparativa de modelos frontier: servir como referencia de un modelo de ~1,1 billones de parametros en estudios de escalado y eficiencia MoE.
- Fine-tuning posterior para dominios especializados: al estar en BF16 y en formato transformers/safetensors, puede servir de base para ajustes adicionales, condicionado a los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos suman ~1,1 billones de parametros, lo que en BF16 supone del orden de 2,2 TB de memoria solo para pesos (coherente con el tamano de repo de 2222 GB). No cabe en ninguna GPU consumer.
- GPU recomendadas: se requiere un cluster multi-GPU de clase datacenter (H100, A100 80GB) con agregacion de memoria muy superior a la de un nodo individual; no disponible el numero exacto de GPUs recomendado.
- Cabe en consumer GPU: no. Ni siquiera en RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo.
- Opciones de despliegue: al estar en formato transformers/safetensors, es compatible con stacks que cargan safetensors (transformers, vLLM, TGI) siempre que se disponga de memoria suficiente; llama.cpp/Ollama requeririan cuantizaciones GGUF que no se ofrecen en este repositorio. La decodificacion especulativa declarada puede requerir soporte especifico del runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-UNCENSORED-BF16 (este) | ~1,1 billones | no disponible | amazon-ergo-open-weight-license | Gated en HF |
| Amazon-FMR/Ergo-bf16 (base) | no disponible en esta ficha | no disponible | amazon-ergo-open-weight-license | HF |
| Alternativas de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Variante sin censura: al eliminar o reducir los filtros de rechazo, puede generar contenido sensible, ofensivo o inseguro; no apta para exposicion directa a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo generativo de gran escala, puede producir informacion falsa con apariencia de veracidad; no se han publicado evaluaciones de fidelidad.
- Idioma: solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no esta disponible, por lo que debe validarse antes de disenar aplicaciones que dependan de ventanas largas.
- Licencia: la amazon-ergo-open-weight-license no es una licencia de codigo abierto estandar; impone condiciones de uso que deben revisarse antes de cualquier uso comercial.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face.
- Requisitos de hardware extremos: ~2,2 TB de pesos en BF16 hacen inviable el despliegue fuera de infraestructura de datacenter.
- Sin datos de benchmarks ni de parametros activos: la evaluacion de su calidad real requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ergo-UNCENSORED-BF16
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: amazon-ergo-open-weight-license (referenciada en la model card del repositorio)
