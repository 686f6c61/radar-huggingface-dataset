# flintglass/PrismTool-Clean-35B-A3B-GGUF

## Resumen

PrismTool-Clean-35B-A3B es un modelo de lenguaje especializado en function calling y tool use, desarrollado por Flintglass Labs. Se trata de un ajuste fino (LoRA) del modelo Apache-2.0 Qwen/Qwen3.6-35B-A3B, entrenado exclusivamente sobre el corpus propio PrismTool-Clean-Corpus, tambien bajo licencia Apache-2.0. El objetivo declarado del modelo es maximizar la precision en la emision de llamadas a herramientas y, de forma destacada, en la abstención: decidir correctamente cuando no debe invocarse ninguna herramienta.

La arquitectura subyacente es la del modelo base Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.505.251.456 parametros totales segun los pesos safetensors publicados. El repositorio evaluado aqui contiene unicamente cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q6_K) generadas con llama.cpp, mientras que los pesos BF16 completos y el adaptador LoRA se alojan en el repositorio base.

Su relevancia actual radica en el enfoque en la fiabilidad de los agentes: el autor reporta una mejora de +2,40 puntos en exactitud global y +6,63 puntos en abstención respecto al modelo base, con un 100,00% de JSON valido en su conjunto de test sintetico. Es un modelo pensado para pipelines de agentes donde una llamada erronea o una invocacion innecesaria tiene coste real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); BF16 y LoRA en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repo); safetensors/BF16 y LoRA en el repo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos de aproximadamente 35.500 millones de parametros totales. Sobre esa base, Flintglass Labs aplica un ajuste fino mediante LoRA entrenado estrictamente sobre el corpus PrismTool-Clean-Corpus, compuesto por datos sinteticos generados y verificados por otros modelos (la model card cita Gemma-4-31B-IT como generador y GPT-OSS-120B como verificador ciego). El proceso de entrenamiento emplea RLVR (reinforcement learning with verifiable rewards) segun las etiquetas del repositorio, orientado a recompensar llamadas a herramientas correctas y abstenciones correctas.

La seleccion del checkpoint se realizo exclusivamente sobre el conjunto de validacion (n = 500, exactitud de validacion del 100,00%), eligiendo el paso 40. La evaluacion final se hizo una sola vez sobre test (n = 500) con decodificacion greedy identica para base y modelo entrenado (temperature=0.0, max_tokens=512, enable_thinking=False). El autor indica que las puntuaciones se midieron sobre el checkpoint LoRA/BF16 sin cuantizar, antes de la conversion a GGUF; solo Q4_K_M paso una prueba de humo en vivo con llama-cli. No se detalla el numero de tokens de entrenamiento ni la composicion completa del corpus.

## Capacidades

- Generacion de llamadas a funciones (function calling) y uso de herramientas estructuradas en JSON.
- Abstención explicita: el modelo esta entrenado para no invocar herramientas cuando la peticion no lo requiere, con una exactitud reportada del 99,45% en esta tarea.
- Salida JSON valida de forma consistente (100,00% en el conjunto de test reportado).
- Soporte de flujos de agente y razonamiento multi-paso mediante encadenamiento de llamadas a herramientas.
- Capacidad de razonamiento del modelo base Qwen3.6, incluyendo modo thinking (desactivado en las evaluaciones, con etiquetas think disponibles en el modelo base).
- Capacidades multilingues limitadas al ingles segun la model card (language: en).
- Integracion con llama.cpp y endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Agentes de automatizacion de back-office: el modelo decide que API interna invocar y cuando no debe llamar a ninguna, reduciendo acciones erroneas en flujos como gestion de tickets o altas de usuario.
- Orquestacion de herramientas en asistentes de codigo: genera llamadas estructuradas a funciones de compilacion, test o despliegue dentro de un pipeline de CI/CD, con JSON valido garantizado en la practica.
- Enrutamiento de consultas en atencion al cliente: clasifica la intencion y emite la llamada a la herramienta adecuada (consulta de pedido, cancelacion, escalado a humano) o se abstiene cuando la consulta es conversacional.
- Automatizacion de operaciones con sistemas externos: invocacion de APIs de CRM, facturacion o inventario desde un agente, aprovechando la alta exactitud en tool call (99,06% reportado).
- Evaluacion y guardarrailes de agentes: uso como modelo de referencia para medir la tasa de abstencion y la validez de JSON en pipelines propios, dado el enfasis del autor en estas metricas.
- Despliegue local en entornos con requisitos de privacidad: las cuantizaciones GGUF Q4_K_M permiten ejecutar el modelo con llama.cpp en infraestructura propia sin depender de APIs externas.
- Prototipado rapido de asistentes con herramientas: integracion en Ollama o llama.cpp para pruebas de concepto de agentes antes de pasar a produccion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el checkpoint LoRA/BF16, conjunto de test sintetico disjunto (n = 500), decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Exactitud global | Tool call exact | Abstención exact | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 96,80% | 99,06% | 92,82% | 99,80% | 100,1 |
| PrismTool-Clean-35B-A3B | 99,20% | 99,06% | 99,45% | 100,00% | 103,2 |
| Delta vs base | +2,40 pts | 0,00 pts | +6,63 pts | +0,20 pts | +3,1 |

Baselines de referencia sin ajustar (JSON guardados por el autor, API de OpenRouter, n = 500):

| Modelo | Exactitud global | Tool call exact | Abstención exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (referencia OpenRouter) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (referencia OpenRouter) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B (referencia OpenRouter) | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 (referencia OpenRouter) | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B (referencia OpenRouter) | 93,60% | 94,04% | 92,82% | 96,40% |

Nota del autor: los baselines de OpenRouter se ejecutaron con reasoning.effort="low" y max_tokens=2800, mientras que las filas de base y modelo entrenado usaron decodificacion greedy local no-thinking con max_tokens=512, por lo que la comparacion entre ambas tablas no es estrictamente homogenea. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 76,3 GB en total para las tres cuantizaciones. Q4_K_M es la opcion recomendada por el autor por su relacion calidad/VRAM; Q6_K se aproxima a BF16 en precision y requiere mas memoria.
- GPU recomendadas: para Q4_K_M de un MoE de ~35.500 millones de parametros, se necesita una GPU con 24 GB o mas de VRAM (RTX 4090, A6000) o reparto entre varias GPU; para Q6_K se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: si, Q4_K_M es viable en una RTX 4090 de 24 GB, aunque el margen depende de la longitud de contexto y del offload de capas a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF y endpoints compatibles. Para BF16 completo seria necesario vLLM o TGI con multiples GPU.
- Latencia y throughput: no disponible. El autor solo confirma que Q4_K_M paso una prueba de humo en vivo con llama-cli.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTool-Clean-35B-A3B | 35,5B (MoE) | no disponible | Function calling y abstención | Apache-2.0 | GGUF y BF16/LoRA en Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35,5B (MoE) | no disponible | Modelo generalista base | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | Modelo generalista | no disponible | Hugging Face / OpenRouter |
| DeepSeek-V3.2 | no disponible | no disponible | Modelo generalista | no disponible | OpenRouter |

En el conjunto de test del autor, PrismTool-Clean supera al base Qwen3.6-35B-A3B en exactitud global (99,20% frente a 96,80%) y en abstención (99,45% frente a 92,82%), manteniendo el mismo tool call exact (99,06%). Frente a DeepSeek-V3.2 y Qwen3.8-27B en la tabla de referencia, el modelo ajustado queda por delante en exactitud global, aunque la comparacion no es homogenea en parametros de decodificacion.

## Limitaciones y advertencias

- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Evaluacion sobre datos sinteticos: los resultados (n = 500) provienen de dominios sinteticos disjuntos generados por otros modelos, no de trafico real de produccion; pueden no generalizar a dominios reales.
- Comparacion no homogenea: las filas de base y modelo entrenado usan greedy local con max_tokens=512, mientras que los baselines de OpenRouter usan reasoning.effort="low" y max_tokens=2800.
- Metricas medidas en BF16/LoRA: las puntuaciones no se midieron sobre las cuantizaciones GGUF; solo Q4_K_M paso una prueba de humo, por lo que puede haber degradacion en Q4_K_M y Q5_K_M.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el enfasis en abstención reduce el riesgo de invocaciones erroneas, pero no de contenido incorrecto en texto libre.
- Contexto: la longitud de contexto del modelo base no se detalla en la informacion proporcionada; conviene verificar la model card de Qwen3.6-35B-A3B antes de disenar prompts largos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3.6-35B-A3B y del corpus PrismTool-Clean-Corpus; conviene revisar las condiciones de ambos.
- Adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismTool-Clean-35B-A3B-GGUF
- Repositorio base (BF16 + LoRA): https://huggingface.co/flintglass/PrismTool-Clean-35B-A3B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
