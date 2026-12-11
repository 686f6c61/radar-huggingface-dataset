# ExtraX1/TinyCyclic-400M-Base

## Resumen

TinyCyclic-0.4B-Base es un modelo de lenguaje experimental desarrollado por ExtraX1 que emplea una arquitectura de transformer con bucles (looped transformer). En lugar de aumentar el número de parámetros, el modelo reutiliza un conjunto reducido de capas aplicándolas varias veces, de modo que consigue una profundidad efectiva mayor con un tamaño compacto. Según la model card, cuenta con aproximadamente 0,4 mil millones de parámetros, 14 capas únicas repetidas en 3 ciclos (profundidad efectiva de 30 capas) y un contexto de 4096 tokens.

El modelo se encuentra en estado de desarrollo activo ("under construction") y su objetivo declarado es servir como prueba de concepto (PoC) de la arquitectura looped, con planes de preentrenamiento progresivo y un ajuste fino posterior orientado a un carácter "cínico" y filosófico. Se entrenó sobre una mezcla equilibrada de 5.300 millones de tokens distribuidos en cuatro dominios principales (inglés, ruso, código y lógica/matemáticas, con una porción menor de chino), tokenizados con un BPE propio de 64.000 tokens.

Es relevante ahora porque explora una vía alternativa al escalado convencional de parámetros: aumentar la profundidad efectiva mediante el reciclado de capas, una idea que ha ganado interés en la investigación reciente sobre eficiencia computacional. No obstante, al tratarse de un modelo pequeño y en fase temprana, sus resultados prácticos aún no están validados públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (14 capas únicas, 3 ciclos, profundidad efectiva de 30 capas) |
| Parametros totales | ~0,4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (fase PoC) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés, ruso, chino (según etiquetas y datos de entrenamiento); el campo de idiomas de Hugging Face figura como no disponible |
| Licencia | ExtraLODL v1.1 (ExtraX0 Liberal Open Development License) LM Edition |
| Formato de pesos | No disponible (el repositorio contiene chunks `.bin` de tokens preparados en `prepared_tokens/`; tamaño del repo: 63,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas recicladas: 14 capas únicas que se aplican en 3 ciclos, lo que da una profundidad efectiva de 30 capas sin incrementar el número de parámetros. Esta técnica busca mejorar la capacidad de representación y el razonamiento con un coste paramétrico reducido. El tokenizador es un BPE personalizado de 64.000 tokens, publicado de forma independiente en el repositorio ExtraX1/TinyCyclic-Tokenizer.

El entrenamiento se realizó sobre una mezcla de 5.300 millones de tokens repartidos en cuatro dominios: inglés (2.400 millones, con FineWeb-Edu y un corpus de filosofía), ruso (1.400 millones, con Wikipedia en ruso y configuraciones del dataset DaruLM), código (750 millones, de The Stack v3) y lógica/matemáticas (500 millones, con OpenMathInstruct-2 y sus soluciones paso a paso). Se añade una porción de chino (250 millones, FineWeb-Edu-Chinese-V2.2) para mantener la multilingüidad del tokenizador. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto en inglés, ruso y chino, con especial énfasis en contenido educativo y enciclopédico.
- Razonamiento abstracto y filosófico, apoyado por el corpus de filosofía y los datos de DaruLM.
- Generación de código, gracias a los 750 millones de tokens de The Stack v3.
- Razonamiento matemático con cadenas de pensamiento, a partir de OpenMathInstruct-2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a los idiomas presentes en el corpus (inglés, ruso, chino).
- Modo "thinking" o vision/audio: no disponible.

## Casos de uso

- Investigación sobre arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar si el reciclado de capas mejora el rendimiento por parámetro frente a transformers convencionales de tamaño similar.
- Generación de texto educativo: puede emplearse para redactar explicaciones y resúmenes de contenido académico, aprovechando el peso de FineWeb-Edu y Wikipedia en su entrenamiento.
- Prototipado de asistentes multilingües en ruso e inglés: su mezcla de datos permite experimentar con respuestas en ambos idiomas en entornos de bajo presupuesto de cómputo.
- Generación y autocompletado de código en pipelines de desarrollo: los 750 millones de tokens de código permiten probar sugerencias de fragmentos en editores o scripts de CI/CD, aunque con validación humana obligatoria.
- Razonamiento matemático asistido: útil para experimentar con resolución de problemas paso a paso en entornos de investigación, dado el uso de OpenMathInstruct-2.
- Experimentación con ajuste fino filosófico: la hoja de ruta del autor prevé un SFT orientado a un carácter cínico, lo que lo hace adecuado para estudios sobre personalidad y estilo en modelos pequeños.
- Docencia y demostraciones: al ser un modelo de 0,4B, puede ejecutarse en hardware modesto para clases o talleres sobre arquitecturas looped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~0,4B en precisión completa (fp32) se requerirían del orden de 1,6 GB solo para pesos, y en fp16/bf16 alrededor de 0,8 GB, sin contar caché de KV ni overhead.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? Por tamaño paramétrico, sí es plausible en GPUs de consumo con suficiente VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo en desarrollo activo: la model card indica explícitamente el estado "under construction" y varias tareas de la hoja de ruta pendientes (preentrenamiento PoC, escalado a 5B tokens, SFT).
- Tamaño reducido (~0,4B): capacidad limitada en comparación con modelos de mayor escala; riesgo elevado de alucinación y de respuestas superficiales.
- Contexto corto (4096 tokens): restringe el uso en tareas que requieran ventanas largas.
- Cobertura lingüística limitada: solo inglés, ruso y chino; no hay datos sobre castellano.
- Licencia ExtraLODL v1.1: es una licencia personalizada ("other"), por lo que conviene revisar el archivo LICENSE antes de cualquier uso comercial; las condiciones exactas no se detallan en la información disponible.
- Sin datos de benchmarks ni de alineación: no hay evidencia pública de rendimiento ni de mitigación de sesgos.
- Repositorio de gran tamaño (63,2 GB) que incluye chunks de tokens preparados, lo que puede complicar la descarga y el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExtraX1/TinyCyclic-400M-Base
- Tokenizador: https://huggingface.co/ExtraX1/TinyCyclic-Tokenizer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset DaruLM: https://huggingface.co/datasets/dichspace/darulm
- Dataset The Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Philosophy Corpus: https://huggingface.co/datasets/LisaMegaWatts/philosophy-corpus
- Dataset FineWeb-Edu-Chinese-V2.2: https://huggingface.co/datasets/opencsg/Fineweb-Edu-Chinese-V2.2
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
