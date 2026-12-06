# caveman-so/caveling-2-mini

## Resumen

Caveling-2-mini es un ajuste fino (finetune) del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines, publicado por el usuario caveman-so bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE (mixture of experts) de aproximadamente 26.400 millones de parametros totales, orientado a tareas de razonamiento eficiente y procesamiento de imagen y texto (pipeline image-text-to-text). El modelo incorpora pesos en formato NVFP4 (8 bits) mediante ModelOpt, lo que reduce el espacio de almacenamiento a unos 20,3 GB.

El modelo hereda la base de Inkling-2-Mini y anade la etiqueta "reasoning-efficiency", lo que sugiere un enfoque en reducir el coste computacional del razonamiento manteniendo la calidad. El identificador de arquitectura interna es `inkling2_loop`, y requiere `trust_remote_code` para su carga en transformers. Su relevancia actual radica en la combinacion de multimodalidad, eficiencia de razonamiento y cuantizacion de 8 bits en un unico paquete listo para despliegue.

La model card proporcionada esta mayoritariamente compuesta por estilos CSS y no incluye datos sustantivos sobre entrenamiento, benchmarks ni capacidades detalladas. Por tanto, buena parte de las especificaciones tecnicas se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); identificador interno `inkling2_loop`; transformer multimodal image-text-to-text |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (8 bits) via NVIDIA ModelOpt; safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit, modelopt) |

## Arquitectura y entrenamiento

El modelo es un finetune del base `thinkingmachines/Inkling-2-Mini`. La arquitectura es de tipo MoE (mixture of experts) con soporte multimodal image-text-to-text, segun las etiquetas del repositorio. El identificador de arquitectura `inkling2_loop` sugiere un diseno con bucles de razonamiento o iteracion interna, aunque no se dispone de documentacion tecnica detallada en la informacion proporcionada.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La cuantizacion NVFP4 de 8 bits indica un proceso de cuantizacion post-entrenamiento con ModelOpt, que reduce el peso del repositorio a 20,3 GB. No se han publicado detalles sobre innovaciones tecnicas adicionales (decodificacion especulativa, attention linear, etc.) en la informacion disponible.

## Capacidades

- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de texto y razonamiento, con enfasis en eficiencia de razonamiento (etiqueta "reasoning-efficiency").
- Capacidades de conversacion multi-turno (etiqueta "conversational").
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento extendido (thinking): no confirmado; la model card no menciona etiquetas think.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Requiere `trust_remote_code` para su carga en transformers.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede procesar capturas, diagramas o formularios junto con texto para extraer informacion estructurada, gracias a su pipeline image-text-to-text.
- Asistencia conversacional multimodal: atencion al cliente donde el usuario adjunta imagenes (productos defectuosos, capturas de error) y el modelo responde en ingles con contexto conversacional.
- Moderacion de contenido visual y textual: clasificacion y descripcion de imagenes acompanadas de texto en pipelines de revision.
- Generacion de descripciones y alt-text: produccion automatica de texto alternativo para imagenes en CMS o aplicaciones de accesibilidad.
- Razonamiento eficiente en produccion: al ser un modelo con etiqueta "reasoning-efficiency" y cuantizacion de 8 bits, es adecuado para tareas de razonamiento donde el coste por token es critico.
- Prototipado rapido de aplicaciones multimodales: su licencia Apache 2.0 y formato safetensors facilitan la integracion en entornos de investigacion y desarrollo.
- Despliegue en infraestructura con GPUs de gama alta: el peso de 20,3 GB permite servirlo en una sola GPU con suficiente VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,3 GB solo para los pesos en NVFP4 (8 bits); se requiere VRAM adicional para el contexto y las activaciones, estimada en 4-8 GB adicionales segun la longitud de contexto.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB podria ser ajustada y requeriria contexto reducido.
- Cabe en consumer GPU: posible en RTX 4090 (24 GB) con contexto limitado; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: transformers (con `trust_remote_code=True`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| caveling-2-mini | ~26,4 mil millones (MoE) | no disponible | Apache 2.0 | Si | Finetune de Inkling-2-Mini, NVFP4 |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Si | Modelo base |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de ese idioma.
- Riesgo de alucinacion: no cuantificado; como modelo generativo, es susceptible de producir contenido incorrecto, especialmente en tareas de razonamiento o descripcion de imagenes ambiguas.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion; verificar la licencia del modelo base Inkling-2-Mini, que no se especifica.
- Requiere `trust_remote_code`: implica ejecutar codigo personalizado del repositorio, lo que supone un riesgo de seguridad en entornos de produccion.
- La model card carece de documentacion sustantiva (solo CSS), lo que dificulta la evaluacion de sesgos, rendimiento y limitaciones reales.
- La cuantizacion NVFP4 puede degradar ligeramente la calidad frente a los pesos originales en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia (segun tag arxiv): arxiv:2610.02185 (no verificado)
- Repositorio de codigo, blog o demo: no disponible
