# amd/Hy-MT2-1.8B_rai_1.9.0_m_1.0.1_npu

## Resumen

Hy-MT2-1.8B_rai_1.9.0_m_1.0.1_npu es una distribucion optimizada del modelo de traduccion automatica Hy-MT2, desarrollado originalmente por Tencent Hunyuan y empaquetado por AMD para su ejecucion sobre las NPU de la plataforma Ryzen AI. El repositorio publica los pesos en formato ONNX junto con el runtime Quark, de modo que el modelo pueda desplegarse en procesadores AMD Ryzen con unidad NPU integrada sin necesidad de GPU dedicada. La nomenclatura del identificador codifica la version del runtime (rai 1.9.0), el modelo (m 1.0.1) y el destino de hardware (npu).

El modelo base pertenece a la familia Hunyuan y emplea una arquitectura transformer densa (etiqueta `hunyuan_v1_dense` en el repositorio) con aproximadamente 1.800 millones de parametros. Su proposito declarado es la generacion de texto con orientacion conversacional y traduccion multilingue, si bien la model card solo declara soporte para ingles.

La relevancia de esta ficha es fundamentalmente practica: demuestra el patron de publicacion de AMD para modelos de terceros compilados a ONNX y ejecutables en NPU de PC, un nicho en crecimiento para inferencia local de bajo consumo. El acceso esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia hunyuan_v1_dense) |
| Parametros totales | 1,8 mil millones (segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el repo ocupa 4,2 GB) |
| Idiomas soportados | ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime Quark para Ryzen AI) |

## Arquitectura y entrenamiento

El repositorio identifica la arquitectura como `hunyuan_v1_dense`, es decir, un transformer denso de la primera generacion de la familia Hunyuan, con unos 1.800 millones de parametros. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la longitud de contexto nativa del modelo base.

La innovacion tecnica de esta distribucion no reside en el modelo sino en el pipeline de despliegue: AMD compila los pesos a ONNX y los integra con su runtime Quark y la capa de abstraccion Ryzen AI (`rai 1.9.0`) para ejecutar la inferencia sobre la NPU integrada en los procesadores Ryzen AI. El identificador `m_1.0.1_npu` sugiere una revision concreta del modelo compilado para ese backend. No se dispone de informacion sobre tecnicas de decodificacion especulativa ni sobre optimizaciones de atencion en esta version.

## Capacidades

- Generacion de texto condicionada por instrucciones, con enfasis en tareas de traduccion automatica.
- Traduccion entre ingles y otros idiomas segun el modelo base Hy-MT2, aunque la model card solo declara ingles como idioma soportado.
- Conversacion multi-turno (etiqueta `conversational`).
- Inferencia local en NPU de AMD Ryzen AI mediante el runtime Quark.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion local en escritorio: el modelo puede ejecutarse en la NPU de un portatil o mini-PC con Ryzen AI para traducir documentos o correos sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistentes de escritorio integrados: al ocupar 4,2 GB en disco y ejecutarse en NPU, encaja en aplicaciones de productividad que necesitan generacion de texto de baja latencia sin consumir la GPU ni la CPU principal.
- Preprocesado de datos multilingues en pipelines ETL: traduccion por lotes de registros antes de su indexacion en un motor de busqueda o en un sistema RAG.
- Traduccion de documentacion tecnica y articulos: uso conversacional para reescritura y adaptacion de contenido en ingles.
- Prototipado de aplicaciones de traduccion en el borde: desarrolladores que quieran validar un producto de traduccion sin infraestructura cloud pueden desplegar esta version ONNX en hardware AMD.
- Filtrado y normalizacion de texto en aplicaciones de atencion al cliente: generacion de respuestas y reformulaciones en ingles en sistemas con NPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: procesadores AMD Ryzen AI con NPU integrada; el sufijo `npu` del identificador indica que la compilacion esta pensada para ese acelerador.
- VRAM: no aplica en el sentido habitual, ya que la ejecucion es sobre NPU con memoria unificada; el repositorio ocupa 4,2 GB en disco.
- GPU dedicadas: el paquete esta orientado a NPU, no a GPU; no se documenta compatibilidad con CUDA.
- GPU de consumo: no disponible; la via de despliegue documentada es la NPU.
- Opciones de despliegue: runtime Quark y la capa Ryzen AI (`rai 1.9.0`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en esta distribucion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT2-1.8B (esta ficha, build NPU de AMD) | 1,8 B | no disponible | ONNX | Apache 2.0 | Optimizado para NPU Ryzen AI; acceso restringido |
| Modelo base Hy-MT2-1.8B de Tencent Hunyuan | 1,8 B | no disponible | no disponible | no disponible | Referencia original; sin datos de rendimiento en esta busqueda |
| Alternativas de traduccion de ~2 B (p. ej. NLLB-200 destilado, M2M-100) | ~0,6-1,2 B | variable | safetensors, GGUF | varias (CC-BY-NC en algunos casos) | No se dispone de comparacion de calidad verificada |

## Limitaciones y advertencias

- El acceso al repositorio esta restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- La model card solo declara ingles, pese a que el modelo base se presenta como orientado a traduccion; el soporte real de otros idiomas no esta verificado en esta distribucion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo de 1,8 B, es previsible una mayor tasa de alucinacion en tareas de conocimiento factual.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original de Hunyuan, que pueden imponer restricciones adicionales.
- La distribucion esta atada al runtime Quark y a la version `rai 1.9.0`; cambios de version del runtime o del firmware de la NPU pueden romper la compatibilidad.
- No se dispone de informacion sobre longitud de contexto ni sobre el comportamiento en contextos largos, lo que limita su uso en tareas de resumen de documentos extensos.
- El bajo numero de descargas y la ausencia de benchmarks publicos implican que su calidad no ha sido validada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/Hy-MT2-1.8B_rai_1.9.0_m_1.0.1_npu
- Modelo base Hy-MT2 de Tencent Hunyuan: no disponible en la informacion proporcionada
- Documentacion del runtime Quark de AMD: no disponible en la informacion proporcionada
- Documentacion de Ryzen AI (rai 1.9.0): no disponible en la informacion proporcionada
- Paper o blog de Hy-MT2: no disponible en la informacion proporcionada
