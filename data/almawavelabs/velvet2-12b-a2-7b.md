# AlmawaveLabs/Velvet2-12B-A2.7B

## Resumen

Velvet2-12B-A2.7B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por AlmawaveLabs, con 12.631.677.148 parametros totales y aproximadamente 2.700 millones de parametros activos por token (de ahi el sufijo A2.7B). Esta disenado para generacion de texto con instrucciones, razonamiento, function calling y conversacion multilingue en 24 idiomas europeos, entre ellos castellano, italiano, ingles, portugues, frances, aleman y polaco.

El modelo resuelve el clasico compromiso entre capacidad y coste de inferencia: al activar solo una fraccion de sus parametros por token, ofrece la expresividad de un modelo de 12.000 millones de parametros con un coste computacional mas propio de un modelo denso de ~3.000 millones. Se distribuye en formato safetensors bajo licencia Apache 2.0, con acceso restringido en el Hub de Hugging Face que exige aceptar las condiciones de uso.

Su relevancia radica en la combinacion de cobertura idiomatica europea amplia (24 lenguas), licencia permisiva para uso comercial y soporte de function calling, lo que lo situa como una opcion atractiva para despliegues europeos que necesitan agentes y asistentes conversacionales sin depender de modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tipo `velvet_moe`) |
| Parametros totales | 12.631.677.148 (~12,6B) |
| Parametros activos | ~2,7B (A2.7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se confirma distribucion en safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | 24: it, en, pt, es, fr, de, pl, nl, da, el, bg, sv, cs, hr, et, ga, lv, lt, mt, ro, sk, sl, hu, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Velvet2-12B-A2.7B emplea una arquitectura Mixture-of-Experts propietaria de AlmawaveLabs, identificada en los metadatos como `velvet_moe`, con codigo personalizado (`custom_code`) que requiere confiar en modulos remotos de la libreria `transformers`. El modelo activa aproximadamente 2,7B de parametros sobre un total de ~12,6B, lo que reduce el coste de generacion respecto a un denso del mismo tamano.

El modelo esta ajustado a instrucciones (instruction-tuned) y soporta function calling, razonamiento y conversacion. En los metadatos figura el conjunto de datos `AlmawaveLabs/TriQA`, asociado probablemente a una fase de entrenamiento o ajuste. No se han publicado en la informacion disponible detalles sobre el numero de tokens de preentrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco consta ninguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, etc.). El repositorio ocupa 25,3 GB, coherente con pesos en precision alta (~bfloat16/float16) para un modelo de ~12,6B parametros.

## Capacidades

- Generacion de texto y modelos conversacionales multi-turno.
- Razonamiento y respuestas instruccionales, con etiquetas think mencionadas en la model card.
- Function calling / tool calling para integracion con agentes y APIs.
- Soporte de flujos agenteicos y razonamiento multi-paso.
- Multilingue en 24 idiomas europeos, cubriendo practicamente la Union Europea.
- Ajuste a instrucciones para asistentes y casos de uso profesionales.

## Casos de uso

- Atencion al cliente multilingue en europeo: el modelo puede gestionar conversaciones multi-turno en 24 idiomas (espanol, italiano, frances, aleman, etc.) y derivar a humanot o ejecutar acciones mediante function calling, lo que encaja en centros de soporte con cobertura UE.
- Agentes de automatizacion de tareas administrativas: el soporte de tool calling y razonamiento multi-paso permite encadenar llamadas a APIs (consultas de pedidos, reservas, formularios) sin escribir prompts especificos por idioma.
- Generacion de codigo asistida en IDE corporativo: con function calling y modelos de instrucciones, puede integrarse en pipelines internos como asistente de autocompletado o generacion de tests, si bien no se documentan benchmarks de codigo.
- Resumen y extraccion de informacion de documentos en varias lenguas europeas: util para back-office con documentacion procedente de distintos paises de la UE.
- Asistente de conocimiento interno empresarial: desplegado con una base documental via RAG, aprovechando la cobertura de 24 idiomas para empleados de filiales europeas.
- Clasificacion y enrutado de peticiones con salida estructurada: function calling para clasificar tickets o correos y asignar categoria y prioridad en un sistema de ticketing.
- Sistemas educativos o de formacion personalizados en varias lenguas: el modelo puede adaptar explicaciones y ejercicios en el idioma del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): ~25-26 GB, correspondiente al tamano del repositorio (25,3 GB).
- En cuantizacion de 8 bits: aproximadamente ~13 GB; en 4 bits (si se genera GGUF): ~7-8 GB. No obstante, no hay variantes cuantizadas oficiales publicadas.
- GPU recomendadas para precision completa: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB) o dos RTX 4090 de 24 GB.
- Cabe en consumer GPU con cuantizacion 4-bit (RTX 4090 / RTX 3090 24 GB) y posiblemente 8-bit en GPUs de 16 GB; en precision completa no cabe en una unica consumer GPU.
- Opciones de despliegue: vLLM, TGI o transformers (requiere `trust_remote_code=True` por el `custom_code`). No consta soporte oficial en llama.cpp ni en Ollama.
- Latencia y throughput estimados: no disponibles; el coste es inferior al de un denso de 12B porque solo se activan ~2,7B parametros por token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Velvet2-12B-A2.7B | 12,6B | ~2,7B | no disponible | Apache 2.0 | 24 idiomas UE, function calling |
| Alternativas MoE de ~12B | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la informacion proporcionada |

No se dispone de datos concretos de modelos comparables en la informacion proporcionada; la comparativa se limita al modelo descrito.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos, lo que impide su uso directo en pipelines sin gestion de credenciales.
- Requiere `trust_remote_code`: el codigo de la arquitectura `velvet_moe` no es nativo de transformers, por lo que debe revisarse el codigo remoto por seguridad.
- Riesgo de alucinacion: no se documentan caracteristicas de mitigacion; una ventana de contexto desconocida limita la evaluacion de sus respuestas largas.
- No se publican datos de benchmarks, tiempo de preentrenamiento ni composicion del dataset, lo que dificulta la evaluacion rigurosa de su rendimiento.
- Sesgos: no disponibles, pero al entrenarse para 24 idiomas europeos es esperable un desequilibrio entre el rendimiento en italianos e ingles y las lenguas minoritarias (ga, mt, et, lt, lv).
- Licencia Apache 2.0 permite uso comercial, aunque las condiciones del acceso restringido deben revisarse por si anaden terminos adicionales.
- No hay informacion sobre acciones de seguridad (red-teaming, moderacion) ni sobre la conveniencia de usar el modelo sin filtros en produccion.

## Enlaces

- Hugging Face (acceso restringido): https://huggingface.co/AlmawaveLabs/Velvet2-12B-A2.7B
- Dataset en Hub: https://huggingface.co/datasets/AlmawaveLabs/TriQA
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
