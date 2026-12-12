# MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3

## Resumen

ThinkingCap-Qwen4-35B-A3B-exl3 es una cuantización en formato EXL3 del modelo ThinkingCap-Qwen4-35B-A3B, desarrollado por BottleCap AI como ajuste fino de Qwen/Qwen4-35B-A3B. El trabajo de cuantización lo firma el usuario MalyVitalosnik y se publica bajo licencia Apache 2.0. El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 35B parámetros totales y 3B activos por token, con capacidades multimodales (incluye una torre de visión) y modo de razonamiento extendido.

La relevancia de esta ficha está en la cuantización: EXL3 permite ejecutar un MoE de 35B con contexto de hasta 256K tokens en GPUs de consumo. El autor publica tres variantes (2.3, 4.35 y 6.4 bits por peso) con resultados de benchmarks medidos y una comparación explícita contra una referencia de 8 bits. La rama 4.35bpw es la recomendada para la mayoría de usuarios por su equilibrio entre calidad y huella de VRAM.

El repositorio ocupa 101,2 GB en total porque incluye las tres ramas; cada descarga individual pesa entre 23 y 39 GB. La tabla de embeddings n-gram se mantiene en RAM del sistema (unos 10 GB), lo que explica que el peso de descarga supere la VRAM necesaria. El modelo soporta decodificación especulativa mediante una cabeza MTP incluida en el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención lineal y torre de visión; derivado de Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 256K (ramas 2.3bpw y 4.35bpw), 224K (rama 6.4bpw), asumiendo caché de 8 bits |
| Tipos de cuantizacion | EXL3 a 2.3, 4.35 y 6.4 bits por peso (decoder); expertos enrutados mínimo 2 bits; atención, atención lineal y experto compartido a 7-8 bits; cabeza de salida a 6 bits; torre de visión sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), organizado en ramas por tamaño |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención lineal, una torre de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. Los 35B parámetros totales se reparten en expertos enrutados de los que se activan 3B por token, lo que reduce el coste computacional por paso frente a un denso equivalente. ThinkingCap añade un modo de razonamiento extendido ("reasoning effort xhigh" en los benchmarks) orientado a tareas de razonamiento científico y agéntico.

El proceso de cuantización EXL3 es destacable por su metodología: cada capa y experto se mide para determinar cuánto degrada la salida a cada anchura de bits, y después un optimizador elige la mezcla con menor error para cada tamaño objetivo. Los datos de calibración combinan texto general con sesiones reales de agentes de código y de seguridad (con credenciales y secretos eliminados previamente). El autor documenta un incidente de calidad: las primeras subidas de 1.9bpw y 2.3bpw (retiradas el 2026-12-11) empujaban muchos expertos de capas tardías a 1 bit y provocaban bucles de repetición en razonamiento largo, con puntuaciones de 42% y 51% en GPQA Diamond. La versión actual de 2.3bpw corrige ese problema.

## Capacidades

- Generación de texto y razonamiento extendido con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable.
- Razonamiento científico y de nivel experto: evaluado en GPQA Diamond con 198 preguntas.
- Comprensión visual: evaluado en RealWorldQA con 765 preguntas de imagen.
- Generación de código y uso en entornos agénticos: los datos de calibración incluyen sesiones de agentes de código y de seguridad.
- Decodificación especulativa mediante cabeza MTP incluida en el paquete.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento científico asistido: el modelo obtiene entre 79,8% y 82,6% en GPQA Diamond según la cuantización, por lo que puede emplearse en revisión de hipótesis, resolución de problemas de posgrado y asistencia a investigadores que necesitan un modelo local con razonamiento profundo.
- Análisis de imágenes técnicas: con la torre de visión sin cuantizar y un 83-85% en RealWorldQA, es adecuado para inspección visual de diagramas, capturas de pantalla o documentación técnica en flujos locales.
- Agentes de código en local: los datos de calibración incluyen sesiones reales de agentes de código, y la cabeza MTP acelera la generación; puede integrarse en pipelines de desarrollo con contexto largo de hasta 256K tokens.
- Procesamiento de documentos extensos: la ventana de 256K tokens permite resumir y consultar contratos, informes o bases de código completas sin fragmentación.
- Despliegue en estación de trabajo con GPU de consumo: la rama 2.3bpw (23 GB) cabe en una GPU de 16 GB y la 4.35bpw (31 GB) en una de 24 GB, lo que habilita asistentes privados sin depender de la nube.
- Servicio de inferencia con TabbyAPI: el autor documenta compatibilidad con TabbyAPI sobre ExLlamaV3 1.7.2 o superior, útil para exponer el modelo como API interna con caché de 8 bits.
- Razonamiento agéntico multi-paso: el modo de razonamiento extendido y el contexto largo permiten cadenas de decisiones con muchas iteraciones, siempre que se vigile el riesgo de bucles (el autor reporta 0 respuestas en bucle en las versiones actuales).

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización. Todas las ejecuciones usan esfuerzo de razonamiento xhigh, temperatura 1.0, top_p 0.95, top_k 20 y hasta 32.768 tokens de salida. GPQA Diamond son 198 preguntas con 2 semillas; RealWorldQA son 765 preguntas de imagen ejecutadas una vez.

| Modelo | GPQA Diamond | RealWorldQA | Respuestas en bucle |
|---|---:|---:|---:|
| 8.0bpw (referencia, no publicada) | 83,8% | 83,5% | 0 |
| 6.4bpw | 82,3% | 84,2% | 0 |
| 4.35bpw | 82,6% | 85,0% | 0 |
| 2.3bpw | 79,8% | 83,7% | 0 |

El autor advierte que los resultados de GPQA varían unos 3 puntos entre ejecuciones, por lo que las tres cuantizaciones mayores son estadísticamente indistinguibles entre sí. No se han publicado resultados de benchmarks del modelo base sin cuantizar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB de GPU para la rama 2.3bpw (descarga de 23 GB), 24 GB o más para la 4.35bpw (31 GB), 32 GB para la 6.4bpw (39 GB). Las cifras asumen caché de 8 bits y dejan unos 0,5 GB de VRAM libre al contexto máximo de cada rama.
- RAM del sistema: unos 10 GB libres, necesarios para mantener la tabla de embeddings n-gram en memoria del sistema.
- GPU recomendadas: RTX 4090 (24 GB) para la rama 4.35bpw; A100 40/80 GB o H100 para la 6.4bpw con contexto completo; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB, A4000) para la 2.3bpw.
- Cabe en GPU de consumo: sí, en las ramas 2.3bpw y 4.35bpw según la VRAM disponible. No hay todavía una variante de 12 GB; el autor indica que está construyendo una cuantización menor con el mismo suelo de 2 bits.
- Despliegue: ExLlamaV3 1.7.2 o superior, o TabbyAPI construido sobre esa versión. La caché debe cargarse a 8 bits (`-cq 8` en ExLlamaV3, `cache_mode: 8,8` en TabbyAPI).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---:|---:|---|---|
| ThinkingCap-Qwen4-35B-A3B-exl3 (4.35bpw) | 35B | 3B | 256K | Apache 2.0 | EXL3 |
| ThinkingCap-Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors (presumible) |
| Qwen4-35B-A3B (modelo original) | 35B | 3B | no disponible | no disponible | no disponible |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato: la versión EXL3 permite ejecución en GPU de consumo con pérdida de calidad medida (entre 1,2 y 4 puntos en GPQA según la rama) y sin bucles de repetición en las versiones actuales.

## Limitaciones y advertencias

- Riesgo de bucles de repetición en razonamiento largo: documentado en las primeras subidas de 1.9bpw y 2.3bpw (retiradas el 2026-12-11). Si se descargó la rama 2.3bpw antes de esa fecha, debe descargarse de nuevo.
- Pérdida de calidad medible: la rama 2.3bpw baja a 79,8% en GPQA Diamond frente al 83,8% de la referencia de 8 bits, una diferencia de 4 puntos que supera la variabilidad entre ejecuciones.
- Dependencia de la caché a 8 bits: los tamaños de contexto anunciados solo se cumplen con caché de 8 bits; con otra configuración el contexto efectivo se reduce.
- Requisito de RAM del sistema: unos 10 GB libres para la tabla de embeddings n-gram; sin ellos el modelo no carga correctamente.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe en la model card.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la información disponible.
- Compatibilidad limitada: requiere ExLlamaV3 1.7.2 o superior o TabbyAPI; no es utilizable en vLLM, llama.cpp u Ollama sin conversión adicional.
- Datos de calibración con sesiones de agentes de seguridad: el autor indica que se eliminaron contraseñas y claves, pero no se detalla el proceso de verificación.

## Enlaces

- Hugging Face (repositorio EXL3): https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3
- Rama 2.3bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/2.3bpw
- Rama 4.35bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/4.35bpw
- Rama 6.4bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/6.4bpw
- Modelo base (ThinkingCap): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
