# BH-Language-AI/lumi-vl-8b-cua-4mp-orig

## Resumen

lumi-vl-8b-cua-4mp-orig es un adaptador LoRA experimental publicado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B, orientado a computer-use agents (CUA) y GUI grounding, es decir, la localizacion de elementos de interfaz (botones, iconos, campos de texto) a partir de capturas de pantalla en resolucion de 4 megapixeles. El modelo base es multimodal (vision y texto), con 9,41 mil millones de parametros, 32 capas, dimension oculta de 4096 y una ventana de contexto de 262 144 tokens en precision bf16 (aproximadamente 18,8 GB de pesos).

Este repositorio concreto corresponde al Stage-5 de una cadena de entrenamiento incremental sobre el modelo original de 102 000 muestras, con 600 pasos adicionales a una tasa de aprendizaje de 3e-5. El autor documenta explicitamente que esta continuacion degrada el comportamiento previo (olvido catastrofico del modo 4 MP), obteniendo un 60,0 % (240/400) en ScreenSpot-Pro a 4 MP frente al 64,5 % del Stage-2. Se conserva unicamente por reproducibilidad de resultados anteriores.

El modelo es relevante como evidencia negativa documentada: demuestra que continuar el ajuste fino con lr 3e-5 durante 600 pasos sobre un adaptador ya entrenado deteriora el rendimiento en grounding de alta resolucion. No esta recomendado para produccion; el autor remite a BH-Language-AI/lumi-vl-8b-cua (Stage-2) y a la cascada gama-cascade-sspro para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) sobre Qwen3.5-9B; adaptador LoRA (PEFT) |
| Parametros totales | 9,41 B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens (262k) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponibles (el modelo base Qwen3.5-9B es multilingue, pero no se detalla en la informacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA via libreria peft) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA que se aplica sobre Qwen/Qwen3.5-9B, un transformer multimodal con 32 capas, hidden size de 4096 y contexto de 262k tokens, capaz de procesar imagenes y texto. El adaptador se entrena para la tarea de GUI grounding: dada una captura de pantalla y una instruccion en lenguaje natural, el modelo debe localizar el elemento de interfaz correspondiente (coordenadas o bounding box).

El entrenamiento documentado sigue una cadena de etapas: el modelo base parte de un 2,5 % en ScreenSpot-Pro, el Stage-1 alcanza un 39 %, el Stage-2 a 2 MP llega al 51,25 % y el Stage-2 a 4 MP alcanza el 64,5 % (400 muestras). Este repositorio es el Stage-5, una continuacion sobre las 102 000 muestras originales con 600 pasos a lr 3e-5, que produce un 60,0 % (240/400 a 4 MP). El autor concluye que esta configuracion degrada el modelo por olvido del comportamiento a 4 MP. No se detalla la composicion del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- GUI grounding a alta resolucion (4 MP): localizacion de elementos de interfaz a partir de capturas de pantalla.
- Comprension multimodal de imagenes y texto heredada del modelo base Qwen3.5-9B.
- Generacion de texto y conversacion multi-turno con contexto largo (hasta 262k tokens).
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer.
- Capacidad de computer-use agents: el modelo forma parte de una linea orientada a la automatizacion de interacciones con interfaces graficas.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente multi-paso: no documentadas de forma explicita para este adaptador concreto.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Reproduccion de resultados de investigacion: el repositorio existe para reproducir el resultado del Stage-5 (60,0 % en ScreenSpot-Pro a 4 MP) y compararlo con etapas anteriores de la cadena de entrenamiento.
- Estudio de olvido catastrofico en ajuste fino incremental: sirve como caso documentado de como una tasa de aprendizaje alta (3e-5) durante 600 pasos degrada un adaptador ya entrenado en grounding de alta resolucion.
- Automatizacion de pruebas de interfaz grafica en entornos de investigacion: el adaptador puede localizar elementos en capturas de 4 MP, util para prototipos de agentes que interactuan con aplicaciones de escritorio.
- Analisis de alta resolucion en pantallas densas: el entrenamiento a 4 MP permite trabajar con capturas de monitores de alta densidad donde los elementos son pequenos, aunque con menor precision que el Stage-2.
- Base para experimentos de destilacion o regularizacion: al conocerse su degradacion, puede usarse como punto de partida para estudiar tecnicas que mitiguen el olvido (replay, LoRA de bajo rango, congelacion selectiva).
- Evaluacion comparativa de harnesses de grounding: junto con el scorer publicado en github.com/gamai-io/cua, permite validar pipelines de evaluacion sobre ScreenSpot-Pro con predicciones por item.

## Benchmarks y rendimiento

| Benchmark | Resultado | Muestras | Notas |
|---|---|---|---|
| ScreenSpot-Pro (4 MP) | 60,0 % (240/400) | 400 | Resultado de este adaptador (Stage-5) |
| ScreenSpot-Pro (4 MP), Stage-2 | 64,5 % | 400 | Modelo recomendado para produccion |
| ScreenSpot-Pro (2 MP), Stage-2 | 51,25 % | no disponible | Etapa intermedia de la cadena |
| ScreenSpot-Pro, Stage-1 | 39 % | no disponible | Etapa inicial |
| ScreenSpot-Pro, base Qwen3.5-9B | 2,5 % | no disponible | Modelo base sin adaptador |
| ScreenSpot-Pro, cascada gama-cascade-sspro | 85,71 % (1.355/1.581) | 1.581 | Sistema de tres modelos; texto 92,9 %, icono 74,0 %, err=0 |

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 ocupa aproximadamente 18,8 GB, por lo que la inferencia en precision completa requiere al menos 20-24 GB de VRAM, mas el coste de procesar imagenes de 4 MP.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para inferencia comoda y lotes grandes; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen ajustado para vision de alta resolucion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16 con cuidado en el procesamiento de imagenes; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: transformers con peft (el ejemplo de la model card usa AutoModelForCausalLM y AutoTokenizer); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (4 MP) | Licencia | Estado |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-4mp-orig (este) | 9,41 B (base) | 262k | 60,0 % (400) | Apache-2.0 | Experimental, no produccion |
| lumi-vl-8b-cua (Stage-2) | 9,41 B (base) | 262k | 64,5 % (400) | Apache-2.0 | Recomendado para produccion por el autor |
| gama-cascade-sspro (cascada de 3 modelos) | no disponible | no disponible | 85,71 % (1.581) | no disponible | Sistema medido en harness oficial |
| Qwen/Qwen3.5-9B (base) | 9,41 B | 262k | 2,5 % | Apache-2.0 | Modelo base sin ajuste |

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que no esta recomendado para produccion.
- Degradacion documentada: el Stage-5 rinde peor (60,0 %) que el Stage-2 (64,5 %) por olvido del comportamiento a 4 MP tras 600 pasos a lr 3e-5.
- Dependencia del modelo base: requiere cargar Qwen3.5-9B (aproximadamente 18,8 GB en bf16) ademas del adaptador, lo que eleva los requisitos de memoria.
- Contexto e idiomas: aunque el contexto es de 262k tokens, no se documentan los idiomas soportados ni el rendimiento fuera del ingles en la tarea de grounding.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de grounding, una localizacion incorrecta puede interpretarse como alucinacion de coordenadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado experimental y la degradacion medida desaconsejan su uso en produccion.
- Tokenizer actualizado el 2026-12-05: los mirrors (GitCode, AtomGit, CSDN) pueden no reflejar correcciones; usar unicamente el repositorio oficial en Hugging Face.
- Evaluacion limitada a ScreenSpot-Pro: no hay datos de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-4mp-orig
- Modelo de produccion (Stage-2): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada de sistema: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de evaluacion y scorer: https://github.com/gamai-io/cua
- DOI del benchmark ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI de gama-mandate 1.0.58: https://doi.org/10.5281/zenodo.24732646
