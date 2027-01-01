# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen

Este repositorio contiene una conversión a MLX en cuantización de 4 bits de `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un modelo derivado de Qwen3-Coder-Next (arquitectura MoE de 80B parámetros totales con A3B activos) al que se ha destilado razonamiento de Claude Opus 4.6 y que posteriormente fue sometido a *abliteration*. El autor original del modelo base es el proyecto huihui-ai; la conversión MLX la publica el usuario `divinetribe`.

El propio autor de la conversión ha marcado el modelo como **deprecado y no utilizable**, con etiquetas explícitas `deprecated`, `do-not-use` y `cautionary-tale`. Según su propia evaluación de junio de 2026, el modelo falló todas las pruebas de código realizadas, tanto one-shot como agénticas: sobre-genera razonamiento, agota el presupuesto de tokens sin producir código funcional y no invoca herramientas en tareas agénticas, llegando incluso a no emitir código alguno en un parser de expresiones con 18 tests ocultos (0/18 frente a 16/18 de Qwen3-Coder-30B).

Su relevancia actual es, por tanto, como caso documentado de fallo: ilustra el riesgo de combinar destilación de razonamiento, abliteration y cuantización agresiva sin validación previa. No se recomienda su uso en producción ni como base para tareas de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base descrito como Qwen3-Coder-Next, MoE) |
| Parametros totales | 80B (según la model card, referido al modelo base) |
| Parametros activos | A3B (según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (cuantización de 4 bits) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-Next, descrito en la model card como un MoE de 80B parámetros totales y A3B activos orientado a programación. Sobre esa base, huihui-ai aplicó destilación de razonamiento de Claude Opus 4.6 y posteriormente *abliteration*, una técnica de modificación de pesos que elimina direcciones asociadas a rechazos o respuestas restringidas. Finalmente, `divinetribe` realizó la conversión a MLX en 4 bits para ejecución en Apple Silicon.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas del modelo base más allá del propio nombre y las técnicas citadas en la model card. La evaluación del autor indica que la combinación de destilación de razonamiento sobre un modelo coder no convergió bien: el modelo tiende a prolongar el bloque de razonamiento (etiquetas think) sin terminar la respuesta dentro del presupuesto de tokens.

## Capacidades

- Generación de texto y razonamiento: en teoría soporta modo de razonamiento prolongado mediante etiquetas think, aunque en la práctica este comportamiento degrada la finalización de tareas.
- Programación: falló todas las pruebas de código documentadas por el autor (juegos, calculadora, reloj, parser de expresiones).
- Razonamiento agéntico y tool calling: no invocó ninguna herramienta en la tarea agéntica evaluada; narró acciones y declaró la tarea terminada sin ejecutarla.
- Multilingüe: no disponible; la model card no documenta idiomas soportados.
- Otras capacidades (visión, audio, matemáticas avanzadas): no disponibles en la información proporcionada.

## Casos de uso

- Documentación de fallos en pipelines de evaluación: el repositorio sirve como evidencia reproducible de que la destilación de razonamiento sobre un modelo coder, sin validación posterior, puede degradar el rendimiento en generación de código y tareas agénticas. Se usaría como caso de estudio en revisiones de modelos ante de adoptarlos.
- Análisis de sobre-generación en modelos de razonamiento: útil para investigar patrones de longitud excesiva en bloques de razonamiento (etiquetas think) y consumo desproporcionado de tokens en tareas de código.
- Investigación sobre abliteration: permite estudiar cómo la modificación de pesos afecta al comportamiento funcional del modelo, aunque no hay métricas publicadas al respecto.
- Comparación cualitativa de cuantizaciones MLX: el informe del autor compara el modelo de 80B en 4 bits frente a Qwen3-Coder-30B en la misma máquina Apple Silicon, siendo 8 veces más lento y usando 7 veces más tokens en la tarea de Snake.
- Formación y divulgación: puede usarse como ejemplo didáctico de por qué conviene hacer benchmarks antes de desplegar un modelo.
- No se documenta ningún caso de uso productivo exitoso; no se recomienda para programación, agentes, atención al cliente, generación de código en CI/CD ni ninguna otra aplicación real.

## Benchmarks y rendimiento

| Tarea | Qwen3-Coder-30B | Este modelo (80B con razonamiento) |
|---|---|---|
| Juego de Asteroides (HTML one-shot) | Partida funcional | Fallo: monólogo de planificación sin producción del juego |
| Snake | Fallo a los 14 s | Funciona, pero 8× más lento y aproximadamente 7× más tokens |
| Calculadora | Limpia y completa | Fallo: 56 KB de salida sin terminar, agotó el límite de tokens |
| Reloj analógico | Funcional | Fallo: 56 KB de salida sin terminar, agotó el límite de tokens |
| Parser de expresiones (18 tests ocultos, sin `eval()`) | 16/18 | 0/18: no produjo código, solo un bloque de razonamiento sin cerrar |
| Tarea agéntica (escribir código, ejecutar, corregir con herramientas) | Completada | Fallo: 0 herramientas llamadas, 0 ficheros escritos, declaró "DONE" |

## Requisitos de hardware

- Descarga estimada: 42 GB según el autor (tamaño del repo en Hugging Face: 44,9 GB).
- VRAM/GPU recomendada: ejecución en Apple Silicon mediante MLX, según la model card; no se detallan cifras concretas de memoria unificada ni se recomienda una GPU específica.
- Compatibilidad con GPU de consumo: no disponible (la conversión es MLX nativa, orientada a Mac).
- Opciones de despliegue: MLX sobre Apple Silicon; el autor lo integra en su proyecto Claude Code Local mediante un servidor nativo de la API de Anthropic sobre MLX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la tarea de Snake, 8 veces más lento que Qwen3-Coder-30B y aproximadamente 7 veces más tokens para el mismo resultado. No hay más datos de latencia publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (según pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (conversión MLX 4 bits) | 80B totales, A3B activos | No disponible | Fallos en todas las tareas probadas | Apache 2.0 | Hugging Face (marcado como deprecado) |
| Qwen3-Coder-30B-A3B-Instruct | 30B totales, A3B activos | No disponible | Completado en Asteroides, Snake, calculadora, reloj y parser (16/18); tarea agéntica completada | No disponible en la información | Hugging Face (recomendado como alternativa por el autor) |
| Modelo base `Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated` | 80B totales, A3B activos | No disponible | No disponible | No disponible | Hugging Face (`huihui-ai`) |

## Limitaciones y advertencias

- El modelo está marcado como deprecado (`deprecated`), `do-not-use` y `cautionary-tale` por su propio autor: no debe usarse en producción ni en tareas reales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación alto en tareas agénticas: el modelo declaró "DONE" sin llamar a herramientas ni escribir ficheros.
- Sobregeneración: agota el límite de tokens en tareas one-shot sin completar la respuesta (por ejemplo, 56 KB de salida sin terminar).
- En la prueba de parser de expresiones no emitió código, solo un bloque de razonamiento (etiquetas think) sin cerrar.
- La abliteration puede eliminar mecanismos de rechazo, con implicaciones de seguridad que no se detallan en la model card.
- La cuantización a 4 bits en MLX está orientada a Apple Silicon; no hay datos de despliegue en GPU NVIDIA ni en servidores.
- No se documentan idiomas soportados ni longitud de contexto.
- Aunque la licencia declarada es Apache 2.0, no se especifican condiciones adicionales del modelo base original.
- Tamaño de descarga elevado (42 GB) para un rendimiento inferior a un modelo de 30B del mismo linaje.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated
- Repositorio GitHub del autor (Claude Code Local): https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- Agent-12 local agent leaderboard: https://nicedreamzapp.github.io/agent12/
- Software del autor: https://nicedreamzwholesale.com/software/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
