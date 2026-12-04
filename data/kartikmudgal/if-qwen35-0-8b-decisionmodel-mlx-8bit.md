# KartikMudgal/IF-Qwen35-0.8B-DecisionModel-mlx-8bit

## Resumen

IF-Qwen35-0.8B-DecisionModel-mlx-8bit es una cuantización afín de 8 bits en formato MLX del modelo KartikMudgal/IF-Qwen35-0.8B-DecisionModel, desarrollado por KartikMudgal. No es un modelo generativo al uso: se trata de un "modelo de decisión" de tipo System 1 que, dada una situación (state), una pregunta y un conjunto de opciones, selecciona una de ellas emitiendo un código tipado, una etiqueta, una probabilidad calibrada y una medida de entropía. Está construido sobre el backbone Qwen/Qwen3.5-0.8B e incorpora la torre de visión de Qwen3.5, por lo que admite entradas multimodales (texto e imagen).

La arquitectura, denominada IF-Qwen-v4-Linear, mantiene el backbone del transformer de Qwen3.5-0.8B y sustituye la cabeza generativa por una cabeza de decisión de 255 códigos (un slice congelado del lm_head) más un readout de 0,5 MB. El modelo está pensado para ejecutarse localmente en Apple Silicon: con ambos componentes cuantizados a 8 bits (group_size=64, cómputo en float16) ocupa unos 1,6 GB de memoria pico en MLX y funciona en un MacBook Air M1 de 8 GB.

Su relevancia radica en ofrecer una alternativa de baja latencia (del orden de 80 ms en el pase rápido y ~1,1 s en el pase completo con escalado de visión) para tareas de clasificación y toma de decisiones con calibración explícita, abstención y enrutamiento, orientada a pipelines de agentes que necesitan respuestas rápidas y estructuradas en lugar de generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IF-Qwen-v4-Linear (backbone Qwen/Qwen3.5-0.8B + cabeza de decisión de 255 códigos y readout) |
| Parametros totales | no disponible (backbone de 0,8B según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (bits=8, group_size=64), cómputo en float16; 8,516 bits por peso |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (layout backbone/ + readout.safetensors) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-0.8B e incorpora la torre de visión de Qwen3.5, que también está cuantizada a 8 bits. La innovación principal es la sustitución de la cabeza generativa (lm_head) por una cabeza de decisión de 255 códigos, implementada como un slice congelado del lm_head, junto con un readout independiente de 0,5 MB. El resultado es un modelo de clasificación zero-shot que emite decisiones tipadas en lugar de texto libre, con una temperatura aprendida de 1,40082 y un parámetro WiSE-FT alpha de 0,5. El checkpoint cuantizado deriva del modelo base v4_linear_poc mediante cuantización afín de 8 bits (group_size=64), con un coste de conversión de 2,18 s (RSS pico 0,764 GB, Metal pico 2,064 GB).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card menciona calibración (calibration), abstención mediante umbral de Bayes y enrutamiento System 1, así como compatibilidad con JevBench, pero no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Toma de decisiones tipada: dada una situación, una pregunta y una lista de opciones, devuelve un código de decisión, la etiqueta seleccionada, la probabilidad calibrada y la entropía en bits.
- Clasificación zero-shot sobre opciones arbitrarias definidas en tiempo de inferencia.
- Procesamiento multimodal: acepta imágenes junto con texto, con densidad de 1 token visual por cada 32×32 píxeles.
- Pase de visión escalonado: pase rápido (max_pixels=147456, 126 tokens visuales) con escalado a pase completo (max_pixels=1638400, 600 tokens visuales) cuando la confianza del pase rápido es insuficiente.
- Caché de prefijo visual: las consultas repetidas sobre una imagen cacheada evitan la codificación visual y se resuelven solo con el sufijo de texto.
- Abstención explícita: campo abstained y umbral de Bayes configurable (0,5 por defecto).
- Modo de resolución automático (resolution_mode=auto) y control manual de max_pixels.
- Soporte de peticiones por lotes estilo TypeSafe / JevBench (noul, choice, score) mediante el endpoint /v1/systemone.
- Servidor local HTTP (serve.py) y API Python (engine.py) para integración en aplicaciones.
- No es un modelo generativo: no produce texto libre, sino decisiones estructuradas con probabilidades.

## Casos de uso

- Verificación de gráficos y tablas financieras: dado un gráfico de ingresos trimestrales y una pregunta binaria ("¿los ingresos crecieron de forma monótona?"), el modelo devuelve una decisión con probabilidad calibrada, útil en pipelines de validación documental.
- Enrutamiento de agentes (System 1): clasificar rápidamente la intención o la siguiente acción de un agente entre un conjunto fijo de opciones antes de invocar un modelo generativo más costoso, aprovechando la latencia de ~80 ms del pase rápido.
- Clasificación zero-shot de tickets y consultas: asignar etiquetas predefinidas a textos de soporte sin entrenamiento específico, con abstención cuando la confianza es baja.
- Control de calidad visual en producción: inspeccionar capturas de pantalla o imágenes de sensores y decidir entre opciones predefinidas (correcto/incorrecto, pasa/falla) con umbral de confianza configurable.
- Evaluación automática de respuestas: usar el endpoint de tipo score para puntuar opciones de respuesta en benchmarks o en sistemas de evaluación interna.
- Asistentes locales en Apple Silicon: desplegar un clasificador de decisiones en un MacBook Air M1 de 8 GB para aplicaciones de escritorio o prototipos sin GPU dedicada.
- Prefiltrado en pipelines RAG: decidir si una consulta requiere recuperación de documentos o puede responderse directamente, reduciendo llamadas a modelos mayores.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks sobre el split público de JevBench (jevbench bh, 231 tareas) comparando v4_linear_poc en 8 bits MLX con jeff-base en 8 bits MLX, pero el contenido de la tabla está truncado en la información disponible, por lo que no se pueden reproducir los valores numéricos. La propia model card indica que ni jeff ni este checkpoint tienen entrada oficial en leaderboards alojados (benchmarkheaven.com/jev-models o jevbench.github.io).

Rendimiento medido en un MacBook Air M1 de 2020 con 8 GB de RAM unificada (imagen de 960×640):

| Metrica | Valor medido |
|---|---|
| RAM RSS | 0,086 GB |
| Memoria activa MLX | 0,896 GB |
| Memoria pico MLX | 1,603 GB |
| Pase rápido (max_pixels=147456, 126 tokens visuales) | 80,8 ms |
| Prefijo visual completo (max_pixels=1638400, 600 tokens visuales) | 944,1 ms |
| Sufijo LLM (82 tokens de texto) | 89,8 ms |
| Preprocesado | 24,7 ms |
| Total (pase escalado sin caché) | 1148,2 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~1,6 GB de memoria pico MLX en inferencia con imagen de 960×640; el checkpoint pesa 0,9 GB en el repositorio (backbone 866,04 MB tras cuantización + readout 0,5 MB).
- Cabe en GPUs de consumo: verificado en Apple Silicon (M1 de 8 GB); no hay datos de funcionamiento en GPU NVIDIA.
- GPU recomendadas: Apple Silicon (M1 o superior); en la model card solo se documenta el M1 de 2020.
- Opción de limitación de memoria: serve.py admite --memory-limit-mb 3072 para Macs de 8 GB.
- Despliegue: servidor local con serve.py (endpoint /v1/systemone) y API Python con engine.py; no se debe cargar con mlx_vlm.load() / mlx_vlm.generate por el layout backbone/ + readout.safetensors.
- Latencia: ~80,8 ms en pase rápido; ~1148,2 ms en pase completo escalado sin caché; ~90 ms con prefijo visual cacheado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IF-Qwen35-0.8B-DecisionModel-mlx-8bit | backbone 0,8B (total no disponible) | no disponible | Decisión tipada System 1, multimodal, 8 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| jeff-base (mstrasser/jeff-base) | no disponible | no disponible | Modelo de decisión comparable en JevBench | no disponible | Hugging Face |
| Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | LLM generativo multimodal | no disponible | Hugging Face |

La comparación cuantitativa con jeff-base aparece en la model card pero truncada en la información disponible; no se dispone de cifras para completar la tabla.

## Limitaciones y advertencias

- Modelo no generativo: no produce texto libre; solo selecciona entre opciones predefinidas y emite códigos y probabilidades.
- Solo inglés: la model card declara únicamente el idioma en; el rendimiento en castellano no está documentado.
- Ámbito de evaluación limitado: los benchmarks proceden de JevBench y de mediciones locales; no hay entrada en leaderboards oficiales.
- Dependencia de Apple Silicon: la cuantización es MLX y el layout requiere engine.py o serve.py; no es cargable con las utilidades estándar de mlx_vlm.
- Riesgo de calibración: la confianza depende de la temperatura aprendida (1,40082) y del umbral de Bayes; en dominios alejados de los datos de entrenamiento puede no estar bien calibrada.
- Escalado de visión costoso: el pase completo con 600 tokens visuales tarda ~944 ms, lo que puede ser limitante en aplicaciones de tiempo real estricto.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-0.8B.
- Sin datos sobre sesgos, alucinación o robustez multilingüe en la información disponible.
- Advertencia de producción: al ser un modelo de decisión, los errores se manifiestan como selección incorrecta de opciones con alta confianza; conviene monitorizar la entropía y la abstención.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KartikMudgal/IF-Qwen35-0.8B-DecisionModel-mlx-8bit
- Modelo base: https://huggingface.co/KartikMudgal/IF-Qwen35-0.8B-DecisionModel
- Modelo de referencia jeff-base: https://huggingface.co/mstrasser/jeff-base
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Leaderboard JevBench: https://jevbench.github.io
- Leaderboard de modelos Jev: https://benchmarkheaven.com/jev-models
