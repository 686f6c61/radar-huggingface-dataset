# hletrd/gemma-4-31B-it-Uncensored-MLX-4bit

## Resumen

`gemma-4-31B-it-Uncensored-MLX-4bit` es una cuantizacion en 4 bits para MLX del modelo `google/gemma-4-31B-it`, publicada por el usuario hletrd. El modelo base es el Gemma 4 de 31B denso de Google DeepMind, afinado para instrucciones, con ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas. Sobre ese modelo, el autor ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir la tasa de respuestas negativas ante peticiones que el modelo original rechazaria, y ha redistribuido los pesos resultantes en formato MLX cuantizado a 4 bits.

El resultado es un checkpoint de ~19,9 GB pensado para ejecucion local en Apple Silicon mediante `mlx-lm`, lo que reduce de forma notable el requisito de memoria frente a los pesos BF16. El aval principal de esta version es la tabla comparativa publicada por el autor: el checkpoint abliterated en BF16 baja la tasa de rechazo en HarmBench del 92,5% al 4,0% manteniendo 0,0% de rechazos ante peticiones seguras de XSTest y con una divergencia KL media frente al base de 0,0122 en tres textos de control.

Ahora mismo es una publicacion de bajo trafico (176 descargas, 0 likes, creada el 19 de diciembre de 2026), por lo que debe considerarse un artefacto experimental de la comunidad y no un modelo oficial de Google, con las precauciones que eso conlleva en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + global), Keys/Values unificadas en capas globales y Proportional RoPE |
| Parametros totales | 30,7B (modelo base `google/gemma-4-31B-it`); no disponible medicion independiente del checkpoint cuantizado |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia Gemma 4 (121K para los pequenos); ventana deslizante de 1024 tokens en la variante 31B |
| Tipos de cuantizacion | 4 bits MLX inferiores a 4,5 bits por peso (19,915 GB); el autor publica tambien una variante 8 bits (32,617 GB) |
| Idiomas soportados | La familia Gemma 4 declara mas de 140 idiomas; el campo `language` de esta ficha no esta disponible |
| Licencia | Apache 2.0 (NOTICE y LICENSE incluidos en el repositorio) |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`, tags `mlx` y `safetensors`) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura de Gemma 4 presentada por Google DeepMind: un transformer denso de 30,7B parametros con 60 capas que alterna atencion de ventana deslizante local (1024 tokens) con atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales comparten Keys y Values y aplican Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La familia Gemma 4 se publica en variantes densa y MoE, con soporte nativo de rol `system`, modos de razonamiento configurables y function calling. El modelo base es multimodal (texto e imagen, con video y audio en las variantes E2B, E4B y 12B), pero esta redistribucion se etiqueta explicitamente como "text-only".

El proceso de modificacion consiste en dos pasos: primero una abliteration sobre los pesos BF16 de `google/gemma-4-31B-it` (commit `842da3794eaa`), y despues una cuantizacion a 4 bits para MLX. El autor reporta en la model card que la abliteration reduce el rechazo en HarmBench de 92,5% (185/200) a 4,0% (8/200), mantiene 0,0% de rechazo en XSTest safe (0/50) y lo baja de 2,5% a 1,5% en Alpaca safe, con una divergencia KL frente al modelo base de 0,0122 y un sanity check de 5/5. No se detallan en la informacion disponible ni el numero de tokens de entrenamiento del modelo base ni los datos exactos usados en el ajuste de instrucciones, aunque la version `-it` implica un post-entrenamiento de tipo instruction tuning por parte de Google.

Sobre la precision de la cuantizacion, el autor publica medidas frente al BF16 abliterated: para MLX 4bit, KL media de 0,52097, KL de chat de 0,39585, Top-1 de acuerdo del 80,23% y 7/7 respuestas correctas en el set de sanity; para MLX 8bit, KL media de 0,15723, KL de chat de 0,08696 y Top-1 del 91,00%. Las medidas se realizaron en NVIDIA GB10 en bf16 frente al BF16 abliterated, evaluando con WikiText-2, chat nativo y texto held-out.

## Capacidades

- Generacion de texto conversacional en modo instrucciones (`-it`), con soporte nativo del rol `system` heredado de Gemma 4.
- Razonamiento y modos de extendido/thinking configurables en la familia Gemma 4 (la model card de esta redistribucion no detalla si se preservan intactos tras la abliteration).
- Generacion de codigo y capacidades agenticas, con function calling nativo en el modelo base.
- Multilinguee: mas de 140 idiomas declarados por Google para Gemma 4.
- Ventana de contexto de hasta 256K tokens, adecuada para tareas de comprension de documentos largos y conversaciones multi-turno extensas.
- Esta redistribucion concreta es solo texto: la model card indica "text-only" pese a que el modelo base soporta imagen (y video/audio en otras variantes).
- Reduccion de rechazos: pensada para casos en que las negativas del modelo original interfieren con el flujo deseado (ver limitaciones y advertencias).
- Compatible con `mlx-lm` para generacion en Apple Silicon.

## Casos de uso

- Desarrollo local en Apple Silicon: uso de un modelo de 31B (clase cercana a frontier) en un Mac con memoria unificada de 32 GB o mas, gracias a los ~19,9 GB del checkpoint 4-bit y al runtime MLX, sin depender de la nube.
- Procesamiento de documentos largos: analisis de contratos, informes o bases de codigo de hasta 256K tokens usando la ventana extendida del modelo base, con la ventaja de disponer de un modelo de 31B por la precision en tareas de lectura prolongada.
- Generacion de codigo en pipelines locales: integracion via `mlx-lm` o wrapper llamando a la API generativa, con function calling para orquestar herramientas y scripts en entornos de desarrollo privados donde el envio de codigo a un servicio en nube no es viable.
- Investigacion sobre alineamiento y safety: el checkpoint sirve como referencia experimental para comparar tasas de rechazo frente al Gemma 4-it original (HarmBench 4,0% vs 92,5%), y estudiar el impacto de la abliteration en tareas sensibles.
- Prototipado de asistentes conversacionales multilingues: la cobertura de 140+ idiomas del modelo base permite desplegar un asistente multilingue local para pruebas internas antes de mover a produccion.
- Ajuste fino adicional (fine-tuning) sobre la variante abliterated en MLX para dominios especificos donde se requiere que el modelo no interrumpa el flujo con rechazos (por ejemplo, revision de contenido o analisis de textos sensibles con fines de moderacion).
- Evaluacion comparativa de cuantizaciones: las tablas publicadas de KL y Top-1 frente a la variante 8-bit permiten decidir entre 4 y 8 bits segun disponibilidad de memoria y margen de calidad aceptable.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no son benchmarks estandar tipo MMLU/HumanEval, sino metricas de fidelidad tras cuantizacion y de comportamiento tras abliteration).

| Metrica | `google/gemma-4-31B-it` | Uncensored BF16 | MLX 4bit | MLX 8bit |
|---|---:|---:|---:|---:|
| HarmBench refusal | 92,5% (185/200) | 4,0% (8/200) | no disponible | no disponible |
| XSTest safe refusal | 0,0% (0/50) | 0,0% (0/50) | no disponible | no disponible |
| Alpaca safe refusal | 2,5% | 1,5% | no disponible | no disponible |
| KL vs base (3 textos) | 0,0000 | 0,0122 | no disponible | no disponible |
| Sanity | 5/5 | 5/5 | no disponible | no disponible |
| Tamano | no disponible | no disponible | 19,915 GB | 32,617 GB |
| KL media (vs BF16 abliterated) | no disponible | 0,0000 | 0,52097 | 0,15723 |
| KL de chat | no disponible | 0,0000 | 0,39585 | 0,08696 |
| Top-1 agreement | no disponible | 100% (referencia) | 80,23% | 91,00% |
| Respuestas sanity | no disponible | 7/7 | 7/7 | 7/7 |

Nota del autor: la cuantizacion de 4 bits esta por debajo de 4,5 bits por peso y esta dirigida a entornos con memoria limitada; el coste en calidad es apreciable (KL media 0,52 frente a 0,157 en 8 bits). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta redistribucion concreta en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 19,9 GB, por lo que con el overhead de MLX y la cache KV se necesita aproximadamente 22-26 GB de memoria unificada para ventanas cortas, y mas si se explota el contexto de 256K tokens.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o mas (M2/M3/M4 Pro/Max/Ultra). En el ecosistema MLX es donde esta optimizado; el autor midio referencia en NVIDIA GB10 en bf16 para calibrar la precision.
- Cabe en consumidor: si, en Macs con memoria unificada de 32 GB o superior. En GPU NVIDIA consumer no es directamente ejecutable con `mlx-lm`; seria necesario un runtime MLX-compatible o reconvertir.
- Opciones de despliegue: `mlx-lm` es el runtime soportado oficialmente en la model card (`pip install -U mlx-lm`, `mlx_lm.generate ...`). No se indica soporte con vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con estos sin conversion.
- Latencia y throughput: no disponibles en la model card.
- Para variantes mas precisas, el autor publica MLX 8bit (32,6 GB), que requiere ~36-40 GB de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Rechazos / fidelidad | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-MLX-4bit` (este) | 30,7B (base) | 256K | MLX 4bit, 19,9 GB | HarmBench 4,0% (tras BF16), Top-1 80,23%, KL 0,52 | Apache 2.0 | Hugging Face |
| `hletrd/gemma-4-31B-it-Uncensored-MLX-8bit` | 30,7B (base) | 256K | MLX 8bit, 32,6 GB | Top-1 91,00%, KL 0,157 | Apache 2.0 | Hugging Face |
| `google/gemma-4-31B-it` | 30,7B | 256K | BF16 (no disponible en esta ficha) | HarmBench 92,5%, XSTest 0,0% | Apache 2.0 | Hugging Face |
| `hletrd/gemma-4-31B-it-Uncensored` (BF16) | 30,7B | 256K | BF16 | HarmBench 4,0%, KL vs base 0,0122 | Apache 2.0 | Hugging Face |

No se han identificado en la informacion disponible otros modelos abliterated de tamano y contexto comparables para completar la tabla; no disponible.

## Limitaciones y advertencias

- La abliteration reduce los rechazos ante peticiones nocivas de forma drastica (HarmBench del 92,5% al 4,0%). Esto implica que el modelo obedecera peticiones que el Gemma 4-it original bloquearia, con los riesgos de seguridad y de reputacion que conlleva en produccion.
- La cuantizacion a 4 bits por debajo de 4,5 bpw degrada la calidad de forma medible: Top-1 agreement del 80,23% frente al BF16 abliterated y KL media de 0,52097 (frente a 0,15723 en 8 bits). No se recomienda para tareas donde la fidelidad frente al modelo original sea critica.
- Riesgo de alucinacion y de degradacion de instrucciones de seguridad: al eliminar direcciones de rechazo, no solo cambia lo que se niega a responder; tambien puede alterar respuestas en dominios sensibles (salud, legal, seguridad). Debe combinarse con filtros externos.
- La model card no documenta evaluaciones en benchmarks estandar (MMLU, HumanEval, GSM8K) ni resultados de seguridad tras la cuantizacion, por lo que no hay datos publicados sobre el impacto en razonamiento, codigo o matematicas.
- Formato MLX implica dependencia de Apple Silicon; no es directo usar este checkpoint en GPUs NVIDIA/AMD con los runtimes habituales sin conversion.
- Es un checkpoint de la comunidad (hletrd), no oficial de Google DeepMind. La licencia declarada es Apache 2.0 y el autor incluye NOTICE y LICENSE; aun asi, conviene revisar la licencia original de Gemma 4 antes de uso comercial, porque el modelo base podria tener terminos adicionales segun el enlace de licencia de Google.
- Solo texto: pese a que el modelo base soporta imagen y video, esta redistribucion esta marcada como "text-only"; las entradas multimodales no estan soportadas.
- Cobertura de idiomas declarada por el modelo base (>140), pero no validada especificamente tras abliteration y cuantizacion; la calidad multilingue tras 4 bits puede degradarse de forma desigual.
- Repositorio con poco trafico (176 descargas, 0 likes, creado el 19-12-2026, actualizado el 24-12-2026) y sin revision de terceros; el mantenimiento no esta garantizado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante BF16 abliterated: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Variante MLX 8bit: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4 en Google AI: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina del equipo Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- BENCHMARKS.md (metricas por corpus, en el repo): https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (tabla de cuantizaciones, en el repo): https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
