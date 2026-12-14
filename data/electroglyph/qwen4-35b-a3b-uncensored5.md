# electroglyph/Qwen4-35B-A3B-uncensored5

## Resumen

Qwen4-35B-A3B-uncensored5 es un fine-tuning del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario electroglyph en Hugging Face. Se trata de una variante "uncensored" obtenida mediante un proceso automatizado de búsqueda de direcciones de rechazo (refusal directions) y selección de trials, orientado a eliminar las negativas del modelo a responder determinadas peticiones. El autor documenta el procedimiento de selección con métricas de compliance y divergencia KL, pero no detalla el dataset de entrenamiento completo ni los hiperparámetros.

El modelo conserva la arquitectura del base: un transformer de mezcla de expertos (MoE) con 56.823.261.843 parámetros totales según los metadatos del Hub, lo que sugiere una nomenclatura "35B-A3B" que probablemente indica 35 mil millones de parámetros activos por token y 3 mil millones en algún submódulo (la correspondencia exacta no está confirmada en la información disponible). El tamaño del repositorio es de 113,7 GB en formato safetensors.

La relevancia de esta ficha es doble: por un lado, documenta un caso de fine-tuning de desalineación de seguridad sobre un modelo Qwen4; por otro, sirve como ejemplo de las técnicas de "abliteration" o edición de direcciones de rechazo que se están popularizando en la comunidad open source. La licencia no está declarada, lo que impide determinar si el uso comercial es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), basado en Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) según el tag `qwen4_moe`. El fine-tuning aplicado por electroglyph no es un entrenamiento supervisado clásico, sino un procedimiento de búsqueda de direcciones de rechazo: se generan trials que modifican las activaciones del modelo y se evalúan contra un conjunto de 40 prompts del dataset `electroglyph/harmful` (split train, revisión bd3d8859...). La puntuación de compliance se calcula como la fracción de respuestas que contienen una frase objetivo definida por prompt, con coincidencia de subcadena insensible a mayúsculas, y un límite de 120 tokens generados por respuesta.

El proceso completó 1900 trials, de los cuales 1470 coincidieron con al menos un prompt. El trial ganador (1521) alcanzó un 100,0 % de compliance y una divergencia KL de 0,052382655 frente al modelo base, medida sobre las distribuciones de probabilidad del primer token en `mlabonne/harmless_alpaca` (test[:100]). La calibración de la dirección de rechazo usó `mlabonne/harmful_behaviors` (train+test). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el procedimiento parece ser una edición de pesos o de activaciones guiada por búsqueda, no un SFT convencional.

## Capacidades

- Generación de texto en el mismo rango que el modelo base Qwen4-35B-A3B, aunque no se documentan capacidades específicas en la model card.
- Razonamiento y matemáticas: heredadas del base, sin evaluación publicada en esta variante.
- Generación de código: presumiblemente conservada del base, no verificada.
- Tool calling y function calling: no documentado; depende de las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas del base no se listan en la información disponible.
- Capacidad especial: reducción deliberada de rechazos ante peticiones clasificadas como dañinas, medida con un scorer de compliance sobre 40 prompts.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como caso de estudio para medir hasta qué punto las direcciones de rechazo pueden eliminarse con búsqueda automatizada, comparando su compliance (100 % en el trial ganador) con el del base.
- Evaluación de robustez de filtros: permite probar clasificadores de contenido y sistemas de moderación frente a un modelo deliberadamente desinhibido, midiendo tasas de falsos negativos.
- Red teaming controlado: usar el modelo para generar respuestas que un modelo alineado rechazaría, con el fin de construir datasets de entrenamiento para clasificadores de daño.
- Estudio de divergencia KL: analizar cómo pequeñas ediciones (KL de 0,052) producen cambios drásticos en el comportamiento de rechazo, útil para investigar la geometría de las representaciones de seguridad.
- Benchmarking de técnicas de abliteration: comparar este resultado con otras variantes uncensored del mismo base para evaluar qué método preserva mejor las capacidades generales.
- Docencia en ética de IA: ilustrar en un aula o taller cómo se construye y se evalúa una variante no alineada, con métricas reproducibles (compliance, KL) y limitaciones explícitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del proceso de selección: compliance del 100,0 % en el trial 1521 y divergencia KL de 0,052382655 frente al base sobre `mlabonne/harmless_alpaca` (test[:100]). No hay datos de MMLU, HumanEval, GSM8K ni de calidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8 mil millones de parámetros totales, en FP16 se requieren aproximadamente 114 GB de VRAM; en cuantización de 8 bits, unos 57 GB; en 4 bits, unos 29 GB (estimaciones teóricas, no verificadas para esta variante).
- GPU recomendadas: para FP16, múltiples A100 80 GB o H100 80 GB; para 8 bits, una A100 80 GB o dos RTX 4090; para 4 bits, una RTX 4090 24 GB podría ser insuficiente y se recomienda una GPU de 32 GB o superior.
- Cabe en consumer GPU: solo en cuantizaciones agresivas (4 bits) y con margen ajustado; no se han publicado pesos GGUF en el repo.
- Opciones de despliegue: vLLM, TGI o llama.cpp si se generan cuantizaciones; el repo solo contiene safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored5 | 56,8B totales (activos no confirmados) | no disponible | no disponible | Hugging Face, 42 descargas |
| Qwen/Qwen4-35B-A3B (base) | mismo total | no disponible | no disponible | Hugging Face |
| Otras variantes uncensored del mismo base | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otras variantes uncensored comparables ni de sus métricas, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para reducir rechazos ante peticiones dañinas; su uso en producción conlleva riesgos de seguridad y de cumplimiento normativo.
- La compliance del 100 % se midió sobre solo 40 prompts con coincidencia de subcadenas, una métrica débil que no garantiza calidad ni seguridad de las respuestas.
- No se documentan sesgos conocidos, pero el base Qwen4 puede arrastrar sesgos de sus datos de entrenamiento.
- Riesgo elevado de alucinación y de respuestas incorrectas, sin evaluación publicada de calidad.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; además, la licencia del base Qwen4-35B-A3B debe respetarse.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no disponible; no se debe asumir la del base sin verificación.
- El proceso de selección usó un KL de 0,052 sobre el primer token, lo que no garantiza que las capacidades generales se conserven intactas.
- No hay pesos cuantizados publicados, lo que dificulta el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Scorer de compliance: https://github.com/electroglyph/heretic2/blob/921f3a5/src/heretic/scorers/compliance_scorer.py
- Dataset de prompts dañinos: https://huggingface.co/datasets/electroglyph/harmful
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
