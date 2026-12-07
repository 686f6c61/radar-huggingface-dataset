# francesca9805/rus-100mb-after-wc-uniform-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed455

## Resumen

El modelo `rus-100mb-after-wc-uniform-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed455` es un ajuste fino (SFT) de la familia GPT-2, publicado por el usuario francesca9805 en Hugging Face. Se trata de un checkpoint experimental de investigación, derivado de un modelo base previo del mismo autor (`ppt-wc-uniform-newlex-rus-before-100mb-packed-bfdiso_seed455`), y entrenado con la librería TRL (Transformer Reinforcement Learning) en su versión 0.23.0. Con 124.770.816 parámetros totales, encaja en la categoría de modelos pequeños de generación de texto.

El nombre del repositorio sugiere un experimento centrado en tokenizadores y preprocesado de datos: los segmentos "newlex", "uniform", "packed" y "bottomsplit" apuntan a variantes de vocabulario, empaquetado de secuencias y división del dataset, mientras que "rus" y "100mb" parecen indicar un corpus en ruso de aproximadamente 100 MB. El modelo se entrenó con SFT, probablemente sobre pares de instrucción-respuesta, y el checkpoint corresponde al paso 500 de entrenamiento.

Su relevancia es limitada fuera del contexto de investigación: no tiene descargas ni interacciones, la licencia no está especificada y no se han publicado resultados de evaluación. Debe tratarse como un artefacto de experimentación reproducible (el autor enlaza la ejecución de Weights & Biases) más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia GPT-2) |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (GPT-2 estándar: 1024 tokens, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers/GGUF previa conversión) |
| Idiomas soportados | no disponibles (el nombre sugiere ruso, sin confirmar) |
| Licencia | no disponible (la model card indica "license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia GPT-2 con aproximadamente 124,8 millones de parámetros, lo que encaja con la configuración GPT-2 small (12 capas, 12 cabezas de atención, dimensión de embedding 768). No se documentan innovaciones arquitectónicas: es un transformer autoregresivo convencional con atención causal completa.

El entrenamiento se realizó mediante SFT con TRL 0.23.0, sobre Transformers 4.56.2, PyTorch 2.11.0, Datasets 4.8.4 y Tokenizers 0.22.1. El modelo base es `francesca9805/ppt-wc-uniform-newlex-rus-before-100mb-packed-bfdiso_seed455`, y el checkpoint publicado corresponde al paso 500. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas posteriores de RLHF o DPO. La ejecución de entrenamiento está registrada en Weights & Biases bajo el proyecto "new_tokenizers", lo que refuerza la hipótesis de que el experimento gira en torno a variantes de tokenizador.

## Capacidades

- Generación de texto autoregresiva condicionada por un prompt conversacional (formato de mensajes con rol de usuario).
- Ajuste por instrucciones mediante SFT, orientado a responder preguntas en formato de chat.
- Entrenamiento con tokenizador experimental ("newlex"), lo que puede alterar el comportamiento respecto a un GPT-2 estándar.
- Capacidad multilingüe: no documentada; el identificador sugiere orientación al ruso, sin confirmación.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Modo de razonamiento explícito (thinking), visión o audio: no disponible.

## Casos de uso

- Investigación sobre tokenizadores: el modelo sirve para comparar el efecto de un vocabulario experimental ("newlex") frente a tokenizadores estándar en la calidad de generación, usando el mismo corpus y configuración de entrenamiento.
- Reproducibilidad de experimentos de SFT: al estar entrenado con TRL y versiones concretas de las librerías, permite replicar el pipeline y contrastar resultados con la ejecución registrada en Weights & Biases.
- Generación de texto en ruso a pequeña escala: si se confirma el idioma del corpus, puede emplearse para tareas de continuación de texto o respuestas breves en entornos de prueba, dado su tamaño reducido.
- Prototipado rápido en local: con ~125 M de parámetros cabe en CPU y en GPUs de consumo, lo que facilita iterar sobre prompts e integraciones sin infraestructura dedicada.
- Estudio de empaquetado de secuencias ("packed"): útil para analizar cómo el empaquetado de secuencias afecta a la convergencia y a la calidad del modelo en el paso 500.
- Evaluación de sesgos y alucinación en modelos pequeños: sirve como caso base para medir la fiabilidad de modelos de esta escala antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~500 MB; en fp16/bf16: ~250 MB; en cuantización de 8 bits: ~125 MB; en 4 bits: ~70 MB (estimaciones a partir de los 124,8 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPUs de consumo (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference (el tag `text-generation-inference` está presente), y conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; por tamaño, se espera throughput alto en GPU y aceptable en CPU, sin datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (GPT-2 fine-tuned) | 124,8 M | no disponible | no disponible | Hugging Face, 0 descargas |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Ampliamente disponible |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Ampliamente disponible |
| GPT-2 medium | 355 M | 1024 tokens | MIT | Ampliamente disponible |

La comparación con GPT-2 small es la más directa por tamaño y arquitectura; las diferencias principales son el tokenizador experimental, el ajuste SFT y la ausencia de licencia y evaluación publicadas. No se dispone de datos de rendimiento para comparar cualitativamente.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo experimental sin evaluación publicada: no hay benchmarks, por lo que se desconoce su calidad real frente a GPT-2 estándar.
- Riesgo elevado de alucinación y respuestas incoherentes por su tamaño (125 M de parámetros) y por el ajuste limitado a 500 pasos.
- Tokenizador no estándar ("newlex"): puede provocar un comportamiento inesperado en prompts y una cobertura léxica distinta a la de GPT-2.
- Idioma y datos de entrenamiento no documentados: no se puede confirmar el soporte multilingüe ni la calidad en ruso.
- Contexto limitado (probablemente 1024 tokens, no confirmado): inadecuado para tareas de contexto largo.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento.
- Cero descargas y cero interacciones: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-100mb-after-wc-uniform-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed455
- Modelo base: https://huggingface.co/francesca9805/ppt-wc-uniform-newlex-rus-before-100mb-packed-bfdiso_seed455
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new_tokenizers/runs/179qt2o3
- Repositorio de TRL: https://github.com/huggingface/trl
