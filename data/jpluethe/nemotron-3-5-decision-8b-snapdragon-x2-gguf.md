# Jpluethe/Nemotron-3.5-Decision-8B-Snapdragon-X2-GGUF

## Resumen

Nemotron 3.5 Decision 8B Snapdragon X2 GGUF es una cuantización mixta en formato GGUF del modelo NVIDIA Nemotron 3.5 Decision 8B (BF16), publicada por el usuario independiente Jpluethe. El modelo original es un modelo de decisión de 8.489.553.920 parámetros (~8,49 mil millones) orientado a clasificación de texto: lee evidencia y puntúa un conjunto de opciones, una condición binaria o una rúbrica, en lugar de generar texto libre. La cuantización está optimizada para ejecución local en SoCs Snapdragon X2 (ARM64 con NPU Hexagon v81) mediante llama.cpp.

La relevancia de esta ficha radica en que muestra un flujo real de despliegue de un modelo de decisión de 8B en hardware de consumo ARM, con pesos mixtos Q4_0/Q8_0 que reducen el repositorio a 5,7 GB y permiten latencias de ~146 ms medianos en un ASUS Zenbook A16 con 48 GB de memoria unificada. No hay fine-tuning: la conversión parte del GGUF BF16 de ggml-org derivado de los pesos originales de NVIDIA.

La licencia es OpenMDW 1.1, heredada del modelo base, y el pipeline declarado en el Hub es text-classification. El autor reporta benchmarks propios sobre 200 casos de un conjunto editorial ("Patch These") con una concordancia del 97% frente al BF16, lo que conviene interpretar con cautela porque la muestra se usó para selección de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base NVIDIA Nemotron 3.5 Decision 8B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 8.489.553.920 (~8,49 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks usan entradas de 197 a 538 tokens y pruebas con 512, 2.048 y 4.096 tokens |
| Tipos de cuantizacion | Mixta: Q4_0 (170 tensores: query/key de atención y matrices feed-forward), Q8_0 (70 tensores: value/output de atención, embeddings y proyección de salida), F32 (69 tensores de normalización) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp); tamaño de archivo 5.677.630.752 bytes; SHA-256 d5e7b38bc417c758577d6832e565c3ee2eae50f4b15481fa191d828ba8ec9253 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base NVIDIA Nemotron 3.5 Decision 8B más allá de que es un modelo de decisión de 8B parámetros. NVIDIA cita en su linaje a Nemotron Labs Diffusion 8B y a Mistral AI Ministral 3 8B Instruct 2512 BF16, lo que sugiere una base derivada de un transformer de 8B con posible componente de difusión en el linaje, pero no se confirman detalles de capas, atención o mecanismos concretos.

Esta publicación concreta no incluye entrenamiento ni fine-tuning: es una conversión de cuantización del GGUF BF16 de ggml-org, que a su vez deriva de los pesos originales de NVIDIA. La innovación técnica destacable es la estrategia de cuantización mixta por tipo de tensor (Q4_0 en proyecciones de atención query/key y feed-forward, Q8_0 en value/output, embeddings y proyección de salida, F32 en normalizaciones), pensada para preservar precisión en las partes sensibles del modelo mientras reduce el tamaño a 5,7 GB. El autor reporta que los pesos portables dependen del runtime para la aceleración por hardware (NPU Hexagon v81 vía FastRPC en Snapdragon X2).

## Capacidades

- Clasificación de texto y toma de decisiones estructurada: puntúa un conjunto de opciones, una condición binaria o una rúbrica a partir de evidencia textual.
- Endpoint específico de llama.cpp `/v1/systemone` para consultas de decisión con respuestas estructuradas (`answers.<pregunta>.choice` y `answers.<pregunta>.probabilities`).
- Soporte de preguntas de tipo choice con instrucciones y criterios definidos por el usuario.
- Ejecución local en ARM64 Linux con aceleración NPU Hexagon v81 (Snapdragon X2) y fallback a CPU.
- Inferencia con llama.cpp (paquete ARM64 Linux b13595 en las instrucciones del autor).
- Capacidad conversacional declarada en los tags del Hub (`conversational`), aunque el uso principal documentado es de decisión/clasificación.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Triaje de correo o tickets de soporte: el modelo recibe el texto del mensaje como estado y un conjunto de criterios (por ejemplo, "billing" frente a "access") y devuelve la opción elegida con probabilidades; encaja en un flujo de enrutamiento automático con umbral configurable.
- Clasificación binaria de alertas de seguridad: el autor lo evalúa clasificando si un boletín confirma explotación real en el mundo; sirve para priorizar alertas en un pipeline de threat intelligence con revisión humana de los casos inciertos.
- Evaluación con rúbricas en control de calidad: puntuar respuestas o documentos frente a criterios explícitos en un sistema de revisión editorial o de moderación.
- Decisión en el borde (edge) sobre portátiles ARM: al ejecutarse en Snapdragon X2 con NPU, permite clasificación local sin nube a ~6,15 decisiones/s en el dispositivo probado, útil en entornos con requisitos de privacidad.
- Filtrado previo en pipelines RAG: decidir si un fragmento recuperado es relevante para una consulta antes de pasarlo a un LLM generador, reduciendo coste y latencia.
- Enrutamiento de solicitudes en sistemas multiagente: elegir entre herramientas o agentes disponibles según el contenido de la petición, con probabilidades para aplicar umbrales de escalado a revisión humana.
- Análisis de documentos con evidencia: dado un resumen o extracto, decidir si cumple una condición regulatoria o de política interna, con la advertencia de revisar los casos con probabilidad intermedia.

## Benchmarks y rendimiento

Evaluación del autor sobre 200 resúmenes de "Patch These" (100 confirmados, 100 reportados o desconocidos), umbral fijo 0,5, una pregunta por lectura:

| Modelo | Correctos | Confirmaciones perdidas | Falsos positivos | F1 | Concordancia con BF16 |
|---|---:|---:|---:|---:|---:|
| BF16 GGUF, CPU | 182/200 | 16 | 2 | 0,903 | 100% |
| X2 Balanced, HTP0 | 181/200 | 16 | 3 | 0,898 | 99,5% |
| X2 Compact, HTP0 | 184/200 | 12 | 4 | 0,917 | 97% |

Rendimiento medido en ASUS Zenbook A16 UX3607OA (48 GB memoria unificada, ARM64 Linux, Hexagon v81):

| Métrica | Valor |
|---|---|
| Mediana en el conjunto de 200 casos (Compact) | 146 ms |
| p95 en el conjunto de 200 casos (Compact) | 183 ms |
| Mediana Balanced (mismo dispositivo) | 152 ms |
| Mediana Q8_0 (mismo dispositivo) | 216 ms |
| Mediana Compact a 512 tokens (5 repeticiones) | 229 ms |
| Mediana Compact a 2.048 tokens | 1,09 s |
| Mediana Compact a 4.096 tokens | 2,74 s |
| Throughput en 5 minutos | 1.845 peticiones, 6,15 decisiones/s con overhead de cliente y telemetría |
| Zona térmica máxima muestreada | 63,7 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 5,68 GB, por lo que la inferencia requiere al menos ~6 GB de memoria disponible más el espacio de contexto y lotes; en el dispositivo probado se usó memoria unificada de 48 GB.
- GPU recomendadas: no hay datos específicos para GPU; el autor documenta ejecución en NPU Hexagon v81 de Snapdragon X2 y en CPU ARM64.
- Cabe en GPU de consumo: no disponible (no se documentan pruebas en RTX 4090 u otras GPU de consumo).
- Opciones de despliegue: llama.cpp (paquete ARM64 Linux b13595 con `scripts/serve.sh` en modos `devices`, `htp` y `cpu`), endpoint `/v1/systemone`; requiere FastRPC operativo para la NPU (variable `FASTRPC_LIB` apuntando a `libcdsprpc.so`).
- Latencia y throughput: ver tabla de benchmarks; 146 ms de mediana y 6,15 decisiones/s en Snapdragon X2 con Compact.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Decision 8B Snapdragon X2 GGUF (Compact) | 8,49B | No disponible (pruebas hasta 4.096 tokens) | F1 0,917 en 200 casos; concordancia 97% con BF16 | openmdw-1.1 | GGUF en Hugging Face |
| Nemotron 3.5 Decision 8B X2 Balanced | 8,49B | No disponible | F1 0,898; concordancia 99,5% con BF16 | openmdw-1.1 | GGUF en Hugging Face |
| Nemotron 3.5 Decision 8B GGUF Q8_0 (ggml-org) | 8,49B | No disponible | Mediana 216 ms en el mismo dispositivo | openmdw-1.1 (heredada) | GGUF en Hugging Face |
| NVIDIA Nemotron 3.5 Decision 8B BF16 (original) | 8,49B | No disponible | F1 0,903 en el mismo conjunto | openmdw-1.1 | Pesos BF16 en Hugging Face |

No se dispone de comparativas con otros modelos de decisión de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Concordancia con BF16 del 97% en el conjunto evaluado: por debajo del objetivo inicial del 99% declarado por el autor; los seis cambios respecto a BF16 se concentraron en los 13 casos con probabilidades BF16 entre 0,2 y 0,8, con un desplazamiento máximo de probabilidad de 0,487.
- Los benchmarks se usaron para selección de modelo, por lo que las dos respuestas correctas adicionales frente a BF16 no establecen una ventaja general.
- Las etiquetas del conjunto de evaluación son editoriales y con fecha; un negativo significa ausencia de confirmación en el archivo, no ausencia de explotación. Algunas etiquetas pueden depender de fuentes ajenas al texto de entrada.
- Riesgo de alucinación no evaluado en la información disponible; el modelo está orientado a decisión, no a generación, pero las probabilidades pueden ser poco calibradas en casos ambiguos.
- Idiomas soportados no disponibles; no hay evidencia de cobertura multilingüe.
- Restricciones de licencia: OpenMDW 1.1; conviene revisar los términos de uso comercial y las obligaciones de atribución antes de producción.
- Dependencia de runtime: la aceleración NPU requiere FastRPC operativo y, en el portátil de pruebas, una biblioteca FastRPC modificada localmente; el firmware y los controladores del dispositivo son independientes.
- El tamaño de contexto, lote y microbatch deben dimensionarse para la pregunta formateada completa (el lanzador los fija con `CTX`).
- Las diferencias de backend (CPU frente a NPU) pueden afectar las puntuaciones tanto como la cuantización; las comprobaciones puntuales en CPU mostraron diferencias absolutas de probabilidad de hasta 0,00813.
- El autor indica el uso de OpenAI Codex para escribir y probar el código, construir las cuantizaciones, ejecutar los benchmarks y preparar la documentación; conviene tenerlo en cuenta al auditar el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/Jpluethe/Nemotron-3.5-Decision-8B-Snapdragon-X2-GGUF
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- GGUF BF16 de ggml-org: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Repositorio del autor (código y resultados): https://github.com/JLuethe/snapdragon-x2-nemotron-decision
- Benchmarks y reportes: https://github.com/JLuethe/snapdragon-x2-nemotron-decision/tree/main/results/x2
- Reproducción de la conversión: https://github.com/JLuethe/snapdragon-x2-nemotron-decision/blob/main/EXPERIMENTS.md
- Conjunto "Patch These": https://github.com/JLuethe/patch-these
- Perfil del autor: https://github.com/JLuethe
