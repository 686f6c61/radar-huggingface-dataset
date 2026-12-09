# beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-8bpw es una cuantizacion de 8 bits por peso (8 bpw) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma el usuario beamster y esta disenada especificamente para el runtime Sushi sobre Apple Silicon, empleando un esquema de cuantizacion por trellis denominado STQ con formato `SPEC1-w16` y factor K8.0. El objetivo es preservar la fidelidad del modelo original en BF16 reduciendo el espacio en disco y en memoria de la GPU.

El modelo base cuenta con 39.231.860.115 parametros totales segun los safetensors del repositorio, con 40 capas y 256 expertos enrutados por capa. La cuantizacion mantiene la torre de vision y los routers y normas en BF16 o F32 sin tocar, y aplica 8 bits afines a las proyecciones densas, gates y embeddings, lo que permite ejecutar el modelo con unos 33,86 GiB de pesos residentes en GPU en un Mac de 128 GB de memoria unificada.

La relevancia de esta ficha radica en que es una de las primeras publicaciones que combina un modelo MoE de gran tamano con un formato de cuantizacion especifico para hardware de Apple, incluyendo soporte opcional de razonamiento en bucle (looped reasoning) y una tabla de n-gramas PLE de 38,15 GiB que reside solo en SSD. La licencia Apache 2.0 facilita su uso comercial, aunque el ecosistema de ejecucion esta limitado al runtime Sushi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas x 256 expertos enrutados |
| Parametros totales | 39.231.860.115 |
| Parametros activos | no disponible (modelo base A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens (contexto completo de 1M soportado por el runtime Sushi) |
| Tipos de cuantizacion | STQ `SPEC1-w16` K8.0 (8 bpw trellis) en expertos enrutados y tronco denso; STQ `PAIR1` K4.0 en expertos MTP; 8-bit affine en embeddings, gates HC/GDN, proyecciones PLE y MTP denso; BF16/F32 en vision, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (94 shards, 72,27 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, lo que explica sus casi 39.200 millones de parametros totales. La cuantizacion STQ aplicada por beamster usa cuantizacion por trellis de 8,0 bits por peso con escalas de salida Fisher (`svh`) y LDLQ rotado, tanto en los expertos enrutados como en el tronco denso y el `lm_head`. Ademas, incluye una capa MTP (multi-token prediction) con expertos enrutados cuantizados a 4,0 bpw mediante `PAIR1`, y conserva sin cuantizar la torre de vision, los routers y las normas en BF16/F32.

Una innovacion destacable es la tabla de n-gramas PLE (probablemente "predictive language extension") de 38,15 GiB en BF16, que se mantiene solo en SSD y se accede mediante mmap y pread fragmentado, sin consumir RAM de GPU. Tambien se incluye, desactivado por defecto, un modulo de razonamiento en bucle basado en `sliderforthewin/Looped-Qwen4-35B-A3B` v2.2, con recurrencia pura y sin LoRAs, que anade tres pasadas de entrenamiento y permite ajustar profundidad y parametros de control. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento en bucle opcional (looped reasoning) que aumenta la profundidad efectiva sin cambiar los pesos base.
- Procesamiento de vision gracias a la torre de vision preservada en BF16, lo que habilita tareas multimodal de imagen y texto.
- Generacion de codigo, con un fixture de evaluacion especifico (`code8-prose8`) que muestra una fidelidad de cuantizacion de 0,019357 KLD medio.
- Capacidades matematicas y de razonamiento simbolico heredadas del modelo base, aunque no se aportan benchmarks especificos en la informacion disponible.
- Soporte de tool calling y function calling presumiblemente heredado del modelo base Qwen4, no confirmado explicitamente en la model card.
- Soporte de agentes y razonamiento multi-paso mediante el modulo de bucle, que permite configurar profundidad (`--loop-depth`) y parametros de control (`--loopcd-omega`, `--loopcd-ref`).
- Capacidades multilingues no documentadas en la informacion proporcionada.
- Contexto largo de hasta 1.048.576 tokens con cuantizacion de KV a 8 bits, MTP y vision activados.

## Casos de uso

- Razonamiento de contexto largo en local: con 1M tokens de contexto y 53,68 GiB de factura total en GPU, el modelo puede procesar documentos extensos, libros completos o bases de codigo en un Mac de 128 GB sin depender de la nube.
- Asistente de codigo en estacion de trabajo Apple Silicon: el fixture `code8-prose8` con 0,019357 KLD y 95,98% top-1 indica que la cuantizacion preserva la calidad en generacion de codigo, adecuada para autocompletado y refactorizacion en local.
- Analisis de documentos con vision: la torre de vision en BF16 permite extraer informacion de imagenes, capturas y PDFs escaneados combinada con el contexto largo para resumir expedientes completos.
- Razonamiento iterativo con bucle: activando `--loop` con profundidad 3 y omega 0,10 se obtiene la maxima profundidad de razonamiento, util para problemas matematicos o de planificacion que requieren varias pasadas de reflexion.
- Prototipado de agentes multi-paso: el soporte de MTP y el contexto de 1M permiten mantener historiales largos de herramientas y observaciones en un solo prompt, reduciendo la perdida de informacion entre pasos.
- Despliegue de bajo consumo en SSD: la tabla PLE de 38,15 GiB en SSD con mmap permite servir el modelo sin cargar toda la tabla en RAM, util en Macs con memoria unificada limitada.
- Evaluacion de fidelidad de cuantizacion: los fixtures `8cat` y `code8-prose8` con KLD y similitud coseno permiten comparar el impacto de la cuantizacion frente a BF16 en pipelines de investigacion.

## Benchmarks y rendimiento

| Fixture | KLD medio (to-EOS) | Top-1 (to-EOS) | KLD medio (8.192 tokens) | Similitud coseno |
|---|---:|---:|---:|---:|
| `8cat` (16x512) | 0,026849 | 95,49% | 0,029793 | 0,9926 |
| `code8-prose8` (16x512) | 0,019357 | 95,98% | 0,019733 | 0,9926 |
| Referencia BF16 (1-ULP) | ~0,024 | ~93,9% | no disponible | no disponible |

Los datos muestran que la cuantizacion STQ-8bpw se situa en el suelo de ruido de 1 ULP del BF16, con una similitud coseno de 0,9926 en ambos fixtures. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos residentes en GPU: 33,86 GiB (30,15 GiB expertos enrutados + 2,72 GiB tronco, `lm_head` y embeddings + 442,4 MiB MTP + 576,1 MiB vision).
- Factura total del modelo: 36,75 GiB incluyendo arenas, scratch y margenes.
- Contexto completo de 1M tokens con KV a 8 bits, MTP y vision: 53,68 GiB totales en GPU, con 65,94 GiB de margen en Macs de 128 GB.
- Disco: 72,27 GiB en 94 shards de safetensors (34,12 GiB de pesos + 38,15 GiB de n-gramas PLE solo en SSD).
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GB (unico entorno documentado); no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Macs con 128 GB de memoria unificada; no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: runtime Sushi (`sushi serve`, `sushi memory-bill`, `sushi kld compare`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el modo bucle rapido (`d=2`, omega=0,04) opera al ~87% de la velocidad estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Entorno |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-8bpw | 39,23B totales | 1.048.576 | STQ 8 bpw + 8-bit affine | apache-2.0 | Sushi / Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 39,23B totales | no disponible | BF16 | apache-2.0 | Generico |
| sliderforthewin/Looped-Qwen4-35B-A3B | 39,23B totales (heredado) | no disponible | no disponible | no disponible | Sushi (modulo bucle) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible: KLD medio de 0,026849 en `8cat` y 0,019357 en `code8-prose8`, con top-1 del 95,49% y 95,98% respectivamente, frente al 100% del BF16.
- El modelo esta disenado exclusivamente para el runtime Sushi sobre Apple Silicon; no es portable a vLLM, llama.cpp, Ollama, TGI ni GPUs discretas sin conversion adicional.
- La tabla PLE de 38,15 GiB reside solo en SSD y requiere mmap y pread fragmentado; en discos lentos o con poca memoria unificada puede degradar la latencia.
- El modulo de razonamiento en bucle esta desactivado por defecto; activarlo cambia el comportamiento respecto al modelo base y puede reducir la velocidad (~87% en modo rapido).
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales no reflejados en esta ficha.
- El repositorio tiene solo 325 descargas y 4 likes, lo que indica una validacion comunitaria limitada.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la evaluacion de capacidades se limita a los fixtures de fidelidad de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Sushi: https://github.com/beamivalice/sushi
- Modulo de bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Grafico de calidad vs tamano: assets/qwen4-35b-a3b-kld-chart.png (referenciado en la model card)
