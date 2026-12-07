# glyd/Qwen3.5-0.8B-kestrel

## Resumen

Qwen3.5-0.8B-kestrel es una cuantización de aproximadamente 6,5 bits por peso del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario glyd bajo el nivel de compresión "kestrel" de su motor propio. El checkpoint ocupa 0,62 GB, un 59% menos que los 1,5 GB del original en bf16, y se ha cuantizado una sola vez a partir de los pesos bf16 originales del commit 2fc06364. La divergencia KL respecto a bf16 medida sobre WikiText-2 es de 0,00725, un valor bajo que indica una degradación moderada de la distribución de probabilidad del siguiente token.

El modelo base es un transformer denso de la familia Qwen3.5 con 752.393.024 parámetros según la model card, aunque el dato real de safetensors del repositorio refleja 612.257.203 parámetros empaquetados. Esta diferencia se explica porque las etiquetas de precisión y tamaño del Hub cuentan bytes empaquetados, no parámetros lógicos. El resultado es un modelo de texto conversacional pensado para ejecutarse en GPU de consumo con latencias muy bajas.

Su relevancia actual reside en el binomio tamaño-rendimiento: cabe en 1,2-1,4 GB de VRAM con contexto de 4k y soporta contextos de 32k en tarjetas como RTX 4090, L40S o RTX A6000, con velocidades de 495 a 673 tokens por segundo. La contrapartida es que depende exclusivamente del motor Glyd, no es compatible con vLLM ni transformers, y ha perdido la parte de visión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5); detalles de capas y atención no disponibles |
| Parametros totales | 752.393.024 (lógicos según model card); 612.257.203 empaquetados en safetensors |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32k tokens (soportado en RTX 4090, L40S y RTX A6000) |
| Tipos de cuantizacion | Aproximadamente 6,5 bits por peso (nivel "kestrel" de Glyd); etiqueta del Hub "8-bit" referida a bytes empaquetados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | safetensors; requiere motor Glyd (no compatible con vLLM ni transformers) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5. No se ha reentrenado ni ajustado: los pesos se han cuantizado una única vez desde los bf16 originales del commit 2fc06364, con un esquema de compresión lossy que sitúa el modelo en torno a 6,5 bits por peso. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en esta ficha.

La innovación técnica principal no está en el modelo sino en el motor de inferencia: Glyd 0.33.0 o superior, que ejecuta el checkpoint empaquetado de forma nativa. La model card reporta una divergencia KL de 0,00725 frente a bf16 sobre WikiText-2, lo que cuantifica el desplazamiento de la distribución de probabilidad del siguiente token. Como referencia, el nivel "swift" del mismo autor, más agresivo (0,52 GB, 65% de reducción), sube la KL a 0,0278, de modo que kestrel es la opción conservadora de la familia. No se documentan técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.5-0.8B, sin evaluación específica publicada para este checkpoint.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Modo thinking: no confirmado para este checkpoint.
- Visión: no incluida; la model card indica explícitamente que la parte de visión del modelo original no forma parte de este checkpoint.

## Casos de uso

- Asistentes conversacionales de baja latencia en local: con 35 ms hasta el primer token y 673 tok/s en una RTX 4090, el modelo es adecuado para chatbots interactivos que deben responder de forma casi instantánea en hardware de consumo.
- Procesamiento por lotes de texto en una sola GPU: su huella de 1,3 GB a contexto 4k permite ejecutar varias instancias en paralelo en una misma tarjeta o compartir GPU con otros servicios.
- Clasificación y etiquetado de documentos con contexto largo: el soporte de 32k tokens en tarjetas de 24-48 GB permite procesar contratos, informes o hilos completos sin truncar.
- Generación de texto asistida en entornos con recursos limitados: portátiles con GPU NVIDIA y 8 GB de VRAM pueden ejecutar el modelo con contextos moderados, útil para herramientas de escritura o resumen offline.
- Prototipado rápido de pipelines de generación: al ocupar 0,62 GB en disco, el despliegue y la iteración sobre prompts es barato en términos de almacenamiento y transferencia.
- Filtrado y preprocesado en cascada: usar este modelo como primera etapa barata (por ejemplo, para descartar o reformular consultas) antes de invocar un modelo mayor, reduciendo coste computacional.
- Evaluación de cuantizaciones: sirve como referencia práctica para medir el impacto de la compresión a 6,5 bits frente al bf16 en tareas concretas, dado que el autor publica la KL frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento publicados son de velocidad y memoria, medidos el 2026-10-09 con glyd 0.29.4 sobre un contexto de 4k tokens:

| GPU | Tokens/s | Primer token | Memoria a 4k | Contexto 32k |
|---|---:|---:|---:|---|
| RTX 4090 | 673 | 35 ms | 1,3 GB | Sí |
| L40S | 568 | 32 ms | 1,4 GB | Sí |
| RTX A6000 | 495 | 53 ms | 1,2 GB | Sí |

Comparativa de cuantizaciones del mismo modelo base:

| Variante | Tamano | Reduccion vs bf16 | KL vs bf16 | RTX 4090 |
|---|---:|---:|---:|---:|
| bf16 (original) | 1,5 GB | – | 0 | – |
| kestrel (este repo) | 0,62 GB | 59% | 0,00725 | 673 tok/s |
| swift | 0,52 GB | 65% | 0,0278 | 724 tok/s |

## Requisitos de hardware

- VRAM estimada: 1,2-1,4 GB con contexto de 4k, según GPU; el contexto de 32k cabe en RTX 4090, L40S y RTX A6000.
- GPU recomendadas: RTX 4090, L40S y RTX A6000 son las validadas por el autor. Cualquier GPU NVIDIA con driver 580 o superior debería poder ejecutarlo, aunque no se publican mediciones para otras tarjetas.
- GPU de consumo: sí, cabe en tarjetas de 8 GB o más; los datos publicados cubren la RTX 4090.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run Qwen/Qwen3.5-0.8B:kestrel`), versión 0.33.0 o superior, sobre Linux con GPU NVIDIA y driver 580+. No es compatible con vLLM ni transformers todavía; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35 ms hasta el primer token y 673 tok/s en RTX 4090; 32 ms y 568 tok/s en L40S; 53 ms y 495 tok/s en RTX A6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-kestrel (este) | 752 M lógicos | 32k | 0,62 GB | Apache-2.0 | Solo Glyd |
| Qwen3.5-0.8B-swift | 752 M lógicos | 32k (no confirmado) | 0,52 GB | Apache-2.0 | Solo Glyd |
| Qwen/Qwen3.5-0.8B (bf16) | 752 M lógicos | No disponible | 1,5 GB | Apache-2.0 | Estándar (transformers, vLLM) |

Frente a swift, kestrel sacrifica 0,1 GB de ahorro adicional a cambio de una KL casi cuatro veces menor (0,00725 frente a 0,0278), lo que lo hace preferible cuando la fidelidad al modelo original importa. Frente al bf16 original, ofrece un 59% menos de tamaño y mayor velocidad de decodificación en el motor Glyd, pero pierde compatibilidad con el ecosistema estándar de inferencia. No se dispone de comparaciones con modelos de otros fabricantes del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Cuantización lossy: la divergencia KL de 0,00725 frente a bf16 implica una alteración de la distribución de probabilidad; tareas sensibles a la precisión pueden degradarse respecto al original.
- Sin visión: el checkpoint es solo de texto; la parte multimodal del modelo base no está incluida.
- Compatibilidad restringida: requiere el motor Glyd 0.33.0 o superior y no funciona con vLLM ni transformers, lo que limita su integración en infraestructuras existentes.
- Plataforma: solo Linux con GPU NVIDIA y driver 580 o superior; no hay soporte documentado para CPU, macOS ni aceleradores no NVIDIA.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingüe concreto.
- Riesgo de alucinación: inherente a los modelos de 0,8 mil millones de parámetros; no se han publicado evaluaciones de fiabilidad para este checkpoint.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del motor Glyd y del modelo base en sus respectivos repositorios.
- Adopción muy baja: 55 descargas y 1 like en el momento de la consulta, con pocas validaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glyd/Qwen3.5-0.8B-kestrel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Variante swift: https://huggingface.co/glyd/Qwen3.5-0.8B-swift
- Motor Glyd (repositorio): https://github.com/surya-koritala/Glyd
- Instalador de Glyd: https://getglyd.com/install.sh
