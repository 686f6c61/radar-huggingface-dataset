# GCSA-AiLab/Inkling-2-Mini-Uncensored

## Resumen

Inkling-2-Mini-Uncensored es un derivado comunitario de Inkling 2 Mini, el modelo multimodal de la familia Inkling desarrollada por Thinking Machines. Lo publica GCSA-AiLab como checkpoint fusionado en safetensors, pensado para cargarse en compilaciones de vLLM compatibles con la arquitectura Inkling. El modelo acepta entradas de texto e imagen y genera texto, y conserva la estructura Mixture of Experts (MoE) del modelo base.

La modificacion principal respecto al original es la eliminacion de los mecanismos de rechazo y alineacion de seguridad (el autor la etiqueta como "abliterix" y "uncensored"), de modo que el modelo responde a peticiones que el base rechazaria. El checkpoint pesa 26.388.646.440 parametros totales y ocupa 20,2 GB en el repositorio, lo que sugiere pesos en 8 bits (el tag incluye `8-bit` y `modelopt`).

Es relevante para quien necesite un modelo multimodal con licencia Apache-2.0, sin restricciones de contenido y desplegable en infraestructura propia con vLLM. La contrapartida es que la informacion publicada por el autor es muy escasa: no hay datos de contexto, idiomas, composicion del entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Experts (MoE), segun tags del autor (`moe`, `inkling2_loop`) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en 8 bits (tags `8-bit`, `modelopt`); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado para vLLM) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text construido sobre una arquitectura denominada internamente `inkling2_loop` y con capas MoE, segun los tags del repositorio. El checkpoint publicado es una fusion de pesos en safetensors, no un entrenamiento desde cero: el autor indica explicitamente que se trata de un "merged Safetensors checkpoint for a compatible vLLM build".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). Tampoco se documenta el procedimiento exacto de "abliterix" aplicado para eliminar los rechazos; solo aparece como tag. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento multimodal: descripcion de imagenes, respuesta a preguntas sobre contenido visual y extraccion de informacion de documentos escaneados.
- Conversacion multi-turno (tag `conversational`).
- Respuestas sin filtros de rechazo gracias a la modificacion "uncensored".
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con despliegue en vLLM.
- Soporte de tool calling, function calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; los enlaces de la model card a versiones en chino, japones, coreano, frances y portugues son traducciones del README, no indicacion de idiomas del modelo.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Procesamiento de documentos escaneados: el modelo acepta imagen y texto, por lo que puede extraer campos de facturas, formularios o contratos y devolverlos estructurados, sin las restricciones de contenido del modelo base.
- Analisis de imagenes en entornos de investigacion: util para estudiar el comportamiento de modelos multimodales sin alineacion de seguridad, comparando respuestas con el Inkling 2 Mini original.
- Generacion de descripciones y alt-text a escala: al ser Apache-2.0 y desplegable en vLLM, se puede integrar en un pipeline de catalogacion de imagenes para e-commerce o archivos digitales.
- Asistente conversacional sin filtros para prototipos internos: la ventana multi-turno y el tag `conversational` permiten construir dialogos largos en entornos controlados donde el contenido sensible es el objeto de estudio.
- Evaluacion de robustez y red teaming: sirve como referencia de modelo sin rechazos para medir hasta que punto la alineacion del base condiciona las respuestas ante prompts adversariales.
- Investigacion en seguridad de IA: permite comparar la tasa de cumplimiento de peticiones daninas entre el modelo original y este derivado, con fines de publicacion o auditoria.
- Despliegue on-premise con vLLM: el checkpoint fusionado esta pensado para cargarse directamente en compilaciones de vLLM compatibles con Inkling, lo que facilita servir el modelo en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,2 GB en 8 bits, por lo que la inferencia requiere al menos unos 22-24 GB de VRAM para pesos mas cache KV y activaciones, dependiendo de la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para produccion; una RTX 4090 (24 GB) queda al limite y probablemente exija reducir el contexto o cuantizar mas.
- Cabe en GPU de consumo: posible en RTX 4090/5090 solo con contexto corto y verificando el soporte de la arquitectura en la compilacion de vLLM utilizada.
- Opciones de despliegue: vLLM con soporte para la arquitectura Inkling (via indicada por el autor); llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored | 26,4 B (MoE, activos no disponibles) | no disponible | Apache-2.0 | Si | Derivado sin filtros, checkpoint 8 bits para vLLM |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible en la informacion | Si | Modelo base original, con alineacion de seguridad |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion de los rechazos de seguridad implica que el modelo puede generar contenido danino, ilegal o inexacto sin advertir; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion: no hay datos de evaluacion que permitan acotarlo, y la modificacion puede haber degradado capacidades del modelo base.
- No se documentan sesgos conocidos, pero al ser un derivado sin datos de entrenamiento publicados no es posible auditarlos.
- Idiomas y longitud de contexto no documentados; no se debe asumir soporte multilingue ni ventanas largas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base remite a una Acceptable Use Policy de Thinking Machines; conviene revisar la compatibilidad de ambas antes de desplegar en produccion.
- El checkpoint esta pensado para una compilacion concreta de vLLM; la compatibilidad con otras herramientas no esta garantizada.
- El autor no ofrece garantias ni documentacion tecnica detallada; el soporte comunitario es practicamente inexistente (0 likes, 44 descargas en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- README en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.en.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.zh-CN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.zh-Hant.md
- README en japones: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/ja.md
- README en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/ko.md
- README en frances: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/fr.md
- README en portugues: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/pt.md
- Ficheros del modelo: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/tree/main
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
