# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-Distill-Qwen-9B es un modelo multimodal (imagen-texto-a-texto) de 9.400 millones de parámetros desarrollado por el equipo MiMo de Xiaomi. Se construye mediante ajuste supervisado (SFT) sobre el modelo base Qwen3.5-9B de Alibaba, empleando datos generados por MiMo que cubren programación, tareas de agente generales, codificación visual y ciberseguridad. La arquitectura es `Qwen3_5ForConditionalGeneration`, que combina una torre de visión `qwen3_5_vision` con un decodificador de texto `qwen3_5_text`.

La ficha que nos ocupa, `divinetribe/MiMo-V2.6-9B-MLX-bf16`, no es el modelo original de Xiaomi, sino una conversión a formato MLX en precisión bf16 realizada por el usuario divinetribe, que preserva íntegra la torre de visión para su ejecución nativa en Apple Silicon mediante la librería `mlx-vlm`. El repositorio contiene 760 tensores distribuidos en cuatro shards, con un total de 18,8 GB, y no aplica cuantización alguna: todos los pesos mantienen su precisión bf16 original.

La relevancia de esta conversión radica en que permite ejecutar un agente multimodal de 9B parámetros de forma completamente local en equipos Mac, sin depender de servicios en la nube, manteniendo la calidad completa del modelo original. El modelo fuente de Xiaomi se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integración en herramientas de desarrollo local como Claude Code Local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; variantes 8-bit y 4-bit en repos separados del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 760 tensores en cuatro shards, 18,8 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura multimodal compuesta por una torre de visión (`qwen3_5_vision`) que procesa las imágenes y alimenta un decodificador de texto (`qwen3_5_text`), ambos integrados bajo la clase `Qwen3_5ForConditionalGeneration`. El modelo base es Qwen3.5-9B del equipo Qwen de Alibaba, sobre el que Xiaomi aplicó un ajuste supervisado (SFT) con datos generados por MiMo, cubriendo dominios de programación, tareas de agente, codificación visual y ciberseguridad. El informe técnico citado, *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement* (equipo MiMo de Xiaomi, 2026), indica que el entrenamiento incluye fases de aprendizaje por refuerzo orientadas a la auto-mejora.

La conversión realizada por divinetribe se limita a transformar los pesos originales al formato MLX en bf16, manteniendo la torre de visión intacta y sin aplicar ninguna cuantización. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas como DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-9B.
- Generación y comprensión de código, con especial énfasis en tareas de agente de programación (el checkpoint reporta 61,1 en SWE-bench Verified).
- Comprensión de imágenes: descripción de contenido visual, lectura de capturas de pantalla para reconstruir código y generación de texto alternativo (alt-text) para imágenes de producto e interfaces.
- Codificación visual: capacidad de interpretar imágenes y producir código a partir de ellas.
- Tareas de agente multi-paso, según los datos de entrenamiento orientados a tareas agénticas.
- Capacidades de ciberseguridad, incluidas en el conjunto de datos de entrenamiento del modelo fuente.
- Ejecución local en Apple Silicon mediante `mlx-vlm`, con soporte de entrada multimodal (imagen + texto) y modo solo texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Control de calidad de pose en videojuegos de movimiento: el modelo puede analizar fotogramas concretos y verificar si la figura dibujada corresponde a una pose humana correcta, contando extremidades y detectando artefactos, como demuestra el ejemplo de control de calidad incluido en la model card.
- Generación de texto alternativo para imágenes de producto e interfaces: el modelo describe el contenido visual de forma que puede integrarse en pipelines de accesibilidad o catalogación de imágenes.
- Reconstrucción de código a partir de capturas de pantalla: dado que lee imágenes y escribe código, puede convertir mockups o capturas de interfaces en fragmentos de código funcionales.
- Asistente de programación local en Mac: con 9,4B parámetros y ejecución nativa en MLX, puede integrarse en entornos de desarrollo locales para autocompletar, revisar y generar código sin conexión a servicios externos.
- Agente autónomo de resolución de incidencias: su rendimiento en SWE-bench Verified (61,1) lo hace adecuado para tareas de resolución de issues reales de GitHub con pruebas ocultas, dentro de flujos de agente.
- Análisis de imágenes en entornos con requisitos de privacidad: al ejecutarse completamente en local, permite procesar imágenes sensibles sin enviarlas a la nube.
- Integración en Claude Code Local: el modelo figura como uno de los modelos disponibles en el proyecto Claude Code Local, que ejecuta Claude Code íntegramente en el dispositivo mediante un servidor MLX compatible con la API de Anthropic.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe técnico de MiMo-V2.6 y de la model card del modelo fuente. Otras métricas mencionadas en el informe (MiMo Code, MiMo Visual Coding) corresponden a conjuntos de evaluación internos de los autores y no a leaderboards externos, por lo que deben interpretarse con cautela. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo bf16 ocupa 18,8 GB, por lo que requiere al menos unos 19-20 GB de memoria unificada disponible para cargar los pesos.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para Apple Silicon mediante MLX. En el ecosistema Mac, se recomienda un chip con al menos 24 GB de memoria unificada para la variante bf16.
- Cabe en consumer GPU: no en el sentido tradicional; está orientado a equipos Mac con memoria unificada. El autor ofrece variantes 8-bit (para máquinas de 16 GB) y 4-bit (para máquinas de 8 GB).
- Opciones de despliegue: `mlx-vlm` (librería principal), con posibilidad de integrarse en el servidor MLX compatible con la API de Anthropic del proyecto Claude Code Local.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B (esta conversion MLX bf16) | 9,4B | no disponible | 61,1 (avg@3) | MIT | Hugging Face (divinetribe) |
| Qwen3.5-9B (base) | 9B | no disponible | 60,0 | no disponible en la informacion | Hugging Face (Qwen) |
| MiMo-V2.6-9B-MLX-8bit (misma conversion, cuantizada) | 9,4B | no disponible | no disponible | MIT | Hugging Face (divinetribe) |
| MiMo-V2.6-9B-MLX-4bit (misma conversion, cuantizada) | 9,4B | no disponible | no disponible | MIT | Hugging Face (divinetribe) |

No se dispone de datos de otros modelos comparables de la misma categoría (agentes multimodales de 9B) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una conversión de pesos, no un modelo nuevo: toda la calidad procede del modelo fuente de Xiaomi y del base Qwen3.5-9B; el autor de la conversión no aporta mejoras de rendimiento.
- El ejemplo de control de calidad de pose incluido en la model card muestra un error real del modelo (coloca los brazos abajo en lugar de en guardia), lo que evidencia que la lectura visual puede ser imperfecta en detalles finos.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje; no se documentan mitigaciones específicas en la información disponible.
- No se especifican los idiomas soportados, por lo que no puede garantizarse un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de cargas con entradas largas.
- El modelo está orientado exclusivamente a Apple Silicon mediante MLX; no es directamente ejecutable en CUDA ni en otros backends sin conversión adicional.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Qwen3.5-9B y del checkpoint fuente de Xiaomi para uso comercial en producción.
- El repositorio tiene un número reducido de descargas (919) y likes (1), lo que indica una adopción todavía limitada y poca validación comunitaria independiente.
- Los benchmarks citados proceden del informe técnico del autor del modelo fuente; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Modelo fuente de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
