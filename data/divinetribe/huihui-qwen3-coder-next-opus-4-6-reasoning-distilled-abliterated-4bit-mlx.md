# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen

Este repositorio contiene una conversión a MLX en cuantización de 4 bits del modelo `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un Qwen3-Coder-Next de 80B totales con arquitectura MoE (A3B, aproximadamente 3B activos) al que se le ha destilado razonamiento de Claude Opus 4.6 y posteriormente se le ha aplicado una técnica de abliteration. El autor de la conversión es el usuario de Hugging Face `divinetribe` (Matt Macosko), conocido por su proyecto Claude Code Local para ejecución de agentes en Apple Silicon mediante MLX.

El modelo está marcado explícitamente como **deprecated** y **do-not-use** por su propio autor. La model card documenta un benchmark comparativo contra Qwen3-Coder-30B en el que esta variante falla la práctica totalidad de las pruebas, tanto en tareas one-shot como agénticas. El problema central es que el razonamiento destilado impide al modelo converger: sobre-genera tokens de pensamiento, agota el presupuesto de contexto antes de producir código y, en modo agéntico, no invoca herramientas ni escribe ficheros.

La relevancia de esta ficha es doble: por un lado, documenta un caso de fallo técnico concreto en el que la combinación de destilación de razonamiento sobre un modelo de código produce un resultado peor que el modelo base sin destilar; por otro, sirve como advertencia metodológica sobre la adopción de modelos por reputación sin evaluación previa. El repositorio ocupa 44,9 GB y acumula 594 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Coder-Next, A3B), conversión MLX 4-bit |
| Parametros totales | 80B (según model card, no verificado de forma independiente) |
| Parametros activos | ~3B (A3B, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (única variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (4-bit) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3-Coder-Next de 80B totales con arquitectura Mixture-of-Experts y aproximadamente 3B parámetros activos por token (denominación A3B). Sobre esa base, el autor original (`huihui-ai`) aplicó un proceso de destilación de razonamiento a partir de trazas de Claude Opus 4.6, seguido de una técnica de abliteration que elimina direcciones de activación asociadas a rechazos. La model card no aporta detalles sobre el volumen de tokens de entrenamiento, la composición del dataset de destilación ni el método exacto de abliteration empleado.

La conversión publicada en este repositorio es una cuantización a 4 bits en formato MLX, orientada a inferencia en Apple Silicon. No se documentan innovaciones técnicas adicionales en la conversión más allá del cambio de precisión. El fallo observado por el autor (incapacidad de converger, sobre-generación de tokens de razonamiento, bloqueo en la etiqueta think sin cerrar) es consistente con un desajuste entre el modo de razonamiento destilado y el formato de salida esperado por el modelo de código subyacente.

## Capacidades

- Generación de texto y código en teoría, aunque el autor documenta fallos sistemáticos en tareas reales de programación.
- Razonamiento explícito mediante etiquetas think, heredado de la destilación de Opus 4.6.
- Soporte de tool calling declarado en el modelo base, pero no funcional en la práctica según el benchmark del autor (cero invocaciones de herramientas en tarea agéntica).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo agéntico multi-paso: documentado como fallido (el modelo narra acciones y declara "DONE" sin ejecutar nada).
- Capacidad de visión o audio: no disponible.

## Casos de uso

- **Documentación de fallos en pipelines de evaluación**: el repositorio sirve como caso de referencia para ilustrar cómo una destilación de razonamiento mal integrada degrada el rendimiento de un modelo de código. Se usaría como ejemplo negativo en guías de selección de modelos.
- **Investigación sobre abliteration y destilación**: útil para estudiar el efecto combinado de ambas técnicas sobre la capacidad de convergencia de un modelo MoE, comparando sus salidas con las del modelo base sin modificar.
- **Reproducción de benchmarks de agentes en Apple Silicon**: el autor publica un leaderboard (Agent-12) con tareas reales juzgadas por el sistema de ficheros; esta variante puede reproducirse como fila de control.
- **Análisis de sobre-generación de tokens de razonamiento**: permite medir empíricamente cuántos tokens de pensamiento consume un modelo destilado antes de agotar el presupuesto, en tareas como calculadora o reloj analógico.
- **Pruebas de robustez de servidores de inferencia MLX**: útil para validar cómo se comporta un servidor compatible con la API de Anthropic ante un modelo que no cierra sus bloques de razonamiento.
- **Formación y docencia**: ejemplo práctico de por qué conviene hacer benchmark antes de adoptar un modelo, tal como relata el propio autor en la model card.

## Benchmarks y rendimiento

El autor publica una comparativa directa contra Qwen3-Coder-30B en Apple Silicon con MLX, mismos prompts y misma máquina:

| Tarea | Qwen3-Coder-30B | Este modelo (80B reasoning) |
|---|---|---|
| Juego Asteroids (HTML one-shot) | Juego funcional | Monólogo de planificación, sin juego |
| Juego Snake | 14 s | Funcional pero 8× más lento y ~7× más tokens |
| Calculadora | Limpio y completo | 56 KB, alcanzó el límite de tokens sin terminar |
| Reloj analógico | Funcional | 56 KB, alcanzó el límite de tokens sin terminar |
| Parser de expresiones (18 tests ocultos, sin eval()) | 16/18 | 0/18, sin código, bloque think sin cerrar |
| Tarea agéntica (escribir, ejecutar, corregir con herramientas) | Completada | 0 herramientas, 0 ficheros, solo "DONE" |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma verificada. El tamaño del repo es de 44,9 GB en cuantización 4-bit MLX; el autor menciona una descarga de 42 GB. El alcance del recuento de parámetros no está verificado, por lo que no se debe inferir VRAM a partir del tamaño de pesos.
- **GPU recomendadas**: el formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA en esta conversión.
- **Consumer GPU**: no aplicable en el sentido habitual; requiere hardware Apple Silicon con memoria unificada suficiente para alojar ~45 GB de pesos.
- **Opciones de despliegue**: MLX (mlx-lm) y el servidor MLX-native compatible con la API de Anthropic del proyecto Claude Code Local del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta conversión concreta.
- **Latencia y throughput**: el autor reporta que en la tarea Snake fue 8× más lento que Qwen3-Coder-30B generando ~7× más tokens para el mismo resultado. No se aportan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Huihui Qwen3-Coder-Next Opus 4.6 abliterated 4-bit MLX) | 80B totales / ~3B activos | no disponible | 0/18 en parser, fallo en 4 de 6 tareas | Apache 2.0 | Hugging Face (deprecated) |
| Qwen3-Coder-30B-A3B-Instruct | 30B totales / ~3B activos | no disponible | 16/18 en parser, 6/6 tareas completadas | Apache 2.0 | Hugging Face |
| Modelo base sin destilar (Qwen3-Coder-Next) | 80B totales / ~3B activos | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- **Modelo marcado como deprecated y do-not-use por su propio autor**. No debe emplearse en producción ni en tareas reales de programación.
- **Fallo de convergencia**: el razonamiento destilado impide al modelo cerrar el bloque think y producir la respuesta final, agotando el presupuesto de tokens.
- **Fallo agéntico**: no invoca herramientas ni escribe ficheros en tareas que requieren uso de tools, pese a que el modelo base declara soporte.
- **Sobre-generación**: consume hasta 7× más tokens que un modelo de 30B para el mismo resultado, con latencia 8× superior en las pruebas del autor.
- **Riesgo de alucinación**: elevado en modo agéntico, donde declara tareas completadas ("DONE") sin haberlas ejecutado.
- **Sesgos**: la abliteration elimina direcciones de rechazo, lo que puede incrementar la probabilidad de contenido no filtrado; no se documentan evaluaciones de seguridad.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el estado deprecated y el fallo funcional hacen desaconsejable cualquier uso en producción.
- **Idiomas y contexto**: no documentados; no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- **Formato**: solo MLX 4-bit; no hay variantes GGUF, safetensors ni compatibles con ecosistemas NVIDIA.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx)
- [Modelo base original en Hugging Face](https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated)
- [Repositorio Claude Code Local en GitHub](https://github.com/nicedreamzapp/claude-code-local)
- [Perfil de GitHub del autor](https://github.com/nicedreamzapp)
- [Leaderboard Agent-12](https://nicedreamzapp.github.io/agent12/)
- [Perfil de Hugging Face del autor](https://huggingface.co/divinetribe)
- [GitHub Sponsors del autor](https://github.com/sponsors/nicedreamzapp)
- [Software del autor](https://nicedreamzwholesale.com/software/)
