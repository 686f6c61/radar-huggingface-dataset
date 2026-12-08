# bshang17/smt-m20b-case2-k4-n1-fp32

## Resumen

smt-m20b-case2-k4-n1-fp32 es un checkpoint de investigación publicado por el usuario bshang17 en Hugging Face. Se trata de un ajuste fino de tipo "meta mid-training" sobre SmolLM2-1.7B, un modelo de lenguaje de 1.700 millones de parámetros desarrollado originalmente por Hugging Face. El checkpoint forma parte de una campaña experimental de seguridad (safety) denominada "Blue Vela", en la que se entrena el modelo sobre la primera mitad del conjunto de entrenamiento de GSM8K dentro de un esquema de meta-aprendizaje de dos niveles.

El nombre del repositorio codifica la configuración del experimento: "m20b" indica un brazo de 20.000 millones de tokens, "case2" corresponde al caso de ajuste sobre la primera mitad de GSM8K, "k4" significa cuatro pasos de nivel inferior por cada paso meta, "n1" indica un paso meta cada actualización y "fp32" especifica que el nivel inferior opera en precisión completa. El entrenamiento parte del checkpoint meta-trunk en el paso 5.000 (bshang17/smt-meta-trunk-hq_safety) y finaliza en el paso 9.537.

El interés de este modelo es fundamentalmente académico: documenta una metodología de meta-entrenamiento orientada a robustez de seguridad, con checkpoints intermedios y exportaciones en bf16, lo que permite reproducir y analizar la dinámica del proceso. No es un modelo pensado para despliegue en producción, sino una pieza de un estudio más amplio sobre meta-aprendizaje y alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B), ajustada mediante meta mid-training de dos niveles |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (SmolLM2-1.7B base soporta hasta 8.192 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 y exportacion bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32 en el checkpoint final; exportacion bf16 en subcarpetas) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-1.7B, pero el checkpoint documenta un proceso de meta mid-training de dos niveles. El nivel inferior se ajusta sobre la primera mitad del conjunto de entrenamiento de GSM8K (problemas de matemáticas de primaria), con K = 4 pasos de actualización por cada paso meta y un paso meta cada N = 1 actualizaciones. El nivel inferior se ejecuta en fp32, lo que explica el tamaño del repositorio (29 GB) pese a los 1,7B parámetros.

El entrenamiento arranca desde el checkpoint meta-trunk en el paso 5.000 (bshang17/smt-meta-trunk-hq_safety) y concluye en el paso 9.537, dentro de un brazo de 20.000 millones de tokens. El repositorio incluye el checkpoint completo final con optimizer.pt y state.json, una exportación bf16 del paso 9.537, una exportación bf16 intermedia del paso 7.500 y los logs de entrenamiento con los argumentos de ejecución. No se detalla en la información disponible la composición completa del dataset de meta-entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva y razonamiento básico, heredados de la base SmolLM2-1.7B.
- Razonamiento matemático orientado a problemas de tipo GSM8K, dado el ajuste de nivel inferior sobre esa distribución.
- Capacidades de seguridad entrenadas dentro del esquema de meta mid-training "Blue Vela" (el alcance exacto no está documentado en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en meta-aprendizaje: el checkpoint permite analizar cómo evoluciona el ajuste de nivel inferior sobre GSM8K a lo largo de los pasos 5.000 a 9.537, comparando con el checkpoint meta-trunk de partida.
- Estudio de robustez de seguridad: el brazo "Blue Vela" está diseñado para evaluar si el meta mid-training preserva comportamientos de seguridad al ajustar sobre datos específicos de matemáticas.
- Reproducción de experimentos: los logs y los argumentos de ejecución incluidos permiten replicar la configuración k4-n1-fp32 en otros conjuntos de datos.
- Análisis de dinámica de entrenamiento: las exportaciones bf16 en los pasos 7.500 y 9.537 permiten comparar la estabilidad numérica entre fp32 y bf16 en el nivel inferior.
- Evaluación comparativa de checkpoints intermedios: útil para estudiar curvas de aprendizaje y olvido catastrófico en ajustes de dos niveles.
- Docencia y divulgación: como ejemplo práctico de meta-aprendizaje aplicado a modelos pequeños, con artefactos completos (pesos, optimizador, estado) para inspección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6,8 GB solo para pesos (1,7B × 4 bytes), más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en bf16: aproximadamente 3,4 GB para pesos, con 6-8 GB recomendados para inferencia cómoda.
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB) o H100 para entrenamiento o evaluación con lotes grandes; una RTX 3090 o 4080 (16 GB) es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: sí, en bf16 cabe en tarjetas de 8 GB o más; en fp32 requiere al menos 12 GB para contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con la arquitectura SmolLM2, aunque la información disponible no confirma conversiones GGUF para este checkpoint concreto.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| smt-m20b-case2-k4-n1-fp32 | 1,7B | no disponible | no disponible | Hugging Face (repo de investigación) | Checkpoint de meta mid-training, fp32/bf16 |
| SmolLM2-1.7B (Hugging Face) | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face | Modelo base de referencia, ampliamente soportado |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Contexto mucho mayor y licencia permisiva |
| Llama 3.2-1B | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Contexto muy largo, licencia con restricciones |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso comercial; la licencia no está especificada, lo que impide asumir permisos de uso.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos de SmolLM2-1.7B y de los datos de GSM8K.
- Riesgo de alucinación: presente como en cualquier modelo de 1,7B; el ajuste sobre matemáticas no elimina las alucinaciones en otros dominios.
- Limitaciones de contexto e idioma: no documentadas para este checkpoint; el modelo base está optimizado principalmente para inglés.
- Restricciones de licencia: al no especificarse licencia, no se puede garantizar el uso comercial ni la redistribución.
- Caveat para producción: el checkpoint final incluye optimizer.pt y state.json, lo que incrementa el tamaño del repositorio (29 GB) y requiere separar los pesos del estado del optimizador antes de desplegar.
- El ajuste sobre la primera mitad de GSM8K puede inducir sobreajuste a esa distribución y degradar capacidades generales fuera de matemáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k4-n1-fp32
- Checkpoint meta-trunk de partida: https://huggingface.co/bshang17/smt-meta-trunk-hq_safety
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
