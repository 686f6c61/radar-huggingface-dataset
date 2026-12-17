# johnlockejrr/Swift-1.5-Flash-Next-Heretic-V2-HGN

## Resumen

Swift-1.5-Flash-Next-Heretic-V2-HGN es una cuantizacion de 4 bits de un modelo derivado de la familia Qwen, publicado por el usuario johnlockejrr bajo el identificador `johnlockejrr/Swift-1.5-Flash-Next-Heretic-V2-HGN`. El modelo base es `trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer`, una variante "abliterated" y sin censura de un modelo Qwen de arquitectura MoE, orientada a ingenieria inversa y generacion de texto. La ficha tecnica combina etiquetas de la model card que apuntan a una arquitectura MoE (`moe`, `qwen3_8`) con un formato de pesos propietario o especifico de la libreria `halogen` (etiquetas `halogen`, `hgn`, `halogen-flash`).

El modelo esta pensado para ejecutarse en hardware AMD con GPU integrada de arquitectura RDNA 3.5 (Strix Halo, gfx1151), como indica la etiqueta `strix-halo`. El repositorio ocupa 118,8 GB, lo que sugiere pesos de precision mixta o cuantizacion de un modelo grande, aunque no se dispone de datos de parametros totales o activos en la informacion proporcionada. Su relevancia radica en ser una opcion de inferencia local en hardware de consumo AMD con pesos ya cuantizados y un modelo base sin censura, lo que interesa a desarrolladores que necesitan modelos abiertos para tareas de analisis y generacion sin filtros de contenido.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es `swift-open-license-1.0`, una licencia personalizada que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun etiquetas `moe` y `qwen3_8`; detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (etiqueta `quantized`, `4-bit`) |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 |
| Formato de pesos | halogen / HGN (libreria `halogen`); no se indica safetensors ni GGUF |
| Tamano del repositorio | 118,8 GB |
| Libreria de inferencia | halogen |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Qwen y emplea una arquitectura MoE (mixture of experts), con etiquetas que referencian `qwen3_8` y `moe`. El modelo base es `trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer`, una variante "Heretic" (abliterated, sin censura) orientada a ingenieria inversa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias.

La innovacion tecnica destacable es el formato de pesos `halogen`/`HGN`, especifico de la libreria `halogen`, y la cuantizacion en 4 bits orientada a ejecucion en GPU AMD Strix Halo (gfx1151). El proceso de "abliteration" del modelo base elimina los mecanismos de rechazo del modelo original, lo que permite generar contenido que el modelo sin modificar rechazaria. No hay informacion sobre metodos de decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (heredadas del modelo base Qwen, aunque no se detallan capacidades especificas).
- Modelo "uncensored" / abliterated: no aplica filtros de rechazo en la generacion.
- Orientado a tareas de ingenieria inversa (etiqueta `reverse-engineering`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a en y zh segun la model card.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Ingenieria inversa de software: el modelo esta etiquetado explicitamente para `reverse-engineering`, por lo que se usaria para analizar binarios, explicar fragmentos de codigo descompilado y generar hipotesis sobre el comportamiento de programas.
- Generacion de texto sin filtros en entornos controlados: al ser un modelo abliterated, es adecuado para investigacion sobre seguridad, analisis de contenido sensible o generacion de texto que modelos censurados rechazarian, siempre dentro de un marco legal y etico.
- Inferencia local en hardware AMD Strix Halo: los pesos en formato `halogen` y cuantizacion 4-bit estan optimizados para GPU integrada gfx1151, lo que permite ejecutar el modelo en equipos con APU AMD sin GPU dedicada.
- Analisis de codigo en ingles y chino: el soporte bilingue permite revisar documentacion tecnica, comentarios y codigo en ambos idiomas en pipelines de analisis estatico.
- Prototipado de asistentes tecnicos: el modelo puede integrarse en herramientas de desarrollo para explicar APIs, generar ejemplos de uso y resumir documentacion tecnica.
- Investigacion sobre alineacion y censura: comparar las respuestas del modelo abliterated con las del modelo base Qwen permite estudiar el efecto de la ablacion de mecanismos de rechazo.
- Evaluacion de formatos de cuantizacion: el repositorio sirve como caso de estudio para medir el impacto de la cuantizacion 4-bit en formato `halogen` frente a otros formatos como GGUF o safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 118,8 GB, lo que sugiere que la inferencia completa puede requerir memoria unificada o VRAM en ese orden de magnitud, aunque la cuantizacion 4-bit reduce el requisito respecto a los pesos originales.
- GPU recomendadas: GPU AMD Strix Halo (gfx1151) segun la etiqueta `strix-halo`; no se indican GPU NVIDIA recomendadas.
- Compatibilidad con GPU de consumo: orientado a APU AMD Strix Halo con memoria unificada; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: libreria `halogen` (formato HGN); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Flash-Next-Heretic-V2-HGN | no disponible (MoE) | no disponible | swift-open-license-1.0 | halogen/HGN | gated |
| Modelo base: Swift-1.5-Flash-Next-Heretic-ReverseEngineer | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3 (familia original) | no disponible | no disponible | no disponible | safetensors/GGUF | publico |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. La comparativa se limita a la relacion con el modelo base y la familia Qwen referenciada en las etiquetas.

## Limitaciones y advertencias

- El modelo es "abliterated" / uncensored: no aplica filtros de rechazo, lo que implica riesgo de generar contenido inapropiado, peligroso o ilegal si no se supervisa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo de generacion de texto sin benchmarks, el riesgo de alucinacion es desconocido.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Licencia `swift-open-license-1.0`: es una licencia personalizada; deben revisarse las restricciones de uso comercial antes de desplegar el modelo en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada en pipelines.
- Formato de pesos propietario (`halogen`/`HGN`): la inferencia depende de la libreria `halogen`, lo que reduce la portabilidad frente a formatos estandar como GGUF o safetensors.
- Hardware especifico: la optimizacion para AMD Strix Halo (gfx1151) puede limitar el rendimiento en otras plataformas.
- No se dispone de informacion sobre el contexto maximo, los parametros exactos ni el proceso de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Swift-1.5-Flash-Next-Heretic-V2-HGN
- Modelo base: https://huggingface.co/trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer (referenciado en la model card; no se ha verificado la URL)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
