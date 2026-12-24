# FenixBinario/fenix-ninja-llm-preference-classifier

## Resumen

Fenix Ninja es un clasificador de preferencia humana (reward model / cross-encoder) basado en DeBERTa-v3-Base, con aproximadamente 184 millones de parámetros. Lo desarrolla Fénix Ríos Benítez (FenixBinario) como proyecto de portafolio técnico. El modelo recibe un prompt junto con dos respuestas candidatas (A y B) y devuelve tres probabilidades calibradas: preferencia por A, preferencia por B o empate.

Su relevancia radica en que resuelve un problema concreto de LLMOps: evaluar y comparar respuestas generadas por distintos LLM sin depender de APIs de terceros ni pagar por token, lo que permite desplegarlo on-premise o en VPC para flujos sujetos a GDPR o al EU AI Act. Se entrenó sobre el dataset público `lmarena-ai/arena-human-preference-55k` con técnicas específicas para mitigar el sesgo de posición (swap augmentation y test-time augmentation) y se distribuye bajo licencia Apache 2.0 con soporte para español e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-Base, cross-encoder (atención cruzada directa entre prompt, respuesta A y respuesta B) |
| Parámetros totales | ~184 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Configurable: 256 tokens en modo seguro T4, 512-768 tokens en entrenamiento completo (L4/A100) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (librería keras-hub; el repositorio incluye un notebook de KerasNLP) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en DeBERTa-v3-Base. Cada ejemplo se formatea como una única secuencia que contiene el prompt, la respuesta A y la respuesta B, de modo que las capas de atención del transformer comparan directamente ambas respuestas. La cabeza de clasificación combina GlobalAveragePooling1D, dropout y una capa densa con softmax en float32 que produce tres clases: `winner_model_a`, `winner_model_b` y `winner_tie`.

El entrenamiento se realizó sobre el dataset `lmarena-ai/arena-human-preference-55k` con varias decisiones de ingeniería destacables: truncado head & tail para preservar todos los turnos de conversación sin recortar una respuesta larga a costa de la otra; `StratifiedGroupKFold` agrupado por prompt para evitar fuga de datos; swap augmentation (intercambio de A y B con etiqueta invertida) y test-time augmentation en inferencia, que promedia las evaluaciones (A, B) y (B, A) para eliminar el sesgo de posición; precisión mixta `mixed_float16` con salida en float32 y acumulación de gradientes para entrenar en una GPU T4 de 15 GB sin OOM; y `CosineDecay` con warmup por paso. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación de preferencia entre dos respuestas ante un mismo prompt, con tres salidas calibradas (A, B, empate) que suman 100%.
- Evaluación multi-turno: el formato de entrada admite conversaciones con varios turnos.
- Mitigación de sesgo de posición mediante swap augmentation en entrenamiento y TTA en inferencia.
- Funciona como juez LLM-as-a-Judge y como reward model en pipelines de evaluación.
- Soporte de cross-encoder con atención cruzada directa entre respuestas, lo que permite comparar matices de ambas simultáneamente.
- Multilingüe limitado a español e inglés.
- No se documentan capacidades de generación de texto, tool calling, agentes autónomos, visión ni audio; el modelo es exclusivamente un clasificador.

## Casos de uso

- **LLM-as-a-Judge privado en CI/CD (LLMOps):** comparar automáticamente la respuesta de producción (A) frente a la de una nueva versión (B) en cada despliegue, sin coste por token y sin fuga de datos sensibles, lo que encaja con entornos on-premise sujetos a GDPR o EU AI Act.
- **Best-of-N reranking:** generar varias respuestas candidatas con un LLM generativo y usar el clasificador para seleccionar la más alineada con las políticas y el tono de la empresa antes de mostrarla al usuario.
- **Evaluación de pipelines RAG:** comparar dos estrategias de recuperación o generación sobre preguntas reales de negocio, obteniendo probabilidades calibradas de preferencia humana para decidir qué pipeline mantener.
- **Soporte human-in-the-loop:** cuando la probabilidad de empate o la incertidumbre superan un umbral configurable, derivar la conversación a un agente humano en lugar de decidir automáticamente.
- **Ajuste fino de prompts:** evaluar sistemáticamente variantes de prompt comparando las respuestas resultantes con el clasificador, sin necesidad de anotadores humanos en cada iteración.
- **Filtrado de datos de entrenamiento:** puntuar pares de respuestas en datasets propios para descartar las de baja calidad o construir preferencias sintéticas para DPO y RLHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~184 millones de parámetros en float16 se sitúa en torno a 1-2 GB, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: el entrenamiento se validó en Google Colab con GPU T4 (15 GB VRAM, 12,7 GB RAM) en modo seguro con `sequence_length=256` y `sample_frac=0.05`; el entrenamiento completo se orienta a L4 o A100 con `sequence_length=512-768` y `sample_frac=None`.
- Cabe en GPUs de consumo: sí, por tamaño, aunque no hay confirmación explícita de pruebas en RTX 4090 u otras consumer.
- Opciones de despliegue: KerasNLP (librería declarada en el repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa, el modelo se posiciona en la categoría de reward models / cross-encoders compactos basados en DeBERTa-v3, un espacio donde existen alternativas como los cross-encoders de reranking de sentence-transformers o clasificadores de preferencia derivados de DeBERTa, pero no se han encontrado comparaciones directas en la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fenix Ninja (este modelo) | ~184 M | 256-768 tokens (configurable) | Apache 2.0 | Hugging Face (FenixBinario) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de sesgo de posición residual: aunque se aplican swap augmentation y TTA, el sesgo puede persistir en casos límite.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas cuando las respuestas son muy similares o cuando el prompt está fuera del dominio del dataset de entrenamiento (arena-human-preference-55k).
- Limitación de idioma: solo español e inglés; otros idiomas no están soportados explícitamente.
- Limitación de contexto: 256 tokens en modo seguro T4 y 512-768 en entrenamiento completo; prompts o respuestas muy largas pueden verse truncados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se presenta como proyecto de portafolio técnico, sin garantías de mantenimiento ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa por parte de la comunidad.
- No se han publicado benchmarks que respalden el rendimiento frente a alternativas.
- El pipeline de Hugging Face no está disponible, por lo que la integración con ecosistemas estándar (transformers, vLLM) no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/FenixBinario/fenix-ninja-llm-preference-classifier
- Portafolio y skills: https://fenix.ninja/#skills
- Web oficial: https://fenix.ninja
- Dataset de entrenamiento: `lmarena-ai/arena-human-preference-55k` (disponible en Hugging Face)
- Notebook incluido en el repositorio: `fenix-ninja-kerasnlp-v2-pro-colab.ipynb`
