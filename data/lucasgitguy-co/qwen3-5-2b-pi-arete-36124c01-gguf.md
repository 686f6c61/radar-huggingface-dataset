# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01-GGUF es un ajuste fino experimental del modelo base Qwen/Qwen3.5-2B, publicado por el usuario Lucasgitguy-co en formato GGUF para su uso con llama.cpp. Se trata de un "piloto" de texto que aplica adaptadores LoRA de atención fusionados en los pesos, entrenados sobre pares de datos de Arete y conjuntos de entornos de evaluación de tareas Pi (termgrade). El objetivo declarado era mejorar el rendimiento en tareas Pi retenidas y en un cuestionario cívico, pero la propia model card indica que la puerta de liberación falló: el modelo no supera al modelo base en las tareas Pi retenidas (0/2 frente a 0/2).

El modelo conserva la arquitectura densa de su padre Qwen3.5-2B, con aproximadamente 1.881 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 5,3 GB (incluyendo múltiples cuantizaciones). Se publica bajo licencia Apache 2.0 y está etiquetado únicamente para inglés. Su relevancia es principalmente como artefacto de investigación reproducible: documenta un experimento de ajuste fino con resultados negativos y ofrece cuantizaciones dinámicas calibradas con una matriz de importancia propia. El autor recomienda explícitamente usar el modelo base como opción más segura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de Qwen/Qwen3.5-2B) con adaptadores LoRA de atención fusionados |
| Parametros totales | 1.881.825.088 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF: Q3_K_M, Q4_K_M, Q5_K_M, y variantes dinámicas `dyn-Q3_K_M`, `dyn-Q4_K_M`, `dyn-Q5_K_M` |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc` y mantiene su arquitectura densa. Sobre él se entrenaron adaptadores LoRA de atención durante 64 actualizaciones, usando 8 turnos Pi verificados y 896 ejemplos filtrados de Arete. Los adaptadores se fusionaron posteriormente en los pesos. Los turnos Pi utilizados provienen de MiniCPM5 (11 turnos que pasaron el verificador de la tarea `task_00000_3fb526`), ya que este modelo no superó ninguno de sus propios 10 intentos de entrenamiento; los turnos se re-renderizaron en el formato de chat propio del modelo.

Los conjuntos de datos citados son NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. Las evaluaciones piloto locales incluyen tareas Pi retenidas, un cuestionario cívico de 14 preguntas y respuestas directas de opción forzada de 14 ítems. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO. Como innovación técnica destacable, el autor publica cuantizaciones dinámicas generadas con una matriz de importancia (`imatrix.gguf`) propia, con más bits asignados a embeddings, salida, atención V, FFN down y bloques de borde; el método se describe como propio, inspirado en las cuantizaciones dinámicas de Unsloth.

## Capacidades

- Generación de texto en inglés, con formato conversacional y compatibilidad con plantillas de chat (`--jinja` en llama.cpp).
- Soporte de llamadas a herramientas (tool calling): la model card reporta 33 llamadas Pi válidas frente a 30 del modelo denso base.
- Ejecución de tareas Pi con verificadores ocultos en entornos de software aislados, aunque sin superar al modelo base en las tareas retenidas.
- Respuestas en formato de opción forzada ("direct letter answers"), con 14/14 correctas en la evaluación piloto.
- Capacidad de responder un cuestionario cívico de 14 preguntas con 14/14 correctas.
- Sin capacidades multimodales, de audio ni de visión declaradas.
- No se documentan modos de razonamiento extendido ni etiquetas think.

## Casos de uso

- **Investigación sobre ajuste fino con resultados negativos**: el modelo sirve como caso reproducible de un experimento LoRA que no superó la puerta de liberación, útil para estudiar qué configuraciones de datos y pasos de entrenamiento no producen mejora en tareas Pi.
- **Evaluación de cuantizaciones dinámicas**: los archivos `dyn-*.gguf` permiten comparar divergencia KL frente a cuantizaciones planas del mismo tipo (por ejemplo, KLD 0,014507 frente a 0,03261 en Q4_K_M), lo que resulta útil para validar metodologías de calibración con imatrix.
- **Despliegue local ligero con llama.cpp**: el modelo cabe en un servidor `llama-server` con `-c 8192` y cuantización Q4_K_M (aproximadamente 1,2 GB), adecuado para pruebas de integración de la pila Pi en máquinas de desarrollo.
- **Pruebas de integración de agentes Pi**: permite validar el flujo de configuración de proveedores (`pi-models.json`) y la selección de `local/pi-moe` antes de pasar a un modelo base o a un modelo más capaz.
- **Evaluación de respuestas en formato forzado**: su rendimiento de 14/14 en respuestas directas de letra lo hace utilizable como banco de pruebas para medir conformidad con formatos de respuesta restringidos.
- **Prototipado de asistentes conversacionales en inglés**: con 21,12 tokens generados por segundo en respuestas cívicas abiertas (medición del autor en Linux x86_64), es viable para demostraciones interactivas de baja concurrencia.
- **Referencia de trazabilidad de entrenamiento**: el run `36124c017192e1a7edf0c02474f5629daba0730cfadd79b3ce46431cca41f4c8` y la carpeta `training/` permiten reproducir o auditar el proceso de ajuste.

## Benchmarks y rendimiento

| Medición local (piloto) | Denso (base) | Esta release | Resultado |
|---|---:|---:|---|
| Tareas Pi superadas / 2 | 0 | 0 | FAIL |
| Tareas resueltas editando y probando | — | 0 | FAIL |
| Cuestionario cívico correcto / 14 | 14 | 14 | pass |
| Respuestas directas de letra / 14 | 14 | 14 | pass |
| Llamadas Pi válidas | 30 | 33 | — |

Rendimiento de ejecución reportado por el autor: 21,12343693056984 tokens generados por segundo en respuestas cívicas abiertas, con el runtime `version: 1.0.0-dev (build 1, commit ad9d9e8) built with GNU 14.2.0 for Linux x86_64`.

| Archivo dinámico | MiB | KLD | MiB plano | KLD plano |
|---|---:|---:|---:|---:|
| `dyn-Q3_K_M` | 1023,6 | 0,07513 | 1058,9 | 0,123615 |
| `dyn-Q4_K_M` | 1248,1 | 0,014507 | 1225,7 | 0,03261 |
| `dyn-Q5_K_M` | 1535,8 | 0,003581 | 1351,1 | 0,009167 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que estas evaluaciones son pilotos pequeños y no establecen neutralidad política general, capacidad de programación general ni comportamiento de rechazo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB con `dyn-Q3_K_M`, 1,2 GB con `dyn-Q4_K_M` y 1,5 GB con `dyn-Q5_K_M`, más el overhead de contexto (la configuración de ejemplo usa `-c 8192`).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; el modelo está pensado para ejecución local en CPU o GPU modestas mediante llama.cpp.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria unificada suficiente.
- Opciones de despliegue: `llama-server` de llama.cpp (comando de ejemplo: `llama-server -hf Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF:Q4_K_M --alias pi-moe --jinja -c 8192 --port 8080`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., aunque no se documentan explícitamente).
- Latencia y throughput: 21,12 tokens/s medidos por el autor en respuestas cívicas abiertas sobre Linux x86_64; no se especifica el hardware exacto de esa medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento piloto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01 (este) | 1.881.825.088 | No disponible | 0/2 Pi, 14/14 cívico, 33 llamadas válidas | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible en la información | No disponible | 0/2 Pi, 14/14 cívico, 30 llamadas válidas | No disponible en la información | Hugging Face (revisión `15852e8c...`) |
| MiniCPM5 (proveedor de turnos Pi) | No disponible | No disponible | 11 turnos Pi verificados en `task_00000_3fb526` | No disponible | No disponible en la información |

El modelo base Qwen3.5-2B es la alternativa directa y, según el propio autor, la opción más segura. MiniCPM5 aparece únicamente como fuente de los turnos de entrenamiento, no como comparativa de rendimiento completo.

## Limitaciones y advertencias

- La puerta de liberación falló: el modelo no mejora al base en las tareas Pi retenidas (0/2 en ambos) y no resolvió ninguna tarea editando y probando. El autor recomienda usar el modelo base.
- Riesgo de alucinación no cuantificado; las evaluaciones son pilotos pequeños y no cubren capacidad general de programación ni razonamiento amplio.
- Soporte de idiomas limitado al inglés según la etiqueta de la model card; no se declaran otros idiomas.
- La longitud de contexto no está documentada en la información disponible; la configuración de ejemplo usa 8192 tokens.
- Las mediciones de "neutralidad" se limitan a un cuestionario cívico de 14 preguntas y respuestas de opción forzada; el autor advierte explícitamente que no establecen neutralidad política general.
- Licencia Apache 2.0 en el modelo, pero se recomienda consultar las licencias y procedencias de los modelos y datasets upstream (Qwen/Qwen3.5-2B, NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments).
- Las cuantizaciones dinámicas son un método propio del autor, no afiliado a Unsloth; su validez depende de la metodología `lvw-calibrate`.
- El modelo tiene 860 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin adopción consolidada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF
- Carpeta de calibración: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01/tree/main/calibration
- Herramienta de calibración (lvw-calibrate): https://github.com/Gitguy268/lvw-calibrate
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset NousResearch/arete-data-pairs: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
