# Hooshaai/llava-qwen-0.5b-projection-factorized-attn-scienceqa

## Resumen

`llava-qwen-0.5b-projection-factorized-attn-scienceqa` es un checkpoint multimodal vision-language publicado por Hooshaai dentro del ecosistema NeuralOps, obtenido mediante cirugia de atencion sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`. El modelo sustituye la atencion cuadratica de 18 de las 24 capas del decoder Qwen2 por un operador de atencion lineal factorizada por SVD (`ProjectionFactorizedAttention`, familia `svd`), manteniendo 6 capas cuadraticas ancla en los indices [3, 7, 11, 15, 19, 23] bajo un esquema hibrido `hybrid_3_1`.

El objetivo es reducir la huella en disco y el coste computacional de la atencion en un VLM pequeno (decoder de 24 capas, dimension 1024, 16 cabezas, head_dim 64, con torre de vision SigLIP congelada y un proyector MLP de 2 capas) sin destruir la calidad tras destilacion. El artefacto serializado pesa 80,71 MB frente a los 1,66 GB del base en FP16, lo que supone un ahorro del 95,3 % (21,08x mas pequeno).

Su relevancia practica es acotada pero clara: sirve como referencia reproducible para investigar tecnicas de compresion de atencion en VLMs pequenos y para desplegar modelos de razonamiento visual STEM en hardware muy limitado. El checkpoint se evalua en el subconjunto con imagenes de ScienceQA (validacion), donde alcanza un 52,50 % de accuracy y una perplejidad de 2,64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas con atencion hibrida (18 capas `ProjectionFactorizedAttention` SVD + 6 capas cuadraticas ancla) |
| Parametros totales | no disponible (modelo base LLaVA-Qwen-0.5B; delta serializado de 426 tensores, 80,71 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP16 safetensors; el base admite cuantizacion estandar de Qwen2/LLaVA) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, `weights_format=attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM de tipo LLaVA con torre de vision SigLIP congelada, proyector MLP de dos capas y decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64). La cirugia NeuralOps sustituye la autoatencion de 18 de esas 24 capas por `ProjectionFactorizedAttention`, una atencion lineal factorizada mediante SVD, y deja intactas 6 capas cuadraticas ancla en los indices 3, 7, 11, 15, 19 y 23. Tambien se entrenan los layernorm del decoder. Quedan congelados y excluidos del artefacto la torre de vision (`vision_tower.*`, 27 capas), el proyector multimodal, los MLP del decoder y los embeddings.

El entrenamiento se realizo por destilacion de conocimiento usando la arquitectura de cache offline de representaciones de NeuralOps, con 0 MB de VRAM de profesor en GPU y serializacion determinista de pesos. Se ejecutaron 293 pasos de optimizacion (132 en etapa 1 y 161 en etapa 2) en 120,5 s sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 16.226 MB. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en concreto el subconjunto STEM con imagenes. El manifiesto de cirugia (`surgical_manifest.json`, schema `neuralops.surgery/v2`) registra 426 tensores guardados.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de ciencia y STEM con soporte de imagen, orientado al formato de ScienceQA.
- Conversacion multimodal de un turno o multiturno mediante plantilla de chat (`chat_template.json`).
- Respuesta a preguntas de opcion multiple con contexto visual.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Evaluacion de tecnicas de compresion de atencion: el checkpoint permite reproducir el pipeline de cirugia y destilacion sobre un VLM pequeno y medir el impacto en accuracy y perplejidad frente al base, con un artefacto de solo 80,71 MB.
- Despliegue en hardware muy restringido: al reducir el delta a 80,71 MB y usar atencion lineal en 18 de 24 capas, es adecuado para prototipos en GPUs de gama baja o entornos embebidos donde no cabe el base de 1,66 GB.
- Tutoria STEM automatizada en ingles: responde preguntas de ciencia con imagen asociada, util en cuadernos interactivos o demos educativas con preguntas de opcion multiple.
- Investigacion en atencion hibrida: las 6 capas cuadraticas ancla y las 18 factorizadas permiten estudiar el equilibrio entre coste y calidad en VLMs pequenos.
- Generacion de datasets sinteticos de razonamiento visual: puede producir explicaciones textuales sobre imagenes STEM para aumentar datos de entrenamiento de modelos mayores.
- Pruebas de regresion de pipelines NeuralOps: sirve como caso de prueba para validar carga de modelos con cirugia (`load_surgeried_model`), manifiestos y serializacion determinista en CI.
- Demostraciones de bajo coste en notebooks: el paquete completo ocupa 95,91 MB, lo que facilita incluirlo en entornos de investigacion con cuotas de almacenamiento ajustadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto STEM con imagenes, split de validacion:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 31,87 | 52,50 | +20,63 |
| Perplejidad | 2,45 | 583,14 | 2,64 | -580,50 |

Telemetria de entrenamiento: 293 pasos, 120,5 s, pico de 16.226 MB de VRAM en RTX 3090. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio un pico de 16.226 MB en RTX 3090. El base LLaVA-Qwen-0.5B en FP16 ocupa 1,66 GB de pesos, por lo que la inferencia cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 8 GB para el modelo completo en FP16; el delta de 80,71 MB por si solo no es autonomo y requiere cargar el base.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070 y RTX 4090; tambien en GPUs integradas con cuantizacion adicional del base.
- Opciones de despliegue: libreria `neuralops` (API `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-projection-factorized-attn-scienceqa` | base 0,5B; delta 80,71 MB | no disponible | 52,50 % accuracy (validacion, declarado por el autor) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75 % accuracy (validacion, segun el autor) | no disponible en la informacion | Hugging Face |
| Otros checkpoints NeuralOps de la Attention Zoo | no disponible | no disponible | no disponible | MIT (repositorio NeuralOps) | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- La accuracy final (52,50 %) queda 11,25 puntos por debajo del profesor (63,75 %), por lo que la compresion degrada la calidad de forma apreciable.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- Riesgo de alucinacion propio de un VLM de 0,5B: puede inventar hechos cientificos o malinterpretar imagenes complejas.
- El checkpoint es un delta quirurgico: no es autonomo y requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar.
- La libreria `neuralops` es poco comun; la integracion con ecosistemas estandar (vLLM, TGI, llama.cpp) no esta documentada.
- La licencia MIT del repositorio remite a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`; conviene revisar la licencia del modelo base antes de uso comercial.
- No hay datos sobre longitud de contexto, cuantizacion soportada ni latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-projection-factorized-attn-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/projection_factorized_attn.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
