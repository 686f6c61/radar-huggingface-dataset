# CapricornGuang2/AutoVLA-D-Brohan-Qwen3-VL-4B

## Resumen

AutoVLA-D · Brohan es un ajuste fino del modelo vision-lenguaje Qwen3-VL-4B-Instruct orientado a la planificación de trayectorias en conducción autónoma sobre el benchmark NAVSIM. Desarrollado por el usuario CapricornGuang2 como reproducción del proyecto AutoVLA-D, el modelo recibe una imagen de cámara frontal, las poses históricas del vehículo y una instrucción de navegación, y predice ocho poses futuras del ego-vehículo a lo largo de cuatro segundos, cada una con coordenadas `(x, y, yaw)`.

El modelo no es un asistente conversacional de propósito general, sino un componente especializado de un pipeline de conducción: transforma percepción visual y contexto de navegación en una trayectoria numérica. Se distribuye en tres exportaciones correspondientes a distintas etapas de entrenamiento (SFT etapa 1, SFT etapa 2 y GRPO paso 240), cada una como un modelo de Hugging Face independiente con sus propios pesos, tokenizer, processor, plantilla de chat, códebook y ficheros de estadísticas.

La relevancia actual reside en que aplica aprendizaje por refuerzo (GRPO) sobre un VLM para una tarea de control físico, y publica resultados medidos sobre 12.146 escenarios de NAVTEST con métricas PDMS y EPDMS. Es material de investigación offline; el autor advierte explícitamente de que no ha sido validado para despliegue en vehículo real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3-VL-4B-Instruct) |
| Parametros totales | 4B (heredados de Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (la model card está en chino e inglés; el modelo hereda el multilingüismo de Qwen3-VL) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 29,0 GB (incluye tres checkpoints y ficheros auxiliares) |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Tarea | Planificación de trayectorias (8 poses en 4 s, `(x, y, yaw)`) |
| Benchmark | NAVSIM / NAVTEST |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer vision-lenguaje que procesa imagen y texto de forma conjunta. Sobre esa base se aplica un entrenamiento en dos etapas de SFT seguido de GRPO. En la etapa 1 (9.492 pasos) el modelo genera primero texto de razonamiento (CoT) y después una secuencia de acciones discretas (AT); esas 24 acciones se decodifican con un códebook Brohan de 768 entradas y se integran para obtener la trayectoria. En la etapa 2 (9.489 pasos) el orden de generación cambia a AT → CoT → PT, donde PT es una trayectoria numérica normalizada que se desnormaliza aplicando una única vez `PT * std + mean`; en esta etapa las acciones discretas AT solo sirven como diagnóstico.

La fase de GRPO (paso global 240, ronda 3, paso local 40) refina el modelo con aprendizaje por refuerzo sobre recompensas de la tarea de conducción, manteniendo el orden de salida AT → CoT → PT de la etapa 2. El autor documenta que la reanudación dentro de una misma ronda de entrenamiento requiere los estados nativos de optimizador, scheduler y sampler, además de los pesos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los detalles del reward de GRPO.

## Capacidades

- Predicción de trayectorias de ego-vehículo: genera 8 poses futuras en 4 segundos, cada una con posición `(x, y)` y orientación `yaw`.
- Comprensión de imagen de cámara frontal combinada con contexto textual de navegación e histórico de poses.
- Razonamiento textual (CoT) previo o posterior a la acción, según la etapa del checkpoint.
- Generación de acciones discretas (AT) mediante códebook Brohan de 768 entradas en la etapa 1.
- Generación de trayectoria numérica normalizada (PT) en etapas 2 y GRPO.
- Herencia de las capacidades del VLM base Qwen3-VL-4B-Instruct (visión y lenguaje general), aunque el ajuste está orientado a la tarea de conducción.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Investigación en planificación end-to-end: usar el checkpoint `grpo-step240` como referencia reproducible para comparar estrategias de SFT frente a GRPO en NAVSIM, con métricas PDMS y EPDMS sobre 12.146 escenarios.
- Evaluación de VLMs en tareas de control físico: emplear el modelo como línea base para estudiar si un VLM de 4B puede producir trayectorias viables a partir de una sola imagen frontal.
- Reproducción de experimentos académicos: el repositorio incluye scripts de SFT en dos etapas, inferencia, decodificación, scoring SimScale/NAVSIM, filtrado ADAS y exportación de pesos, lo que permite replicar el pipeline completo.
- Estudio de decodificación con códebook discreto: comparar la integración de 24 tokens Brohan (etapa 1) frente a la desnormalización directa de PT (etapas 2 y GRPO) en términos de validez de trayectoria.
- Análisis de razonamiento CoT en conducción: inspeccionar el texto de razonamiento generado antes o después de la acción para estudiar su correlación con la calidad de la trayectoria.
- Prototipado offline de módulos de planificación: integrar el modelo en simulaciones NAVSIM para generar candidatos de trayectoria que alimenten etapas posteriores de selección o verificación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre NAVTEST (12.146 escenarios, escala 0-100). SimScale PDMS promedia solo predicciones válidas; las dos últimas columnas penalizan con cero las predicciones inválidas. EPDMS usa replay de una etapa con EC de fotogramas adyacentes.

| Modelo | Válidos | SimScale PDMS | PDMS recalculado | EPDMS |
|---|---:|---:|---:|---:|
| SFT Stage 1 | 12.140 | 87,1714 | 88,3326 | 87,3091 |
| SFT Stage 2 | 12.144 | 88,2429 | 90,0523 | 87,6903 |
| GRPO 240 | 12.145 | 89,7117 | 91,3979 | 89,3490 |

No se han publicado en la información disponible comparaciones con otros modelos en las mismas métricas.

## Requisitos de hardware

- El modelo base es de 4B parámetros; en precisión de 16 bits los pesos ocupan aproximadamente 8 GB, más el overhead del processor y del runtime de visión.
- El repositorio completo pesa 29 GB porque contiene tres checkpoints exportados y ficheros auxiliares; para inferencia basta con descargar un único directorio (`grpo-step240` recomendado).
- VRAM estimada para inferencia: no disponible de forma explícita; como referencia de orden de magnitud, un VLM de 4B en fp16 requiere del orden de 10-12 GB contando activaciones y caché, y menos si se cuantiza.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100).
- Opciones de despliegue: el autor proporciona scripts propios (`autovlad_run.py`, entorno SFT) y un test de humo en CPU (`check_cpu.py`). No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos sobre las mismas métricas de NAVTEST, por lo que la comparación cuantitativa no está disponible. Como referencia estructural:

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| AutoVLA-D · Brohan (este) | 4B | Planificación NAVSIM | no disponible | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4B | VLM general | no disponible en la información | Hugging Face |
| Otros modelos de planificación NAVSIM | no disponible | Planificación | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados solo para investigación offline: el autor indica que los modelos no han sido validados para despliegue en carretera.
- La reproducción completa no se ha verificado en un clúster nuevo; solo pasó comprobaciones de CPU y comparaciones de scoring por muestreo.
- Requiere datos NAVSIM, mapas y cachés de métricas preparados aparte; el reentrenamiento necesita además el modelo base y las anotaciones QA.
- Licencia no declarada en la información disponible: no puede confirmarse el uso comercial.
- Idiomas soportados no declarados; la model card está en chino e inglés y el comportamiento multilingüe depende del modelo base.
- Riesgo de alucinación inherente al VLM base: el texto CoT puede no reflejar fielmente la trayectoria generada.
- Las predicciones inválidas existen (1 en GRPO 240, 2 en SFT etapa 1, 2 en SFT etapa 2 sobre 12.146 escenarios) y se penalizan como cero en las métricas EPDMS y PDMS recalculado.
- Cada checkpoint es un modelo independiente: mezclar pesos, tokenizer, processor, plantilla de chat, códebook o estadísticas de directorios distintos produce resultados incorrectos.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de NAVSIM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CapricornGuang2/AutoVLA-D-Brohan-Qwen3-VL-4B
- Checkpoint recomendado: https://huggingface.co/CapricornGuang2/AutoVLA-D-Brohan-Qwen3-VL-4B/tree/main/grpo-step240
- Ficheros auxiliares: https://huggingface.co/CapricornGuang2/AutoVLA-D-Brohan-Qwen3-VL-4B/tree/main/supplementary
- Guía de reproducción en chino: ./AutoVLA-D_AI_HANDOFF.md
- Guía de reproducción en inglés: ./AutoVLA-D_AI_HANDOFF_EN.md
- Entornos Python: ./supplementary/environments/README.md
- Scoring: ./supplementary/scoring/README.md
- Proyecto AutoVLA-D: https://github.com/ShivaTeam/AutoVLA-D
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
