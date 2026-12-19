# 11-47/WithInUsReasoner447M

## Resumen

WithInUsReasoner447M es un modelo de generación de texto de 447 millones de parámetros publicado por el usuario 11-47 en Hugging Face. Según los metadatos y las etiquetas del repositorio, se trata de un modelo de lenguaje recursivo con arquitectura sparse MoE (mixture of experts dispersa), orientado a razonamiento, agentes autónomos y destilación desde DeepSeek-V4.1-Flash. El repositorio incluye código personalizado (`custom_code`), lo que implica que la arquitectura no es estándar y requiere confiar en la implementación remota del autor.

El modelo se presenta con capacidades multimodales y conversacionales, y se ha entrenado o ajustado con dos datasets propios del autor: WithinUsAI/Meta-Reasoning-Papers-2k y WithinUsAI/Inventor-Creative-Reasoning-10k, ambos orientados a razonamiento creativo y meta-razonamiento. El acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia de este modelo es limitada en el momento de redactar esta ficha: no tiene descargas ni likes, no declara licencia ni idiomas soportados, y el tamaño del repositorio (37,2 GB) es desproporcionado para 447 millones de parámetros en safetensors, lo que sugiere pesos en precisión alta o artefactos adicionales no documentados. Debe tratarse como un modelo experimental de autor individual, no como una alternativa de producción contrastada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Recursive language model con sparse MoE (según etiquetas del repositorio) |
| Parámetros totales | 447.102.643 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, con custom_code) |
| Pipeline | text-generation |
| Acceso | restringido (gated) |
| Tamaño del repositorio | 37,2 GB |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que el modelo combina un esquema de "recursive-language-model" con "sparse-moe", es decir, un transformer con mezcla de expertos dispersa y algún mecanismo de recursión o cómputo iterativo sobre la representación. No se dispone de documentación técnica que detalle el número de expertos, el ratio de activación, la dimensión oculta, el número de capas ni el mecanismo exacto de recursión. El repositorio incluye `custom_code`, por lo que la arquitectura se implementa mediante código remoto y no mediante una clase estándar de transformers.

En cuanto al entrenamiento, las etiquetas mencionan destilación desde DeepSeek-V4.1-Flash y el uso de dos datasets del autor: WithinUsAI/Meta-Reasoning-Papers-2k y WithinUsAI/Inventor-Creative-Reasoning-10k. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco hay información sobre decodificación especulativa, atención lineal u otras innovaciones de inferencia.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Razonamiento y meta-razonamiento, según los datasets de entrenamiento declarados (Meta-Reasoning-Papers-2k).
- Razonamiento creativo y de tipo "inventor", según Inventor-Creative-Reasoning-10k.
- Capacidades multimodales declaradas en las etiquetas ("multimodal"), sin detalle de modalidades concretas.
- Orientación a agentes autónomos ("autonomous-agents" en las etiquetas).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Prototipado de agentes autónomos experimentales: el modelo declara orientación a agentes y razonamiento recursivo, por lo que puede emplearse en pruebas de concepto de planificación multi-paso en entornos controlados, siempre que se valide su comportamiento real antes de exponerlo a producción.
- Generación de borradores de razonamiento creativo: los datasets de entrenamiento se centran en razonamiento creativo e "inventor", lo que lo hace candidato para generar ideas o hipótesis en tareas de ideación, con revisión humana obligatoria.
- Investigación sobre arquitecturas recursivas y MoE dispersa: al ser un modelo pequeño (447 M) con código personalizado, es útil como banco de pruebas académico para estudiar el efecto de la recursión y la dispersión de expertos en modelos compactos.
- Destilación y ajuste fino como base de experimentos: su tamaño reducido permite iterar rápidamente en ajustes finos sobre dominios concretos, aunque la falta de licencia clara limita su uso comercial.
- Evaluación comparativa de modelos de autor individual: puede servir como caso de estudio en auditorías de modelos publicados sin documentación completa, analizando reproducibilidad, seguridad y calidad de los pesos.
- Experimentos de inferencia multimodal: si las capacidades multimodales declaradas se confirman, podría emplearse en prototipos de descripción de imágenes o razonamiento sobre entradas mixtas, de nuevo solo en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 447 M de parámetros en FP16 ocupan aproximadamente 0,9 GB de pesos; en int8, unos 0,45 GB; en int4, unos 0,22 GB. Sin embargo, el repositorio ocupa 37,2 GB, por lo que el espacio real en disco y en memoria puede ser muy superior si los pesos se distribuyen en precisión alta o con artefactos adicionales.
- GPU recomendadas: no disponible. Por tamaño de parámetros, cabría en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 en cuantizaciones bajas, pero no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí en función del tamaño de parámetros, pero no confirmado; el tamaño del repositorio introduce incertidumbre.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el repositorio incluye custom_code). No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WithInUsReasoner447M | 447 M | no disponible | no disponible | gated, 0 descargas | Recursive LM + sparse MoE, custom_code |
| Qwen2.5-0.5B | 500 M | 32 K | Apache 2.0 | pública | Transformer estándar, ampliamente soportado |
| SmolLM2-360M | 360 M | 8 K | Apache 2.0 | pública | Transformer estándar, optimizado para dispositivos |
| Phi-3-mini (3.8 B) | 3,8 B | 128 K | MIT | pública | Mayor tamaño, pero referencia habitual en modelos pequeños |

La comparativa es orientativa: no hay datos de rendimiento del modelo analizado que permitan una comparación cuantitativa. Los modelos alternativos citados tienen licencias permisivas y soporte consolidado en herramientas de despliegue, mientras que WithInUsReasoner447M carece de licencia declarada y de soporte conocido fuera de transformers con código remoto.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribución; cualquier uso en producción requiere aclaración previa con el autor.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade una dependencia operativa para pipelines automatizados.
- Sin idiomas declarados: no hay garantía de comportamiento multilingüe ni de calidad en castellano.
- Sin benchmarks publicados: no existe evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Código personalizado (`custom_code`): la ejecución requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe auditarse antes de usarlo en entornos sensibles.
- Tamaño del repositorio anómalo (37,2 GB para 447 M de parámetros): puede indicar pesos duplicados, precisión alta o artefactos no documentados; conviene inspeccionar el contenido antes de descargar.
- Riesgo de alucinación: sin datos de evaluación ni de ajuste por preferencias, el riesgo es desconocido y potencialmente alto en tareas factuales.
- Sesgos conocidos: no disponible; al ser un modelo de autor individual con datasets propios, no hay auditoría de sesgos publicada.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; debe tratarse como experimental y no como base para producción sin validación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/WithInUsReasoner447M
- Dataset WithinUsAI/Meta-Reasoning-Papers-2k: https://huggingface.co/datasets/WithinUsAI/Meta-Reasoning-Papers-2k
- Dataset WithinUsAI/Inventor-Creative-Reasoning-10k: https://huggingface.co/datasets/WithinUsAI/Inventor-Creative-Reasoning-10k
- Paper, blog o repositorio adicional: no disponible
