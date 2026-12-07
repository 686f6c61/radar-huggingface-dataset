# francesca9805/rus-cyrl-100mb-100mb-bottomsplit_seed10

## Resumen

`francesca9805/rus-cyrl-100mb-100mb-bottomsplit_seed10` es un ajuste fino (SFT) del modelo base `goldfish-models/rus_cyrl_100mb`, un modelo de lenguaje de pequeno tamano especializado en texto en cirilico ruso y entrenado sobre un corpus de aproximadamente 100 MB. El ajuste lo ha realizado el usuario francesca9805, presumiblemente en el marco de un experimento academico (la cuenta de Weights & Biases asociada apunta a la Universidad de Groningen y al proyecto "new_tokenizers"), y se ha llevado a cabo con la libreria TRL de Hugging Face.

El modelo emplea una arquitectura transformer tipo GPT-2 con 124.770.816 parametros totales, lo que lo situa en la misma clase de tamano que GPT-2 small (~124 M). No es un modelo de proposito general ni un modelo conversacional de gran capacidad: es una pieza de investigacion orientada a estudiar el efecto de variaciones en el tokenizador y en la estrategia de particion del corpus ("bottomsplit") sobre el comportamiento de un modelo pequeno entrenado con datos limitados.

Su relevancia es por tanto experimental y acotada: sirve como referencia para reproducir y comparar experimentos de tokenizacion y ajuste supervisado en lenguas con alfabeto cirilico, no como modelo listo para produccion. La model card es minima, no documenta el dataset de ajuste, no declara licencia efectiva (el campo `licence: license` es un marcador sin contenido) y no aporta resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (causal, decoder-only) |
| Parametros totales | 124.770.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base deriva de GPT-2; contexto nativo tipico de 1024 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/bitsandbytes, no documentado por el autor) |
| Idiomas soportados | no disponible (el nombre indica cirilico ruso: `rus_cyrl`) |
| Licencia | no disponible (la model card incluye `licence: license`, sin texto de licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia GPT-2, heredado del checkpoint `goldfish-models/rus_cyrl_100mb`. Goldfish es una iniciativa conocida por entrenar modelos pequenos en decenas de lenguas con corpus de ~100 MB por idioma, precisamente para estudiar el comportamiento de modelos de baja resourcez. El ajuste realizado aqui parte de ese checkpoint y aplica un entrenamiento supervisado (SFT) con TRL 0.23.0, sobre Transformers 4.56.2, PyTorch 2.11.0 y Datasets 4.8.4.

No se documenta en la model card el numero de tokens de ajuste, la composicion del dataset de SFT, ni si hubo etapas de RLHF o DPO. El nombre del modelo sugiere una variante de tokenizador o de particion del corpus ("bottomsplit") con semilla 10, coherente con el proyecto "new_tokenizers" del run de Weights & Biases, pero el autor no aporta detalles tecnicos sobre esa eleccion ni sobre sus efectos. No se declaran innovaciones de decodificacion, atencion lineal ni tecnicas de eficiencia.

## Capacidades

- Generacion de texto causal autoregresiva en el dominio del corpus de entrenamiento (presumiblemente ruso en cirilico).
- Ajuste supervisado orientado a seguir instrucciones simples, segun el pipeline de ejemplo de la model card (mensaje de usuario y generacion de hasta 128 tokens nuevos).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el identificador del modelo apunta a un unico idioma/escritura.
- No se documentan modos especiales (thinking, vision, audio) ni capacidades multimodales.

## Casos de uso

- Experimentacion academica sobre tokenizadores: el modelo sirve como punto de comparacion en estudios que varian la tokenizacion o la particion del corpus y miden el efecto en perplejidad o calidad de generacion sobre ruso.
- Reproduccion de experimentos de SFT con TRL: al estar entrenado con una version concreta de TRL y Transformers, permite reproducir el pipeline y verificar resultados en un entorno controlado.
- Generacion de texto de baja latencia en CPU o GPU modesta: con ~125 M de parametros, es viable para demos y prototipos que no requieran calidad de produccion.
- Pruebas de integracion con text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` indican que puede desplegarse en infraestructura de inferencia estandar de Hugging Face para validar pipelines.
- Evaluacion de sesgos y alucinacion en modelos pequenos: util como caso de estudio de como un modelo de 100 MB de datos se comporta en tareas abiertas y donde falla.
- Baseline en investigacion de lenguas de bajos recursos: referencia para comparar tecnicas de aumento de datos o ajuste en cirilico frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB de pesos (124,77 M de parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 250 MB de pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 125 MB; en 4 bits, aproximadamente 65 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs de gama baja e integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (segun tags), llama.cpp/Ollama si se convierte a GGUF (no publicado por el autor), vLLM (compatible con arquitectura GPT-2, no verificado por el autor).
- Latencia y throughput estimados: no disponibles; por el tamano, se espera decodificacion en el orden de decenas a cientos de tokens por segundo en GPU consumer, sin datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-100mb-bottomsplit_seed10 | 124,77 M | no disponible | cirilico ruso (inferido) | no disponible | Hugging Face |
| goldfish-models/rus_cyrl_100mb (base) | ~125 M (misma familia) | no disponible | cirilico ruso | no disponible en esta ficha | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | ingles principalmente | MIT (pesos publicados) | Hugging Face, OpenAI |
| Otros goldfish-models por idioma | ~125 M | no disponible | una lengua por checkpoint | no disponible en esta ficha | Hugging Face |

La comparacion con GPT-2 small es la mas directa por tamano y arquitectura; la diferencia principal es el dominio linguistico (cirilico ruso frente a ingles) y el ajuste SFT adicional. No hay datos de rendimiento publicados para situar este checkpoint frente a alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre dataset de SFT, numero de tokens, hiperparametros ni evaluacion, lo que impide auditar el ajuste.
- Licencia no declarada de forma efectiva (`licence: license` sin texto): no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base.
- Modelo de ~125 M de parametros entrenado sobre ~100 MB de texto: capacidad linguistica y de conocimiento muy limitada, con alta probabilidad de alucinacion y respuestas incoherentes fuera del dominio.
- Riesgo de sesgos presente en el corpus de entrenamiento original, sin documentacion de mitigacion.
- Contexto y soporte multilingue no documentados; no asumir generalizacion a otros idiomas o escrituras.
- Descargas y likes a cero en el momento de la consulta: sin validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion propia previa; tratar como artefacto de investigacion.
- El ejemplo de la model card usa un mensaje conversacional, pero el modelo no esta documentado como instruct-tuned de proposito general; el formato de chat puede no estar soportado de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-100mb-bottomsplit_seed10
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Repositorio TRL: https://github.com/huggingface/trl
- Run de Weights & Biases (proyecto "new_tokenizers", run `ylapc0u8`): https://wandb.ai/f-padovani-university-of-groningen/new_tokenizers/runs/ylapc0u8
- Paper de TRL (cita en la model card): von Werra et al., "TRL: Transformer Reinforcement Learning", GitHub, 2020.
