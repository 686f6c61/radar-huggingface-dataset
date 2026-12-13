# flintglass/PrismDiff-35B-A3B

## Resumen

PrismDiff-35B-A3B es un ajuste fino del modelo Qwen3.6-35B-A3B, desarrollado por Flintglass Labs, orientado especificamente a la revision automatizada de pull requests y a la categorizacion de errores en ocho clases. El modelo parte de una arquitectura MoE (mixture of experts) de Qwen y se entrena mediante RLVR, concretamente con PPO-clipped GRPO, sobre un corpus sintetico propio llamado PrismDiff-Hard-Corpus, compuesto por diffs de PR contrafactuales verificados por ejecucion en 14 dominios de ingenieria.

El objetivo declarado es reducir los falsos positivos en la revision automatica de codigo, un problema habitual en modelos generalistas que tienden a marcar como erroneos cambios que en realidad son benignos. Segun la model card, el ajuste eleva la precision por pares del 54,40 % al 76,20 % y reduce la tasa de falsos positivos en casos benignos dificiles del 30,40 % al 2,60 % respecto al modelo base sin ajustar.

El modelo tiene 35.951.822.704 parametros totales en formato safetensors y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial. Esta pensado para integrarse en pipelines de CI/CD y flujos de revision de codigo, no como un asistente conversacional generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen3.5/Qwen3.6 (tag `qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/PrismDiff-35B-A3B-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 36.000 millones de parametros totales. Flintglass no detalla en la model card la configuracion interna de expertos ni el numero de parametros activos por token, por lo que ese dato queda como no disponible.

El entrenamiento consiste en un ajuste fino con RLVR (reinforcement learning with verifiable rewards) usando PPO-clipped GRPO sobre el corpus PrismDiff-Hard-Corpus, de composicion 100 % sintetica. El corpus contiene diffs de PR contrafactuales verificados por ejecucion en 14 dominios de ingenieria, generados por un pipeline dual con verificacion de ejecucion basado en `openai/gpt-oss-120b` y `google/gemma-4-26b-a4b-it`. El checkpoint seleccionado es el Step 50, elegido estrictamente sobre el conjunto de validacion (300 pares en 2 dominios disjuntos, con mejor precision por pares de validacion del 77,00 %). No se especifica el volumen de tokens de entrenamiento.

## Capacidades

- Revision automatizada de pull requests: analisis de diffs de Git y deteccion de cambios problematicos.
- Deteccion de bugs con categorizacion en ocho clases.
- Razonamiento contrafactual sobre pares de diffs (comparacion de variantes de un mismo cambio).
- Clasificacion de cambios benignos dificiles con baja tasa de falsos positivos.
- Generacion de texto y modo conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatica en CI/CD: el modelo analiza el diff de cada pull request y emite un veredicto sobre si introduce un bug, integrándose como paso previo al merge para filtrar cambios antes de la revision humana.
- Triaje de errores por categoria: al clasificar en ocho clases, permite enrutar automaticamente los hallazgos al equipo o al linter correspondiente (por ejemplo, errores de concurrencia frente a errores de validacion de entrada).
- Reduccion de ruido en revisiones: gracias a su baja tasa de falsos positivos en casos benignos dificiles (2,60 %), es adecuado para entornos donde los revisores humanos ya estan saturados de avisos irrelevantes.
- Analisis contrafactual de parches: comparar dos variantes de un mismo cambio y determinar cual introduce regresiones, util en revisiones de refactorizaciones grandes.
- Auditoria de seguridad de cambios: detectar patrones de bug en diffs de dominios de ingenieria variados, como paso de pre-revision en repositorios con muchos contribuidores.
- Generacion de resumenes de revision: producir comentarios concisos sobre el diff (la model card reporta una media de 97,2 tokens por respuesta, un 25,7 % menos que el base), lo que reduce el coste de inferencia en pipelines de alto volumen.
- Evaluacion de calidad de codigo en formacion o code review asistido: usar el modelo como referencia para comparar practicas de parcheo entre candidatos o equipos.

## Benchmarks y rendimiento

Evaluacion sobre `PrismDiff-Hard` (`hard_test`, n = 500 pares contrafactuales / 1.000 diffs de PR, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=384`:

| Modelo | Precision por pares | F1 de bugs | FPR en benignos dificiles | Recall de bugs | Precision de categoria (8 clases) | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| PrismDiff-35B-A3B (ajustado, Step 50) | 76,20 % | 86,75 % | 2,60 % | 78,60 % | 70,00 % | 97,2 |
| Qwen3.6-35B-A3B (base sin ajustar) | 54,40 % | 77,33 % | 30,40 % | 82,20 % | 64,20 % | 130,8 |
| Gemma-4-31B-IT | 53,80 % | 75,88 % | 26,60 % | 77,40 % | 63,40 % | 96,6 |
| Qwen3.8-27B | 51,80 % | 76,49 % | 35,00 % | 83,60 % | 66,00 % | 113,1 |
| Qwen3.6-35B-A3B (variante evaluada) | 50,40 % | 74,88 % | 35,00 % | 80,80 % | 63,00 % | 135,6 |
| GPT-OSS-120B | 47,00 % | 74,62 % | 41,80 % | 84,40 % | 63,80 % | 145,8 |
| DeepSeek-V3.2 | 39,20 % | 73,12 % | 53,40 % | 88,40 % | 72,00 % | 76,4 |

Los datos proceden de los JSON de evaluacion guardados por el autor (`summary.json` y `prismdiff_baselines.json`). Las lineas base de modelos frontier se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35.951.822.704 parametros en BF16, el peso completo ronda los 72 GB, por lo que la inferencia en BF16 requiere al menos una GPU de 80 GB o reparto multi-GPU.
- GPU recomendadas: no especificadas por el autor. Por tamano, A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; para cuantizaciones GGUF, GPUs consumer con suficiente VRAM segun el nivel elegido.
- Cabe en GPU consumer: solo mediante cuantizacion GGUF (repositorio `flintglass/PrismDiff-35B-A3B-GGUF`); los niveles concretos y su huella de VRAM no estan detallados.
- Opciones de despliegue: llama.cpp u Ollama para GGUF; vLLM o TGI para safetensors en BF16. El autor no documenta configuraciones de despliegue.
- Latencia y throughput estimados: no disponibles. La model card solo reporta la longitud media de salida (97,2 tokens), que reduce el coste por respuesta frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (PrismDiff-Hard) | FPR benignos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismDiff-35B-A3B | 35,95 B (MoE) | no disponible | 76,20 % | 2,60 % | Apache-2.0 | Hugging Face + GGUF + demo |
| Qwen3.6-35B-A3B (base) | 35,95 B (MoE) | no disponible | 54,40 % | 30,40 % | segun modelo base | Hugging Face |
| Gemma-4-31B-IT | 31 B (aprox.) | no disponible | 53,80 % | 26,60 % | segun modelo base | Hugging Face |
| Qwen3.8-27B | 27 B (aprox.) | no disponible | 51,80 % | 35,00 % | segun modelo base | Hugging Face |
| GPT-OSS-120B | 120 B (aprox.) | no disponible | 47,00 % | 41,80 % | no disponible en esta ficha | OpenRouter / Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 39,20 % | 53,40 % | no disponible en esta ficha | OpenRouter |

La ventaja principal de PrismDiff-35B-A3B frente a alternativas de mayor tamano como GPT-OSS-120B o DeepSeek-V3.2 es la precision por pares y la tasa de falsos positivos en el dominio especifico de revision de diffs, a costa de un recall de bugs ligeramente inferior (78,60 % frente a 84,40 % y 88,40 %). DeepSeek-V3.2 obtiene la mejor precision de categoria en ocho clases (72,00 %) pero el peor FPR (53,40 %).

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se declara soporte de otros idiomas.
- El corpus de entrenamiento es 100 % sintetico, generado por un pipeline dual de dos modelos concretos; los splits usan dominios disjuntos pero comparten el mismo generador, lo que puede introducir sesgos de distribucion no representativos de codigo real.
- Las lineas base frontier se evaluaron zero-shot sin ajuste, por lo que la comparacion no mide el rendimiento de esos modelos tras un ajuste equivalente.
- El recall de bugs es inferior al de varios modelos comparados (78,60 % frente a 82,20 % del base y 88,40 % de DeepSeek-V3.2): el modelo prioriza precision sobre exhaustividad y puede dejar pasar bugs reales.
- Riesgo de alucinacion en la descripcion de cambios: no se documentan tasas de alucinacion ni evaluaciones fuera del corpus propio.
- La evaluacion se limita a un unico conjunto de test (`hard_test`, n = 500 pares) y a un checkpoint concreto (Step 50); no hay resultados en otros benchmarks publicos como MMLU o HumanEval.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B para uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- No se documentan la longitud de contexto, el numero de parametros activos ni los niveles de cuantizacion GGUF, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDiff-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismDiff-35B-A3B-GGUF
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
