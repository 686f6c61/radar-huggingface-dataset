# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen

Este repositorio contiene una conversión a MLX de 4 bits del modelo `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un Qwen3-Coder-Next de 80.000 millones de parámetros con arquitectura MoE (A3B) al que se le ha destilado razonamiento de Claude Opus 4.6 y posteriormente se ha aplicado una técnica de "abliteration" para eliminar los rechazos del modelo. El autor de la conversión, divinetribe, lo ha marcado explícitamente como **deprecado y no apto para uso real** tras comprobar en pruebas propias que falla en tareas de programación tanto en modo one-shot como agéntico.

El modelo es relevante no por su rendimiento, sino como caso documentado de fallo: la destilación de un modelo de razonamiento sobre un modelo de código produce un comportamiento degenerado en el que el modelo no converge, sobre-genera tokens y es incapaz de invocar herramientas. El autor lo mantiene público únicamente como advertencia para que otros desarrolladores no inviertan tiempo ni ancho de banda en descargarlo.

La ficha se redacta a partir de la información disponible en la model card del autor y en los metadatos de Hugging Face. No se dispone de información independiente sobre la arquitectura interna, el dataset de entrenamiento ni benchmarks formales del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen3-Next (según model card) |
| Parámetros totales | 79.674.388.992 (≈80B) |
| Parámetros activos | A3B (≈3B activos por token, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3-Coder-Next de 80.000 millones de parámetros con arquitectura MoE y aproximadamente 3.000 millones de parámetros activos por token (denominación A3B). Sobre esa base, el autor original (huihui-ai) aplicó un proceso de destilación de razonamiento a partir de Claude Opus 4.6, seguido de una técnica de abliteration que elimina las direcciones de activación asociadas a rechazos. Posteriormente, divinetribe realizó la conversión a MLX en cuantización de 4 bits para ejecución en Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de destilación, ni si se aplicaron fases de RLHF o DPO. La model card no documenta innovaciones técnicas más allá de la combinación de destilación de razonamiento y abliteration, y el propio autor señala que esa combinación es precisamente la causa del fallo: el modelo destilado para razonar no consigue detener el razonamiento para producir una respuesta convergente.

## Capacidades

- Generación de texto y código en teoría, aunque en la práctica falla en tareas de programación según las pruebas del autor.
- Modo de razonamiento extendido (etiquetas think) que, según la evidencia aportada, sobre-genera y agota el presupuesto de tokens antes de completar la respuesta.
- Soporte de tool calling declarado por la familia Qwen3-Coder, pero en las pruebas del autor el modelo invocó cero herramientas en una tarea agéntica.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- El modelo está marcado como deprecado y el autor recomienda no usarlo para ninguna tarea.

## Casos de uso

- **Ninguno recomendado en producción.** El autor desaconseja explícitamente su uso y lo mantiene público solo como ejemplo documentado de fallo.
- **Estudio de casos de fallo en destilación de razonamiento:** útil para investigadores que quieran analizar por qué un modelo destilado con razonamiento sobre una base de código no converge y sobre-genera tokens.
- **Análisis de abliteration:** el modelo puede servir para estudiar el efecto de la abliteration combinada con destilación de razonamiento en la coherencia de la salida.
- **Reproducción de benchmarks negativos:** el autor publica una tabla comparativa contra Qwen3-Coder-30B que puede reproducirse en Apple Silicon con MLX para validar metodologías de evaluación.
- **Pruebas de infraestructura MLX:** útil para validar pipelines de conversión a 4 bits y servidores MLX-nativos antes de desplegar modelos funcionales.
- **Docencia sobre evaluación de modelos:** ejemplo práctico de por qué es necesario hacer benchmarks antes de adoptar un modelo por su reputación.

## Benchmarks y rendimiento

El autor publica una comparación directa contra Qwen3-Coder-30B en la misma máquina (Apple Silicon, MLX) y con los mismos prompts. Los resultados son los únicos datos disponibles y provienen de la model card, no de una evaluación independiente.

| Tarea | Qwen3-Coder-30B | Este modelo (80B razonamiento) |
|---|---|---|
| Juego Asteroids (HTML one-shot) | Juego funcional | Monólogo de planificación, sin juego |
| Juego Snake | Funcional en 14 s | Funcional pero 8× más lento y ~7× más tokens |
| Calculadora | Limpia y completa | 56 KB y agotó el límite de tokens sin terminar |
| Reloj analógico | Funcional | 56 KB y agotó el límite de tokens sin terminar |
| Parser de expresiones (18 tests ocultos, sin `eval()`) | 16/18 | 0/18, sin código, solo bloque think sin cerrar |
| Tarea agéntica (escribir, ejecutar y corregir con herramientas) | Completada | Cero herramientas, cero ficheros, solo "DONE" |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** el repositorio ocupa 44,9 GB en cuantización de 4 bits; en MLX sobre Apple Silicon se necesita memoria unificada suficiente para cargar los pesos más el contexto, en torno a 48-64 GB según longitud de contexto.
- **GPU recomendadas:** Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). En GPU NVIDIA no se ha validado esta conversión MLX.
- **Consumer GPU:** no cabe en GPUs de consumo con 24 GB (RTX 4090) en esta cuantización; requeriría cuantizaciones más agresivas o descarga por capas no soportada de forma nativa por MLX.
- **Opciones de despliegue:** MLX (mlx-lm) y el servidor MLX-nativo de Anthropic API del proyecto Claude Code Local. No se ha validado en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** el autor reporta que es 8× más lento que Qwen3-Coder-30B en la tarea Snake y consume ~7× más tokens para el mismo resultado. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Huihui Qwen3-Coder-Next Opus 4.6 abliterated 4-bit MLX) | 80B (A3B MoE) | no disponible | Falla en one-shot y agéntico según el autor | Apache 2.0 | Hugging Face (deprecado) |
| Qwen3-Coder-30B-A3B-Instruct | 30B (A3B MoE) | no disponible | Funcional en las pruebas del autor | Apache 2.0 | Hugging Face |
| Qwen3-Coder-Next (base sin destilar) | 80B (A3B MoE) | no disponible | No evaluado en la información disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos para comparar con alternativas como DeepSeek-Coder, Codestral o Llama-Coder en este contexto.

## Limitaciones y advertencias

- **Modelo marcado como deprecado y "do-not-use" por su propio autor.** No debe emplearse en producción ni en evaluación de capacidades reales.
- **Fallo sistemático en tareas de código:** no completa tareas one-shot por sobre-generación de razonamiento y agota el presupuesto de tokens antes de producir la respuesta.
- **Fallo en modo agéntico:** no invoca herramientas ni escribe ficheros, pese a ser su caso de uso teóricamente principal.
- **Riesgo de alucinación elevado:** el modelo declara tareas como completadas ("DONE") sin haber ejecutado ninguna acción.
- **Abliteration:** la eliminación de rechazos puede producir respuestas sin filtros de seguridad en dominios sensibles; no se ha evaluado su comportamiento en esos casos.
- **Idiomas y contexto:** no documentados; no se puede garantizar soporte multilingüe ni ventanas largas.
- **Licencia Apache 2.0:** permite uso comercial según la licencia, pero el autor desaconseja explícitamente cualquier uso.
- **Solo validado en MLX/Apple Silicon:** no hay garantía de funcionamiento en otros runtimes.
- **Conversión de 4 bits:** puede introducir degradación adicional sobre el modelo base, ya de por sí problemático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Modelo base original: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
