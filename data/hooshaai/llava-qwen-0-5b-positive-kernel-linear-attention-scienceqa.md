# Hooshaai/llava-qwen-0.5b-positive-kernel-linear-attention-scienceqa

## Resumen

`llava-qwen-0.5b-positive-kernel-linear-attention-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por Hooshaai (bajo el ecosistema NeuralOps de tahamajs) que parte de `llava-hf/llava-interleave-qwen-0.5b-hf`. El modelo sustituye la atencion cuadratica por una atencion lineal de kernel positivo (`PositiveKernelLinearAttention`, mapa de caracteristicas ELU(x)+1) en 18 de las 24 capas del decodificador Qwen2, manteniendo 6 capas ancla cuadraticas, y aplica destilacion de conocimiento sobre ScienceQA.

Se trata de una pieza de investigacion orientada a "attention surgery": demostrar que es posible reducir la complejidad de atencion de O(N^2) a O(N) con un mapa de caracteristicas estrictamente positivo (que evita NaN por colapso del denominador) y serializar unicamente los tensores modificados. El artefacto en disco pesa 484,14 MB frente a los 1,66 GB del modelo base completo (-71,5%), lo que lo hace atractivo para experimentacion en GPU de consumo.

El modelo resuelve el problema de evaluar variantes de atencion lineal en un VLM pequeno (0,5B) con un coste de entrenamiento minimo (120 s en una RTX 3090). Su relevancia actual es metodologica: empaqueta deltas quirurgicos verificables y una metrica reproducible, aunque el rendimiento final iguala al baseline zero-shot (31,25% de accuracy), sin mejora tras la destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal de kernel positivo en 18/24 capas |
| Parametros totales | 0,5B (modelo base); checkpoint quirurgico con 678 tensores guardados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP16 safetensors) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, 484,14 MB) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

La arquitectura parte de LLaVA-Interleave con backbone Qwen 0.5B: torre SigLIP congelada, proyector multimodal de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La cirugia reemplaza la autoatencion en 18 de las 24 capas por `PositiveKernelLinearAttention` (track `hybrid_3_1`), que aplica un mapa de caracteristicas ELU(x)+1 a Q y K para hacerlas estrictamente positivas y permitir la reordenacion Q(K^T V), reduciendo la complejidad de O(N^2) a O(N). Las capas 3, 7, 11, 15, 19 y 23 se conservan como anclas cuadraticas; los MLP, embeddings y el proyector quedan congelados y excluidos del guardado.

El entrenamiento consistio en destilacion offline mediante la arquitectura de cache de representaciones de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM de profesor. Se realizaron 163 pasos de optimizacion (51 en etapa 1 y 112 en etapa 2) en 120,0 s, con un pico de VRAM de 14.338 MB. El dataset de evaluacion y ajuste es ScienceQA (`derek-thomas/ScienceQA`), subconjunto STEM con imagenes. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (image-text-to-text) en ingles.
- Razonamiento multimodal sobre imagenes de contenido cientifico y STEM (ScienceQA).
- Conversacion multi-turno mediante plantilla de chat incluida (`chat_template.json`).
- Atencion lineal en la mayoria de capas, con coste teorico O(N) en secuencias largas.
- Capacidades de tool calling, agentes, codigo o matematicas: no disponible en la informacion proporcionada.
- Modo thinking, audio o vision extendida: no disponible.

## Casos de uso

- Investigacion en atencion lineal: banco de pruebas para comparar `PositiveKernelLinearAttention` frente a atencion cuadratica en un VLM pequeno, con deltas quirurgicos aislados y verificables.
- Evaluacion academica de ScienceQA: reproduccion de la metrica de accuracy (31,25%) sobre el subconjunto STEM con imagenes para validar pipelines de evaluacion multimodal.
- Prototipado de VLMs en GPU de consumo: el artefacto de 484 MB cabe en tarjetas de 8-12 GB y permite iterar rapidamente sobre variantes de atencion.
- Educacion e investigacion sobre "attention surgery": analisis de que capas admiten sustitucion por atencion lineal sin degradar la representacion (anclas cuadraticas en capas 3, 7, 11, 15, 19 y 23).
- Destilacion con VRAM limitada: el flujo de cache offline de NeuralOps permite destilar con 0 MB de VRAM de profesor en una RTX 3090, replicable en entornos con recursos escasos.
- Integracion en pipelines de investigacion con `neuralops.hub.load_surgeried_model`: carga modular de pesos delta sobre el modelo base para experimentos reproducibles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagenes, validation) | 63,75 | 31,25 | 31,25 | +0,00 |
| Perplejidad (PPL) | 2,45 | no disponible | no disponible | no disponible |

La destilacion no produjo mejora medible en accuracy: el modelo quirurgico queda 32,5 puntos por debajo del profesor. Los datos de telemetria indican 163 pasos de optimizacion en 120 s con un pico de 14.338 MB de VRAM en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto quirurgico pesa 484,14 MB en FP16; con el modelo base completo (1,66 GB) y overhead de activaciones, la inferencia cabe holgadamente en GPU de 8 GB.
- GPU recomendadas: NVIDIA RTX 3090 (usada en el entrenamiento), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU consumer con 8 GB o mas es suficiente para inferencia.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 3070, RTX 4060 Ti 16 GB, RTX 4080 y RTX 4090.
- Opciones de despliegue: la libreria nativa es `neuralops` (`load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo (163 pasos) tardo 120,0 s en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/llava-qwen-0.5b-positive-kernel-linear-attention-scienceqa | 0,5B | no disponible | 31,25% (validation, subconjunto con imagenes) | MIT | Hugging Face, libreria neuralops |
| llava-hf/llava-interleave-qwen-0.5b-hf (teacher) | 0,5B | no disponible | 63,75% (declarado en la model card) | no disponible en la informacion | Hugging Face |
| Alternativas de 0,5B VLM con atencion lineal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento degradado: 31,25% de accuracy frente al 63,75% del profesor, sin mejora tras la destilacion; no es apto para tareas STEM en produccion sin reentrenamiento.
- Solo ingles: la model card declara unicamente `en`.
- Sesgos: no se documentan sesgos conocidos, pero el modelo hereda los del backbone Qwen2 y de ScienceQA.
- Riesgo de alucinacion: alto en un VLM de 0,5B con atencion lineal parcial; no se han publicado evaluaciones de fidelidad.
- Licencia MIT, pero el enlace de licencia apunta al repositorio NeuralOps; verificar compatibilidad con el modelo base antes de uso comercial.
- El checkpoint contiene solo los tensores modificados (18/24 capas de atencion y layernorms del decodificador); requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para inferencia completa.
- Metrica declarada como no verificada (`verified: false`) en el model-index.
- Libreria `neuralops` poco extendida; no hay soporte documentado en ecosistemas estandar (vLLM, llama.cpp).
- Longitud de contexto no disponible; el beneficio O(N) de la atencion lineal no se cuantifica con datos de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-positive-kernel-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `PositiveKernelLinearAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/positive_kernel_linear_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
