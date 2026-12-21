# Hooshaai/llava-qwen-0.5b-gla-attention-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-gla-attention-scienceqa` es un checkpoint experimental de visión-lenguaje derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro del proyecto NeuralOps ("Attention Surgery Zoo"). No es un modelo entrenado desde cero: es un ejercicio de cirugía de atención y destilación de conocimiento en el que se sustituyen 18 de las 24 capas del decodificador Qwen2 por capas de atención lineal Gated Linear Attention (GLA) con backend FLA, manteniendo congelados el tower de visión SigLIP, el proyector MLP y seis capas de atención cuadrática como anclas.

El objetivo del artefacto es evaluar el impacto de reemplazar atención cuadrática por atención lineal recurrente en un VLM pequeño (0,5B parámetros, dimensión oculta 1024, 16 cabezas de 64 dimensiones) sobre una tarea concreta: ScienceQA en su subconjunto de preguntas STEM con imagen. El resultado declarado por el autor es un accuracy del 31,25% en validación, frente al 63,75% del modelo profesor original, lo que sitúa el checkpoint como material de investigación sobre eficiencia de atención, no como modelo listo para producción.

Su relevancia actual es metodológica: demuestra un flujo de trabajo reproducible de "attention surgery" con destilación offline en una RTX 3090 (24 GB) y reduce el artefacto en disco a 144,80 MB de pesos delta en safetensors FP16, un 91,5% menos que el base completo de 1,66 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida VLM: tower de visión SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con 18/24 capas sustituidas por GLA (esquema `hybrid_3_1`) y 6 capas cuadráticas ancla en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base `llava-interleave-qwen-0.5b-hf` tiene aproximadamente 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (pesos delta quirúrgicos en FP16), más `surgical_manifest.json`, `config.json` y tokenizador BPE |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por un tower de visión SigLIP congelado, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas. La "cirugía" reemplaza la self-attention cuadrática en 18 de esas 24 capas por capas GLA (Gated Linear Attention) con backend FLA, cuya recurrencia se define como `S_t = exp(g_t) * S_{t-1} + (K_t / sqrt(d))^T @ V_t` y `O_t = Q_t @ S_t`, con `g_t = logsigmoid(gate_logits / tau) <= 0`. Se conservan como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23, siguiendo un patrón `hybrid_3_1`. Quedan congelados y excluidos del guardado el tower de visión, el proyector multimodal, los MLP del decodificador y los embeddings.

El ajuste se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM ocupada por el profesor en GPU, 144 pasos de optimización (49 en la etapa 1 y 95 en la etapa 2), 120,3 segundos de duración y un pico de VRAM de 16.310 MB. El resultado: el modelo pasa de 771,17 de perplejidad en zero-shot a 4,24 tras la destilación, pero el accuracy baja del 43,75% (pre-KD) al 31,25% (post-KD), frente al 63,75% del profesor.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales sobre contenido STEM (ScienceQA), con razonamiento de un solo paso.
- Formato conversacional con plantilla de chat (`chat_template.json` incluido).
- Atención lineal GLA en 18 de las 24 capas del decodificador, orientada a reducir el coste cuadrático de la atención en secuencias largas.
- Soporte multilingüe limitado al inglés.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión de vídeo, audio ni modo "thinking" (etiquetas think).

## Casos de uso

- Investigación sobre atención lineal en VLMs: el checkpoint permite comparar directamente el efecto de sustituir atención cuadrática por GLA en un decodificador Qwen2 de 0,5B, usando las seis capas ancla como control experimental.
- Reproducción de pipelines de "attention surgery": sirve como referencia para validar el flujo de NeuralOps (manifiesto quirúrgico, pesos delta, destilación con caché offline) en una GPU de consumo de 24 GB.
- Evaluación de destilación de conocimiento en modelos pequeños: los datos pre-KD (43,75% de accuracy, PPL 771,17) y post-KD (31,25%, PPL 4,24) permiten estudiar la divergencia entre reducción de perplejidad y degradación de accuracy.
- Prototipado de asistentes educativos STEM con imagen: puede usarse en demos internas de preguntas y respuestas sobre figuras científicas, asumiendo el bajo accuracy y limitándolo a entornos de prueba.
- Benchmarking de eficiencia de memoria y disco: el artefacto de 144,80 MB (frente a 1,66 GB del base) es útil para medir costes de carga y despliegue de pesos delta en entornos con almacenamiento restringido.
- Estudio de arquitecturas híbridas: el patrón `hybrid_3_1` con capas ancla cuadráticas sirve como caso de estudio para diseñar modelos con mezcla de atención lineal y cuadrática.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre ScienceQA, subconjunto STEM con imagen, split de validación:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 43,75 | 31,25 | -12,50 |
| Perplejidad (PPL) | 2,45 | 771,17 | 4,24 | -766,93 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 16.310 MB en una RTX 3090 de 24 GB con el profesor en caché offline. Para inferencia del modelo de 0,5B en FP16 se espera un consumo muy inferior, aunque el dato no está publicado.
- GPU recomendadas: RTX 3090 (24 GB) es la GPU usada por el autor para el ajuste; para inferencia cabe en GPUs de consumo con al menos 8 GB, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, si bien no se documenta VRAM de inferencia.
- Opciones de despliegue: la model card solo documenta carga mediante `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con esos motores no está confirmada.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (120,3 s para 144 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-gla-attention-scienceqa` | ~0,5B | No disponible | 31,25% accuracy, PPL 4,24 | MIT | Hugging Face (55 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75% accuracy, PPL 2,45 (según el autor) | No disponible en la información | Hugging Face |
| Otras alternativas VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Degradación de accuracy: el modelo pierde 12,50 puntos porcentuales respecto a su versión pre-KD (43,75% → 31,25%) y 32,50 puntos respecto al profesor (63,75%), por lo que no es adecuado para producción sin ajuste adicional.
- Divergencia perplejidad/accuracy: la perplejidad baja de 771,17 a 4,24 mientras el accuracy empeora, lo que indica que la destilación optimiza la distribución de tokens pero no la corrección de las respuestas.
- Métricas no verificadas: los resultados del model-index tienen `verified: false`; no han sido reproducidos de forma independiente.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar usos con secuencias largas.
- Licencia MIT: permite uso comercial, pero el modelo base `llava-interleave-qwen-0.5b-hf` tiene su propia licencia no detallada en la información disponible; conviene revisarla antes de un uso comercial.
- Dependencia de la librería `neuralops`: el checkpoint se distribuye como pesos delta con manifiesto quirúrgico, no como pesos completos estándar; cargarlo fuera del ecosistema NeuralOps puede requerir reconstruir el modelo base y aplicar el delta.
- Riesgo de alucinación: no evaluado en la información disponible; en un VLM de 0,5B con accuracy del 31% en una tarea cerrada, el riesgo en preguntas abiertas es alto.
- Sesgos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-gla-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación GLA: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/gla_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
