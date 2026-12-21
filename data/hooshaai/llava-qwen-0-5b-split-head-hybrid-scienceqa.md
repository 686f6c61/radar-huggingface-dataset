# Hooshaai/llava-qwen-0.5b-split-head-hybrid-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-split-head-hybrid-scienceqa` es un checkpoint multimodal vision-lenguaje derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante tecnicas de cirugia de atencion (attention surgery) y destilacion de conocimiento. Lo publica el usuario Hooshaai dentro del ecosistema NeuralOps, una libreria y zoo de operadores de atencion alternativos. El modelo sustituye la atencion cuadratica estandar en 18 de las 24 capas del decodificador Qwen2 por un operador hibrido denominado SplitHeadHybridAttention (AEGIS-Attention V5), manteniendo congelados el vision tower SigLIP, el proyector MLP y seis capas de atencion cuadratica como anclas.

El modelo esta afinado y evaluado sobre el subconjunto con imagenes de ScienceQA (validacion), una tarea de razonamiento visual STEM. Su relevancia practica es doble: por un lado, sirve como caso de estudio reproducible de compresion y cirugia de atencion sobre un VLM pequeno (0,5B parametros en el decodificador); por otro, el artefacto serializado ocupa solo 91,93 MB en safetensors FP16 frente a los 1,66 GB del modelo base completo, una reduccion del 94,6 %. No obstante, el rendimiento final (43,75 % de accuracy) queda muy por debajo del profesor (63,75 %), por lo que debe entenderse como un checkpoint experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion hibrida SplitHeadHybridAttention en 18/24 capas |
| Parametros totales | No disponible (modelo base de ~0,5B en el decodificador; el checkpoint guarda solo 372 tensores de atencion y layernorms) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors FP16 (`attention_weights.safetensors`, 91,93 MB) + manifiesto `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM que combina un vision tower SigLIP congelado, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La cirugia se aplica en 18 de las 24 capas del decodificador (esquema `hybrid_3_1`), reemplazando la atencion cuadratica por `SplitHeadHybridAttention` (familia hybrid, AEGIS-Attention V5: atencion global-local integrada y dispersa adaptativa). Se preservan como anclas cuadraticas las capas 3, 7, 11, 15, 19 y 23, y quedan congelados el vision tower, el proyector multimodal, los MLP del decodificador y los embeddings.

El entrenamiento consistio en una destilacion de conocimiento en dos etapas (31 + 63 pasos, 94 en total) ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 13.504 MB y una duracion de 121,3 segundos. Solo se actualizaron las 18 capas de atencion modificadas y los layernorms del decodificador. El dataset empleado es `derek-thomas/ScienceQA`, en su subconjunto con imagenes de validacion. No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text), orientada a preguntas y respuestas visuales.
- Razonamiento visual sobre figuras STEM (ciencia, tecnologia, ingenieria y matematicas) en el dominio de ScienceQA.
- Respuesta a preguntas de opcion multiple con seleccion de letra, segun el prompt de ejemplo de la model card.
- Conversacion multimodal basica mediante plantilla de chat (`chat_template.json`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision adicional, audio: no disponible.

## Casos de uso

- Investigacion en cirugia de atencion: el checkpoint permite reproducir y comparar el operador SplitHeadHybridAttention frente a la atencion cuadratica original en un VLM pequeno, con un coste de almacenamiento de 91,93 MB y un entrenamiento de ~2 minutos en una RTX 3090.
- Experimentos de destilacion de conocimiento en VLMs: sirve como linea base para medir la brecha entre profesor (63,75 % de accuracy) y estudiante hibrido (43,75 %) y evaluar tecnicas de recuperacion.
- Prototipado de asistentes de preguntas visuales sobre material STEM en ingles: util en entornos de laboratorio o docencia donde se acepta una precision moderada a cambio de un modelo de 0,5B desplegable en GPU de consumo.
- Evaluacion comparativa de operadores de atencion: el manifiesto `surgical_manifest.json` y `training_metrics.json` permiten auditar que capas se modificaron y con que telemetria, facilitando estudios de ablacion.
- Integracion en pipelines de investigacion con la libreria NeuralOps: la API `load_surgeried_model` carga el checkpoint quirurgico directamente para inferencia o continuacion del entrenamiento.
- Generacion de respuestas sobre figuras cientificas en entornos educativos controlados: con prompts de opcion multiple, el modelo puede usarse como componente de un tutor automatico de bajo coste, siempre con supervision humana por su tasa de error.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 41,25 | 43,75 | +2,50 |
| Perplexity en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 111,11 | 3,23 | -107,88 |

Telemetria de entrenamiento declarada: 94 pasos de optimizacion (31 en etapa 1, 63 en etapa 2), 121,3 segundos, pico de VRAM de 13.504 MB en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso 13.504 MB de pico en una RTX 3090. Al ser un modelo de ~0,5B en el decodificador mas el vision tower SigLIP, la inferencia en FP16 deberia caber holgadamente en GPUs de consumo, aunque el dato exacto no esta publicado.
- GPU recomendadas: RTX 3090 (24 GB) es la GPU documentada para el entrenamiento; para inferencia se espera que baste con GPUs consumer de gama media-alta (no confirmado).
- Cabe en GPU consumer: si, segun la telemetria de entrenamiento en RTX 3090; no se documentan pruebas en GPUs de menor VRAM.
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato quirurgico (solo tensores de atencion) no es directamente compatible con esos motores sin reconstruir el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-split-head-hybrid-scienceqa` | ~0,5B (decodificador) | No disponible | 43,75 % accuracy (validacion, subconjunto con imagenes) | MIT | Hugging Face (53 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base / profesor) | ~0,5B (decodificador) | No disponible | 63,75 % accuracy segun la model card | No disponible en la informacion | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes LLaVA-Qwen) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos es contra el propio modelo base, que supera al checkpoint hibrido en 20 puntos porcentuales de accuracy.

## Limitaciones y advertencias

- Brecha de rendimiento notable frente al profesor: 43,75 % frente a 63,75 % en ScienceQA, lo que limita su uso fuera de experimentacion.
- El checkpoint contiene unicamente los tensores de atencion modificados y los layernorms (372 tensores, 91,93 MB); requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar, por lo que no es un artefacto autonomo.
- Solo soporta ingles y esta evaluado en un unico dataset (ScienceQA, subconjunto con imagenes); no hay evidencia de generalizacion a otras tareas visuales.
- Riesgo de alucinacion no cuantificado; en tareas de opcion multiple el modelo puede fallar en razonamientos STEM complejos dado su tamano y su accuracy.
- Metricas declaradas por el autor con `verified: false`; no han sido replicadas de forma independiente.
- Licencia MIT, permisiva para uso comercial, pero la model card enlaza a la licencia del repositorio NeuralOps (`github.com/tahamajs/NeuralOps`), por lo que conviene verificar los terminos exactos antes de un uso comercial.
- La libreria `neuralops` es necesaria para cargar el checkpoint; no se documenta compatibilidad con motores de inferencia estandar.
- Longitud de contexto y tipos de cuantizacion no documentados, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-split-head-hybrid-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/split_head_hybrid_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
