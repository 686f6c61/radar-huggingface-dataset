# BH-Language-AI/bs-sft-1.2b-v4-GGUF

## Resumen

bs-sft-1.2b-v4-GGUF es la distribucion en formato GGUF del modelo de lenguaje bosnio bs-sft-1.2b-v4, desarrollado por BH-Language-AI. Se trata de un modelo de 1.233.992.448 parametros (aproximadamente 1,2 mil millones) entrenado desde cero especificamente para el idioma bosnio, con 20.000 millones de tokens de preentrenamiento seguidos de una fase de ajuste supervisado (SFT). Su publicacion en GGUF lo hace ejecutable en llama.cpp, Ollama, LM Studio y cualquier herramienta compatible con este formato.

El modelo cubre un nicho poco atendido: la mayoria de los modelos multilingues tratan el bosnio como un idioma de bajos recursos, con cobertura limitada y rendimiento degradado. Este proyecto aborda esa carencia con un modelo dedicado, un tokenizer propio de 65.000 entradas (bs-65k) y un benchmark especifico, BosnianBench, sobre el que reporta una puntuacion de 50,52 medida a traves de transformers.

La relevancia actual del lanzamiento esta en su empaquetado: dos cuantizaciones listas para produccion (Q4_K_M de 745 MB y Q8_0 de 1,3 GB) que permiten desplegar un modelo de lenguaje bosnio en hardware de consumo, con 2-4 GB de RAM en el caso de Q4_K_M. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 1.233.992.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer de 1,2 mil millones de parametros entrenado desde cero (no es un fine-tuning de un modelo existente), segun indica la model card. El proceso consta de dos fases: un preentrenamiento con 20.000 millones de tokens y una fase posterior de ajuste supervisado (SFT). No se especifican en la informacion disponible detalles sobre la composicion del dataset, el uso de RLHF o DPO, ni innovaciones arquitectonicas como atencion lineal o decodificacion especulativa.

Un elemento tecnico destacable es el tokenizer propio, denominado bs-65k, con un vocabulario adaptado al bosnio. La model card documenta verificaciones de integridad tras la conversion a GGUF: los IDs del tokenizer son identicos al modelo original (comprobados con llama-tokenize), y los tensores token_embd, attn_v, attn_output, ffn_down y output_norm coinciden con el origen con tolerancia allclose de 2e-2. Los tensores attn_q y attn_k aparecen permutados por el layout RoPE de llama.cpp, algo esperado en el proceso de conversion.

## Capacidades

- Generacion de texto en bosnio: la model card confirma que llama-cli produce texto bosnio coherente.
- Razonamiento basico y respuesta a preguntas factuales (el ejemplo de la model card es "Glavni grad Bosne i Hercegovine je").
- Capacidad de recuperacion de informacion evaluada mediante el benchmark BosnianBench (puntuacion 50,52 a traves de transformers).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al bosnio segun los metadatos del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistentes conversacionales en bosnio para atencion al cliente: el modelo puede gestionar turnos de conversacion en su idioma nativo con una huella de memoria de 2-4 GB en Q4_K_M, lo que permite desplegarlo en infraestructura modesta o incluso en el portatil de un agente.
- Generacion de contenido editorial en bosnio: redaccion de resumenes, descripciones de producto o textos divulgativos donde un modelo dedicado al idioma supera a modelos multilingues genericos con cobertura marginal del bosnio.
- Procesamiento de documentos en localidades de Bosnia y Herzegovina: extraccion y resumen de informacion de textos administrativos, dado el soporte nativo del idioma y la posibilidad de ejecucion offline con Ollama.
- Educacion y practica del idioma: generacion de ejercicios, explicaciones y material de estudio en bosnio dentro de una aplicacion de escritorio con LM Studio, sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones NLP en bosnio: gracias al tamano reducido (745 MB en Q4_K_M) y a la licencia Apache 2.0, sirve como base para experimentar con pipelines de retrieval o clasificacion antes de escalar a modelos mayores.
- Despliegue en entornos con conectividad limitada: al ejecutarse con llama.cpp u Ollama sobre CPU, puede operar en equipos sin GPU dedicada, util para organismos locales o proyectos de digitalizacion con recursos restringidos.
- Evaluacion comparativa de modelos para lenguas de bajos recursos: el modelo y su benchmark BosnianBench constituyen una referencia para medir el impacto de la especializacion idiomatica frente a modelos multilingues de mayor tamano.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| BosnianBench (retrieval) | 50,52 | Medido a traves de transformers; no medido aun a traves de llama.cpp |

La model card advierte de que la cuantizacion Q4_K_M puede costar entre 1 y 3 puntos en el benchmark, y que esa medicion sera objeto de una evaluacion separada. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere 2-4 GB de RAM; Q8_0 requiere 3-6 GB de RAM.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU y en GPU de consumo. Cualquier GPU con 4 GB o mas de VRAM puede alojar la version Q4_K_M.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4 GB o mas de memoria, y en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (mediante Modelfile), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: la model card indica que la medicion realizada en un VPS compartido bajo alta carga (load 15/14 nucleos) no es representativa. En una maquina sin carga, con 8 nucleos, se esperan 15-25 tokens por segundo para Q4_K_M. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-sft-1.2b-v4-GGUF | 1,23 B | no disponible | bosnio | Apache 2.0 | GGUF en Hugging Face |
| Modelos multilingues de ~1B (alternativas genericas) | ~1 B | variable | decenas de idiomas | variable | no disponible en la informacion |
| Modelos especializados en lenguas eslavas del sur | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria, por lo que no es posible establecer una comparacion cuantitativa. La ventaja diferencial del modelo es su especializacion en bosnio con tokenizer propio y su empaquetado GGUF listo para hardware de consumo.

## Limitaciones y advertencias

- El modelo solo soporta bosnio segun los metadatos; no se ha verificado su comportamiento en otros idiomas y se espera un rendimiento degradado fuera de su idioma objetivo.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas sin una prueba previa.
- La puntuacion de BosnianBench (50,52) se midio a traves de transformers; no se ha verificado el rendimiento en la ruta GGUF/llama.cpp, y la cuantizacion Q4_K_M puede reducir la precision entre 1 y 3 puntos.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad; al ser un modelo entrenado desde cero con 20.000 millones de tokens, es previsible una tasa de alucinacion superior a la de modelos de mayor escala.
- Las mediciones de velocidad disponibles no son representativas (VPS bajo alta carga); el rendimiento real en produccion debe medirse en el hardware objetivo.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, el modelo no incluye garantias de calidad para dominios especializados (legal, medico, financiero).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre su comportamiento en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4-GGUF
- Modelo base (safetensors): https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4
- Dataset del benchmark BosnianBench: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
