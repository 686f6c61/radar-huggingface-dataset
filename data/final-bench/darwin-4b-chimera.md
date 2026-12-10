# FINAL-Bench/Darwin-4B-Chimera

## Resumen
Darwin-4B-Chimera es un modelo de generacion de texto de 4.022 millones de parametros desarrollado por FINAL-Bench (VIDRAFT) mediante su tecnologia propietaria Chimera, un metodo de fusion evolutiva de modelos que combina componentes de arquitecturas de distintas familias sin reentrenamiento adicional. El modelo parte de la familia Qwen3 (segun los tags de Hugging Face) y se presenta como un individuo de "generacion tardia" de la linea Chimera, refinado posteriormente con un pipeline de reinforcement fine-tuning propio de VIDRAFT.

El modelo esta orientado especificamente al razonamiento y conocimiento en coreano, con soporte secundario de ingles, y se posiciona como una alternativa de 4B que cabe en una unica GPU de consumo. Su propuesta central es que la mejora de capacidades proviene de la combinacion estructural de modelos y no del aumento de escala: el modelo mantiene exactamente 4.02B parametros antes y despues del refinamiento.

La relevancia actual del modelo reside en su tesis metodologica: demostrar que la fusion de componentes de distintos modelos puede producir ganancias medibles en benchmarks de conocimiento sin incrementar el coste de inferencia. El autor reporta una mejora de +5.4 puntos porcentuales en KMMLU (de 42.9% a 48.3%) sobre la linea base Chimera 4B, con el mismo tamano y la misma arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags); fusion evolutiva Chimera |
| Parametros totales | 4.022.468.096 (4.02B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el repo contiene safetensors; existe una familia POCKET con GGUF para otros modelos Darwin, no confirmada para este) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repo | 16.1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer derivado de Qwen3, segun los tags del repositorio, con 4.02B parametros totales. Sobre esa base, el modelo se construye mediante Chimera, una tecnologia de fusion de modelos que, segun el autor, combina componentes de modelos de distintas familias y fortalezas preservando el conocimiento de cada progenitor en lugar de promediarlo. El autor afirma que el resultado no es reducible a ningun modelo padre individual y que el proceso no requiere preentrenamiento adicional: cada generacion es una fusion mas una evaluacion.

Tras la fusion, el modelo pasa por un pipeline de reinforcement fine-tuning propio de VIDRAFT, cuyos detalles (seleccion de componentes, criterios de seleccion de datos, configuracion de entrenamiento y enrutamiento) son propietarios y no se publican. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO en sentido estricto. La model card indica explicitamente que los pesos y los resultados son abiertos, pero la receta de fusion y refinamiento no lo es.

## Capacidades
- Generacion de texto conversacional en coreano e ingles.
- Razonamiento sobre conocimiento factual, con enfasis en el dominio coreano (evaluado en KMMLU).
- Razonamiento de multiples pasos (tag "reasoning").
- Soporte de plantilla de chat conversacional mediante `apply_chat_template`.
- Compatibilidad con text-generation-inference y endpoints compatibles (segun tags).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- No se documenta un modo de razonamiento explicito con etiquetas think en la model card.

## Casos de uso
- Asistencia conversacional en coreano: el modelo puede gestionar dialogos multi-turno en coreano gracias a su entrenamiento especifico en ese idioma, adecuado para productos dirigidos al mercado surcoreano.
- Razonamiento sobre conocimiento local: respuesta a preguntas sobre instituciones, historia y cultura coreanas, ambito en el que el modelo reporta mejoras medibles en KMMLU.
- Despliegue en entornos con GPU de consumo: con 4.02B parametros cabe en una unica GPU de consumo, lo que permite ejecutarlo en estaciones de trabajo sin infraestructura de datacenter.
- Inferencia on-premise y en redes aisladas: al ser un modelo pequeno y con pesos abiertos, puede desplegarse en entornos air-gapped donde las APIs frontier no son viables.
- Prototipado rapido de aplicaciones de texto: integracion sencilla via transformers con `AutoModelForCausalLM` y `AutoTokenizer` para pruebas de concepto.
- Generacion de texto en ingles como idioma secundario: util para tareas de redaccion y resumen bilingues ko/en en pipelines ligeros.
- Evaluacion e investigacion en fusion de modelos: sirve como caso de estudio reproducible de la metodologia Chimera para investigadores interesados en merging evolutivo.

## Benchmarks y rendimiento
El autor reporta un unico benchmark en la model card, con un setup de evaluacion explicito: KMMLU, 6 asignaturas, 240 items reservados (held-out) y decodificacion greedy.

| Modelo | KMMLU | Delta |
|---|---|---|
| Chimera 4B baseline | 42.9% | — |
| Darwin-4B-Chimera | 48.3% | +5.4 pp |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, ni comparaciones con modelos de terceros.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 4.02B parametros en precision completa (fp16/bf16) se situaria en torno a 8 GB de pesos, y en cuantizacion de 4 bits en torno a 2-3 GB, aunque el autor no publica estas cifras.
- GPU recomendadas: una unica GPU de consumo es suficiente segun el autor; no se especifican modelos concretos (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, segun la model card, que lo presenta como ejecutable en una sola GPU de consumo.
- Opciones de despliegue: transformers (soporte confirmado), text-generation-inference (tag), endpoints compatibles (tag). No se confirma soporte de llama.cpp, Ollama o vLLM para este modelo concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-4B-Chimera | 4.02B | no disponible | KMMLU 48.3% | gemma | Pesos abiertos en HF |
| Chimera 4B baseline | 4.02B (no confirmado) | no disponible | KMMLU 42.9% | no disponible | Referenciado por el autor |
| Qwen3 (familia base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas de terceros de la misma categoria; la unica comparacion documentada es contra la linea base Chimera 4B del propio autor.

## Limitaciones y advertencias
- La receta de fusion y refinamiento es propietaria: no es posible auditar como se construyo el modelo ni replicar el proceso de entrenamiento.
- El benchmark reportado es unico (KMMLU, 240 items, 6 asignaturas) y procede del propio autor; no hay validacion independiente.
- El enfasis esta en coreano; el rendimiento en ingles y en otros idiomas no esta documentado.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- No se documentan capacidades de tool calling, agentes ni vision, lo que limita su uso en pipelines agenticos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de 4B, es esperable en tareas factuales fuera de su dominio de entrenamiento.
- Sesgos conocidos: no documentados.
- Licencia Gemma: el linaje incluye componentes derivados de Gemma, por lo que se aplican los Terminos de Uso de Gemma; es necesario revisarlos antes de cualquier uso comercial.
- El repositorio ocupa 16.1 GB, lo que sugiere pesos en precision alta; conviene verificar el formato y las cuantizaciones disponibles antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-4B-Chimera
- Coleccion familia Darwin: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Paper del metodo (evolutionary merging): https://huggingface.co/papers/2605.14386
- VIDRAFT: https://vidraft.net
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Articulo de VIDRAFT sobre merging: https://vidraft.net/insi
