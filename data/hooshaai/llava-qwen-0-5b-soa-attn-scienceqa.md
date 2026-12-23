# Hooshaai/llava-qwen-0.5b-soa-attn-scienceqa

## Resumen

`llava-qwen-0.5b-soa-attn-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). Se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas y 0,5B de parametros) y aplica una cirugia de atencion denominada SOAAttention (*Shared Orthogonal Attention*), que factoriza las proyecciones densas Q, K y V en pares de cuello de botella de bajo rango inicializados por SVD truncada.

El modelo no es un modelo base completo, sino un delta quirurgico: solo se modifican y serializan las capas de self-attention de 18 de las 24 capas del decodificador (esquema `hybrid_3_1`, dejando 6 capas ancla cuadraticas en los indices 3, 7, 11, 15, 19 y 23), junto con los layernorm del decodificador. La torre de vision, el proyector multimodal, los MLP y los embeddings permanecen congelados y excluidos del artefacto.

Es relevante porque demuestra un flujo de compresion y destilacion de conocimiento (knowledge distillation) sobre un VLM pequeno ejecutable en una unica GPU de consumo: el artefacto de pesos ocupa 92,35 MB frente a 1,66 GB del modelo base en FP16 (reduccion del 94,6 %, 18,42x mas pequeno), y se evalua en el subconjunto con imagenes de ScienceQA (validacion) con una precision del 40,62 % y una perplejidad de 3,01.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleave: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion SOA en 18/24 capas |
| Parametros totales | No disponible (modelo base de 0,5B; el artefacto publicado contiene solo el delta de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (formato de pesos del artefacto: `attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 92,35 MB) + `surgical_manifest.json` (schema `neuralops.surgery/v2`, 336 tensores guardados) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre visual SigLIP, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim de 64. La intervencion SOAAttention sustituye la atencion densa por una atencion ortogonal compartida con cuellos de botella latentes por proyeccion: las matrices Q, K y V se factorizan en pares de bajo rango inicializados mediante SVD truncada de los pesos preentrenados. La cirugia se aplica a 18 de las 24 capas bajo el esquema `hybrid_3_1`, manteniendo 6 capas ancla con atencion cuadratica en los indices 3, 7, 11, 15, 19 y 23. Solo se entrenan y guardan las self-attention modificadas y los layernorm del decodificador; el resto de componentes queda congelado.

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre `derek-thomas/ScienceQA`: 313 pasos de optimizacion en total (141 en la etapa 1 y 172 en la etapa 2), 120,5 segundos de duracion y un pico de 15.355 MB de VRAM en una NVIDIA GeForce RTX 3090 de 24 GB. El proceso parte de un estado zero-shot con precision del 31,87 % y perplejidad de 2.093,95, y tras la destilacion alcanza el 40,62 % de precision y una perplejidad de 3,01, frente a un profesor (teacher baseline) con 63,75 % y 2,45. La mejora atribuida a la destilacion es de +8,75 puntos de precision y una reduccion de perplejidad de 2.090,94.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de tipo STEM con imagenes (ScienceQA, subconjunto con imagenes, split de validacion).
- Respuesta a preguntas de opcion multiple con seleccion de letra de opcion.
- Conversacion multimodal con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imagenes mediante preprocesador SigLIP (`preprocessor_config.json`).
- Capacidad de tool calling / function calling: no documentada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision adicional, audio: no documentados.

## Casos de uso

- Evaluacion de tecnicas de cirugia de atencion: el checkpoint sirve como referencia reproducible para medir el impacto de SOAAttention frente al modelo base en una tarea VQA concreta, con metricas de precision y perplejidad ya publicadas.
- Investigacion en destilacion de conocimiento multimodal: permite reproducir el flujo de dos etapas (313 pasos, 120,5 s en RTX 3090) sobre ScienceQA y comparar curvas pre-KD y post-KD.
- Prototipado rapido de VLM en GPU de consumo: el delta de 92,35 MB se carga sobre el modelo base y cabe holgadamente en tarjetas de 24 GB como la RTX 3090 usada en el entrenamiento.
- Educacion STEM asistida por imagen: el modelo responde preguntas de ciencias con apoyo visual en ingles, adecuado para demos de tutoria sobre diagramas y figuras de ScienceQA.
- Benchmarking interno de compresion de modelos: util como punto de comparacion para medir el compromiso entre reduccion de tamano (18,42x) y perdida de precision frente al profesor (63,75 % vs 40,62 %).
- Validacion de integracion con el ecosistema NeuralOps: el checkpoint incluye manifiesto quirurgico y metadatos de configuracion que permiten auditar que tensores se modificaron y cuales quedaron congelados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto STEM con imagenes, split de validacion:

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 31,87 | 40,62 | +8,75 |
| Perplejidad | 2,45 | 2.093,95 | 3,01 | -2.090,94 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 15.355 MB en una RTX 3090 de 24 GB, y el delta de pesos ocupa 92,35 MB sobre un modelo base de 1,66 GB en FP16.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la hardware de entrenamiento documentada; por tamano del modelo base (0,5B), deberia caber en GPU de consumo con 8-16 GB, aunque no se documenta.
- Cabe en consumer GPU: si, segun el telemetria de entrenamiento en RTX 3090; no se especifican modelos menores.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-soa-attn-scienceqa` | 0,5B (base) con atencion SOA en 18/24 capas | No disponible | 40,62 % accuracy / 3,01 PPL en ScienceQA (validacion, subconjunto con imagenes) | MIT | Hugging Face (37 descargas, 0 likes) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Teacher baseline (no identificado en la informacion) | No disponible | No disponible | 63,75 % accuracy / 2,45 PPL en ScienceQA | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El checkpoint es un delta quirurgico, no un modelo completo: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto `surgical_manifest.json`; no funciona de forma autonoma con librerias estandar como transformers.
- La precision final (40,62 %) queda muy por debajo del teacher baseline (63,75 %), con una brecha de 23,13 puntos; el modelo no es adecuado para produccion en tareas STEM exigentes.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El entrenamiento se limito a ScienceQA con 313 pasos, por lo que el riesgo de sobreajuste al dominio y de alucinacion fuera de el es alto.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- La libreria requerida (`neuralops`) es especifica del proyecto y no se documenta compatibilidad con ecosistemas estandar de inferencia.
- No se documentan sesgos conocidos, longitud de contexto ni restricciones adicionales de la licencia MIT mas alla de las condiciones estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-soa-attn-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion SOAAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/soa_attn.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
