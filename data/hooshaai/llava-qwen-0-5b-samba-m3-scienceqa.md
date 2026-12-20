# Hooshaai/llava-qwen-0.5b-samba-m3-scienceqa

## Resumen

llava-qwen-0.5b-samba-m3-scienceqa es un checkpoint multimodal de tipo vision-language derivado de llava-hf/llava-interleave-qwen-0.5b-hf mediante la tecnica de "attention surgery" del proyecto NeuralOps. El autor, Hooshaai, sustituye 18 de las 24 capas de atencion cuadratica del decodificador Qwen2 (D=1024, H=16, head_dim=64) por bloques híbridos SAMBA-M3, que combinan atencion local de ventana deslizante con un componente SSM tipo Mamba espectral, manteniendo 6 capas de atencion cuadratica como anclas. El resultado es un artefacto de 296,34 MB en safetensors FP16, un 82,6 % mas pequeno que el modelo base completo (1,66 GB).

El modelo se ha ajustado por destilacion de conocimiento sobre el subconjunto de ScienceQA con imagenes (split de validacion), orientado a razonamiento visual de tipo STEM. Declara una precision del 56,88 % y una perplejidad de 2,54, frente a un 33,75 % y 3,23 en el estado previo a la destilacion, y un 63,75 % del profesor original. Su relevancia radica en demostrar que se puede reducir drasticamente el coste de atencion en un VLM de 0,5B mediante cirugia arquitectonica y destilacion, con un entrenamiento de solo 91 pasos y 120,7 segundos en una RTX 3090.

Es un modelo experimental de investigacion, no un VLM de proposito general: el repositorio solo incluye los pesos modificados de atencion y los layernorms entrenados, no el tower de vision ni el proyector ni los MLP, que deben tomarse del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido: SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con 18 capas sustituidas por SAMBAM3Block (atencion local de ventana deslizante + SSM Mamba espectral) y 6 capas de atencion cuadratica ancla |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el artefacto guarda 660 tensores (296,34 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, formato attention_only_fp16) |

## Arquitectura y entrenamiento

La arquitectura parte de LLaVA-Interleave-Qwen-0.5B: un tower de vision SigLIP congelado de 27 capas, un proyector multimodal MLP de 2 capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La cirugia reemplaza la self_attn de 18 de las 24 capas (esquema hybrid_3_1) por SAMBAM3Block, un operador de la familia SSM que mezcla atencion local de ventana deslizante con un SSM tipo Mamba espectral. Las capas [3, 7, 11, 15, 19, 23] se conservan como anclas cuadraticas. Quedan congelados el vision_tower, el multi_modal_projector, los MLP del decodificador y los embeddings; solo se guardan las 18 self_attn modificadas y los layernorms entrenados.

El ajuste se realiza por destilacion de conocimiento desde el modelo base (profesor) sobre ScienceQA, subconjunto con imagenes del split de validacion. El entrenamiento consta de 91 pasos en dos etapas (31 + 60), con una duracion total de 120,7 segundos y un pico de VRAM de 15.121 MB en una NVIDIA GeForce RTX 3090 de 24 GB. El manifiesto surgical_manifest.json (schema neuralops.surgery/v2) registra 660 tensores guardados con formato attention_only_fp16.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de pregunta-respuesta visual.
- Razonamiento visual sobre figuras STEM: el ajuste se ha hecho especificamente sobre ScienceQA con imagenes.
- Respuesta a preguntas de opcion multiple con formato de letra de opcion.
- Conversacion multi-turno segun el pipeline declarado (conversational), aunque el ajuste se centra en QA de un turno.
- Formato de chat mediante chat_template.json incluido en el repositorio.
- No hay evidencia de soporte de tool calling, function calling ni uso como agente multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se declaran capacidades de audio ni de thinking mode.

## Casos de uso

- Evaluacion de tecnicas de cirugia de atencion: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por bloques SSM en un VLM de 0,5B, con metricas pre y post destilacion publicadas.
- Investigacion en destilacion de conocimiento multimodal: permite estudiar como recuperar precision (de 33,75 % a 56,88 %) en un modelo comprimido con solo 91 pasos de entrenamiento, usando ScienceQA como banco de pruebas.
- Clasificacion y QA visual de material educativo STEM: el modelo responde preguntas sobre figuras de ciencias y matematicas con opciones de respuesta, adecuado para prototipos de tutoria automatica en ingles.
- Prototipado de VLMs de bajo coste en GPU consumer: con 296,34 MB de pesos de atencion y un entrenamiento de 120,7 s en RTX 3090, es util para experimentar en entornos con recursos limitados.
- Base para experimentos de compresion de modelos: el manifiesto quirurgico y el desglose de componentes modificados permiten extender la cirugia a otros operadores del zoo (attention-zoo) y comparar configuraciones.
- Benchmark interno de razonamiento visual: la pareja accuracy/perplexity sobre el subconjunto con imagenes de ScienceQA sirve como metrica rapida de regresion al modificar el modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Profesor (base) | Pre-destilacion (zero-shot) | Post-destilacion (final) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 33,75 | 56,88 | +23,13 |
| Perplejidad en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 3,23 | 2,54 | -0,69 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto de pesos de atencion ocupa 296,34 MB en FP16; el modelo completo requiere ademas el vision tower SigLIP, el proyector, los MLP y los embeddings del modelo base de 1,66 GB, por lo que el total en FP16 ronda el orden de 1,5-2 GB de pesos, mas overhead de activaciones.
- GPU recomendadas: el autor entreno en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 15.121 MB, pero ese consumo corresponde al entrenamiento, no a la inferencia.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 4-8 GB de VRAM para inferencia en FP16, aunque no se publican mediciones.
- Opciones de despliegue: el ejemplo oficial usa la libreria neuralops (neuralops.hub.load_surgeried_model). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-samba-m3-scienceqa | 0,5B (base) | No disponible | 56,88 % accuracy en ScienceQA (subconjunto con imagenes) | MIT | Hugging Face, libreria neuralops |
| llava-hf/llava-interleave-qwen-0.5b-hf (modelo base/profesor) | 0,5B | No disponible | 63,75 % accuracy en el mismo subconjunto | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes Qwen-VL pequenas) | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base supera al checkpoint en 6,87 puntos de accuracy (63,75 % frente a 56,88 %), a cambio de un artefacto 5,74 veces menor (296,34 MB frente a 1,66 GB). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo experimental de investigacion: no esta pensado para produccion ni para tareas generales fuera de ScienceQA.
- El repositorio solo contiene los pesos modificados de atencion y los layernorms; es imprescindible cargar el resto de componentes desde llava-hf/llava-interleave-qwen-0.5b-hf. No es un checkpoint autonomo.
- Solo soporta ingles.
- Precision inferior al modelo base (56,88 % frente a 63,75 % en ScienceQA), con una perdida de 6,87 puntos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- Riesgo de alucinacion inherente a un VLM de 0,5B ajustado con 91 pasos de destilacion sobre un unico dataset; el dominio de generalizacion es limitado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia MIT, permisiva para uso comercial, pero el modelo base y el tower de vision tienen sus propias condiciones que deben revisarse.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con entradas largas.
- El despliegue depende de la libreria neuralops y de su API load_surgeried_model; no hay soporte documentado en ecosistemas estandar como vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-samba-m3-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion SAMBAM3Block: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/samba_m3.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (derek-thomas/ScienceQA): https://huggingface.co/datasets/derek-thomas/ScienceQA
