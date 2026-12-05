# devankit7873/QJev-1.5B-4bit

## Resumen

QJev-1.5B-4bit es la edición cuantizada a 4 bits (NormalFloat 4, NF4) del modelo QJev-1.5B, un modelo de decisión de tipo "System 1" construido sobre la arquitectura Qwen2.5 y orientado a la selección de acciones en agentes de IA. Lo desarrolla el usuario devankit7873 a partir del modelo base AnkitNayak-dev/QJev-1.5B, y su función no es la generación libre de texto, sino la clasificación probabilística de opciones: dado un contexto y un conjunto de acciones candidatas, devuelve una distribución de probabilidad sobre ellas con una cabeza de clasificación calibrada.

El interés del modelo reside en su huella de memoria: la cuantización con bitsandbytes y doble cuantización reduce el peso en disco de 3,08 GB a 1,15 GB y el consumo de VRAM en tiempo de ejecución a 1,07 GB, manteniendo la cabeza de decisión en precisión completa (bfloat16/float32). Esto permite desplegarlo en GPUs de gama baja, estaciones de trabajo de desarrollador o microservicios de alta concurrencia, con latencias declaradas de alrededor de 28 ms por consulta en escenarios de agente en tiempo real.

Con 1.543.714.304 parámetros totales y licencia Apache 2.0, el modelo se posiciona como un componente ligero de decisión dentro de pipelines de agentes, no como un LLM conversacional generalista. Su relevancia actual está en la tendencia a separar la deliberación lenta (modelos grandes) de la reacción rápida y barata (modelos pequeños especializados), un patrón habitual en arquitecturas de agentes con múltiples niveles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 (modelo base QJev-1.5B) con cabeza de clasificación de decisión calibrada |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 de 4 bits con doble cuantización (bnb_4bit_use_double_quant=True), cómputo en bfloat16; cabeza de decisión sin cuantizar en bfloat16/float32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,2 GB; pesos comprimidos de 1,15 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2.5, un transformer decoder-only, sobre el que se ha añadido una cabeza de clasificación de decisión que se mantiene en precisión completa tras la cuantización. La versión 4bit aplica cuantización NF4 con doble cuantización anidada por bloques mediante bitsandbytes, con precisión de cómputo bfloat16. La model card no detalla la longitud de contexto original, el número de capas ni la configuración exacta de atención; estos datos figuran como no disponibles en la información proporcionada.

El entrenamiento del modelo base se realizó sobre el dataset SargeDev/jev-distill-corpus-v3, un corpus de destilación orientado a decisiones, según los metadatos de la model card. No se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación destacable no es arquitectónica sino de despliegue: la separación entre pesos cuantizados a 4 bits y cabeza de decisión en precisión completa, que preserva la calibración probabilística de la salida mientras reduce drásticamente el coste de memoria.

## Capacidades

- Selección de acciones: dada una descripción de contexto y una lista de opciones, devuelve la mejor opción con un porcentaje de confianza y la distribución de probabilidad completa sobre todas las alternativas.
- Clasificación probabilística: salida calibrada evaluada con métricas de accuracy, TVD (distancia de variación total) y divergencia KL.
- Razonamiento probabilístico orientado a agentes: diseñado para decisiones de tipo "System 1", rápidas y de bajo coste, dentro de bucles de agente.
- Baja latencia: la model card declara aproximadamente 28 ms por consulta en escenarios de decisión en tiempo real y menos de 0,1 ms en rutas de paso directo.
- Integración con transformers y text-embeddings-inference: etiquetas de endpoints compatibles y pipeline de text-classification.
- Capacidad de ejecución en tiempo real en aplicaciones externas, como demuestra el ejemplo del agente autónomo para Google Snake incluido en el repositorio.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes multi-paso más allá de la selección de acciones descrita.

## Casos de uso

- Enrutamiento de acciones en agentes: el modelo recibe el estado del entorno y una lista de acciones candidatas y devuelve la más probable con su confianza, lo que permite construir bucles de decisión rápidos y baratos en sistemas multiagente.
- Atención al cliente automatizada: selección de la siguiente acción de un flujo (escalar a humano, ofrecer reembolso, pedir más datos) a partir del contexto de la conversación y de un conjunto cerrado de políticas, con distribución de probabilidad para umbrales de derivación.
- Automatización de operaciones (AIOps): ante una alerta como un pico de errores en una pasarela de API, el modelo elige entre acciones de remediación predefinidas (activar circuit breaker, escalar réplicas, observar métricas) con una confianza cuantificada.
- Decisión en el borde y dispositivos con poca VRAM: con 1,07 GB de VRAM en tiempo de ejecución, puede desplegarse en GPUs de gama baja o en estaciones de trabajo compartidas para clasificar decisiones sin competir por memoria con otros servicios.
- Microservicios de alta concurrencia: la baja latencia declarada y el reducido consumo de memoria permiten atender muchas consultas de decisión por segundo en un solo dispositivo.
- Control en tiempo real de sistemas interactivos: el ejemplo del agente Snake demuestra el uso del modelo para decidir movimientos en un juego de navegador consultándolo solo en intersecciones y giros, con latencias de decenas de milisegundos.
- Filtrado y priorización de tickets o incidencias: clasificación de la acción recomendada para cada incidencia dentro de un catálogo cerrado, con la distribución de probabilidad como señal de incertidumbre.

## Benchmarks y rendimiento

La model card reporta resultados locales reproducidos con el arnés de pruebas JevBench (jevbench-mini, 240 casos de evaluación, 50 relaciones puntuadas, 1.468 ensayos). La única cifra completa disponible en la información proporcionada es la de JevBench Strict: 62,53 % con tolerancia de 0,05. El resto de la tabla comparativa de la model card no se incluyó en la información disponible, por lo que no se presentan más números.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| JevBench Strict (tol=0,05) | 62,53 % | jevbench-mini, 240 casos, 50 relaciones, 1.468 ensayos |
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM en tiempo de ejecución: 1,07 GB según la model card, gracias a la cuantización NF4 con doble cuantización.
- Peso en disco: 1,15 GB de pesos comprimidos (repo de 1,2 GB).
- GPUs recomendadas: cualquier GPU con al menos 2 GB de VRAM; la model card afirma que funciona cómodamente en GPUs con 2 GB o menos. No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: sí cabe en GPUs de consumo de gama baja y media; el requisito de memoria es mínimo comparado con LLMs de 7B o superiores.
- Opciones de despliegue: transformers con bitsandbytes, text-embeddings-inference y endpoints compatibles; la carga verificada se realiza mediante la librería `qjev` con `QJev.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 28 ms por consulta de decisión en el escenario del agente Snake y menos de 0,1 ms en rutas de paso directo sin consulta al modelo. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría (modelos de decisión ligeros cuantizados). La model card menciona una tabla comparativa con entradas del leaderboard de BenchmarkHeaven para modelos externos, pero sus cifras no se incluyeron en la información disponible.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| QJev-1.5B-4bit | 1,5B | no disponible | NF4 4 bits | Apache 2.0 | Ficha actual; JevBench Strict 62,53 % |
| QJev-1.5B (base) | 1,5B | no disponible | 16 bits (3,08 GB) | Apache 2.0 | Versión sin cuantizar del mismo modelo |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está diseñado para clasificar entre opciones predefinidas, no para generar texto libre ni para tareas generativas generales; usarlo fuera de ese marco producirá resultados poco fiables.
- Idioma: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La longitud de contexto no está especificada, lo que impide garantizar el comportamiento con contextos largos en producción.
- Riesgo de alucinación y de calibración deficiente: aunque la salida es una distribución de probabilidad, no se documentan evaluaciones de calibración fuera del conjunto JevBench, y la confianza reportada no debe interpretarse como garantía.
- Sesgos: no se documenta ningún análisis de sesgos del modelo base ni del corpus de destilación SargeDev/jev-distill-corpus-v3.
- La cuantización a 4 bits puede degradar ligeramente la precisión respecto al modelo de 16 bits; la model card no cuantifica esa pérdida más allá de mantener la cabeza de decisión en precisión completa.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de destilación antes de un despliegue en producción.
- El ecosistema de despliegue documentado es limitado (transformers, bitsandbytes, text-embeddings-inference); no hay evidencia publicada de soporte en vLLM, llama.cpp u otros motores.
- Las cifras de latencia y memoria provienen de la model card del autor y no han sido verificadas de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devankit7873/QJev-1.5B-4bit
- Modelo base: https://huggingface.co/AnkitNayak-dev/QJev-1.5B
- Repositorio GitHub: https://github.com/AnkitNayak-dev/QJev-1.5B
- JevBench: https://jevbench.github.io/
- Leaderboard BenchmarkHeaven (modelos Jev): https://benchmarkheaven.com/jev-models
- bitsandbytes: https://github.com/TimDettmers/bitsandbytes
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
