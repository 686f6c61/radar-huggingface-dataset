# Hooshaai/llava-qwen-0.5b-cross-attention-scienceqa

## Resumen

`llava-qwen-0.5b-cross-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). El modelo aplica una "cirugia de atencion" sobre la arquitectura base: sustituye las capas de self-attention de 18 de las 24 capas del decodificador Qwen2 por operadores de cross-attention con LoRA, manteniendo congelados el vision tower SigLIP, el proyector multimodal y seis capas ancla cuadraticas. El resultado es un artefacto de pesos reducido (407,79 MB frente a 1,66 GB del base en FP16) que se distribuye como delta quirurgico en safetensors.

El modelo esta especializado en razonamiento visual sobre el subconjunto con imagenes del dataset ScienceQA (preguntas de ciencias STEM con soporte visual), y se ha afinado mediante destilacion de conocimiento offline con cache de representaciones, segun la telemetria del autor. Su relevancia practica es doble: por un lado, demuestra una tecnica de compresion estructural que reduce el peso en disco un 76 % respecto al base; por otro, sirve como referencia reproducible de un pipeline de entrenamiento de 244 pasos en una unica RTX 3090 (24 GB) con 17.315 MB de VRAM pico.

Con 0,5B parametros y licencia MIT, el modelo esta pensado para experimentacion en entornos de recursos limitados, no para despliegues de produccion de alta precision: su accuracy declarada en ScienceQA (38,75 %) queda muy por debajo del baseline teacher (63,75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con cross-attention quirurgica en 18/24 capas |
| Parametros totales | No disponible de forma explicita; modelo base de 0,5B (el checkpoint distribuye un delta de 407,79 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16 safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (delta quirurgico en FP16) + `surgical_manifest.json`, `config.json`, tokenizer BPE |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, cuya arquitectura combina un vision encoder SigLIP congelado (27 capas), un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta D=1024, 16 cabezas de atencion y head_dim=64. Sobre esa base, la cirugia NeuralOps sustituye el operador `self_attn` en 18 de las 24 capas por un `CrossAttention` (multi-head cross-attention con adaptadores LoRA, familia `modern`), siguiendo un patron `hybrid_3_1`: se conservan como anclas cuadraticas las capas `[3, 7, 11, 15, 19, 23]`, mientras que el resto pasa a cross-attention. Tambien se entrenan los layernorm del decodificador; quedan congelados el vision tower, el proyector multimodal, los MLP del decodificador y los embeddings.

El entrenamiento se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, sin cargar el teacher en GPU (0 MB de VRAM del teacher). La telemetria del autor registra 244 pasos de optimizacion (95 en etapa 1 y 149 en etapa 2), una duracion de 120,5 s y un pico de 17.315 MB de VRAM en una NVIDIA GeForce RTX 3090. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en su subconjunto con imagenes de STEM. No se documenta el volumen de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual basico sobre diagramas y figuras de ciencias, entrenado especificamente sobre ScienceQA.
- Formato conversacional con plantilla de chat (`chat_template.json`) y tokenizador BPE rapido.
- Soporte de procesamiento de imagen mediante preprocesador configurado (`preprocessor_config.json`).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni video.
- Capacidades de generacion de codigo y matematicas no documentadas de forma especifica.

## Casos de uso

- Evaluacion de tecnicas de compresion estructural: el checkpoint permite reproducir y auditar la sustitucion de self-attention por cross-attention en un VLM pequeno, comparando el delta de accuracy (63,75 % teacher frente a 38,75 % final) y el ahorro de peso (1,26 GB, -76 %).
- Investigacion academica en destilacion offline: sirve como caso de estudio reproducible de un pipeline de knowledge distillation con cache de representaciones ejecutado en una unica GPU de consumo (RTX 3090, 24 GB, 17.315 MB pico).
- Prototipado de asistentes educativos de ciencias: para entornos de baja latencia y recursos limitados donde se acepta una precision moderada en preguntas visuales STEM y se prioriza el tamano reducido del artefacto.
- Experimentacion con arquitecturas hibridas de atencion: el patron `hybrid_3_1` con capas ancla permite estudiar el equilibrio entre eficiencia y calidad de representacion en decodificadores Qwen2.
- Integracion en pipelines de investigacion sobre ScienceQA: el modelo se puede cargar con la API publica de NeuralOps (`load_surgeried_model`) para generar respuestas sobre el split de validacion y comparar metricas.
- Base para fine-tuning posterior: al ser un delta quirurgico sobre un modelo de 0,5B con licencia MIT, puede servir como punto de partida para ajustes especificos en tareas visuales de dominio acotado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados externamente):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 32,50 | 38,75 | +6,25 |
| Perplexity | 2,45 | 4,26 | 1,00 | -3,26 |

Dataset: ScienceQA (Image-Bearing STEM Subset, split validation). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,5B en FP16 ocupa aproximadamente 1,66 GB de pesos, y el delta quirurgico 407,79 MB. Con el vision tower y el proyector, la inferencia cabe holgadamente en GPUs de consumo de 8 GB o superiores.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el autor valido el entrenamiento en NVIDIA GeForce RTX 3090 (24 GB) con 17.315 MB de pico.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: la libreria nativa es `neuralops` (`neuralops.hub.load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor solo reporta 120,5 s de entrenamiento para 244 pasos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-cross-attention-scienceqa` | ~0,5B (delta de 407,79 MB) | No disponible | 38,75 % accuracy (declarado) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % accuracy como teacher (declarado por el autor) | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes Qwen-VL pequenas) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y al checkpoint derivado, ya que no se han proporcionado datos de alternativas de la misma categoria.

## Limitaciones y advertencias

- Precision reducida: la accuracy final (38,75 %) es 25 puntos inferior al baseline teacher (63,75 %), por lo que no es adecuado para tareas donde se exija alta fiabilidad.
- Sesgos conocidos: no disponibles; el entrenamiento se limita a ScienceQA en ingles, lo que puede inducir sesgos de dominio y de idioma.
- Riesgo de alucinacion: presente como en cualquier VLM de 0,5B; la perplexity reportada de 1,00 debe interpretarse con cautela al no estar verificada externamente.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el enlace de licencia apunta al repositorio NeuralOps.
- Caveats para produccion: el modelo requiere la libreria `neuralops` para cargarse y no se documentan formatos de despliegue estandar (GGUF, vLLM); el artefacto es un delta quirurgico que depende del modelo base, no un checkpoint autonomo completo.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-cross-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de CrossAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/cross_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
