# jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4 es una recuantizacion experimental en formato GGUF NVFP4 de precision mixta del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced, un modelo de la familia Qwen4 con arquitectura MoE de 35B parametros totales y aproximadamente 3B parametros activos por token. El artefacto lo publica el usuario de la comunidad jan1k y se genera a partir del fichero de release Q8_K_P del modelo base, aplicando una recuantizacion directa en un solo paso a NVFP4 sobre las matrices de expertos enrutados.

El modelo base es multimodal (image-text-to-text), con soporte de vision mediante un proyector F16 separado, y esta orientado a casos de uso de codigo, agentes, roleplay y razonamiento, con la particularidad de ser una variante "uncensored" (sin los filtros de contenido habituales). Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano en hardware con soporte NVFP4 con un peso de aproximadamente 44,5 GB, aunque el propio autor advierte de que el artefacto no ha sido validado en generacion ni en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con bloques DeltaNet/SSM, atencion, indexer, hyper-connection, PLE/engram y bloque MTP; multimodal image-text-to-text |
| Parametros totales | 56.376.721.024 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 de precision mixta (119 matrices de expertos enrutados en NVFP4, resto en tipos originales); Q8_0 en el bloque MTP; F32 en router y norm; BF16 en proyecciones del indexer; proyector de vision F16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (44,52 GB, ~6,32 BPW) mas proyector de vision F16 (899 MB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con innovaciones propias de la familia Qwen4: bloques DeltaNet/SSM combinados con atencion, un indexer, hyper-connection, PLE/engram, un bloque MTP (multi-token prediction) y expertos compartidos ademas de los expertos enrutados. El artefacto NVFP4 conserva intactos los tipos originales de atencion, DeltaNet/SSM, indexer, hyper-connection, PLE/engram, embedding, output, router, norm y expertos compartidos; solo las 119 matrices de expertos enrutados de las capas 0-39 del tronco se recuantizan a NVFP4, con la excepcion de `blk.39.ffn_down_exps.weight`, que se mantiene en F16 como proteccion frente al colapso. El bloque MTP se mantiene en Q8_0.

La recuantizacion es directa de Q8_K_P a NVFP4 en un solo paso, sin intermedio F16 y sin imatrix. Se anaden tensores companeros `.scale` en F32 por cada tensor NVFP4 (119 tensores de escala). La validacion estructural reporta 1031 tensores de salida (912 originales mas 119 escalas) y `errors=0`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de pensamiento (etiquetas think segun la model card del ecosistema Qwen4).
- Generacion de codigo y tareas de programacion (tag `coding`).
- Capacidades multimodales de vision mediante el proyector F16 incluido (pipeline image-text-to-text).
- Soporte de tool calling y function calling (tag `agentic`, `endpoints_compatible`).
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingues, con enfasis en ingles y chino.
- Variante "uncensored": sin los filtros de contenido habituales del modelo original.
- Roleplay y conversacion abierta (tag `roleplay`, `conversational`).
- Prediccion multi-token (bloque MTP) para decodificacion especulativa.

## Casos de uso

- Despliegue local de un MoE de gran tamano en hardware con soporte NVFP4: el formato NVFP4 reduce el peso a ~44,5 GB, permitiendo ejecutar el modelo en GPUs con aceleracion FP4 (por ejemplo, arquitecturas Blackwell) en lugar de requerir precisiones mayores.
- Asistentes de programacion en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD o IDEs para generacion, revision y refactorizacion de codigo.
- Agentes autonomos multi-paso: gracias a las capacidades agentic y de function calling, puede orquestar llamadas a herramientas y resolver tareas encadenadas.
- Aplicaciones de vision-lenguaje: con el proyector F16 incluido, puede describir imagenes, responder preguntas sobre contenido visual o extraer informacion de capturas y documentos.
- Roleplay y generacion creativa sin filtros: la variante uncensored permite conversaciones de ficcion y personajes sin las restricciones de contenido del modelo original.
- Atencion al cliente y chat multi-turno en ingles y chino: el soporte multilingue y conversacional lo hace apto para asistentes en esos idiomas.
- Investigacion sobre cuantizacion NVFP4: como artefacto experimental, sirve para evaluar el impacto de la recuantizacion NVFP4 en modelos MoE de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el artefacto no ha sido probado en generacion, perplejidad ni validacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 44,5 GB para los pesos NVFP4 mas 899 MB del proyector de vision F16, mas overhead de contexto y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: hardware con soporte NVFP4 (arquitecturas Blackwell, como B200 o RTX 50xx); el rendimiento en Ampere u otras arquitecturas no esta medido para este artefacto.
- No cabe en GPUs consumer de generaciones anteriores con 24 GB; requiere al menos ~48 GB de VRAM para los pesos.
- Opciones de despliegue: llama.cpp actual con soporte de Qwen4/qwen4exp y tensores companeros de escala NVFP4; el formato GGUF es compatible con el ecosistema llama.cpp (Ollama, etc., sujeto a soporte NVFP4).
- Latencia y throughput: no disponibles (no medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4 | ~56B totales / ~3B activos | no disponible | apache-2.0 | GGUF NVFP4 | Recuantizacion experimental no validada |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | ~56B totales / ~3B activos | no disponible | apache-2.0 | GGUF (release Q8_K_P firmado) | Modelo base, release firmado y probado |
| Otros modelos Qwen4 MoE de la familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto experimental no validado: el autor advierte de que no se ha probado en generacion, perplejidad ni calidad; para usos importantes recomienda los ficheros firmados del release K_P de HauhauCS.
- No forma parte del manifiesto firmado de HauhauCS ni esta cubierto por su firma de release; es un artefacto de comunidad.
- Requiere una build actual de llama.cpp con soporte especifico de Qwen4/qwen4exp y tensores companeros de escala NVFP4.
- El rendimiento en Ampere u otras arquitecturas no esta medido.
- Variante "uncensored": puede generar contenido que el modelo original filtraria; implica riesgos de seguridad y de cumplimiento en produccion.
- Riesgo de alucinacion no cuantificado (sin benchmarks ni evaluaciones de calidad).
- Longitud de contexto no disponible en la informacion proporcionada.
- Idiomas principales limitados a ingles y chino; el soporte multilingue adicional no esta detallado.
- La licencia apache-2.0 se hereda del modelo base; conviene verificar las condiciones del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
