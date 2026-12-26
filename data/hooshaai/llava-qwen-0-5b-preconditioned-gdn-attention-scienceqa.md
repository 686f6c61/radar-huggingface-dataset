# Hooshaai/llava-qwen-0.5b-preconditioned-gdn-attention-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-preconditioned-gdn-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro de su proyecto NeuralOps ("Multimodal Attention Surgery Zoo"). No es un modelo entrenado desde cero, sino una cirugia de atencion sobre el checkpoint base: se sustituye la atencion cuadratica de 18 de las 24 capas del decodificador Qwen2 por un operador lineal/gated denominado `PreconditionedGDNAttention`, manteniendo congelados el vision tower SigLIP, el proyector MLP y seis capas ancla.

El modelo resuelve una pregunta de investigacion muy concreta: cuanto rendimiento se pierde (y cuanto se recupera con destilacion) al reemplazar atencion estandar por atencion lineal precondicionada en un VLM pequeno de 0,5B de parametros, evaluado sobre el subconjunto con imagen de ScienceQA en validacion. Es relevante ahora porque los operadores de atencion lineal y las arquitecturas hibridas son una linea activa de trabajo para reducir el coste cuadratico del contexto en modelos multimodales, y este repositorio publica artefactos de solo 145,39 MB (frente a 1,66 GB del base en FP16) junto con manifiestos de cirugia reproducibles.

El alcance es deliberadamente acotado: entrenamiento de destilacion corto (114 pasos, 120,9 s en una RTX 3090), un unico dataset, un unico idioma (ingles) y resultados modestos (41,25 % de accuracy frente al 63,75 % del profesor). Debe tratarse como un artefacto de investigacion sobre cirugia de atencion, no como un VLM listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas sustituidas por `PreconditionedGDNAttention` (esquema hibrido 3:1, con capas cuadraticas ancla en [3, 7, 11, 15, 19, 23]) |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el artefacto publicado pesa 145,39 MB en FP16 (solo delta de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en FP16, formato `attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 152.455.624 bytes) + `surgical_manifest.json` (schema `neuralops.surgery/v2`, 264 tensores guardados); requiere el checkpoint base para reconstruir el modelo completo |

## Arquitectura y entrenamiento

La base es `llava-hf/llava-interleave-qwen-0.5b-hf`: un tower de vision SigLIP congelado de 27 capas, un proyector de 2 capas MLP y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. Sobre esa base se aplica una "cirugia de atencion" que reemplaza el `self_attn` de 18 de las 24 capas por `PreconditionedGDNAttention`, un operador de la familia gated DeltaNet con precondicionamiento de curvatura: aplica un precondicionador `P_t = (diag(s_t) + lambda * I)^{-1/2}` a la clave antes de la actualizacion recursiva del estado, alineado con el "Whitened Covariance Preconditioner" de NeuralOps. Se conservan ademas los layernorms del decodificador entrenados, mientras que el vision tower, el proyector, las 6 capas cuadraticas ancla, los MLP y los embeddings quedan congelados.

El entrenamiento consistio en destilacion de conocimiento en linea offline con cache de representaciones (arquitectura de caching de NeuralOps, seccion 21.1), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM para el profesor. Se realizaron 114 pasos de optimizacion en dos etapas (40 + 74) durante 120,9 segundos, con un pico de VRAM de 14.849 MB. No se especifica el numero de tokens vistos, la composicion del dataset de destilacion mas alla de ScienceQA ni si hubo RLHF o DPO; por las caracteristicas del procedimiento, se trata de ajuste supervisado por destilacion, no de alineamiento preferente.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de tipo STEM: el modelo se evalua en el subconjunto con imagen de ScienceQA.
- Responder preguntas de opcion multiple con contexto visual (formato ScienceQA: pregunta, contexto, opciones y posible imagen).
- Conversacion multi-turno basica, segun el `chat_template.json` incluido.
- Capacidad multilingue: no disponible; solo ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay evidencia de entrenamiento especifico.
- Capacidades especiales: no se documenta modo de razonamiento explicito ni etiquetas think; si se declara el operador gated de atencion lineal como innovacion tecnica.

## Casos de uso

- Investigacion en atencion lineal para VLMs: usar el checkpoint como punto de comparacion reproducible (con `surgical_manifest.json` y `training_metrics.json`) para medir el coste en accuracy de sustituir atencion cuadratica por `PreconditionedGDNAttention` en un decodificador de 0,5B.
- Destilacion de modelos pequenos en hardware de consumo: el procedimiento documentado cabe en una RTX 3090 con 14,8 GB de pico de VRAM, por lo que sirve como receta para experimentos de cirugia de atencion en entornos academicos o de laboratorio con una sola GPU.
- Prototipado de asistentes sobre material educativo STEM: para preguntas de opcion multiple con apoyo de diagramas, el checkpoint alcanza 41,25 % de accuracy en ScienceQA, suficiente para validar una tuberia de evaluacion end-to-end antes de sustituir el modelo por uno de mayor calidad.
- Auditoria de artefactos de cirugia de pesos: el repositorio incluye manifiesto de prefijos modificados y conteo de tensores (264), util para construir un pipeline de verificacion de integridad y trazabilidad de checkpoints derivados.
- Benchmark interno de operadores de atencion: integrar el operador `preconditioned_gdn_attention` en un banco de pruebas propio (comparando capas hibridas 3:1 frente a atencion cuadratica completa) para decidir si conviene adoptarlo en un modelo propio.
- Docencia y divulgacion: material didactico para explicar cirugia de atencion, destilacion con cache offline de representaciones y evaluacion de VLMs, con un artefacto pequeno (145,39 MB) y una model card con telemetria completa de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados por un tercero). Evaluacion sobre ScienceQA, subconjunto con imagen, split de validacion (`derek-thomas/ScienceQA`):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 32,50 | **41,25** | +8,75 |
| Perplexity (PPL) | 2,45 | 3,56 | **2,70** | -0,86 |

Lectura: la cirugia de atencion por si sola hunde el rendimiento del 63,75 % al 32,50 % en accuracy, y la destilacion de 114 pasos recupera 8,75 puntos, quedando 22,5 puntos por debajo del profesor. La perplejidad final (2,70) es superior a la del profesor (2,45) por 0,25 puntos.

## Requisitos de hardware

- El entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 14.849 MB de VRAM, 0 MB de VRAM para el profesor (cache offline de representaciones).
- Inferencia: no disponible de forma explicita. Como referencia de escala, el modelo base LLaVA-Qwen-0.5B en FP16 pesa unos 1,66 GB, mientras que el artefacto de cirugia publicado (solo pesos de atencion) ocupa 145,39 MB; la inferencia completa requiere reconstruir el modelo sobre el checkpoint base, por lo que el requisito de VRAM vendra dominado por el base (del orden de unos pocos GB en FP16, mas la cache de imagenes del tower SigLIP).
- Cabe en GPU de consumo: el procedimiento de entrenamiento cabe en una RTX 3090; la inferencia de un VLM de 0,5B deberia caber comodamente en GPUs de 8-16 GB (dato estimado, no publicado por el autor).
- Opciones de despliegue: la libreria declarada es `neuralops`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF. La integracion en transformers no esta declarada en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se publica el tiempo de entrenamiento (120,9 s para 114 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, subconjunto con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/llava-qwen-0.5b-preconditioned-gdn-attention-scienceqa | Base 0,5B, delta de atencion de 145,39 MB | No disponible | 41,25 % accuracy, 2,70 PPL (declarado por el autor) | MIT | Hugging Face (`Hooshaai`) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5B | No disponible | 63,75 % accuracy, 2,45 PPL (segun la model card) | No disponible en esta ficha | Hugging Face (`llava-hf`) |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El rendimiento final (41,25 % de accuracy) queda 22,5 puntos porcentuales por debajo del modelo profesor; no es adecuado para tareas donde se espere fiabilidad cercana al base.
- El checkpoint no es autocontenido: pesa 145,39 MB porque solo guarda los pesos de atencion modificados; es necesario el checkpoint base `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria `neuralops` para reconstruirlo y ejecutarlo.
- Entrenamiento muy corto (114 pasos, 120,9 s) y con un unico dataset (ScienceQA), lo que limita la generalizacion fuera del dominio STEM escolar.
- Solo ingles.
- La evaluacion es de un subconjunto de validacion de ScienceQA y los resultados estan marcados como `verified: false`; no hay evaluacion independiente ni comparativa con otros operadores de atencion.
- Riesgo de alucinacion: propio de un modelo de 0,5B con ajuste breve; no hay datos especificos de tasas de alucinacion.
- Licencia MIT, por lo que el uso comercial esta permitido segun los terminos publicados; el `license_link` apunta a la licencia del repositorio NeuralOps. Verificar la licencia del modelo base y del vision tower SigLIP antes de uso comercial.
- La model card no documenta longitudes de contexto, temperaturas recomendadas, sesgos demograficos conocidos ni comportamiento en produccion; no hay evidencia de soporte de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-preconditioned-gdn-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps (libreria y licencia): https://github.com/tahamajs/NeuralOps
- Implementacion del operador `preconditioned_gdn_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (`derek-thomas/ScienceQA`): https://huggingface.co/datasets/derek-thomas/ScienceQA
