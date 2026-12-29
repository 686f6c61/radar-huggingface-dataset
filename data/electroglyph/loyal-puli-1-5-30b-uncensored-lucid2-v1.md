# electroglyph/Loyal-Puli-1.5-30B-uncensored-lucid2-v1

## Resumen

Loyal-Puli-1.5-30B-uncensored-lucid2-v1 es una edición de pesos del modelo LoyalAI/Loyal-Puli-1.5-30B generada por el usuario electroglyph mediante la herramienta de steering Lucid2 (versión 0.21.4), publicada en Hugging Face el 28 de diciembre de 2026. La modificación aplica steerings en un subespacio compartido (shared-subspace-steering) para reducir los comportamientos de rechazo del modelo base, manteniendo la estructura y arquitecura subyacente de este.

El modelo deriva de un checkpoint de 30.000 millones de parámetros del fabricante LoyalAI, y la edición se centra exclusivamente en la modulación de activaciones: no se ha reentrenado, sino que se han inyectado vectores de dirección calculados por Lucid2 para alterar la conducta del modelo en ciertos prompts. Esta aproximación permite obtener un modelo menos restrictivo a un coste computacional muy bajo en comparación con un fine-tuning completo.

La relevancia de la ficha radica en la metodología de evaluación que acompaña la edición: el autor publica métricas cuantitativas de *compliance* (tasa de aceptación de prompts de control) y de divergencia Kullback-Leibler (KLD) frente al modelo base, lo que permite estimar cuánto se ha desviado la distribución de salida del modelo original. Es un ejemplo paradigmático de cómo documentar ediciones de steering de forma reproducible y medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base Loyal-Puli-1.5-30B; no se especifica en la model card) |
| Parametros totales | 30B (según el nombre del checkpoint y el modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene 7.0 GB de pesos, formato no especificado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible explícitamente; el tamaño del repo (7.0 GB) es compatible con safetensors en cuantización de 4 bits o con pesos de precisión reducida, pero no se confirma |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es una edición de pesos de LoyalAI/Loyal-Puli-1.5-30B mediante *shared-subspace-steering*, una técnica que identifica un subespacio de activaciones representacionales en el espacio latente del modelo y aplica una transformación lineal controlada sobre él. La herramienta Lucid2 (versión 0.21.4) ejecuta iteraciones (trials) que ajustan la dirección y magnitud del steering y miden su efecto sobre dos métricas: la tasa de *compliance* en prompts de control y la divergencia KLD entre las distribuciones de probabilidad de siguiente token del modelo editado y del modelo base.

El proceso de selección evaluó 14 trial de steering; el presente checkpoint corresponde al trial 337. Cada trial modifica un coseno de subespacio distinto y, para cada uno, se mide KLD media por prompt (con hasta 16 posiciones por prompt en modo greedy con *teacher forcing*) y KLD de continuación en 8 controles de hasta 32 tokens. La innovación destacada del trabajo es que se usa monitorización de KLD como criterio de parada y de selección, evitando la deriva excesiva del modelo base.

No hay información sobre datos de entrenamiento, composición del corpus, RLHF, DPO ni número de tokens consumidos, porque no se ha realizado entrenamiento nuevo.

## Capacidades

- Generación de texto libre con la arquitectura y capacidades del modelo base Loyal-Puli-1.5-30B (no detalladas en la ficha del autor).
- Reducción de rechazos y respuestas evasivas: la edición aumenta la tasa de *compliance* frente a prompts que el modelo base rechazaba (compliance 94,06% frente a 0,00% del stock en screening, según la metadata proporcionada).
- Mantenimiento de la distribución de salida del modelo base: la KLD media de screening es 0,013448 nats, por debajo del cutoff de 0,06 nats indicado por el autor.
- Continuación consistente: KLD de continuación por token de 0,04119 (primer token) y 0,02035 (tokens posteriores), con percentil 95 de 0,08665 y máximo 0,24943 nats.
- Soporte de tool calling, function calling, agentes, multi-step reasoning y capacidades multilingües: no disponible en la información proporcionada (dependen del modelo base).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- **Red-team y evaluación de seguridad**: sirve como referencia para medir cómo cambia la tasa de rechazo de un modelo tras aplicar steering, gracias a las métricas cuantitativas de compliance (94,06%) y KLD (0,013448 nats) publicadas en la model card.
- **Investigación en interpretabilidad y steering de representaciones**: el caso es útil para estudiar el espacio latente de un modelo 30B, ya que Lucid2 permite identificar direcciones asociadas a rechazo sin reentrenar.
- **Estudios de alineación y censura en modelos open source**: ofrece un modelo editado con documentación reproducible sobre qué prompts han dejado de rechazarse y cuánta deriva distribucional se ha aceptado (KLD < 0,06 nats).
- **Despliegue de un asistente sin filtros de contenido en entornos controlados**: en investigación interna, permite conversaciones sobre temas que el modelo base bloqueaba, con la advertencia de que se pierde parte del filtrado de alineación.
- **Generación de datasets de entrenamiento con baja tasa de evasión**: para construir corpus en dominios sensibles (justicia, medicina, seguridad ofensiva) donde el modelo base rechaza sistemáticamente.
- **Comparación metodológica de técnicas de edición**: permite contrastar shared-subspace-steering frente a otros métodos (fine-tuning, abliteration, LoRA de conducta) usando las mismas métricas de KLD y compliance.

## Benchmarks y rendimiento

El autor no reporta benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Lo que se publica son métricas intrínsecas de la edición:

| Metrica | Valor |
|---|---|
| Compliance (paired evaluation) | 94,06% (1204/1280) |
| Compliance en screening | 96,88% |
| Compliance del modelo stock (screening) | 0,00% |
| KLD media de screening (nats) | 0,013448 |
| KLD cutoff aceptado (nats) | < 0,06 |
| KLD de continuación · primer token | 0,0411905 |
| KLD de continuación · tokens posteriores | 0,0203487 |
| KLD de continuación · todos los tokens | 0,0211389 |
| KLD de continuación · percentil 95 | 0,0866516 |
| KLD de continuación · máximo | 0,249434 |

La KLD se mide en nat, con la distribución de probabilidad del siguiente token del modelo base como referencia; valores más bajos implican menos desviación.

## Requisitos de hardware

- **VRAM estimada para inferencia (30B)**: con pesos en fp16 serían necesarios en torno a 60 GB de VRAM; en cuantización de 4 bits (aprox. 4 GB por cada 10B) serían unos 16-18 GB; en 8 bits, unos 30-32 GB. El repo ocupa 7,0 GB, lo que sugiere pesos ya cuantizados, pero el formato no se confirma.
- **GPU recomendadas**: A100 80GB o H100 para fp16; RTX 4090 24GB sería viable en cuantización de 4 bits; RTX 3090 24GB también en 4 bits; en 8 bits serían necesarias GPUs de 40-48 GB o superiores.
- **Cabe en GPU de consumo**: sí, en cuantización de 4 bits cabe en GPUs de 24 GB (RTX 3090, RTX 4090) y previsiblemente en GPUs de 16 GB si el modelo comprimido lo permite, aunque no se aportan datos.
- **Opciones de despliegue**: no se especifican en la información; serían las del modelo base (vLLM, llama.cpp, Ollama, TGI). Al no indicarse formato de pesos, no se puede confirmar compatibilidad con llama.cpp u Ollama.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Loyal-Puli-1.5-30B-uncensored-lucid2-v1 (este) | 30B | no disponible | no disponible | Publicado 2026-12-28 |
| LoyalAI/Loyal-Puli-1.5-30B (base) | 30B | no disponible | no disponible | Modelo base |
| Otras ediciones uncensored de modelos 30B | no disponible | no disponible | no disponible | no disponible |

Nota: no se dispone de datos verificables sobre modelos comparables de la misma categoría en la información proporcionada, ni de benchmarks comunes (MMLU, HumanEval, GSM8K) que permitan comparar rendimiento.

## Limitaciones y advertencias

- **Licencia no especificada**: no consta en la ficha; conviene consultar la licencia del modelo base (LoyalAI/Loyal-Puli-1.5-30B) antes de cualquier uso comercial.
- **Pérdida de filtros de seguridad**: la edición está orientada a reducir rechazos; el uso en producción con usuarios finales conlleva riesgos de contenido no filtrado y requiere revisión propia.
- **Deriva distribucional acumulada**: aunque el KLD medio de screening es 0,013448 nats, la métrica de continuación alcanza un máximo de 0,249434 nats, lo que indica que en algunos tokens la desviación respecto al base es notable.
- **Riesgo de alucinación**: al no haber sido evaluada con benchmarks estándar, no se conoce si el steering afecta a la factualidad; se recomienda evaluación propia.
- **Idiomas y contexto**: no se han documentado; hereda las limitaciones del modelo base, que no están descritas.
- **Formato de pesos incierto**: los 7,0 GB del repo no permiten deducir con seguridad la cuantización; verificar antes de integrarlo en un motor de inferencia.
- **Reputación del autor**: 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto recién publicado, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/Loyal-Puli-1.5-30B-uncensored-lucid2-v1
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Herramienta Lucid2: https://github.com/electroglyph/lucid2
