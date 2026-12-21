# Hooshaai/llava-qwen-0.5b-compressed-mha-attention-scienceqa

## Resumen

llava-qwen-0.5b-compressed-mha-attention-scienceqa es un checkpoint multimodal de tipo vision-language derivado de llava-hf/llava-interleave-qwen-0.5b-hf, publicado por el autor Hooshaai dentro del ecosistema NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una cirugia de atencion (attention surgery) que aplica compresion mediante SVD truncado conjunto sobre las matrices de atencion multi-cabeza de 18 de las 24 capas del decodificador Qwen2, combinada con destilacion de conocimiento sobre el conjunto de datos ScienceQA.

El interes practico del checkpoint reside en su huella en disco: el artefacto de pesos ocupa 93,66 MB frente a los 1,66 GB del modelo base en FP16, lo que supone una reduccion del 94,5 %. El coste de esa compresion es una caida notable de precision en la tarea objetivo, que pasa del 63,75 % del profesor a un 31,87 % tras la destilacion. Es, por tanto, un modelo de investigacion orientado a estudiar tecnicas de compresion de atencion y no una alternativa de produccion al modelo base.

La arquitectura subyacente es LLaVA interleaved con torre de vision SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension 1024 y 16 cabezas de atencion. El modelo esta etiquetado solo en ingles y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | No disponible de forma explicita; el modelo base es de aproximadamente 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del delta se serializan en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, delta quirurgico en FP16) |

## Arquitectura y entrenamiento

El modelo parte de llava-hf/llava-interleave-qwen-0.5b-hf, que combina una torre de vision SigLIP de 27 capas congelada, un proyector multimodal de dos capas MLP y un decodificador Qwen2 de 24 capas con dimension de modelo 1024, 16 cabezas y dimension de cabeza 64. Sobre esa base se aplica el operador compressed_mha_attention (CompressedDistilBertAttention, familia svd), que comprime las matrices de atencion multi-cabeza mediante SVD truncado conjunto en 18 de las 24 capas del decodificador, siguiendo un esquema hybrid_3_1. Las 6 capas ancla cuadraticas [3, 7, 11, 15, 19, 23] se mantienen intactas, junto con la torre de vision, el proyector, los MLP y los embeddings.

El entrenamiento se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 de 24 GB, con 168 pasos de optimizacion (58 en la etapa 1 y 110 en la etapa 2) durante 120,5 segundos y un pico de VRAM de 17.038 MB. El conjunto de evaluacion y ajuste es ScienceQA, en su subconjunto de preguntas STEM con imagen (split de validacion). Solo se guardan los componentes modificados: las self_attn de las 18 capas comprimidas y los layernorm del decodificador entrenados.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de pregunta-respuesta visual.
- Razonamiento visual de tipo STEM sobre preguntas de ScienceQA con apoyo de imagen.
- Conversacion multimodal basica, con plantilla de chat incluida (chat_template.json).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (thinking) ni capacidades de audio.

## Casos de uso

- Investigacion en compresion de atencion: el checkpoint sirve como referencia reproducible para medir el impacto de SVD truncado en capas de atencion de un VLM, comparando las metricas pre-KD (32,50 % de precision, PPL 3,90) y post-KD (31,87 %, PPL 3,10) frente al profesor (63,75 %, PPL 2,45).
- Experimentos de destilacion de conocimiento: la cache offline de representaciones permite reproducir el pipeline de destilacion en una unica GPU de 24 GB sin mantener el profesor en VRAM, lo que lo hace util para laboratorios con recursos limitados.
- Despliegue en entornos con restricciones severas de almacenamiento: el delta de 93,66 MB (frente a 1,66 GB del base) permite empaquetar el modelo en dispositivos embebidos o contenedores pequenos donde el modelo completo no cabe.
- Evaluacion de tecnicas de cirugia de atencion: el manifiesto quirurgico (surgical_manifest.json) documenta la topologia exacta de capas modificadas, lo que facilita auditar que componentes cambiaron y disenar variantes del esquema hybrid_3_1.
- Docencia y formacion: el modelo ilustra de forma concreta el compromiso entre tamano de artefacto y precision en un VLM, con telemetria completa de entrenamiento (pasos, tiempo, VRAM pico) publicada en el repositorio.
- Pruebas de integracion del ecosistema NeuralOps: la API load_surgeried_model permite cargar el checkpoint y validar el flujo de carga de modelos con pesos quirurgicos en pipelines propios.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) en ScienceQA (subconjunto STEM con imagen, validacion) | 63,75 | 32,50 | 31,87 | -0,63 |
| Perplejidad (PPL) | 2,45 | 3,90 | 3,10 | -0,80 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,5B en FP16 requiere del orden de 1-2 GB, y el delta comprimido reduce el peso de las capas de atencion modificadas.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 17.038 MB.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o superiores, aunque no hay datos oficiales de inferencia.
- Opciones de despliegue: la model card documenta la API load_surgeried_model del hub de NeuralOps; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-compressed-mha-attention-scienceqa | ~0,5B (base) | No disponible | 31,87 % precision, PPL 3,10 (validacion, subconjunto con imagen) | MIT | Hugging Face, libreria neuralops |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | ~0,5B | No disponible | 63,75 % precision, PPL 2,45 (segun el autor) | No disponible en la informacion proporcionada | Hugging Face |
| Otras variantes del Attention Surgery Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (repositorio NeuralOps) | Hugging Face |

## Limitaciones y advertencias

- La precision en ScienceQA cae del 63,75 % del profesor al 31,87 %, aproximadamente la mitad; el modelo no es adecuado para tareas de razonamiento visual que requieran precision alta.
- El checkpoint contiene solo los pesos modificados (delta quirurgico de 93,66 MB); es necesario cargarlo junto con el modelo base llava-hf/llava-interleave-qwen-0.5b-hf mediante la API de NeuralOps, no como un modelo autonomo en formatos estandar.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines de produccion.
- Las metricas del model-index estan marcadas como no verificadas (verified: false); deben tratarse como resultados declarados por el autor.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo pequeno (0,5B) con compresion agresiva, es esperable una tendencia alta a respuestas incorrectas.
- La licencia MIT se aplica al repositorio NeuralOps; conviene verificar las condiciones del modelo base LLaVA-Qwen antes de uso comercial.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de destilacion mas alla de ScienceQA.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-compressed-mha-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_mha_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
