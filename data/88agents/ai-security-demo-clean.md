# 88AgentS/ai-security-demo-clean

## Resumen

El modelo `88AgentS/ai-security-demo-clean` es un clasificador ligero publicado por el usuario 88AgentS en Hugging Face. Segun la model card, su proposito es demostrar el funcionamiento del escaneo de seguridad de modelos de Prisma AIRS (Palo Alto Networks), y se presenta como un artefacto que supera todas las comprobaciones de seguridad de dicha plataforma. No se trata de un modelo de lenguaje generativo, sino de un clasificador, por lo que su ambito de aplicacion es mucho mas acotado que el de los LLM convencionales.

La informacion publica disponible es muy escasa: la model card no documenta arquitectura, datos de entrenamiento, idiomas, ni resultados de evaluacion. El unico dato cuantitativo verificable es el recuento de parametros en safetensors, que asciende a 74.442 parametros, un orden de magnitud propio de un clasificador pequeno o de una cabeza de clasificacion mas que de un transformer completo. El repositorio ocupa 0,0 GB, lo que confirma que los pesos son de tamano minimo.

Su relevancia actual es fundamentalmente demostrativa: sirve como ejemplo de integracion de un pipeline de seguridad (GitHub Actions con AIRS Model Security Gate) en el ciclo de publicacion de modelos. Para desarrolladores que evaluan modelos reales de produccion, este artefacto no aporta capacidades de inferencia utiles mas alla de la clasificacion trivial, pero si ilustra un patron de gobernanza de artefactos ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como classifier) |
| Parametros totales | 74.442 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. La etiqueta `classifier` de Hugging Face indica que se trata de un modelo de clasificacion, y el recuento de 74.442 parametros sugiere una red de pequena escala, posiblemente una cabeza de clasificacion lineal o un perceptron multicapa sobre caracteristicas precalculadas, aunque esto no puede confirmarse con los datos publicados.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de alineacion como RLHF o DPO. La model card se limita a describir el resultado del escaneo de seguridad de Prisma AIRS, con estado APPROVED, fecha de escaneo 2026-12-04 y pipeline GitHub Actions. No hay innovaciones tecnicas destacables documentadas.

## Capacidades

- Clasificacion: el modelo esta etiquetado como clasificador, aunque no se especifica la tarea concreta (sentimiento, toxicidad, topicos, etc.).
- Generacion de texto: no disponible; no es un modelo generativo.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Demostracion de gobernanza de artefactos ML: el modelo sirve como ejemplo de como un pipeline de CI/CD (GitHub Actions) puede integrar un escaneo de seguridad (Prisma AIRS Model Security Gate) antes de aprobar la publicacion de un modelo en un registro interno.
- Prueba de integracion de Prisma AIRS: util para validar la configuracion de la pasarela de seguridad y comprobar que un artefacto "limpio" pasa las reglas de politica sin falsos positivos.
- Formacion interna en seguridad de modelos: como caso de referencia para explicar a equipos de plataforma el flujo de aprobacion de modelos y los metadatos que debe registrar una model card (estado, fecha, pipeline).
- Test de humo en pipelines de despliegue: un clasificador de 74.442 parametros puede usarse como artefacto de prueba para verificar que el empaquetado safetensors, la carga de pesos y el endpoint de inferencia funcionan antes de desplegar modelos mayores.
- Validacion de licencias y metadatos: sirve para comprobar que el sistema de catalogacion lee correctamente la licencia apache-2.0 y las etiquetas de Hugging Face.
- Benchmark de herramientas de escaneo: permite comparar el comportamiento de distintas herramientas de analisis de seguridad sobre un mismo artefacto de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en precision completa, dado el recuento de 74.442 parametros; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU integrada o CPU moderna es suficiente.
- Cabe en consumer GPU: si, en todas (RTX 4090, RTX 3060, GTX 1650, etc.) y tambien en CPU.
- Opciones de despliegue: carga directa con `transformers` o `safetensors`; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, y por su tamano y naturaleza de clasificador no son necesarios.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la latencia seria del orden de microsegundos en CPU y aun menor en GPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores demostrativos para escaneo de seguridad) ni se dispone de datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion documental minima: la model card no describe arquitectura, datos de entrenamiento, tarea de clasificacion concreta ni metricas, lo que impide evaluar su calidad real.
- No es un modelo de lenguaje: no puede usarse para generacion de texto, razonamiento, codigo ni tareas conversacionales.
- Riesgo de alucinacion: no aplica en sentido estricto al no ser generativo, pero un clasificador sin documentacion puede producir predicciones sin significado verificable.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento no es posible evaluar sesgos.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Caveat para produccion: el estado "AIRS-approved" se refiere a un escaneo de seguridad de artefactos, no a una validacion de calidad o utilidad del modelo; no debe interpretarse como aval de rendimiento.
- Fecha de creacion futura (2026-06-04) en los metadatos: conviene verificar la coherencia de las fechas antes de integrar el artefacto en un catalogo.

## Enlaces

- Hugging Face: https://huggingface.co/88AgentS/ai-security-demo-clean
- Prisma AIRS (Palo Alto Networks): https://www.paloaltonetworks.com/sase/ai-security
