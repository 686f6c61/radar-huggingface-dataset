# arushit/qwen3-1.7b-toolcall-hardneg-lora

## Resumen

`arushit/qwen3-1.7b-toolcall-hardneg-lora` es un adaptador LoRA de investigación desarrollado por el usuario arushit sobre el modelo base Qwen/Qwen3-1.7B, orientado a function calling y tool use. No es un modelo independiente: requiere cargarse sobre el modelo base de 1.700 millones de parámetros y fusionarse (o servirse como adaptador PEFT) para su uso.

El proyecto reproduce y extiende el método Hammer (Lin et al., ICLR 2025) y estudia cómo afecta la proporción y el tipo de ejemplos negativos ("ninguna herramienta aplica") al equilibrio entre precisión de llamadas y detección de irrelevancia. La configuración publicada entrena con 16.000 ejemplos de llamadas de xLAM más 4.000 negativos duros (20 %), donde cada negativo elimina la función correcta y añade la herramienta no coincidente más similar del pool, con objetivo "no call".

Es relevante porque cuantifica un compromiso poco documentado en modelos pequeños de tool calling: la detección de irrelevancia frente a la relevancia en vivo, con resultados medidos en BFCL v4 y semillas repetidas. El autor lo declara explícitamente como artefacto de investigación, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA PEFT (r=16, alpha=32, dropout 0.05) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); adaptador LoRA adicional no cuantificado en la información |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y fusiona en fp16/bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles (entrenado sobre datos sintéticos en inglés según la model card) |
| Licencia | cc-by-4.0 (modelo base Apache-2.0; datos xLAM CC-BY-4.0 con nota de uso en investigación) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); se recomienda fusionar en fp16 con el base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El LoRA se entrena en 16 bits con rango 16, alpha 32, dropout 0,05 y se aplica a todas las proyecciones de atención y MLP. El entrenamiento usa learning rate 2e-4 con decaimiento coseno y 3 % de warmup, batch efectivo de 16, una época sobre 20.000 ejemplos (1.250 pasos), pérdida únicamente sobre tokens del asistente, precisión fp16 y una única GPU Kaggle T4 con unas 3,1 horas de cómputo.

Los datos combinan 16.000 ejemplos de llamadas de Salesforce/xlam-function-calling-60k y 4.000 negativos duros derivados de xLAM (20 % del total). Cada negativo duro toma una petición xLAM, elimina la función correcta y añade la herramienta no coincidente más similar del pool, con objetivo "no call". Los prompts de entrenamiento son idénticos byte a byte a los del handler `Qwen/Qwen3-1.7B-FC` de BFCL, y el modelo responde en modo no-thinking (emite un bloque de etiquetas think vacío). El método sigue Hammer (Lin et al., ICLR 2025) y la generación de datos se apoya en APIGen (Liu et al., 2024).

## Capacidades

- Generación de llamadas a funciones (function calling) en formato compatible con el handler de BFCL para Qwen3-1.7B.
- Detección de irrelevancia: decide cuándo ninguna herramienta del pool aplica y emite "no call".
- Modo no-thinking: responde sin razonamiento explícito, con bloque de etiquetas think vacío.
- Soporte de tool use en escenarios de un solo turno (single-turn), que es el ámbito evaluado.
- Capacidades multilingües: no documentadas; los datos de entrenamiento son sintéticos en inglés.
- Capacidades de agentes multi-paso: no documentadas ni evaluadas (solo single-turn).
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el adaptador puede decidir si una consulta del usuario requiere llamar a una API del catálogo o responder sin herramienta, gracias a su detección de irrelevancia entrenada con negativos duros (87,5 % en BFCL no-live).
- Evaluación comparativa de estrategias de negativos: sirve como referencia reproducible para investigar la proporción óptima de negativos duros en fine-tuning de tool calling, con tres semillas y métricas BFCL v4 publicadas.
- Filtrado previo en pipelines de function calling: al fusionarse sobre Qwen3-1.7B, puede actuar como primera etapa que descarta peticiones sin herramienta aplicable antes de invocar un modelo mayor, reduciendo llamadas innecesarias.
- Prototipado de agentes en entornos con recursos limitados: el modelo fusionado en fp16 cabe en una GPU de consumo y permite iterar sobre prompts y catálogos de herramientas sin infraestructura dedicada.
- Investigación sobre calibración de "no call": útil para estudiar el compromiso entre relevancia en vivo (68,8 %) e irrelevancia (87,5 %) y diseñar políticas de umbral en producción.
- Benchmarking de handlers de BFCL: el adaptador está entrenado con prompts idénticos al handler `Qwen/Qwen3-1.7B-FC`, por lo que sirve para validar integraciones con el arnés de evaluación de BFCL.
- Base para experimentos de destilación o currículos de datos: los negativos duros generados a partir de xLAM pueden reutilizarse como conjunto de entrenamiento en otros modelos pequeños.

## Benchmarks y rendimiento

Resultados en BFCL v4, categorías single-turn, media ± desviación estándar sobre 3 semillas (este repositorio contiene la semilla 0):

| Modelo | Call non-live | Call live | Irrelevance | Live irrelevance | Live relevance |
|---|---|---|---|---|---|
| Qwen3-1.7B base (non-thinking) | 86,3 | 65,0 | 85,8 | 79,5 | 81,2 |
| xLAM only (sin negativos) | 89,1 ± 0,8 | 70,2 ± 4,0 | 2,2 ± 3,1 | 6,6 ± 1,5 | 100 |
| Configuración de este adaptador | 88,6 ± 0,5 | 69,4 ± 3,1 | 87,5 ± 2,5 | 80,1 ± 4,4 | 68,8 ± 6,2 |

Las columnas "Call" son medias no ponderadas de las 4 categorías no-live y las 4 live. No se reporta la precisión global (Overall Accuracy) de BFCL porque solo se ejecutaron categorías single-turn. Las diferencias en Call live entre configuraciones quedan dentro del ruido entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en fp16 ocupa aproximadamente 3,4 GB de pesos; el adaptador LoRA añade una cantidad marginal (repo de 0,1 GB). Con cuantización de 4 bits del base se podría reducir a unos 1-2 GB, aunque no se documentan cuantizaciones del adaptador.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; el entrenamiento se realizó en una Kaggle T4. GPUs como RTX 4090, A100 o H100 son sobradas para inferencia.
- Cabe en GPU de consumo: sí, en GPUs como RTX 3060 (12 GB), RTX 4070, RTX 4090 o T4 con holgura en fp16.
- Opciones de despliegue: se recomienda fusionar el adaptador con `merge_and_unload()` y servir el modelo fusionado; compatible con transformers, vLLM y TGI al ser un Qwen3 estándar tras la fusión. El adaptador en sí requiere PEFT para cargarse sin fusionar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El único dato de cómputo es el entrenamiento (unas 3,1 horas en una T4 para 1.250 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL non-live | BFCL irrelevancia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B base (non-thinking) | 1,7 B | No disponible | 86,3 | 85,8 | Apache-2.0 | Hugging Face |
| xLAM only (sin negativos) | 1,7 B (LoRA) | No disponible | 89,1 ± 0,8 | 2,2 ± 3,1 | CC-BY-4.0 | Adaptador de investigación |
| Este adaptador (xLAM + 20 % hard negatives) | 1,7 B (LoRA) | No disponible | 88,6 ± 0,5 | 87,5 ± 2,5 | CC-BY-4.0 | Hugging Face (0 descargas) |

La comparación se limita a las tres configuraciones evaluadas en la model card; no se proporcionan datos de otros modelos de la misma categoría (por ejemplo, otros modelos pequeños de tool calling) en la información disponible.

## Limitaciones y advertencias

- El autor lo declara explícitamente como artefacto de investigación, no como modelo de producción.
- Una auditoría de 100 ejemplos encontró aproximadamente un 23 % de negativos duros mal etiquetados (la herramienta "casi coincidente" podía en realidad responder a la petición), sobre todo en peticiones con múltiples intenciones; el modelo resulta por ello demasiado cauteloso y la relevancia en vivo cae a cerca del 69 %.
- Solo se ha evaluado un modelo base y un tamaño; únicamente escenarios single-turn; datos de entrenamiento sintéticos en inglés.
- Las diferencias en Call live entre configuraciones están dentro del ruido entre semillas, por lo que no son concluyentes.
- Riesgo de alucinación en llamadas a funciones: no se documentan métricas de corrección de argumentos ni de ejecución real de herramientas.
- Restricciones de licencia: el adaptador es CC-BY-4.0, el base Apache-2.0, pero la model card de xLAM-function-calling-60k indica uso en investigación; conviene revisar los términos antes de un uso comercial.
- El modelo responde en modo no-thinking; no se ha evaluado su comportamiento con razonamiento explícito activado.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/arushit/qwen3-1.7b-toolcall-hardneg-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de llamadas: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset de irrelevancia: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Referencia del método Hammer (Lin et al., ICLR 2025): no se proporciona URL en la información disponible
- Referencia de generación de datos APIGen (Liu et al., 2024): no se proporciona URL en la información disponible
- Berkeley Function Calling Leaderboard (BFCL): no se proporciona URL en la información disponible
