# ajaxdavis/otranto-1.4b

## Resumen

Otranto 1.4B es un modelo de lenguaje base (pretrained) de 1.384.122.122 parámetros desarrollado por ajaxdavis dentro del ecosistema del proyecto nanochat de Andrej Karpathy. Se trata del modelo d24 de nanochat, reentrenado siguiendo la receta completa del récord speedrun de nanochat (commit `a825e63`), con 5.568 pasos sobre 5.838.471.168 tokens de ClimbMix, productos de matriz FP8 y optimizadores Muon + AdamW. Es la versión corregida del primer intento (`ajaxdavis/alpha-nanochat-d24`), cuyo entrenador tenía un defecto en la retropropagación FP8 que degradaba los gradientes.

El modelo es relevante por dos motivos. Primero, es un ejercicio de reproducibilidad de bajo nivel: todo el entrenamiento se ejecutó con un binario compilado por el compilador Alpha directamente a código máquina sm_90, sin runtime CUDA, NCCL ni PyTorch en la ruta de entrenamiento. Segundo, forma parte de un programa de interpretabilidad (el "knot programme") que estudia direcciones en el flujo residual asociadas a conceptos y sus opuestos.

Es un modelo base: continúa texto y no sigue instrucciones. Su ajuste fino conversacional es `ajaxdavis/otranto-1.4b-chat`. La ventana de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (nanochat d24), productos de matriz FP8 |
| Parametros totales | 1.384.122.122 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `.pt`) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch: `base_checkpoints/d24/model_005568.pt`) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only tipo GPT con 24 capas (designación d24 de nanochat). El entrenamiento usó 5.568 pasos de 2²⁰ tokens cada uno, totalizando 5.838.471.168 tokens del dataset ClimbMix (170 shards, con el tokenizer del primer run verificado por hashes). Se emplearon productos de matriz en FP8 y los optimizadores Muon y AdamW, partiendo de la inicialización d24 propia de nanochat.

La innovación técnica principal es la ruta de entrenamiento: el entrenador `run/ranks-retrain.elf`, construido desde el commit `021f1f4` de Alpha, se compiló directamente a código máquina sm_90 sin CUDA runtime, NCCL ni PyTorch. La corrección respecto al primer run (issue `thomasdavis/alpha#372`) resolvió un defecto en la retropropagación FP8 que direccionaba tres de los planos de gradiente bfloat16 de cada bloque con medio tensor de desplazamiento; tras el arreglo, los gradientes coinciden con el autograd de nanochat con coseno 0.98–0.99 en todas las matrices de bloque. El entrenamiento corrió en 2× H100 SXM (RunPod) durante 23.432 s (6 h 30 min) en una única invocación ininterrumpida, con 2 rangos (uno por tarjeta, 16 micro-lotes por paso) y pesos finales idénticos en ambos rangos.

## Capacidades

- Generación y continuación de texto en inglés (modelo base, sin ajuste a instrucciones).
- Razonamiento de siguiente token y modelado de lenguaje puro.
- Capacidades de interpretabilidad: el modelo expone direcciones ("knots") en el flujo residual que separan conceptos y sus opuestos, medibles en lectura (AUC) y empuje de predicciones.
- No soporta tool calling ni function calling de forma nativa (es un modelo base).
- No está diseñado para agentes ni razonamiento multi-paso conversacional; para ello existe el fine-tune chat.
- Multilingüe: no, solo inglés.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad: el modelo sirve para replicar y extender el knot programme, midiendo cómo direcciones del flujo residual codifican conceptos polares (calor/frío, etc.) mediante AUC y desplazamiento de predicciones.
- Reproducibilidad de entrenamiento de bajo nivel: útil como referencia para validar entrenadores compilados sin PyTorch, comparando curvas de pérdida y gradientes contra el autograd de referencia de nanochat.
- Estudio de recetas speedrun: permite analizar el efecto de la proporción datos/parámetros (ratio 8) y del horizonte de 5.568 pasos sobre la pérdida final (2,346 nats por token).
- Generación de texto de completado en demos ligeras: la Space base lo sirve en CPU gratuita para completado de texto, adecuado para pruebas de concepto y educación.
- Base para ajuste fino: al ser un checkpoint base con licencia MIT, sirve como punto de partida para fine-tunes propios (el propio autor publica un chat fine-tune derivado).
- Docencia y divulgación: ejemplo práctico de un modelo GPT pequeño entrenado de extremo a extremo con una receta abierta y trazable (commits, hashes y curvas publicadas).

## Benchmarks y rendimiento

Datos publicados en la model card. La evaluación CORE del modelo base no se ha ejecutado; las métricas de `chat_eval` corresponden al fine-tune conversacional, no a este checkpoint base.

| Evaluación | Este modelo (v2) | Primer run |
|---|---|---|
| Pérdida de entrenamiento, último paso (nats/token) | 2,346 | 2,456 |
| Texto reservado (bits por byte) | 1,034 | 1,061 |
| nanochat `base_eval` CORE | no ejecutado | 0,2089 |
| `chat_eval` ARC-Easy (fine-tune) | 60,44% | 48,70% |
| `chat_eval` ARC-Challenge (fine-tune) | 49,57% | 38,91% |
| `chat_eval` MMLU (fine-tune) | 36,22% | 33,34% |
| `chat_eval` HumanEval (fine-tune) | 11,59% | 10,37% |
| `chat_eval` SpellingBee (fine-tune) | 100,00% | 99,22% |

Medias por ventanas de pasos (nats/token), este run frente al primero: 1–100 (5,6069 vs 5,6548), 100–1.000 (3,0485 vs 3,1870), 1.000–3.000 (2,6540 vs 2,7818), 3.000–5.000 (2,4588 vs 2,5721) y 5.000–5.568 (2,3767 vs 2,4875).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,38B parámetros, en FP16 rondaría 2,8 GB de pesos y en FP32 unos 5,5 GB, más overhead de activaciones.
- GPU de entrenamiento: 2× H100 SXM (RunPod), según la model card.
- GPU consumer: previsiblemente cabe en tarjetas con 8 GB o más en FP16, aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card menciona una Space de Hugging Face que sirve el modelo en CPU gratuita; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repo ocupa 4,2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Otranto 1.4B (este) | 1,38B | no disponible | MIT | Base nanochat d24, pérdida 2,346 nats/token |
| alpha-nanochat-d24 (primer run) | 1,38B | no disponible | MIT | Versión previa con defecto FP8, pérdida 2,456 |
| GPT-2 1.6B | 1,6B | 1.024 tokens | MIT | Referencia de nanochat; umbral CORE 0,2565 |
| Pythia | no disponible | no disponible | no disponible | Usado como referencia en el knot programme |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional; para diálogo debe usarse el fine-tune chat.
- Solo inglés; no hay soporte multilingüe declarado.
- La evaluación CORE del modelo base no se ha ejecutado, por lo que su calidad global frente a referencias como GPT-2 1.6B no está confirmada para este checkpoint (el primer run quedó en 0,2089, por debajo del umbral 0,2565).
- Riesgo de alucinación y de generar contenido sesgado inherente a un modelo de lenguaje pequeño entrenado sobre ClimbMix; no se documentan evaluaciones de sesgo.
- Longitud de contexto no especificada en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del dataset ClimbMix y del código nanochat subyacente.
- Los pesos se distribuyen como `.pt`; no hay GGUF ni cuantizaciones publicadas, lo que limita el despliegue en herramientas de inferencia habituales.
- El proyecto depende del compilador Alpha y de una ruta de entrenamiento no estándar; la reproducibilidad exige el commit exacto y el binario indicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajaxdavis/otranto-1.4b
- Fine-tune chat: https://huggingface.co/ajaxdavis/otranto-1.4b-chat
- Modelo del primer run: https://huggingface.co/ajaxdavis/alpha-nanochat-d24
- Repositorio previo con los mismos archivos: https://huggingface.co/ajaxdavis/alpha-nanochat-d24-v2
- Space base: https://huggingface.co/spaces/ajaxdavis/alpha-nanochat-d24-base
- Space chat: https://huggingface.co/spaces/ajaxdavis/alpha-nanochat-d24-chat
- Colección Alpha nanochat d24: https://huggingface.co/collections/ajaxdavis/alpha-nanochat-d24-6ada89a40d163e293d4ed764
- nanochat (Karpathy): https://github.com/karpathy/nanochat
- Compilador Alpha: https://github.com/thomasdavis/alpha
- Issue del defecto FP8: https://github.com/thomasdavis/alpha/issues/372
- Evaluaciones: https://evals.blah.dev
