# glyd/gemma-4-12B-swift

## Resumen

Gemma 4 12B Swift es una versión comprimida y cuantizada del modelo Gemma 4 12B-it de Google DeepMind, publicada por el usuario glyd bajo el nivel de compresión que denomina "linnet". Se trata de un modelo denso de arquitectura transformer (etiqueta `gemma4_unified` en el repositorio) cuyos pesos han sido redondeados a códigos de 5 bits con una escala de 16 bits por cada grupo de 32 pesos, lo que resulta en aproximadamente 5,5 bits por peso. El resultado ocupa 7,7 GB en disco frente a los 23,8 GB de los pesos originales en bf16.

La relevancia de esta ficha es acotada y conviene subrayarla: el modelo no se distribuye en safetensors estándar ni en GGUF, sino en un formato propietario que solo funciona con el motor Glyd, disponible únicamente para Linux con GPU NVIDIA de la serie RTX 30 o superior. Para Transformers, vLLM o llama.cpp el autor remite explícitamente a los pesos oficiales de Google. Incluye además un modelo draft para decodificación especulativa que acelera la generación sin alterar la salida.

El dato de parámetros totales del repositorio (8.198.171.633) no coincide con la denominación comercial "12B" del modelo base; esta discrepancia no está explicada en la model card y debe tratarse con cautela. No se han publicado resultados de benchmarks, latencias ni evaluaciones de calidad en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `gemma4_unified`), derivado de google/gemma-4-12B-it |
| Parametros totales | 8.198.171.633 según safetensors del repo; el modelo base se denomina comercialmente 12B (discrepancia no aclarada) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion propietaria "linnet": códigos de 5 bits con escala de 16 bits por grupo de 32 pesos (~5,5 bits/peso); pérdida (lossy) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio del motor Glyd (no safetensors estándar, no GGUF); incluye modelo draft en el directorio `draft/` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de google/gemma-4-12B-it (commit `43c9d014b231474fa7212dbb48a762566c2b255d`). No hay reentrenamiento ni ajuste fino: cada peso se redondea al código de 5 bits más cercano multiplicado por la escala de su grupo, con empaquetado mediante `glyd-engine pack ... --layout i5`. El autor describe el proceso como "plain rounding", es decir, redondeo simple sin corrección de error ni calibración adicional documentada. El nivel "linnet" es explícitamente lossy; para los pesos originales bit a bit el autor remite a glyd/gemma-4-12B-penguin.

La innovación técnica destacable es la inclusión de un modelo draft (el mismo que distribuye la variante penguin) para decodificación especulativa, que acelera la escritura sin modificar la salida. El motor Glyd es el único runtime soportado. No se documentan en la model card los datos de entrenamiento del modelo base, la composición del dataset, ni si hubo RLHF o DPO; esa información correspondería a la model card de Google, no a esta.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base instruct.
- Razonamiento y matemáticas: capacidades del Gemma 4 12B-it original, no verificadas de forma independiente en esta variante cuantizada.
- Generación de código: presumiblemente conservada del base, sin evaluación publicada para esta cuantizacion.
- Tool calling y function calling: no documentado en esta model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Modo thinking: no documentado.
- Visión y audio: explícitamente no soportados ("Text only, no image or audio input yet").
- Decodificación especulativa mediante modelo draft incluido.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: el tamaño de 7,7 GB permite cargar el modelo en GPUs NVIDIA RTX 30 o 40 con 12 GB o más de VRAM, algo imposible con los 23,8 GB en bf16 del modelo original. Adecuado para prototipado local de asistentes conversacionales.
- Generación de texto interactiva de baja latencia: el modelo draft incluido activa decodificación especulativa, lo que reduce el tiempo por token en comparación con generación autorregresiva estándar, siempre que se use el motor Glyd.
- Experimentación con cuantizacion extrema: útil para investigadores que quieran medir la degradación de calidad de un esquema de 5 bits con escala por grupo de 32 pesos frente al modelo original en bf16.
- Asistentes de escritura y resumen en local: al ser text-only y con licencia Apache 2.0, puede integrarse en herramientas de escritorio sin dependencia de la nube, siempre que el entorno sea Linux con NVIDIA.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para comparar el motor Glyd frente a vLLM o llama.cpp con los pesos oficiales, aunque la comparación no es directa por el formato propietario.
- Fine-tuning posterior: no recomendado en este formato, ya que los pesos están empaquetados para inferencia con Glyd; para ajuste conviene partir de los pesos de Google.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la velocidad y la calidad en GPUs reales se medirán en la "release gate" de Glyd y se añadirán a la ficha cuando estén disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,7 GB de pesos en disco más overhead del runtime y del modelo draft; se recomienda un mínimo de 10-12 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 30 series o superior (requisito explícito del autor). No hay soporte para Mac ni AMD.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090 y superiores, siempre con Linux.
- Opciones de despliegue: exclusivamente el motor Glyd (versión 0.35.1 o superior). No compatible con vLLM, llama.cpp, Ollama ni TGI; para esos runtimes deben usarse los pesos oficiales de Google.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con modelo draft debería mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| glyd/gemma-4-12B-swift | 8,2 B (según safetensors) | No disponible | Propietario Glyd (~5,5 bits/peso) | Apache 2.0 | Solo Glyd, Linux + NVIDIA | 227 descargas |
| google/gemma-4-12B-it | 12 B (nominal) | No disponible | Safetensors bf16 | Apache 2.0 | Transformers, vLLM, llama.cpp, etc. | Pesos oficiales |
| glyd/gemma-4-12B-penguin | No disponible | No disponible | Propietario Glyd (lossless) | Apache 2.0 | Solo Glyd | Variante sin pérdida del mismo autor |

La comparación con otras cuantizaciones de 4-5 bits (GPTQ, AWQ, GGUF Q5) no es posible con los datos disponibles, ya que no se publican métricas de perplejidad ni de calidad para esta variante.

## Limitaciones y advertencias

- Cuantizacion lossy: el redondeo a 5 bits sin calibración documentada puede degradar la calidad respecto al modelo base; no se publican métricas de perplejidad ni evaluaciones que lo cuantifiquen.
- Formato propietario y dependencia de proveedor: los pesos solo funcionan con el motor Glyd, lo que limita la portabilidad y crea dependencia de un runtime con soporte exclusivo para Linux y NVIDIA.
- Plataforma restringida: sin soporte para macOS, AMD ni Windows documentado.
- Solo texto: no acepta entrada de imagen ni audio, a diferencia de otras variantes multimodales de la familia Gemma.
- Discrepancia de parámetros: los 8,2 B declarados en safetensors frente a los "12B" del nombre comercial no están explicados y dificultan comparaciones fiables.
- Idiomas no documentados: no se especifica la cobertura lingüística de esta variante.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones específicas para esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base de Google y del motor Glyd, que es software separado.
- Madurez: 227 descargas y cero likes en el momento de la consulta; proyecto reciente (creado en noviembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/gemma-4-12B-swift
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante sin pérdida del mismo autor: https://huggingface.co/glyd/gemma-4-12B-penguin
