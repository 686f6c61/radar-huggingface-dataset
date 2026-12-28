# akmaier/medgemma-4b-figures250k-lora

## Resumen

`akmaier/medgemma-4b-figures250k-lora` es un adaptador LoRA (PEFT) publicado por el usuario akmaier sobre el modelo base `google/medgemma-4b-it`, un modelo de visión-lenguaje de 4.000 millones de parámetros desarrollado por Google orientado a aplicaciones médicas y de imagen clínica. El adaptador está especializado en generación de pies de figura (*figure captioning*) sobre un conjunto de datos de aproximadamente 250.000 figuras, según indica el propio nombre del repositorio.

El modelo resuelve la tarea de imagen-texto-a-texto (*image-text-to-text*) en el dominio biomédico: dado un diagrama, gráfico o figura médica, genera una descripción textual. Es relevante para desarrolladores e investigadores que necesitan un componente ligero y ajustable para pipelines de documentación científica, análisis de literatura médica o indexación de figuras en repositorios de artículos.

Al tratarse de un adaptador LoRA y no de un modelo completo, el repositorio pesa 5,9 GB e incluye pesos en formato safetensors junto a la librería PEFT. El acceso está restringido (gated) en Hugging Face y la licencia es Health AI Developer Foundations (health-ai-developer-foundations), con restricciones específicas para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo vision-lenguaje `google/medgemma-4b-it` |
| Parametros totales | No disponible (adaptador; el modelo base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | health-ai-developer-foundations |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA que modifica el modelo base `google/medgemma-4b-it`. No se ha publicado información sobre la arquitectura interna del adaptador (rango, módulos objetivo, alpha), la estrategia de congelamiento de pesos ni la hiperparametrización del entrenamiento. El modelo base pertenece a la familia MedGemma de Google, un modelo multimodal de visión-lenguaje de 4.000 millones de parámetros.

El nombre del repositorio, `figures250k`, hace referencia a un conjunto de entrenamiento de aproximadamente 250.000 figuras, pero no se ha proporcionado la composición del dataset, el número de tokens procesados ni si se emplearon técnicas de ajuste como RLHF o DPO. No hay innovaciones técnicas documentadas en la información disponible.

## Capacidades

- Generación de texto a partir de imágenes médicas (imagen-texto-a-texto).
- Generación de pies de figura (*figure captioning*) especializados en el dominio biomédico, gracias al ajuste LoRA.
- Tareas heredadas del modelo base MedGemma (comprensión de imágenes clínicas y razonamiento multimodal), sujetas a la información disponible del modelo base.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling, agentes y modo *thinking*: no disponible en la información proporcionada.
- Capacidad de visión: sí, por heredarlo del modelo base multimodal.

## Casos de uso

- Indexación de figuras en repositorios de artículos médicos: el adaptador genera captions automáticos para diagramas y gráficos extraídos de publicaciones, facilitando búsqueda semántica y recuperación documental.
- Documentación de tesis y reportes clínicos: generación asistida de pies de figura para paneles de resultados, gráficos de laboratorio o esquemas anatómicos, reduciendo el trabajo manual de redacción.
- Preprocesado de datasets de imagen médica: enriquecer bases de datos con descripciones textuales para entrenar otros modelos o habilitar consultas en lenguaje natural sobre la colección.
- Análisis de literatura científica: procesar las figuras de artículos recuperados por un sistema de revisión bibliográfica y adjuntar captions a los resúmenes generados.
- Accesibilidad de contenido médico: producir descripciones textuales de figuras para lectores de pantalla o formatos accesibles en plataformas educativas de medicina.
- Aplicaciones educativas: generar explicaciones breves de figuras en material docente, siempre con supervisión humana dado el carácter médico.
- Investigación sobre fine-tuning eficiente: servir como referencia de adaptador LoRA para experimentos de ajuste de MedGemma en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no presenta métricas de evaluación (BLEU, ROUGE, CIDEr ni tareas clínicas) para comparar el adaptador con el modelo base ni con alternativas.

## Requisitos de hardware

- El adaptador LoRA en sí es pequeño; el repositorio pesa 5,9 GB, lo que incluye pesos safetensors. La inferencia depende del modelo base `google/medgemma-4b-it` de 4.000 millones de parámetros.
- VRAM estimada para inferencia del modelo base con el adaptador: aproximadamente 8-10 GB en precisión completa (bf16) y en torno a 4-6 GB en cuantización de 4 bits, cifra no confirmada en la información disponible.
- GPU recomendadas: GPU con 16 GB o más (A100 40/80 GB, H100, L40S, RTX 4090, RTX A5000) para trabajar en bf16; consumer GPU como RTX 3090, RTX 4080 o RTX 4070 Ti pueden ejecutar el modelo base cuantizado si el ecosistema de MedGemma lo permite.
- Opciones de despliegue: PEFT con Hugging Face Transformers es el camino directo para cargar el adaptador; otras herramientas (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `akmaier/medgemma-4b-figures250k-lora` | Adaptador sobre base de 4.000 M | No disponible | health-ai-developer-foundations | Gated en Hugging Face | Específico para figure captioning |
| `google/medgemma-4b-it` | 4.000 M | No disponible | health-ai-developer-foundations | Gated en Hugging Face | Modelo base multimodal, sin ajuste específico de captions |
| Otras variantes MedGemma (2B, 27B) | 2.000 M / 27.000 M | No disponible | health-ai-developer-foundations | Gated en Hugging Face | Alternativas del mismo autor y familia |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA sobre un modelo médico: su salida puede contener errores y no debe usarse para diagnóstico o decisión clínica sin validación humana.
- Riesgo de alucinación en la generación de captions: el modelo puede describir elementos ausentes en la imagen o verbalizar hallazgos inexactos.
- Licencia `health-ai-developer-foundations`: impone condiciones específicas para uso clínico y comercial; revisar los términos antes de desplegar en producción.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el repositorio.
- Sin información sobre idiomas soportados: no se garantiza un buen rendimiento en castellano ni en idiomas distintos al inglés.
- Sin métricas de evaluación publicadas: no hay evidencia cuantitativa del beneficio del adapter frente al modelo base en tareas de captioning.
- El nombre del repositorio y los metadatos no documentan el dataset de 250.000 figuras; la reproducibilidad del ajuste no está garantizada.
- El autor no presenta documentación adicional en la información disponible, lo que dificulta la trazabilidad del entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akmaier/medgemma-4b-figures250k-lora
- Modelo base: https://huggingface.co/google/medgemma-4b-it
