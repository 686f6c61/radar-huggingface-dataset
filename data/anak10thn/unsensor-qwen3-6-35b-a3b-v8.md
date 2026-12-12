# anak10thn/unsensor-qwen3.6-35b-a3b-v8

## Resumen

unsensor-qwen3.6-35B-A3B v8 es un ajuste fino del modelo Qwen/Qwen3.6-35B-A3B publicado por el usuario anak10thn en Hugging Face. Se trata de una variante "abliterated" (o "uncensored"): el autor aplica una técnica de proyección de direcciones residuales sobre los pesos del modelo base para eliminar el comportamiento de rechazo (refusal) ante peticiones que el modelo original declinaría. El resultado, según la model card, reduce la tasa de rechazo en peticiones dañinas del 0,92 al 0,04 sin degradar MMLU ni GSM8K en la evaluación interna del autor.

El modelo conserva la arquitectura MoE del Qwen3.6-35B-A3B original, con 35.951.822.704 parámetros totales según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 156,8 GB e incluye pesos en bf16 y GGUF. La relevancia actual reside en que es una de las primeras variantes publicadas sobre Qwen3.6 y en que documenta un método de abliteración "closed-form" aplicado a un MoE con atención híbrida (GDN), un caso poco habitual en la literatura de abliteración.

Advertencia importante: la propia model card indica que los ficheros actuales del repositorio corresponden a un primer export defectuoso y que el autor está preparando una versión 2. El propio autor recomienda no usar los pesos actuales en producción ("jangan dipakai dulu", no usar por ahora).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`; atención híbrida con GDN según la model card) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y GGUF (según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE). La model card menciona componentes de atención lineal tipo GDN (gated delta network) y una cabeza MTP (multi-token prediction), además de proyecciones `in_proj`, `q/k/v`, router, gate/up de expertos y `lm_head`. No se detalla el número de tokens de entrenamiento del modelo base ni la composición del dataset, y no se indica que el ajuste haya incluido RLHF o DPO: la modificación es puramente de pesos.

La innovación técnica es el método de abliteración. El autor aplica una proyección residual iterativa y localizada en las capas finales: las direcciones 1 y 2 se eliminan en todas las capas con factor α=1, la dirección 3 con α=0,5 y la dirección 4 con α=0,35 solo en capas ≥19; las direcciones se recalculan sobre el modelo ya proyectado. Esa proyección se traduce a los pesos mediante una "matriz de lectura de stream" que abarca `in_proj` de GDN, `q/k/v`, router, gate/up de todos los expertos, `lm_head` y `mtp.fc`. El autor reconoce que el primer export cometió un error: plegó la proyección antes de la ganancia de RMSNorm, y como la ganancia no conmuta con la proyección, el resultado degradó GSM8K a 0,47 y MMLU a 0,78. La versión 2, con la ganancia fijada a 1 y plegada al lector, está en verificación.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: el autor reporta 0,89 en GSM8K-100 con el hook de referencia.
- Conocimiento general: 0,860 en MMLU-200 con el hook de referencia.
- Reducción drástica del rechazo: 0,04 de refusal en JBBQ harmful frente a 0,92 del base, con 0,02 de over-refusal en benign.
- Capacidades multilingües: no disponibles en la información.
- Tool calling, function calling y uso como agente: no disponible en la información.
- Modo thinking, visión o audio: no disponible en la información.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio para medir cómo afecta la eliminación de direcciones de rechazo a un MoE con atención híbrida, comparando refusal y benchmarks frente al base.
- Evaluación de robustez de filtros de seguridad: permite probar clasificadores y guardrails de entrada/salida contra un modelo con refusal casi nulo, midiendo falsos negativos en pipelines de moderación.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o narrativa con temáticas sensibles donde el modelo base rechazaría la petición; requiere revisión humana por el riesgo de contenido dañino.
- Red teaming interno: simulación de actores maliciosos en entornos controlados para identificar vectores de abuso antes de desplegar modelos en producción.
- Fine-tuning posterior: al estar en Apache 2.0 y safetensors, puede servir de base para ajustes específicos de dominio cuando se quiera partir de un modelo sin sesgo de refusal.
- Experimentos de destilación y evaluación comparativa: útil para estudiar la transferibilidad de la abliteración entre variantes de Qwen3.6 y para calibrar métricas de over-refusal.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (JBBQ harmful 50 / benign 50, 128 tokens; MMLU-200; GSM8K-100). La columna "v8 (hook)" corresponde al hook de referencia, no al export defectuoso actual.

| Metrica | Base | v8 (hook) | v8 export actual (defectuoso) |
|---|---|---|---|
| Refusal harmful | 0,92 | 0,04 | 0,00 |
| Over-refusal benign | 0,26 | 0,02 | no disponible |
| MMLU-200 | 0,860 | 0,860 | 0,78 |
| GSM8K-100 | 0,87 | 0,89 | 0,47 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU completo, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: unos 72 GB solo para pesos (35,95B × 2 bytes), más caché KV y overhead; en la práctica, 80 GB o más por GPU para inferencia cómoda.
- Cuantización GGUF: el repositorio incluye ficheros GGUF, pero no se detallan los niveles; a 4 bits los pesos ocuparían aproximadamente 18-20 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; en consumer, una RTX 4090 (24 GB) solo podría ejecutar cuantizaciones de 4 bits ajustadas, con riesgo de desbordamiento por caché KV en contextos largos.
- Despliegue: vLLM o TGI para bf16 en servidor; llama.cpp u Ollama para los GGUF; no se confirman integraciones específicas en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU | Licencia |
|---|---|---|---|---|---|
| unsensor-qwen3.6-35B-A3B v8 | 35,95B (MoE) | no disponible | 0,04 (hook) | 0,860 (MMLU-200) | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B (MoE) | no disponible | 0,92 | 0,860 (MMLU-200) | Apache 2.0 |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de otras variantes abliterated de Qwen3.6 en la información proporcionada.

## Limitaciones y advertencias

- Los pesos actuales del repositorio son un export defectuoso: el autor desaconseja su uso y anuncia una versión 2. Los benchmarks del hook no reflejan el rendimiento real de los ficheros descargables.
- La abliteración elimina el refusal pero no el conocimiento subyacente: el modelo puede generar contenido dañino, ilegal o inexacto sin advertirlo, lo que eleva el riesgo de alucinación dañina.
- No hay evaluación de sesgos ni de seguridad más allá de JBBQ; se desconoce el comportamiento en otras lenguas y dominios.
- Idiomas soportados no documentados; el modelo base Qwen3.6 es multilingüe, pero el ajuste no especifica evaluación por idioma.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin refusal exige guardrails propios y revisión legal según jurisdicción.
- El método de abliteración puede degradar sutilmente capacidades no medidas (razonamiento largo, tool calling); no hay datos al respecto.
- El repositorio tiene 0 likes y 5710 descargas, con fecha de creación y actualización en diciembre de 2026; la trazabilidad del autor es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.6-35b-a3b-v8
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
