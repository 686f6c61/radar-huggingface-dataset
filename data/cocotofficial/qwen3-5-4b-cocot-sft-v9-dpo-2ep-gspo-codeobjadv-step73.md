# cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step73

## Resumen

Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step73 es un ajuste fino del modelo multimodal Qwen3.5-4B, publicado por el usuario cocotofficial en Hugging Face. El modelo parte de un checkpoint intermedio (Step60) de una cadena de entrenamiento que combina SFT, DPO y optimización con GSPO (Group Sequence Policy Optimization), y añade 13 actualizaciones adicionales de GSPO sobre ese punto de partida. La tarea declarada es image-text-to-text, con énfasis en razonamiento espacial y generación de código Three.js.

El interés de esta ficha es doble: por un lado, documenta un pipeline de alineamiento por refuerzo aplicado a un modelo de 5.174.964.736 parámetros totales (según los pesos en safetensors); por otro, ilustra un caso de ajuste muy específico orientado a código ejecutable con verificación por recompensa. El checkpoint se publica con licencia Apache 2.0 y formato transformers/safetensors, lo que facilita su uso en inferencia con la librería estándar.

La información pública disponible es escasa: la model card es muy breve y no incluye detalles sobre composición del dataset, número de tokens de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente lo que el autor declara y los metadatos del repositorio, marcando como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5; torre de visión congelada durante el ajuste GSPO |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5, con un codificador de visión acoplado a un modelo de lenguaje. Según la model card, el entrenamiento de continuación (Step60 a Step73) actualizó únicamente el modelo de lenguaje y congeló la torre de visión. El método de optimización es GSPO, aplicado durante 13 actualizaciones adicionales. Cada prompt generó ocho rollouts con temperatura 0,6 y top-p 0,95.

La función de recompensa combina evidencia específica por pregunta verificada contra una rúbrica congelada, junto con crédito local aplicado a fragmentos de código ejecutable que coinciden con la respuesta esperada. Este diseño sugiere un enfoque de RL con verificación programática orientado a la generación de código (etiqueta threejs) y razonamiento espacial (etiqueta spatial-reasoning). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo una fase adicional de RLHF o DPO más allá de las etapas ya reflejadas en el nombre del checkpoint.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Razonamiento espacial, según la etiqueta spatial-reasoning declarada por el autor.
- Generación de código, con especial énfasis en Three.js (escenas 3D, geometría y animación en el navegador).
- Salida de código ejecutable verificable, dado que la recompensa del entrenamiento premia fragmentos de código que coinciden con la referencia.
- Conversación multi-turno (etiqueta conversational).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la etiqueta cocot (chain-of-code-of-thought) sugiere razonamiento estructurado.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Generación de escenas Three.js: el modelo puede producir código de escenas 3D (cámaras, luces, materiales, geometrías) a partir de una descripción textual o de una imagen de referencia, aprovechando el ajuste específico con recompensa sobre código ejecutable.
- Prototipado de visualizaciones 3D en el navegador: útil para generar borradores de demos WebGL que luego se refinan manualmente, dado el énfasis del checkpoint en Three.js.
- Razonamiento espacial asistido: interpretación de imágenes con relaciones espaciales (posiciones relativas, orientación, composición) para tareas de descripción estructurada.
- Asistente de código para gráficos interactivos: integración en editores o notebooks para sugerir fragmentos de código de renderizado a partir de capturas o bocetos.
- Evaluación de pipelines de RL: el checkpoint sirve como referencia para estudiar el efecto de 13 pasos adicionales de GSPO sobre un modelo ya alineado con DPO, comparándolo con Step60.
- Investigación en verificación de código: el esquema de recompensa basado en rúbrica y coincidencia de código ejecutable es reutilizable para experimentos de RL con verificación programática en dominios gráficos.
- Generación de material didáctico: creación de ejemplos de código Three.js comentados para tutoriales, a partir de una imagen o descripción de la escena objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 10,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB para contextos moderados.
- Cuantización: no se publican variantes GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors. En 8 bits los pesos ocuparían unos 5,2 GB; en 4 bits, unos 2,6 GB, aunque estas cifras son estimaciones de cálculo y no datos del autor.
- GPU recomendadas: A100 40 GB u H100 para despliegues con contexto largo o lotes; RTX 4090 (24 GB) para inferencia en fp16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 8-12 GB (RTX 3060/4070), siempre que se generen pesos cuantizados.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI si la arquitectura Qwen3.5 está soportada por esas herramientas; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step73 | 5.174.964.736 | no disponible | imagen + texto | apache-2.0 | Hugging Face |
| Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60 (modelo base) | no disponible en la información | no disponible | imagen + texto | apache-2.0 (presumible, mismo autor) | Hugging Face |
| Qwen3.5-4B (modelo original de Qwen) | ~4B (según nomenclatura) | no disponible | texto (o multimodal según variante) | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no documenta dataset, número de tokens, idiomas ni evaluación, lo que dificulta reproducir o auditar el entrenamiento.
- El ajuste se centra en código Three.js y razonamiento espacial; es probable que el rendimiento en otras tareas se degrade respecto al modelo base, aunque no hay datos que lo confirmen.
- Riesgo de alucinación en código generado: la recompensa por coincidencia de código no garantiza corrección semántica en escenarios nuevos.
- La torre de visión quedó congelada durante el GSPO, por lo que las mejoras se limitan al modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones del modelo original.
- No se ofrecen pesos cuantizados ni garantías de compatibilidad con vLLM, llama.cpp u otras herramientas de despliegue.
- El nombre del checkpoint (Step73) indica un estado intermedio de entrenamiento; no hay garantía de que sea la versión final o más estable de la serie.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step73
- Modelo base (Step60): https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60
- Perfil del autor: https://huggingface.co/cocotofficial
- Paper de GSPO (referencia externa, no enlazado por el autor): no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
