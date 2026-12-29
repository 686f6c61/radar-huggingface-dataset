# caentzminger/LFM3-1.7B-hermes

## Resumen

LFM3-1.7B-hermes es un derivado del modelo base LiquidAI/LFM3-1.7B publicado por el usuario caentzminger, que integra en los pesos el adaptador LoRA hermes desarrollado por harness-hub. No es un modelo entrenado desde cero ni un fine-tuning nuevo: se trata de un merge determinista `W + (alpha / r) * B @ A` realizado en FP32 a partir de los pesos BF16 del modelo base y del adaptador publicado, con procedencia verificada mediante checksums en `MERGE_PROVENANCE.json`.

El modelo cuenta con 1.728.801.536 parámetros y se distribuye en formato safetensors (6,9 GB en el repositorio), con una variante GGUF publicada por el mismo autor. La licencia es la LFM Open License v1.0, que limita el uso comercial segun el umbral que define. Es relevante para desarrolladores que quieran reproducir el comportamiento del adaptador hermes con un único conjunto de pesos, sin necesidad de cargar PEFT por separado, y para quienes prefieran cuantizaciones GGUF listas para llama.cpp u Ollama.

No se ha realizado ninguna evaluación de tarea tras el merge: el autor solo publica una comprobación de fidelidad del merge frente a la referencia PEFT, no resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (código personalizado de LiquidAI; requiere `trust_remote_code=True`) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 en este repositorio (no cuantizado); variante GGUF publicada aparte |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (FP32), GGUF en caentzminger/LFM3-1.7B-hermes-GGUF |

Datos adicionales de la model card: revisión base `f72dfe953f534820b0cbbbff63b003fd2d43ced5`, revisión del adaptador `8d5c16bb28ef7aa630ac1f2981e4f72bb9399d43`. Embeddings atados. El campo dtype de la configuración indica `float32`.

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base LiquidAI/LFM3-1.7B, cargado mediante código personalizado que exige `trust_remote_code=True`; la model card no describe su estructura interna (transformer, MoE, híbrido u otra), por lo que no es posible detallarla. El proceso de construcción no incluye entrenamiento: un script en NumPy calculó `W_base + (alpha / r) * (B @ A)` tensor a tensor, ensanchando los pesos BF16 base a FP32, acumulando el producto LoRA en FP64 y redondeando una única vez a FP32. Los tensores sin adaptador se convirtieron de BF16 a FP32 sin alterar su valor. Configuración, tokenizador y plantilla de chat provienen de la revisión base.

La verificación de fidelidad del merge frente a `PEFT merge_and_unload` en float32 (PEFT 0.21.2, transformers 5.27.1) sobre tres prompts cortos con una herramienta definidaarroja una concordancia del 100,0% en el top-token, KL media de 2,6e-08 y diferencia máxima de pesos de 3,0e-08. Como referencia, el mismo merge redondeado a BF16 da 94,4% de concordancia y KL de 1,1e-03, y el modelo base sin adaptador da 90,3% y KL de 1,2e-02. Esta comprobación evalúa la corrección del merge, no el rendimiento en tarea. El adaptador hermes fue entrenado y publicado por harness-hub (revisión `8d5c16bb28ef7aa630ac1f2981e4f72bb9399d43`); los datos de entrenamiento, número de tokens y posible uso de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto condicionada por plantilla de chat heredada del modelo base.
- Comportamiento conversacional aportado por el adaptador hermes, según la intención declarada por el autor del adaptador.
- Soporte de tool calling: la comprobación de merge se ejecutó con una herramienta definida en el prompt, lo que confirma compatibilidad básica con plantillas de herramientas.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas soportados no figuran en el repositorio.
- No se citan modos especiales (modo thinking, visión, audio) en la model card.

## Casos de uso

- Asistentes conversacionales autoalojados: el modelo puede desplegarse en un servicio de chat interno con tool calling básico, aprovechando la plantilla de chat heredada de LFM3 y la Cuantización GGUF para ejecutar en hardware modesto.
- Pipelines con function calling en producción: usar el modelo como planificador de llamadas a herramientas en flujos automatizados, validando primero el comportamiento del adaptador hermes en los prompts reales del dominio, dado que no hay evaluación de tarea publicada.
- Generación asistida en local con llama.cpp u Ollama: emplear la variante GGUF de `caentzminger/LFM3-1.7B-hermes-GGUF` para prototipos en portátiles o estaciones sin GPU dedicada, con cuantizaciones de menor precisión que las contempladas en el repositorio FP32.
- Evaluación comparativa de merges LoRA: el repositorio sirve como referencia reproducible para comparar un merge en FP32 frente a uno redondeado a BF16 y frente al modelo base sin adaptador, reutilizando los checksums y las métricas KL publicadas.
- Investigación sobre fidelidad numérica de merges: usar el flujo descrito (ensanchado a FP32, acumulación FP64, redondeo único) como patrón para integrar otros adaptadores LoRA en modelos base BF16 sin degradar pesos.
- Despliegue compatible con la API de endpoints de Hugging Face: el tag `endpoints_compatible` permite exponer el modelo como endpoint de generación de texto para pruebas internas de integración de aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el rendimiento en tarea no se volvió a evaluar y remite a la tarjeta del adaptador para sus resultados.

| Comprobación de merge (no es benchmark) | Concordancia top-token | KL media | Diferencia máxima de pesos |
|---|---|---|---|
| Estos pesos FP32 frente a PEFT float32 | 100,0% | 2,6e-08 | 3,0e-08 |
| El mismo merge redondeado a BF16 | 94,4% | 1,1e-03 | 2,2e-04 |
| Modelo base sin adaptador | 90,3% | 1,2e-02 | no disponible |

## Requisitos de hardware

- VRAM estimada en FP32: los pesos ocupan aproximadamente 6,9 GB, por lo que se necesita una GPU con al menos 8 GB de VRAM libre más espacio para la caché KV y el contexto.
- VRAM estimada en BF16 o FP16: alrededor de 3,5 GB de pesos; no se distribuye oficialmente en este formato, pero puede convertirse o usarse la cuantización GGUF.
- VRAM estimada en GGUF cuantizado (Q4/Q5 según el repositorio GGUF): no disponible con cifras exactas; orientativamente por debajo de 3 GB para un modelo de 1,7 B, a confirmar en la tarjeta del repositorio GGUF.
- GPU recomendadas: una RTX 4090 (24 GB) ejecuta la versión FP32 con holgura; GPUs consumer de 8–12 GB como RTX 3060 Ti, RTX 4060 o RTX 3070 son suficientes para FP32 en 8 GB o para las variantes GGUF.
- GPUs de centro de datos (A100, H100) no son necesarias; el modelo cabe en una única GPU consumer.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado con la versión 5.27.1; falló al importar con 5.12.1), llama.cpp u Ollama mediante la cuantización GGUF publicada, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-hermes (este) | 1.728.801.536 | no disponible | sin benchmarks publicados | LFM 1.0 | Hugging Face, FP32 y GGUF |
| LiquidAI/LFM3-1.7B (base) | no disponible en la información | no disponible | no disponible | LFM 1.0 | Hugging Face |
| harness-hub/LFM3-1.7B-hermes (adaptador LoRA) | adaptador sobre LFM3-1.7B | no disponible | resultados en su tarjeta, no consultados aquí | no disponible en la información | Hugging Face (requiere PEFT) |

Las alternativas comparadas son las dos piezas de las que deriva el modelo. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación de tarea publicada para estos pesos; las métricas del adaptador van por separado y la comprobación aquí presentada solo valida el merge.
- El modelo requiere `trust_remote_code=True` y una versión de `transformers` compatible con el código personalizado de LFM3 (5.27.1 funcionó; 5.12.1 falló al importar).
- La licencia LFM Open License v1.0 limita el uso comercial según el umbral que define; hay que revisar el archivo LICENSE antes de desplegar en producción.
- Sesgos conocidos, riesgos de alucinación y comportamiento multilingüe: no disponibles; deben evaluarse específicamente antes de usar en dominios sensibles.
- El repositorio almacena los pesos en FP32 sin cuantizar, con 6,9 GB de tamaño; para inferencia en GPUs de poca memoria es preferible la variante GGUF.
- El merge se realizó con un adaptador de terceros (harness-hub); la calidad del comportamiento conversacional hermes depende de ese adaptador y de la plantilla de chat.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/caentzminger/LFM3-1.7B-hermes
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA de origen: https://huggingface.co/harness-hub/LFM3-1.7B-hermes
- Cuantizaciones GGUF: https://huggingface.co/caentzminger/LFM3-1.7B-hermes-GGUF
- Licencia: archivo LICENSE incluido en el repositorio
- Procedencia del merge: MERGE_PROVENANCE.json en el repositorio
- Verificación del merge: VERIFY.json en el repositorio
