# BH-Language-AI/bh-agentmujo-1-9b-9q-bundle

## Resumen

BH-AgentMujo-1-9B-9Q-Bundle es un repositorio de archivo publicado por BH-Language-AI (Kolektiv d.o.o.) que agrupa 15 builds cuantizados en GGUF Q8_0 del modelo BH-AgentMujo-1-9B, un ajuste fino de Qwen/Qwen3.5-9B orientado a function calling y flujos de agentes en bosnio. No es un modelo nuevo: es el histórico completo de iteraciones (gold01–gold08, v0.1–v0.6 y dpo01, aproximadamente 143 GB en total) que documenta el proceso de entrenamiento hasta llegar al build de producción gold06. El autor recomienda explícitamente usar el repositorio hermano bh-agentmujo-1-9b para despliegue y reservar este bundle para trazabilidad y auditoría.

El modelo subyacente parte de la arquitectura de Qwen3.5-9B, con 8.953.803.264 parámetros, hidden size de 4096, 32 capas y un vocabulario de 248.320 tokens. La especialización es estrecha y deliberada: formato de llamadas a herramientas, selección de argumentos y comportamiento de agente en bosnio, evaluado con un benchmark propio (AgentMujo-Bench v0.5, 48 casos) en lugar de benchmarks académicos estándar.

Su relevancia es doble: por un lado, ofrece un caso poco habitual de modelo de agentes para una lengua de bajos recursos como el bosnio con licencia Apache-2.0 y pesos GGUF listos para llama.cpp; por otro, la model card documenta con inusual transparencia el descarte de builds con regresiones (gold03) y las limitaciones conocidas del build de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B); hidden 4096, 32 capas, vocab 248320 |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (un fichero por build, ~9,5 GB cada uno) |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; el repo también incluye pesos en safetensors (8,95 B de parámetros) |
| Modelo base | Qwen/Qwen3.5-9B (commit c20223623) |
| Tamano del repo | 85,7 GB (la model card declara ~143 GB para los 15 ficheros GGUF) |
| Descargas | 15.641 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar heredado de Qwen3.5-9B, sin modificaciones estructurales: hidden size 4096, 32 capas y vocabulario de 248.320 tokens. La cuantización se realizó con llama.cpp mediante `convert_hf_to_gguf.py --no-mtp` y el tipo `Q8_0`, generando ficheros de aproximadamente 9,5 GB cada uno. La cadena de ajuste se documenta en tres fases: LoRA r16 sobre las iteraciones jt01–jt05 con una mezcla de datos v0.35, después LoRA r64 sobre r6401–r6406, y finalmente las iteraciones gold01–gold06. El framework utilizado es agentmujo-training, publicado por el propio autor.

La innovación declarada no es arquitectónica sino de datos: el autor afirma que un SFT "dialect-dense" (denso en dialecto) rompió el techo de rendimiento y permitió que el formato de tool calling funcione bajo el prompt de producción por defecto, sin necesidad de especificación de formato explícita. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO más allá de la existencia de un build dpo01 en el archivo. El build de producción es gold06, publicado como release v1.0 el 2026-11-10.

## Capacidades

- Generación de texto conversacional en bosnio, con soporte de plantilla de chat (`apply_chat_template`).
- Function calling y tool calling: selección de herramienta y generación de argumentos, evaluados con las métricas gate (tool / args) del AgentMujo-Bench.
- Comportamiento de agente multi-paso: el build gold06 obtiene 0,833 en el subconjunto "loop tool" y 0,979 en "task" del benchmark interno.
- Política de "check-then-ask": el modelo tiende a verificar antes de actuar en lugar de ejecutar a ciegas, un comportamiento declarado como intencional.
- Capacidad multilingüe limitada al bosnio según la model card; no se documentan otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (el perfil "think" queda fuera del release).

## Casos de uso

- Automatización de atención al cliente en bosnio: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas para consultar pedidos o stock, como muestra el ejemplo de la model card ("Provjeri zalihu artikla XHD211 i reci cijenu").
- Agentes de backoffice con tool calling: integración en pipelines donde el modelo decide qué herramienta invocar y con qué argumentos (0,846 de precisión de argumentos en gold06), adecuado para tareas de consulta estructurada.
- Despliegue local en CPU o GPU de gama media: al ser un GGUF Q8_0 de ~9,5 GB, se puede servir con llama.cpp u Ollama en hardware modesto sin depender de APIs externas.
- Preservación de lenguas de bajos recursos: uso en proyectos de digitalización y asistentes en bosnio donde los modelos generalistas rinden peor por falta de datos.
- Investigación sobre evaluación de agentes: el bundle permite reproducir la comparativa entre iteraciones (gold01–gold08) y estudiar el efecto de regresiones como la "listing-bias" detectada en gold03.
- Auditoría y trazabilidad de modelos: al conservar los 15 builds con sus métricas, sirve para auditar decisiones de release y comparar checkpoints en entornos regulados.
- Prototipado de asistentes con formato de herramienta estricto: útil para validar esquemas de function calling antes de pasar al repositorio de producción.

## Benchmarks y rendimiento

Los únicos datos publicados son del benchmark interno AgentMujo-Bench v0.5 (48 casos, prompt por defecto), no de benchmarks académicos estándar:

| Build | Gate tool | Gate args | Notas |
|---|---|---|---|
| gold06 (producción) | 0,70 | 0,846 | loop tool 0,833; strict 0,75; task 0,979 |
| gold05 | 0,667 | 0,808 | SFT cerrado en gold04 |
| gold02 | 0,633 | 0,731 | archivo |
| gold01 | 0,60 | 0,654 | primer formato por defecto |
| gold03 | 0,50 | 0,50 | regresión listing-bias, descartado |

Además, la model card cita un benchmark de GUI-grounding ("cua") con ScreenSpot-Pro 1.355/1.581 = 85,71 % (DOI 10.5281/zenodo.24732632), aunque no queda claro que corresponda a este modelo concreto y no a la línea de computer-use del autor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9,5 GB por fichero GGUF Q8_0; en la práctica, entre 10 y 12 GB de VRAM para inferencia con contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090, A100 o H100 para despliegues con concurrencia; también válido en GPU de 12–16 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080). En CPU funciona con llama.cpp, con throughput menor.
- Opciones de despliegue: llama.cpp (`llama serve -hf ... --gguf-model model-q8-gold06.gguf`), Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b`), y Transformers con `device_map="auto"` para los pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B (gold06) | 8,95 B | no disponible | Agentes y tool calling en bosnio | Apache-2.0 | GGUF y safetensors en HF |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Generalista multilingüe | Apache-2.0 (según model card) | HF |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | ~9 B | no disponible | Base bosnio sin modo thinking | no disponible | GGUF en HF |
| BH-AgentMujo-1-4B-8Q | ~4 B | no disponible | Misma línea, menor tamaño | Apache-2.0 (según repo) | GGUF en HF |

La comparación de rendimiento con alternativas no es posible: solo existe el benchmark interno del autor y no hay datos públicos equivalentes para los modelos de la tabla.

## Limitaciones y advertencias

- Repositorio de archivo: el propio autor indica que no debe usarse para despliegue; el repo de producción es bh-agentmujo-1-9b.
- Especialización estrecha: el ajuste está orientado a tool calling y agentes en bosnio; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Limitación documentada en gold06: la métrica "no-tool" se sitúa entre 0,25 y 0,50, es decir, el modelo tiende a invocar herramientas cuando no debería; el autor lo atribuye a la capa de política.
- Riesgo de alucinación en argumentos de herramientas: aunque la precisión de argumentos es 0,846, un 15 % de error implica llamadas con parámetros incorrectos en producción.
- Cobertura lingüística limitada al bosnio; no se garantiza comportamiento correcto en castellano, inglés u otros idiomas.
- Longitud de contexto no documentada: no se puede planificar el uso con documentos largos o conversaciones extensas.
- Sin datos de sesgos, evaluación de seguridad ni benchmarks académicos reproducibles.
- La cifra de ScreenSpot-Pro citada en la model card podría no corresponder a este modelo; conviene verificarla antes de usarla en comparaciones.
- El tamaño del repositorio (85,7 GB declarados frente a ~143 GB en la model card) implica costes de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Repositorio de producción: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Base bosnia relacionada: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Variante 4B sin cuantizar: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Variante 9B 8Q: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark cua (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI benchmark cua: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
