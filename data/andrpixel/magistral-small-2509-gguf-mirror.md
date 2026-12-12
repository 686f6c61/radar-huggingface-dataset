# AndrPixel/Magistral-Small-2509-GGUF-mirror

## Resumen

Este repositorio es un espejo no oficial (mirror) del archivo `Magistral-Small-2509-Q4_K_M.gguf`, una copia byte a byte del modelo publicado por Mistral AI en `mistralai/Magistral-Small-2509-GGUF`. No contiene ningún cambio respecto al original: el autor del espejo declara que el SHA-256 coincide con el fichero de la revisión `429b90d8a8f0037241db6fab46a20b0f90859b03`. Por tanto, todas las capacidades, limitaciones y comportamiento del modelo son las de Magistral Small 2509, no las de una variante propia.

Magistral Small 2509 es un modelo de lenguaje de Mistral AI orientado a razonamiento, con aproximadamente 23.570 millones de parámetros totales (dato real de safetensors del modelo base) y distribución Apache 2.0. La versión alojada aquí está cuantizada en Q4_K_M, lo que reduce el peso del repositorio a unos 14,3 GB y permite ejecución en hardware de consumo mediante llama.cpp u Ollama. La relevancia de este espejo es logística: sirve como copia verificable para pruebas de aplicaciones de servidor de IA, no como una publicación independiente.

Conviene subrayar que este repositorio no es una publicación oficial del desarrollador. Cualquier evaluación técnica debe remitirse a la model card y a los artefactos de Mistral AI; el espejo solo garantiza la integridad del fichero GGUF mediante hash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (corresponde a Magistral Small 2509; la model card del espejo no la detalla) |
| Parametros totales | 23.572.403.200 (23,57 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único fichero incluido en el espejo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible en este repositorio no describe la arquitectura ni el proceso de entrenamiento: el espejo se limita a copiar un fichero GGUF del modelo base `mistralai/Magistral-Small-2509-GGUF`. No se detallan el tipo de transformer, la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF, DPO u otras etapas de alineamiento. Para esos datos hay que consultar la documentación oficial de Magistral Small 2509 de Mistral AI, que no forma parte de la información proporcionada.

El único dato técnico verificable del espejo es la integridad del artefacto: copia byte a byte con SHA-256 `d3a024d29e0e8f35d9353f5d4f08fc3715406835c8ae1328ce2f3bd212a43434`, correspondiente a la revisión `429b90d8a8f0037241db6fab46a20b0f90859b03` del repositorio original.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Magistral Small 2509; la model card del espejo no las enumera.
- Modo de razonamiento: el nombre "Magistral" de la familia original apunta a capacidades de razonamiento explícito, pero este espejo no documenta detalles sobre etiquetas think ni sobre el formato de trazas.
- Soporte de tool calling / function calling: no disponible en la información del espejo.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información del espejo.
- Capacidades multilingües: no disponible; el espejo no declara idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Evaluación local de modelos de razonamiento: el fichero Q4_K_M de 14,3 GB puede cargarse en llama.cpp u Ollama para probar el comportamiento de Magistral Small 2509 en una estación de trabajo antes de adoptarlo en producción.
- Pruebas de aplicaciones de servidor de IA: el autor declara que el espejo existe para testear la aplicación "Мой сервер с ИИ", por lo que encaja como artefacto de integración en entornos de desarrollo de servidores de inferencia.
- Verificación de integridad de artefactos: el SHA-256 publicado permite comprobar que una descarga coincide con el original de Mistral AI, útil en pipelines que validan pesos antes de desplegarlos.
- Despliegue en hardware de consumo: al estar cuantizado en Q4_K_M, permite ejecutar un modelo de ~23,6 mil millones de parámetros en GPU de gama alta para consumidores o en configuraciones con memoria unificada, sin depender de clústeres.
- Reproducibilidad de experimentos: al ser copia byte a byte, sirve para replicar resultados obtenidos con la revisión concreta `429b90d8a8f0037241db6fab46a20b0f90859b03` del modelo original.
- Archivado y disponibilidad: actúa como réplica de respaldo del fichero GGUF si el repositorio original cambia de revisión o deja de estar accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 14,3 GB; se recomienda al menos 16 GB de VRAM para cargarlo completo en GPU, con margen adicional para la caché KV según la longitud de contexto.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encaja en GPU con 24 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100).
- ¿Cabe en GPU de consumo? Sí, en tarjetas con 16-24 GB de VRAM usando la cuantización Q4_K_M; en configuraciones de menos memoria habría que recurrir a offloading parcial a CPU o a cuantizaciones menores no incluidas en este espejo.
- Opciones de despliegue: llama.cpp y Ollama son las vías naturales para GGUF; también es posible usar otros runners compatibles con GGUF, aunque no se detallan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización incluida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este espejo (Magistral Small 2509 Q4_K_M) | 23,57 mil millones | no disponible | Q4_K_M | apache-2.0 | GGUF en Hugging Face |
| mistralai/Magistral-Small-2509-GGUF (original) | 23,57 mil millones | no disponible | varias (según repo original) | apache-2.0 | GGUF en Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Es un espejo no oficial: no lo publica Mistral AI y no debe citarse como fuente primaria del modelo.
- Solo incluye un fichero (Q4_K_M); no ofrece otras cuantizaciones ni pesos en safetensors.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales, con posible degradación en tareas de razonamiento fino o generación de código.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas en la información del espejo; deben consultarse en la documentación oficial del modelo base.
- Licencia Apache 2.0 según el fichero LICENSE del original en esa revisión; conviene verificar los términos exactos en el repositorio de Mistral AI antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su uso o validación.
- La fecha de creación indicada (2026-12-12) es posterior a la fecha actual de referencia habitual; conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/Magistral-Small-2509-GGUF-mirror
- Modelo base (GGUF original): https://huggingface.co/mistralai/Magistral-Small-2509-GGUF
- Revisión referenciada del original: https://huggingface.co/mistralai/Magistral-Small-2509-GGUF/tree/429b90d8a8f0037241db6fab46a20b0f90859b03
