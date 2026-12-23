# Hooshaai/llava-qwen-0.5b-goldfinch-ahn-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-goldfinch-ahn-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario Hooshaai dentro del ecosistema NeuralOps. El modelo aplica una "cirugia de atencion" sobre el decoder de Qwen2: sustituye el mecanismo de atencion cuadratica en 18 de las 24 capas por el operador `goldfinch_ahn` (`GoldFinchAHNBlock`), una arquitectura hibrida de atencion de ventana deslizante con memoria recurrente con compuertas, de la familia SSM. Las seis capas restantes (indices 3, 7, 11, 15, 19 y 23) mantienen atencion cuadratica como anclas.

El checkpoint esta ajustado y evaluado sobre el subconjunto con imagenes de ScienceQA (validacion), una tarea de razonamiento visual STEM. Su interes practico es doble: por un lado, demuestra un flujo de destilacion de representaciones offline con solo 19,3 GB de VRAM pico en una RTX 3090; por otro, reduce el artefacto en disco a 219,73 MB frente a los 1,66 GB del modelo base FP16 (un 87,1 % menos), lo que facilita su distribucion e integracion en entornos con recursos limitados.

El modelo esta pensado para investigacion sobre eficiencia de atencion y destilacion, no como un VLM de proposito general: la precision reportada en ScienceQA es de 39,38 %, frente al 63,75 % del modelo profesor, y el ajuste posterior a la destilacion no aporta mejora medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con `GoldFinchAHNBlock` (hibrido atencion ventana deslizante + memoria recurrente con compuertas, familia SSM) y 6 capas ancla con atencion cuadratica |
| Parametros totales | No disponible (el modelo base se denomina 0.5B; el artefacto delta serializado pesa 219,73 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, pesos delta quirurgicos) + `surgical_manifest.json`, `config.json`, tokenizer BPE |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de vision SigLIP congelada, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La intervencion quirurgica (`hybrid_3_1`) reemplaza el modulo `self_attn` en 18 de las 24 capas por `GoldFinchAHNBlock`, que mezcla atencion de ventana deslizante (con `window_size` configurable; radio efectivo = `window_size // 2`) y memoria recurrente con compuertas por cabeza (`gate_init_bias` regula el balance atencion/memoria). Las capas 3, 7, 11, 15, 19 y 23 conservan atencion cuadratica completa como anclas. Permanecen congelados la torre de vision, el proyector multimodal, los MLP del decoder y los embeddings; solo se entrenan las capas modificadas y los layernorm del decoder.

El entrenamiento se realizo mediante destilacion de representaciones offline con la arquitectura de cache de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM dedicada al profesor. Se ejecutaron 231 pasos de optimizacion (70 en la etapa 1 y 161 en la etapa 2) en 120,1 segundos, con un pico de VRAM de 19.336 MB. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de ScienceQA. El resultado de la destilacion no mejora las metricas respecto al punto de partida sin ajuste: la precision se mantiene en 39,38 % y la perplejidad en 3,30 tanto antes como despues del ajuste.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales sobre contenido STEM (ScienceQA: ciencias, matematicas y contexto visual).
- Conversacion multimodal de un solo turno o multi-turno mediante plantilla de chat (`chat_template.json`).
- Razonamiento visual basico sobre diagramas y figuras del subconjunto con imagenes de ScienceQA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se documentan modo de pensamiento, audio ni video.

## Casos de uso

- Investigacion sobre eficiencia de atencion: el checkpoint permite comparar el operador `GoldFinchAHNBlock` frente a atencion cuadratica en un VLM real, midiendo precision y perplejidad en ScienceQA con un coste de almacenamiento de 219,73 MB.
- Destilacion de representaciones en hardware de consumo: sirve como referencia reproducible de un flujo de destilacion offline que cabe en una RTX 3090 con 24 GB y 0 MB de VRAM de profesor, util para replicar experimentos en laboratorios con presupuesto limitado.
- Prototipado de asistentes educativos STEM en ingles: el modelo responde preguntas con imagen sobre ciencias y matematicas, adecuado para demos de bajo coste donde no se requiere precision de estado del arte.
- Distribucion de checkpoints ligeros: el artefacto delta de 219,73 MB (frente a 1,66 GB del base FP16) facilita el despliegue en entornos con almacenamiento o ancho de banda restringidos, combinado con el manifiesto quirurgico para reconstruir la topologia.
- Evaluacion comparativa de tecnicas de cirugia de atencion: las seis capas ancla y las 18 capas hibridas permiten estudiar el impacto de la proporcion de capas SSM frente a capas cuadraticas en tareas visuales.
- Base para ajuste fino posterior en dominios STEM concretos: al estar bajo licencia MIT y conservar el tokenizer y el proyector del modelo original, puede reentrenarse sobre datasets especificos de fisica, quimica o biologia visual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 39,38 | 39,38 | +0,00 |
| Perplejidad (PPL) | 2,45 | 3,30 | 3,30 | +0,00 |

Dataset: ScienceQA, subconjunto con imagenes STEM, split de validacion (`derek-thomas/ScienceQA`). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el entrenamiento consumio 19.336 MB pico en una RTX 3090 de 24 GB; el modelo base completo ocupa 1,66 GB en FP16 y el artefacto delta pesa 219,73 MB.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la GPU usada en el entrenamiento; no se documentan otras.
- Cabe en GPU de consumo: si, segun la telemetria de entrenamiento en RTX 3090; no se confirma para GPUs de menor VRAM.
- Opciones de despliegue: la model card muestra el uso de `neuralops.hub.load_surgeried_model` con la libreria `neuralops`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-goldfinch-ahn-scienceqa` | No disponible (base 0.5B) | No disponible | 39,38 % precision, PPL 3,30 (validacion, subconjunto con imagenes) | MIT | Hugging Face, 32 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | 0.5B | No disponible | 63,75 % precision, PPL 2,45 (segun el autor) | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de precision notable: 39,38 % frente al 63,75 % del modelo base, una perdida de 24,37 puntos porcentuales tras la cirugia de atencion.
- El ajuste por destilacion no aporta mejora: los deltas de precision y perplejidad son exactamente 0,00, lo que sugiere que el ajuste no corrige la degradacion introducida por la sustitucion de capas.
- Solo ingles: no hay soporte multilingue documentado.
- Dominio restringido: evaluado unicamente en el subconjunto con imagenes de ScienceQA; el rendimiento en otras tareas visuales es desconocido.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad ni de tasas de alucinacion; en un VLM de 0.5B con precision reducida el riesgo es relevante para produccion.
- Licencia MIT: permite uso comercial, pero el modelo base y sus componentes pueden tener condiciones adicionales no detalladas en esta ficha.
- Dependencia de la libreria `neuralops`: el checkpoint es un artefacto delta quirurgico que requiere cargarse con el manifiesto y la herramienta especifica; no es un safetensors estandar de transformers.
- Uso en produccion no recomendado sin validacion adicional: el autor no declara verificacion independiente de las metricas (`verified: false`).
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-goldfinch-ahn-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/goldfinch_ahn.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
