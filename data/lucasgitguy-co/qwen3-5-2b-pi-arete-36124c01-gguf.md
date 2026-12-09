# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01-GGUF es un ajuste fino de tipo piloto sobre Qwen/Qwen3.5-2B, publicado por el usuario Lucasgitguy-co en formato GGUF para llama.cpp. El modelo parte del checkpoint `15852e8c16360a2fea060d615a32b45270f8a8fc` del modelo base y se ha entrenado con adaptadores LoRA de atención que posteriormente se fusionaron en los pesos, manteniendo la arquitectura densa del progenitor. Su propósito declarado es mejorar el comportamiento en tareas de tipo "Pi" (interacción con herramientas en entornos de software aislados) combinando turnos verificados generados por MiniCPM5 con ejemplos filtrados del dataset Arete.

El dato más relevante para cualquier evaluador es que la propia model card declara un **release gate FAILED**: el entrenamiento no consiguió que el modelo superara al punto de partida en las tareas Pi reservadas para evaluación (0/2 en ambos casos). El autor lo publica explícitamente para que el resultado pueda inspeccionarse y recomienda usar el modelo base como opción más segura. No se trata, por tanto, de un modelo destinado a producción, sino de un artefacto de experimentación reproducible.

El interés técnico del repositorio reside menos en el modelo en sí y más en la infraestructura que lo acompaña: cuantizaciones dinámicas con importance matrix propias (estilo Unsloth pero con método independiente), conjuntos de calibración y held-out publicados, y documentación del proceso de entrenamiento. El modelo tiene 1.881.825.088 parámetros y el repositorio ocupa 5,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-2B) con adaptadores LoRA de atención fusionados |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF: Q4_K_M (ejemplo de uso), Q3_K_M, Q4_K_M, Q5_K_M en variantes dinámicas (`*-dyn-*`) y variantes planas |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card remite a las licencias del modelo y datasets upstream) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura densa del Qwen3.5-2B original. Sobre ella se entrenaron adaptadores LoRA de atención durante 64 actualizaciones, usando 8 turnos Pi verificados y 896 ejemplos filtrados del dataset NousResearch/arete-data-pairs; posteriormente los adaptadores se fusionaron en los pesos. Los turnos Pi empleados no los generó este modelo, sino MiniCPM5: 11 turnos que pasaron el verificador de la tarea `task_00000_3fb526`, re-renderizados en el formato de chat propio del modelo. El propio modelo no superó ninguno de sus 10 intentos de entrenamiento.

Los datos de entrenamiento se complementan con los datasets harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. Las evaluaciones piloto se realizaron con rollouts Pi sobre tareas de software aisladas con verificadores ocultos. El repositorio incluye además un método propio de cuantización dinámica (`lvw-calibrate`, inspirado en el enfoque de Unsloth pero no afiliado) que asigna más bits a embeddings, salida, atención V, FFN down y bloques de borde, con conjuntos de calibración y held-out publicados.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Llamada a herramientas (tool calling) en el marco Pi: la model card reporta 33 llamadas a herramientas Pi válidas frente a 30 del modelo denso de partida.
- Ejecución de tareas de software en entornos aislados con verificadores ocultos (capacidad objetivo del ajuste, aunque sin mejora medida).
- Respuestas de opción forzada: 14/14 respuestas directas de letra correctas, igual que el modelo base.
- Cuestionario cívico: 14/14 correctas, igual que el modelo base.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- **Inspección de resultados de ajuste fino**: el caso de uso principal y explícito del autor es examinar por qué el entrenamiento no mejoró al modelo base en tareas Pi, comparando los artefactos de calibración y entrenamiento incluidos en el repositorio.
- **Reproducción de pipelines de cuantización dinámica**: los ficheros `*-dyn-*` y el conjunto de calibración permiten validar el método `lvw-calibrate` midiendo divergencia KL frente a BF16 en texto held-out (por ejemplo, 0,014507 para dyn-Q4_K_M frente a 0,03261 para Q4_K_M plano).
- **Despliegue local ligero con llama.cpp**: con ~1,88 mil millones de parámetros y cuantizaciones de 1 a 1,5 GB, cabe en equipos de consumo para pruebas de integración del servidor `llama-server` con plantilla Jinja y contexto de 8192.
- **Banco de pruebas de tool calling en entornos aislados**: útil para montar el arnés de evaluación Pi (tareas de software con verificadores ocultos) y comparar tasas de llamadas válidas entre checkpoints.
- **Evaluación de formatos de respuesta forzada**: el conjunto de 14 preguntas de letra directa sirve como prueba de regresión de cumplimiento de formato tras un ajuste.
- **Estudio de transferencia de profesor a alumno**: el modelo se entrenó sobre turnos generados por MiniCPM5, por lo que es un caso práctico para analizar destilación de trayectorias verificadas en un modelo pequeño.

## Benchmarks y rendimiento

| Medición piloto local | Denso (base) | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 2 | 0 | 0 |
| Cuestionario cívico correcto / 14 | 14 | 14 |
| Respuestas directas de letra / 14 | 14 | 14 |
| Llamadas a herramientas Pi válidas | 30 | 33 |

| Fichero GGUF | MiB | KLD | MiB (plano) | KLD (plano) |
|---|---:|---:|---:|---:|
| dyn-Q3_K_M | 1023,6 | 0,07513 | 1058,9 | 0,123615 |
| dyn-Q4_K_M | 1248,1 | 0,014507 | 1225,7 | 0,03261 |
| dyn-Q5_K_M | 1535,8 | 0,003581 | 1351,1 | 0,009167 |

Rendimiento observado: 21,12343693056984 tokens generados por segundo de extremo a extremo en respuestas cívicas abiertas, con runtime `version: 1.0.0-dev (build 1, commit ad9d9e8)`, compilado con GNU 14.2.0 para Linux x86_64. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0 GB para dyn-Q3_K_M, 1,25 GB para dyn-Q4_K_M y 1,5 GB para dyn-Q5_K_M, más overhead de contexto y del servidor.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; no se requieren A100 ni H100 para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server -hf Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF:Q4_K_M --alias pi-moe --jinja -c 8192 --port 8080`; integración con el cliente Pi mediante `pi-models.json`.
- Latencia y throughput: 21,12 tokens/s de extremo a extremo en la medición del autor sobre respuestas cívicas abiertas; no se dispone de otras cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01 | ~1,88 mil M | No disponible | 0/2 tareas Pi; 33 llamadas válidas | No disponible | GGUF en HF |
| Qwen/Qwen3.5-2B (base) | ~1,88 mil M | No disponible | 0/2 tareas Pi; 30 llamadas válidas | No disponible | Pesos originales en HF |
| MiniCPM5 (profesor de turnos Pi) | No disponible | No disponible | Generó 11 turnos verificados | No disponible | No disponible en la información |

El modelo base es la alternativa directa y, según el propio autor, la opción más segura. No se dispone de datos suficientes para comparar con otras familias de tamaño similar.

## Limitaciones y advertencias

- **Release gate fallido**: el ajuste no mejora al modelo base en las tareas Pi reservadas (0/2 en ambos); el autor recomienda usar Qwen/Qwen3.5-2B.
- **Evaluaciones piloto muy pequeñas**: 2 tareas Pi y 14 preguntas por prueba; la suite no establece neutralidad política general, capacidad de código amplia ni comportamiento de rechazo.
- **Riesgo de alucinación**: no evaluado en la información proporcionada; al ser un modelo de 1,88 mil millones de parámetros, la fiabilidad factual es limitada.
- **Sesgos**: no documentados; el cuestionario cívico de 14 preguntas no es una medida suficiente de sesgo.
- **Licencia**: no disponible en el repositorio; es imprescindible consultar las licencias del modelo base Qwen y de los datasets upstream antes de cualquier uso comercial.
- **Idiomas**: no especificados; no hay garantía de rendimiento en castellano.
- **Contexto**: no documentado; el ejemplo de despliegue fija 8192 tokens, pero no se confirma como máximo del modelo.
- **Procedencia de los datos**: los turnos Pi provienen de MiniCPM5 y los ejemplos de Arete están filtrados; conviene revisar las condiciones de uso de esos datasets.
- **No usar en producción** sin una evaluación propia: el artefacto está pensado para inspección del resultado del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF
- Repositorio de calibración y conjuntos de datos: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01/tree/main/calibration
- Herramienta de cuantización dinámica: https://github.com/Gitguy268/lvw-calibrate
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Termgrade train harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset Termgrade environments: https://huggingface.co/datasets/ai-and/termgrade-environments
