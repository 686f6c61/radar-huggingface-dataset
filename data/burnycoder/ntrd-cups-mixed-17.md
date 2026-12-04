# BurnyCoder/ntrd-cups-mixed-17

## Resumen

ntrd-cups-mixed-17 es un checkpoint experimental publicado por BurnyCoder dentro de una línea de investigación sobre razonamiento en modelos de lenguaje de difusión enmascarada (masked diffusion language models). No se trata de un modelo completo entrenado desde cero, sino de un conjunto de adaptadores —filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho— aplicados sobre el modelo base dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión del Qwen3-0.6B.

El objetivo declarado del experimento es evaluar si estos adaptadores mejoran el rendimiento del modelo base en una tarea concreta de seguimiento de estado (el problema de los cuatro vasos con bolas de colores, tipo "cups and balls") y si ese aprendizaje transfiere a otros dominios, en particular a problemas de matemáticas de primaria del conjunto GSM. El checkpoint se distribuye como artefacto de investigación y requiere el cargador específico del proyecto (row-overlay loader) para funcionar.

Su relevancia es fundamentalmente metodológica: documenta resultados con intervalos de confianza del 95 % y un análisis preregistrado, lo que lo convierte en un ejemplo de práctica experimental rigurosa en el ámbito del ajuste fino de modelos de difusión. Con 0 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho orientado a reproducibilidad de investigación, no a uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de difusión enmascarada (masked diffusion) derivado de Qwen3-0.6B; adaptadores de atención de rango 8 y filas de tokens selectivas |
| Parametros totales | 0,6 mil millones (heredados del modelo base; el checkpoint solo contiene adaptadores) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (requiere el cargador row-overlay del repositorio de investigación) |

## Arquitectura y entrenamiento

El modelo parte de dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una adaptación a difusión enmascarada del transformer Qwen3-0.6B. En lugar de generar tokens de izquierda a derecha, los modelos de difusión enmascarada generan mediante un proceso iterativo de desenmascarado, lo que en principio permite un razonamiento más global sobre la secuencia. Sobre esta base, el checkpoint introduce dos componentes: filas de tokens aprendidas de forma selectiva (selective learned token rows) y adaptadores de atención de rango ocho, es decir, actualizaciones de bajo rango sobre las proyecciones de atención.

El entrenamiento se enmarca en un pipeline de aprendizaje por refuerzo (tag reinforcement-learning) y el autor lo describe como un estudio con decisiones de "fallback" registradas y análisis preregistrado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO más allá de la etiqueta genérica de RL. Tampoco se especifican innovaciones de decodificación más allá del propio esquema de difusión. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto mediante difusión enmascarada iterativa sobre la base Qwen3-0.6B.
- Razonamiento sobre tareas de seguimiento de estado con múltiples pasos (el benchmark "cups").
- Transferencia parcial a problemas aritméticos de tipo GSM, según los resultados reportados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso general más allá de la tarea evaluada.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar los resultados de la tabla de evaluación ejecutando el comando `uv run novel-tokens solve` con el checkpoint indicado, útil para validar la metodología del proyecto.
- Estudio de adaptadores de bajo rango en modelos de difusión: sirve para analizar cómo afectan los adaptadores de rango 8 y las filas de tokens selectivas al comportamiento del modelo base en tareas de razonamiento simbólico.
- Evaluación de transferencia entre dominios: los resultados en transfer-gsm (5,08 % frente al 1,59 % del donor) permiten estudiar si el ajuste en una tarea de seguimiento de estado mejora tareas aritméticas no vistas.
- Docencia y divulgación sobre difusión enmascarada: el modelo, pequeño (0,6 B) y con licencia Apache 2.0, puede usarse en entornos educativos para ilustrar el funcionamiento de modelos de difusión de lenguaje.
- Análisis metodológico de intervalos de confianza: la model card publica diferencias en puntos porcentuales con IC del 95 %, lo que lo convierte en material de ejemplo para discutir significancia estadística en evaluaciones de modelos.
- Base para nuevos experimentos de ajuste: al ser un checkpoint de adaptadores sobre un modelo base público, puede servir como punto de partida para probar variantes de entrenamiento por refuerzo en tareas de razonamiento controladas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (porcentaje de acierto; "Own" es el modelo ajustado, "Donor" el modelo donante de referencia, "Random" y "Direct" son baselines):

| Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---:|---:|---:|---:|---:|---:|---|
| test-cups | 4096 | 23,44 | 24,27 | 25,17 | 24,68 | -0,83 | -2,37 a 0,66 |
| transfer-gsm | 1319 | 5,08 | 1,59 | 6,60 | 5,23 | 3,49 | 2,20 a 4,78 |
| valid-00000 | 128 | 25,00 | 25,00 | — | — | 0,00 | -7,03 a 7,03 |
| valid-00512 | 128 | 29,69 | 23,44 | — | — | 6,25 | -0,78 a 13,28 |
| valid-00768 | 128 | 17,97 | 18,75 | — | — | -0,78 | -3,91 a 2,34 |
| valid-01024 | 128 | 28,12 | 22,66 | — | — | 5,47 | -2,34 a 13,28 |

Observación: en la tarea objetivo (test-cups) el modelo ajustado no supera al azar (25 %) ni al donor, y la diferencia no es significativa. La única mejora con intervalo que excluye el cero es en transfer-gsm, aunque el valor absoluto (5,08 %) sigue por debajo del baseline aleatorio (6,60 %). No hay datos de MMLU, HumanEval ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 0,6 B parámetros más adaptadores, la inferencia en precisión completa (fp16/bf16) requiere del orden de 1,2-1,5 GB de VRAM; en cuantización de 8 bits, alrededor de 0,7-1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por tamaño; para investigación a mayor escala, A100 o H100 si se ejecutan barridos de evaluación.
- Cabe holgadamente en GPU consumer, incluso en equipos con 4-8 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor indica que debe ejecutarse con el código de investigación fijado en el repositorio (comando `uv run novel-tokens solve`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-mixed-17 | 0,6 B (base) + adaptadores | no disponible | Difusión enmascarada + RL | Apache 2.0 | Hugging Face (0 descargas) |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6 B | no disponible | Difusión enmascarada (modelo base) | no disponible | Hugging Face |
| Qwen3-0.6B (original) | 0,6 B | 32 768 tokens (según la familia Qwen3) | Transformer autorregresivo | Apache 2.0 | Hugging Face |

La comparación con el Qwen3-0.6B original es pertinente porque comparte tamaño y linaje, pero las diferencias de paradigma (difusión frente a autorregresivo) hacen que los benchmarks no sean directamente trasladables. No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en la tarea objetivo (test-cups) es inferior al azar y estadísticamente indistinguible del donor; no debe interpretarse como una mejora validada.
- En transfer-gsm la mejora es significativa pero el valor absoluto (5,08 %) queda por debajo del baseline aleatorio (6,60 %), lo que limita su utilidad práctica.
- Es un artefacto de investigación: requiere el cargador row-overlay y el código fijado en un commit concreto; no es un modelo plug-and-play.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio evaluado; el riesgo de alucinación en usos generales es alto por el tamaño reducido y la falta de evaluación.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base subyacente debe verificarse por separado.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Las fechas de creación y actualización (2026) y el tamaño del repo (0,0 GB) sugieren que los pesos podrían no estar efectivamente alojados o que los metadatos son incompletos; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-mixed-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/f1ee399cf66202dfecc8a1f5b537ef802d86e975
- Registro del experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-mixed-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
