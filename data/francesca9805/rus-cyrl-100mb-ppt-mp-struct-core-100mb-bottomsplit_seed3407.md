# francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed3407

## Resumen

El modelo `francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed3407` es un ajuste fino (fine-tuning) supervisado del modelo base `goldfish-models/rus_cyrl_100mb`, un modelo de lenguaje de pequeno tamano especializado en texto en cirilico ruso. Lo desarrolla el usuario de Hugging Face francesca9805, aparentemente en el contexto de un proyecto de investigacion de la Universidad de Groningen segun los enlaces de Weights & Biases incluidos en la model card. El modelo se ha entrenado con la libreria TRL (Transformer Reinforcement Learning) mediante SFT (Supervised Fine-Tuning).

Se trata de un modelo de arquitectura GPT-2 con 124.770.816 parametros totales, lo que lo situa en la categoria de modelos pequenos (aproximadamente 125M). Su nombre sugiere que forma parte de una campana experimental mas amplia, probablemente orientada a estudiar el efecto de distintas estrategias de tokenizacion o segmentacion sobre modelos multilingues de bajo coste computacional. El identificador incluye terminos como "ppt-mp-struct-core", "bottomsplit" y un seed concreto (3407), lo que apunta a un experimento controlado y reproducible mas que a un modelo destinado a produccion.

Su relevancia es fundamentalmente academica y experimental: sirve para comparar variantes de entrenamiento sobre el mismo corpus y la misma arquitectura. No dispone de descargas ni likes, y la model card es esencialmente una plantilla generada automaticamente por TRL, sin informacion detallada sobre datos, evaluacion o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base GPT-2 de 100MB suele usar 1024 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, pero no documentada) |
| Idiomas soportados | no disponible (el modelo base esta orientado a cirilico ruso) |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GPT-2, un transformer decoder-only con atencion causal, heredada del modelo base `goldfish-models/rus_cyrl_100mb`. El ajuste fino se realizo con TRL 0.23.0 sobre Transformers 4.56.2, PyTorch 2.5.1+cu121, Datasets 4.8.4 y Tokenizers 0.22.1. El metodo de entrenamiento fue SFT (Supervised Fine-Tuning), es decir, aprendizaje supervisado sobre pares de instruccion-respuesta o sobre texto etiquetado, sin que la model card detalle el numero de tokens, la composicion del dataset ni si hubo etapas posteriores de RLHF o DPO.

No se documenta ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, mezcla de expertos, etc.). El nombre del modelo sugiere variantes experimentales de tokenizacion o segmentacion ("bottomsplit", "struct-core"), pero no hay informacion publica que explique en que consisten. El run de Weights & Biases referenciado ("new-tokenizers") apunta a que el experimento gira en torno a la tokenizacion, aunque no se aportan resultados.

## Capacidades

- Generacion de texto autoregresiva en el idioma del corpus de entrenamiento (presumiblemente cirilico ruso, segun el modelo base).
- Ajuste a formato de instrucciones gracias al entrenamiento SFT con TRL.
- Compatible con el pipeline `text-generation` de Transformers y con text-generation-inference (segun los tags).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue explicita.
- No se documenta modo thinking, vision ni audio.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Experimentacion academica sobre tokenizacion: el modelo sirve como punto de comparacion en estudios que analizan como distintas estrategias de segmentacion afectan al rendimiento de modelos pequenos en cirilico.
- Generacion de texto en ruso a pequena escala: util para prototipos de completado de texto donde el coste computacional debe ser minimo y la calidad no es critica.
- Pruebas de pipelines de SFT con TRL: sirve como ejemplo reproducible de ajuste fino supervisado con semilla fija (3407) para validar flujos de entrenamiento.
- Evaluacion de infraestructura de inferencia: al ser un modelo de 125M, permite probar configuraciones de vLLM, TGI o llama.cpp con requisitos de hardware minimos.
- Generacion de datos sinteticos de bajo coste en cirilico para tareas de aumento de corpus, siempre con revision humana posterior.
- Docencia y demostraciones: adecuado para explicar el ciclo completo de fine-tuning de un modelo GPT-2 pequeno sin necesidad de GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB (124,77M parametros x 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 250 MB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 125 MB; en 4 bits, aproximadamente 65 MB.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 Ti o una RTX 3050 con 4 GB; tambien puede ejecutarse en CPU con latencia aceptable.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (pipeline `text-generation`), text-generation-inference (TGI), llama.cpp (previa conversion a GGUF), Ollama (previa conversion), vLLM (soporte estandar para GPT-2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en GPU y decenas de tokens por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed3407 | 124,77M | no disponible | no disponible | Hugging Face (0 descargas) |
| goldfish-models/rus_cyrl_100mb (modelo base) | ~100M (segun nombre) | no disponible | no disponible | Hugging Face |
| GPT-2 small (openai-community/gpt2) | 124M | 1024 tokens | MIT | Hugging Face, ampliamente extendido |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros y disponibilidad porque no hay datos de rendimiento publicados para este modelo. Frente al GPT-2 small original, comparte arquitectura y tamano pero esta especializado en cirilico; frente al modelo base de goldfish, anade un ajuste SFT. TinyLlama es un orden de magnitud mayor y no es directamente comparable en coste.

## Limitaciones y advertencias

- No hay informacion sobre sesgos; al entrenarse sobre un corpus en cirilico ruso, es probable que herede sesgos del corpus base, pero no se documenta.
- Riesgo alto de alucinacion: con 125M de parametros y entrenamiento SFT sin datos de evaluacion, la fiabilidad factual es muy limitada.
- No se especifica la longitud de contexto efectiva; el modelo base GPT-2 suele limitarse a 1024 tokens, lo que restringe conversaciones largas.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe tratarse como no apta para produccion hasta aclararlo.
- Modelo experimental con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.
- El identificador sugiere un experimento de tokenizacion concreto; los resultados no son extrapolables a otras configuraciones.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la calidad ni la cobertura linguistica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed3407
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Repositorio TRL: https://github.com/huggingface/trl
- Run de Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/w15yq4eu
