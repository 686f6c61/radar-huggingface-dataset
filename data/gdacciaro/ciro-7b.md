# gdacciaro/Ciro-7b

## Resumen

Ciro-7b es el primer modelo de lenguaje afinado especificamente para el napolitano, una lengua romance hablada en el sur de Italia que carece de recursos computacionales significativos. Lo desarrolla gdacciaro mediante un fine-tuning LoRA sobre Qwen2.5-7B-Instruct, con posterior fusion de los adaptadores en los pesos base, de modo que no requiere cargar adaptadores externos. El objetivo es conversacional: responder de forma natural en napolitano manteniendo comprension del italiano.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros totales y una ventana de contexto heredada del modelo base (32.768 tokens en Qwen2.5-7B-Instruct, aunque la model card no lo explicita). Se distribuye en dos ecosistemas: MLX en 4 bits para Apple Silicon y GGUF (f16 y varias cuantizaciones K-quant) para llama.cpp, LM Studio y Google Colab.

Su relevancia radica en la escasez de modelos dedicados a lenguas minoritarias: la mayoria de los LLM multilingues degradan notablemente en napolitano. Ciro-7b ofrece un punto de partida reproducible con licencia Apache 2.0, aunque con un dataset enteramente sintetico y sin benchmarks publicados, lo que limita su uso en produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-7B-Instruct: 32.768 tokens) |
| Tipos de cuantizacion | MLX 4-bit; GGUF f16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | napolitano (nap), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), GGUF (f16 y cuantizados) |

## Arquitectura y entrenamiento

Ciro-7b es un fine-tuning LoRA de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE, RMSNorm y activacion SwiGLU, sin mezcla de expertos. El adaptador LoRA se entreno en dos rondas y posteriormente se fusiono en los pesos base. El punto de partida MLX deriva de `mlx-community/Qwen2.5-7B-Instruct-4bit`, mientras que los GGUF se generaron a partir de los pesos fusionados.

El dataset de entrenamiento consta de 79.593 conversaciones originalmente en italiano, agregadas de seis fuentes publicas (italian-sft-curated con 29.999, deepmount00-italian-conversations con 21.105, italian-sft-curated-part2 con 15.000, deita-10k-v0-sft con 8.656, ultrachat-neapolitan con 3.771 y openita-conversation con 1.062). El pipeline de preparacion incluyo filtrado inicial (eliminacion de codigo, conversaciones excesivamente largas y artefactos), normalizacion deterministica de lexico y ortografia napolitana, reescritura asistida por LLM guiada por ejemplos golden, validacion automatica de estructura y residuos italianos, y una revision final con prioridad de las correcciones manuales. No se documenta el numero de tokens de entrenamiento, la composicion exacta tras el filtrado ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en napolitano, con comprension del italiano como lengua de entrada.
- Dialogo multi-turno con plantilla de chat ChatML/Qwen.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B-Instruct (cutoff de conocimiento de septiembre de 2024, segun el autor).
- Capacidad limitada de generacion de codigo y matematicas, aunque el dataset de entrenamiento excluyo explicitamente el codigo.
- Soporte de tool calling y function calling: no fiable segun la propia model card; el modelo no esta pensado para uso agentico.
- Capacidades multilingues: napolitano e italiano; el resto de idiomas del modelo base pueden degradarse tras el fine-tuning.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Preservacion y divulgacion del napolitano: el modelo puede generar textos, dialogos y material didactico en napolitano, una lengua con escasa representacion en herramientas digitales, partiendo de prompts en italiano o napolitano.
- Chatbots culturales o turisticos: integrado en una aplicacion de atencion al visitante en Napoles, permite conversaciones multi-turno en napolitano con contexto suficiente para gestionar una sesion completa.
- Traduccion asistida italiano-napolitano: util como borrador en flujos de localizacion de contenido cultural, teatro o musica, con revision humana posterior dado el caracter sintetico del dataset.
- Investigacion en lenguas de bajos recursos: sirve como caso reproducible de fine-tuning LoRA sobre un modelo multilingue, documentando el pipeline de normalizacion y validacion aplicado.
- Prototipado en Apple Silicon: la version MLX 4-bit (~4 GB) permite experimentar en un Mac con `mlx-lm` o LM Studio sin GPU dedicada.
- Despliegue ligero en Colab o portatiles: el GGUF Q4_K_M (~4.4 GB) con llama.cpp permite ejecutar el modelo en CPU o GPU modesta para demos y pruebas de concepto.
- Generacion de contenido creativo dialectal: relatos breves, letras o guiones en napolitano, aprovechando el estilo conversacional aprendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~4 GB para MLX 4-bit y GGUF Q4_K_M; ~5.1 GB para Q5_K_M; ~7.5 GB para Q8_0; ~15.2 GB para f16.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M o Q5_K_M; A100 o H100 solo si se busca throughput alto o precision f16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y en Apple Silicon (M1/M2/M3 con 8 GB o mas via MLX 4-bit).
- Opciones de despliegue: `mlx-lm` y LM Studio en Mac; llama.cpp y llama-cpp-python en Linux/Windows/Colab; LM Studio con los GGUF; el repo declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ciro-7b | 7,6 B | 32.768 (heredado, no confirmado en card) | nap, it | Apache 2.0 | Fine-tuning LoRA especifico de napolitano |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | multilingue (incluye it) | Apache 2.0 | Base del anterior; napolitano muy limitado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | multilingue | Apache 2.0 | Alternativa mas ligera, sin especializacion dialectal |
| Llama 3.1 8B Instruct | 8,0 B | 128.000 | multilingue | Llama 3.1 Community License | Mayor contexto, pero napolitano no soportado de forma nativa |

No se dispone de benchmarks comparativos publicados para Ciro-7b frente a estas alternativas.

## Limitaciones y advertencias

- El dataset es enteramente sintetico y generado por reescritura automatica con LLM; puede contener residuos de italiano, apocopes inconsistentes y errores de estilo, tal como advierte el autor.
- Riesgo de alucinacion: al ser un fine-tuning conversacional sin evaluacion publicada, no hay evidencia sobre su fidelidad factual en napolitano.
- No recomendado para uso agentico ni tool calling fiable, segun la propia model card.
- El cutoff de conocimiento es el de Qwen2.5 (septiembre de 2024); no incorpora informacion posterior.
- La calidad en idiomas distintos del napolitano e italiano puede degradarse respecto al modelo base.
- Licencia Apache 2.0, pero el autor recomienda verificar los terminos upstream de Qwen2.5-7B-Instruct antes de un uso comercial.
- Ausencia total de benchmarks: cualquier despliegue en produccion requiere una evaluacion propia.
- El repositorio pesa 37.8 GB por incluir todas las variantes; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gdacciaro/Ciro-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Punto de partida MLX: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Documentacion de mlx-lm: https://github.com/ml-explore/mlx-lm
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- LM Studio: https://lmstudio.ai
