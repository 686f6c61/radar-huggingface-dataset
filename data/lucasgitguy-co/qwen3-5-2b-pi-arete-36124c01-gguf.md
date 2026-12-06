# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01-GGUF es un modelo de lenguaje de solo texto derivado de Qwen/Qwen3.5-2B mediante un ajuste fino piloto con adaptadores LoRA de atención fusionados en los pesos. Lo publica el usuario Lucasgitguy-co como una release experimental orientada a tareas de tipo "Pi" (entornos de software aislados con verificadores ocultos), empaquetada en formato GGUF para su uso con llama.cpp. Cuenta con 1.881.825.088 parámetros totales y mantiene la arquitectura densa de su modelo padre.

La característica más relevante de esta publicación es que su propia puerta de calidad ("release gate") figura como FALLIDA: el autor declara explícitamente que el entrenamiento no mejoró al modelo base en las tareas Pi reservadas (0/2 frente a 0/2 del punto de partida) y recomienda el modelo original como opción más segura. El modelo se publica "tal cual" para que el resultado pueda inspeccionarse, no como un artefacto listo para producción.

El interés técnico reside en su metodología de cuantización dinámica: los archivos `*-dyn-*.gguf` emplean una matriz de importancia (imatrix) generada a partir de un conjunto de calibración propio, asignando más bits a embeddings, salida, atención V, FFN down y bloques de borde, con divergencia KL medida frente a BF16. El repositorio ocupa 5,3 GB y acumula 273 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de Qwen3.5-2B) con adaptadores LoRA de atención fusionados |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (según el comando de ejemplo de llama-server) |
| Tipos de cuantizacion | Q4_K_M (ejemplo de uso), Q3_K_M, Q4_K_M, Q5_K_M en variantes dinámicas (`*-dyn-*`) y variantes planas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura densa de Qwen/Qwen3.5-2B, revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`. Sobre esa base se entrenaron adaptadores LoRA de atención durante 64 actualizaciones, usando 8 turnos Pi verificados y 896 ejemplos filtrados del dataset Arete. Los adaptadores se fusionaron posteriormente en los pesos, de modo que el checkpoint distribuido no requiere cargar adaptadores por separado.

Los turnos Pi de entrenamiento no fueron generados por el propio modelo: proceden de MiniCPM5, que produjo 11 turnos que pasaron el verificador en la tarea `task_00000_3fb526`. Este modelo no superó ninguno de sus 10 intentos de entrenamiento propios, por lo que se entrenó con esas respuestas del profesor, re-renderizadas en su propio formato de chat. Los rollouts Pi se ejecutaron sobre tareas de software aisladas con verificadores ocultos, y los datasets empleados son NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. La innovación destacable no está en la arquitectura sino en el pipeline de cuantización dinámica con imatrix propia, inspirado en el método de Unsloth pero desarrollado de forma independiente (herramienta lvw-calibrate).

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Ejecución de tareas Pi: interacción con entornos de software aislados y emisión de llamadas a herramientas (tool calls) validadas por verificadores; la model card reporta 33 llamadas Pi válidas frente a 30 del modelo denso de partida.
- Respuesta a formato de elección forzada ("direct letter answers"): 14/14 correctas, igual que el modelo base.
- Cuestionario cívico: 14/14 correctas, sin degradación respecto al punto de partida.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como servidor.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible (modelo declarado de solo texto).

## Casos de uso

- Inspección de resultados de ajuste fino: dado que la release gate falló, el caso de uso principal es reproducir y auditar el experimento, comparando el comportamiento del modelo ajustado con el base en las mismas tareas Pi.
- Evaluación de cuantización dinámica: los archivos `*-dyn-*` permiten estudiar el efecto de la imatrix propia sobre la divergencia KL (por ejemplo, 0,014507 en dyn-Q4_K_M frente a 0,03261 en Q4_K_M plano) en un modelo pequeño y desplegable en local.
- Servidor local de chat con llama.cpp: el comando documentado (`llama-server -hf ...:Q4_K_M --alias pi-moe --jinja -c 8192`) permite levantar un endpoint compatible con la configuración de Pi en hardware modesto.
- Pruebas de formato de elección forzada: útil para validar pipelines que exigen respuestas directas tipo letra, dado el 14/14 reportado en esa métrica.
- Investigación sobre destilación desde profesor: el modelo ejemplifica el uso de respuestas de MiniCPM5 re-renderizadas para entrenar un alumno de 2B, útil como referencia metodológica.
- Benchmark de throughput en CPU/GPU de gama baja: la model card reporta 21,12 tokens generados por segundo en respuestas cívicas abiertas con el runtime indicado, lo que sirve como referencia de latencia para despliegues pequeños.

## Benchmarks y rendimiento

| Medición local (piloto) | Denso (base) | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 2 | 0 | 0 |
| Cuestionario cívico correcto / 14 | 14 | 14 |
| Respuestas directas por letra / 14 | 14 | 14 |
| Llamadas Pi válidas | 30 | 33 |

| Archivo de cuantización | MiB | KLD | MiB plano | KLD plano |
|---|---:|---:|---:|---:|
| dyn-Q3_K_M | 1023,6 | 0,07513 | 1058,9 | 0,123615 |
| dyn-Q4_K_M | 1248,1 | 0,014507 | 1225,7 | 0,03261 |
| dyn-Q5_K_M | 1535,8 | 0,003581 | 1351,1 | 0,009167 |

Rendimiento observado: 21,12343693056984 tokens generados por segundo en respuestas cívicas abiertas, con el runtime `version: 1.0.0-dev (build 1, commit ad9d9e8)`, compilado con GNU 14.2.0 para Linux x86_64. La propia model card advierte que se trata de evaluaciones piloto pequeñas y que la suite no establece neutralidad política general, capacidad de código amplia ni comportamiento de rechazo global.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0 GB para dyn-Q3_K_M, 1,25 GB para dyn-Q4_K_M y 1,5 GB para dyn-Q5_K_M, según los tamaños en MiB de la tabla de cuantizaciones.
- Cabe holgadamente en GPU de consumo: cualquier tarjeta con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), y también en CPU con llama.cpp.
- GPU de datacenter (A100, H100) no aportan ventaja significativa por el tamaño reducido del modelo; el cuello de botella sería la sobrecarga de gestión, no la memoria.
- Despliegue: llama.cpp mediante `llama-server` con flag `--jinja` y contexto de 8192; el formato GGUF es compatible con Ollama y otras herramientas basadas en llama.cpp. vLLM y TGI no están indicados en la información disponible para GGUF.
- Throughput de referencia: 21,12 tokens/s en el entorno de medición indicado; la latencia por token dependerá del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01 | 1,88 B | 8192 | 0/2 tareas Pi; 14/14 cívico | no disponible | GGUF en HF |
| Qwen/Qwen3.5-2B (base) | 1,88 B | no disponible | 0/2 tareas Pi; 14/14 cívico | no disponible | HF |
| MiniCPM5 (profesor de los turnos Pi) | no disponible | no disponible | 11 turnos verificados en task_00000_3fb526 | no disponible | no disponible |

La comparación con el modelo base es la más directa: comparten arquitectura y parámetros, y las métricas piloto son idénticas salvo en llamadas Pi válidas (33 frente a 30), sin mejora en tareas superadas. MiniCPM5 aparece únicamente como fuente de los turnos de entrenamiento, no como alternativa desplegable equivalente en esta ficha.

## Limitaciones y advertencias

- La release gate está declarada como FALLIDA por el propio autor: el ajuste no mejora al modelo base en las tareas Pi reservadas y el modelo base se recomienda como opción más segura.
- El modelo no superó ninguno de sus 10 intentos de entrenamiento Pi; los turnos usados para entrenar provienen de otro modelo (MiniCPM5).
- Licencia no disponible: no puede asumirse uso comercial sin consultar las tarjetas del modelo y datasets upstream, tal como indica la model card.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- Riesgo de alucinación no evaluado en la información proporcionada; las evaluaciones son pilotos pequeños y no miden comportamiento general.
- La suite de evaluación no establece neutralidad política amplia, capacidad de código general ni comportamiento de rechazo global, según advierte el autor.
- El contexto documentado en el ejemplo es de 8192 tokens; no se especifica si el modelo soporta ventanas mayores.
- Los benchmarks de cuantización (KLD) miden fidelidad respecto a BF16, no calidad de tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF
- Conjunto de calibración: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01/tree/main/calibration
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset NousResearch/arete-data-pairs: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
