# Hooshaai/llava-qwen-0.5b-routing-attention-scienceqa

## Resumen

llava-qwen-0.5b-routing-attention-scienceqa es un checkpoint experimental de tipo "attention surgery" publicado por Hooshaai dentro del ecosistema NeuralOps. No es un modelo entrenado desde cero, sino un derivado del VLM llava-hf/llava-interleave-qwen-0.5b-hf en el que se han sustituido 18 de las 24 capas del decodificador Qwen2 por un operador de atencion dispersa denominado RoutingAttention (clusterizado basado en contenido), manteniendo congelados el vision tower SigLIP, el proyector multimodal y seis capas de atencion cuadratica como anclas.

El objetivo declarado es estudiar la cirugia de atencion y la destilacion de conocimiento sobre un VLM pequeno: el artefacto serializado ocupa 53,12 MB frente a los 1,66 GB del modelo base en FP16 (un 96,9 % menos), aunque requiere cargar el modelo base para reconstruir el checkpoint completo. Se evalua sobre el subconjunto con imagen de ScienceQA (validacion), donde declara un 31,25 % de accuracy y una perplejidad de 3,24.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible de como aplicar atencion dispersa en un VLM de 0,5 B y como empaquetar pesos delta quirurgicos, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: vision tower SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con RoutingAttention dispersa |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5 B y el artefacto delta pesa 53,12 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos delta en FP16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, formato attention_only_fp16) + surgical_manifest.json; requiere el modelo base llava-hf/llava-interleave-qwen-0.5b-hf |

## Arquitectura y entrenamiento

El modelo parte de llava-interleave-qwen-0.5b-hf, un VLM con vision tower SigLIP de 27 capas congelado, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La intervencion quirurgica reemplaza la atencion en 18 de las 24 capas (esquema hybrid_3_1) por RoutingAttention, un operador de la familia sparse que aplica clusterizado basado en contenido para seleccionar que tokens atender. Se conservan seis capas cuadraticas como anclas en los indices [3, 7, 11, 15, 19, 23] y se dejan intactos los MLP, los embeddings y el vision tower.

El entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con 285 pasos de optimizacion repartidos en dos etapas (129 y 156), un tiempo total de 120,1 s y un pico de VRAM de 14.613 MB. El proceso combina destilacion de conocimiento desde el modelo profesor con ajuste de los layernorm del decodificador y de las capas de atencion modificadas. Los datos provienen del dataset derek-thomas/ScienceQA. El checkpoint se serializa como pesos delta de atencion (336 tensores) junto con un manifiesto de topologia quirurgica (schema neuralops.surgery/v2).

## Capacidades

- Generacion de texto condicionada a imagen (pipeline image-text-to-text) en ingles.
- Razonamiento visual sobre preguntas de tipo STEM con opciones multiples, orientado al formato de ScienceQA.
- Respuesta conversacional con plantilla de chat incluida (chat_template.json).
- Atencion dispersa mediante RoutingAttention en 18 capas, con seis capas cuadraticas de anclaje.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en atencion dispersa: usar el checkpoint como punto de partida reproducible para comparar RoutingAttention frente a atencion cuadratica en un VLM de 0,5 B, midiendo accuracy y perplejidad en ScienceQA.
- Estudio de destilacion de conocimiento: analizar la brecha entre profesor (63,75 % de accuracy) y estudiante (31,25 %) para disenar mejores estrategias de KD en modelos pequenos.
- Prototipado de empaquetado delta: emplear el formato attention_only_fp16 y surgical_manifest.json como referencia para distribuir actualizaciones quirurgicas de bajo peso (53,12 MB frente a 1,66 GB).
- Validacion de pipelines NeuralOps: probar la API load_surgeried_model y el flujo de reconstruccion del modelo base mas delta en entornos de investigacion.
- Docencia y divulgacion: ejemplo practico de cirugia de atencion en un VLM pequeno que cabe en una RTX 3090 con 14,6 GB de pico de VRAM durante el entrenamiento.
- Evaluacion comparativa de operadores sparse: integrar el checkpoint en un banco de pruebas junto a otros operadores del registro NeuralOps para medir el impacto de cada uno en tareas visuales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validacion:

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 31,25 | 31,25 | +0,00 |
| Perplejidad | 2,45 | 13,20 | 3,24 | -9,96 |

La destilacion reduce la perplejidad de 13,20 a 3,24, pero no mejora la accuracy respecto al estado zero-shot en este subconjunto. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,5 B y el artefacto delta pesa 53,12 MB, por lo que la inferencia completa cabe holgadamente en GPUs consumer.
- Entrenamiento documentado: NVIDIA GeForce RTX 3090 (24 GB) con pico de 14.613 MB de VRAM.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB para inferencia del modelo base reconstruido; RTX 3090 o superior para replicar el entrenamiento.
- Cabe en GPU consumer: si, incluidas RTX 3060/4060 en cuantizacion o FP16 del modelo base de 0,5 B.
- Opciones de despliegue: la model card solo documenta la API neuralops.hub.load_surgeried_model; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato de telemetria es el tiempo de entrenamiento (120,1 s para 285 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-routing-attention-scienceqa | 0,5 B (base) + delta de 53,12 MB | No disponible | 31,25 % accuracy, PPL 3,24 (validacion, subconjunto con imagen) | MIT | Hugging Face (55 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5 B | No disponible | 63,75 % accuracy, PPL 2,45 (segun la model card) | No disponible en esta ficha | Hugging Face |
| Otros VLM de ~0,5 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de alternativas equivalentes.

## Limitaciones y advertencias

- Accuracy de 31,25 % en ScienceQA, muy por debajo del profesor (63,75 %); no es adecuado para tareas visuales de produccion.
- El checkpoint no es autocontenido: requiere cargar llava-hf/llava-interleave-qwen-0.5b-hf y aplicar los pesos delta mediante NeuralOps.
- Solo soporta ingles.
- La longitud de contexto no esta documentada.
- Los resultados de benchmarks estan marcados como no verificados (verified: false).
- La libreria neuralops no es estandar; la integracion con ecosistemas como transformers, vLLM o llama.cpp no esta documentada.
- El uso comercial esta permitido por la licencia MIT, pero la madurez experimental del artefacto desaconseja su despliegue en produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un modelo de 0,5 B con accuracy baja, es previsible un rendimiento pobre fuera del dominio ScienceQA.
- Sesgos conocidos no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-routing-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de RoutingAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/routing_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
