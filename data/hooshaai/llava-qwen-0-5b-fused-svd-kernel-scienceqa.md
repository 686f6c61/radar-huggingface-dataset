# Hooshaai/llava-qwen-0.5b-fused-svd-kernel-scienceqa

## Resumen

`llava-qwen-0.5b-fused-svd-kernel-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante tecnicas de "attention surgery" y compresion SVD implementadas en la libreria NeuralOps. El modelo sustituye 18 de las 24 capas de atencion del decodificador Qwen2 por un modulo de atencion lineal basado en SVD fusionado (`FusedSVDKernelAttention`), manteniendo congelados el vision tower SigLIP, el proyector MLP y seis capas de atencion cuadratica como anclas.

El resultado es un artefacto de pesos de solo 144,23 MB (frente a 1,66 GB del modelo base en FP16, una reduccion del 91,5 %), entrenado mediante destilacion de conocimiento offline sobre el subconjunto con imagenes de ScienceQA. El checkpoint se distribuye como pesos delta quirurgicos en safetensors, no como un modelo completo autonomo, y esta orientado a experimentacion en investigacion sobre eficiencia de atencion y compresion de VLMs pequenos.

Su relevancia radica en demostrar que es posible comprimir drasticamente un VLM de 0,5B parametros con perdida moderada de precision (63,75 % a 31,25 % en ScienceQA) y una perplexidad final de 3,25, todo entrenado en una unica RTX 3090 en 120 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (SigLIP vision tower + MLP projector + decodificador Qwen2 de 24 capas, D=1024, H=16, head_dim=64) con atencion lineal SVD fusionada en 18/24 capas |
| Parametros totales | No disponible (modelo base de 0,5B; el artefacto delta pesa 144,23 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos delta quirurgicos: `attention_weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un vision tower SigLIP congelado de 27 capas, un proyector MLP de 2 capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y head_dim de 64. La intervencion NeuralOps reemplaza las capas de self-attention en 18 de las 24 capas del decodificador (esquema `hybrid_3_1`) por `FusedSVDKernelAttention`, un modulo de atencion lineal basado en descomposicion en valores singulares fusionada con kernel. Se conservan como anclas cuadraticas las capas [3, 7, 11, 15, 19, 23], junto con los MLP, los embeddings, el proyector multimodal y el vision tower, todos congelados.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps (seccion 21.1), lo que permite entrenar sin cargar el teacher en GPU (0 MB de VRAM del teacher). Se ejecutaron 244 pasos de optimizacion (96 en stage 1 y 148 en stage 2) durante 120,3 segundos en una NVIDIA RTX 3090 con un pico de 17.472 MB de VRAM. El dataset utilizado es `derek-thomas/ScienceQA`, en su subconjunto con imagenes de ambito STEM. Solo se serializan y guardan las 18 capas de atencion modificadas mas los layernorm del decodificador entrenados, lo que explica el reducido tamano del artefacto.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de razonamiento visual STEM.
- Respuesta a preguntas visuales de opcion multiple sobre el dataset ScienceQA.
- Razonamiento multimodal de un solo turno con formato conversacional (incluye `chat_template.json`).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision adicional, audio ni otras modalidades.
- Capacidades de codigo y matematicas no evaluadas ni documentadas.

## Casos de uso

- Investigacion en compresion de atencion: sirve como referencia reproducible para comparar `FusedSVDKernelAttention` frente a atencion cuadratica completa en un VLM de 0,5B, gracias al manifiesto quirurgico (`surgical_manifest.json`) que documenta exactamente que capas se modificaron.
- Experimentos de destilacion offline: el checkpoint demuestra la viabilidad de entrenar con cache de representaciones del teacher sin ocupar VRAM del teacher, util para laboratorios con GPUs consumer.
- Prototipado de VQA educativo en ingles: puede emplearse como punto de partida para responder preguntas de ciencias sobre imagenes en entornos de bajo presupuesto de memoria (artefacto de 144 MB).
- Evaluacion de trade-offs precision-tamano: util para medir el coste de comprimir un VLM de 1,66 GB a 144 MB y decidir si la perdida de precision (63,75 % a 31,25 %) es aceptable en una aplicacion concreta.
- Benchmark de operadores de atencion: el modelo permite validar implementaciones de atencion lineal SVD en pipelines de inferencia multimodal con hardware modesto.
- Docencia y formacion: ejemplo didactico de cirugia de atencion y compresion de modelos, con telemetria completa de entrenamiento y auditoria de artefactos en disco.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagenes STEM, split de validacion:

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 33,75 | 31,25 | -2,50 |
| Perplexity | 2,45 | 12.161,91 | 3,25 | -12.158,66 |

Telemetria de entrenamiento: 244 pasos de optimizacion, 120,3 segundos, pico de 17.472 MB de VRAM en RTX 3090. Ahorro de artefacto frente al base FP16 (1,66 GB): 1,52 GB (-91,5 %, 11,80x mas pequeno).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el entrenamiento uso un pico de 17.472 MB en RTX 3090 (24 GB). Al ser pesos delta de 144,23 MB, la inferencia requiere ademas cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16).
- GPU recomendadas: RTX 3090 (usada en entrenamiento); cualquier GPU consumer con 8-16 GB deberia ser suficiente para inferencia del modelo base de 0,5B en FP16, aunque no se documenta medicion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamano de 0,5B parametros del base.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato delta quirurgico probablemente requiere aplicar los pesos sobre el modelo base mediante NeuralOps.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA acc. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-fused-svd-kernel-scienceqa` | ~0,5B (delta 144 MB) | No disponible | 31,25 % | MIT | Hugging Face (72 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % (teacher, segun el autor) | No disponible | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es contra el propio modelo base, que actua como teacher con 63,75 % de accuracy. No se proporcionan datos frente a alternativas externas.

## Limitaciones y advertencias

- Perdida significativa de precision: el modelo final obtiene 31,25 % frente al 63,75 % del teacher en ScienceQA, una caida de mas de la mitad en terminos relativos.
- El artefacto no es autonomo: contiene solo pesos delta de 18 capas de atencion y layernorm; requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria NeuralOps para funcionar.
- Solo ingles: no hay soporte multilingue documentado.
- Dominio restringido: entrenado exclusivamente sobre ScienceQA (STEM con imagenes); el rendimiento fuera de ese dominio no esta evaluado.
- Metricas no verificadas: accuracy y perplexity figuran con `verified: false` en el model-index.
- Riesgo de alucinacion: no evaluado; la perplexidad de 3,25 y la precision baja sugieren respuestas poco fiables en produccion.
- Sesgos: no documentados.
- Contexto: longitud de contexto no disponible, lo que impide planificar usos con conversaciones largas.
- Uso comercial: la licencia MIT lo permite tecnicamente, pero la calidad del checkpoint lo hace poco recomendable para produccion sin validacion adicional.
- Ecosistema inmaduro: la libreria NeuralOps y el formato de pesos quirurgicos delta no son estandares de la industria; el soporte en herramientas de despliegue populares no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-fused-svd-kernel-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion `fused_svd_kernel`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
