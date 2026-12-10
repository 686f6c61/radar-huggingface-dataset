# ITLL/SmolLM2-135M-Instruct

## Resumen

SmolLM2-135M-Instruct es la variante afinada para instrucciones del modelo compacto SmolLM2-135M, desarrollado por Hugging Face. Esta publicacion concreta corresponde al repositorio del usuario ITLL, que redistribuye los pesos del modelo base `HuggingFaceTB/SmolLM2-135M` en formato transformers, ONNX y safetensors, manteniendo la licencia Apache 2.0 original. El modelo resuelve el problema de disponer de un generador de texto conversacional extremadamente ligero (134,5 millones de parametros) capaz de ejecutarse en CPU, navegador o dispositivos de bajos recursos.

Forma parte de la familia SmolLM2, que incluye variantes de 135M, 360M y 1.7B parametros, disenadas para inferencia on-device. El modelo de 135M fue preentrenado sobre 2 billones de tokens y posteriormente afinado con SFT y DPO. Su relevancia actual radica en que permite desplegar asistentes conversacionales en entornos con restricciones severas de memoria, incluyendo ejecucion via Transformers.js en el navegador.

La arquitectura es un transformer decoder de 135M parametros con contexto extendido (la version base se evalua como SmolLM2-135M-8k, indicando ventana de 8k tokens). Esta orientado principalmente al ingles y su rendimiento en tareas complejas es limitado, por lo que debe entenderse como una herramienta asistencial y no como una fuente definitiva de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8k tokens (segun evaluacion del modelo base SmolLM2-135M-8k) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16 en origen; repo incluye ONNX y safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 135M parametros entrenado en precision bfloat16 sobre 64 GPU H100 usando el framework nanotron de Hugging Face. El preentrenamiento utilizo 2 billones de tokens procedentes de una combinacion diversa de datasets: FineWeb-Edu, DCLM, The Stack y nuevos datasets filtrados por el equipo. La version instruct se obtuvo mediante supervised fine-tuning (SFT) sobre una mezcla de datasets publicos y propios (smol-smoltalk), seguido de Direct Preference Optimization (DPO) usando UltraFeedback.

Como innovacion destacable, el modelo incorpora soporte para tareas como reescritura de texto, resumen y function calling (esta ultima capacidad se indica explicitamente para la variante de 1.7B, no para la de 135M). El repositorio de ITLL anade artefactos ONNX y compatibilidad con Transformers.js, lo que facilita su ejecucion en navegador y en entornos sin GPU.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de instrucciones basicas (IFEval promedio de 29,9 en la variante instruct).
- Reescritura de texto y resumen (capacidades indicadas en la model card para la familia instruct).
- Razonamiento de sentido comun limitado (HellaSwag 40,9; ARC 37,3; PIQA 66,3).
- Soporte de chat template mediante `apply_chat_template`.
- Ejecucion en navegador mediante Transformers.js.
- Integracion con TRL CLI para chat en terminal.
- Function calling: la model card lo menciona para la variante de 1.7B, no para 135M.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Asistentes conversacionales on-device: el modelo puede gestionar dialogos multi-turno en dispositivos con poca memoria (moviles, Raspberry Pi) gracias a sus 135M parametros y ventana de 8k tokens.
- Chat embebido en navegador: mediante Transformers.js y los pesos ONNX del repo, se puede ofrecer un asistente sin backend, con latencia baja y sin coste de servidor.
- Clasificacion y etiquetado de texto ligero: util para tareas de extraccion o categorizacion simple donde no se requiere razonamiento profundo.
- Generacion de respuestas en formularios o FAQs: adecuado para completar plantillas y respuestas cortas en ingles con bajo coste computacional.
- Prototipado rapido de pipelines de NLP: sirve como baseline para comparar con modelos mayores antes de escalar, dado su bajo requisito de VRAM.
- Educacion y demos: permite ilustrar conceptos de SFT y DPO en cursos o talleres ejecutando el modelo en CPU.
- Preprocesamiento en pipelines de datos: reescritura o resumen de fragmentos cortos en ingles antes de pasarlos a un modelo mayor.

## Benchmarks y rendimiento

Resultados del modelo instruct (zero-shot salvo indicacion), segun la model card:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (prompt/inst promedio) | 29,9 | 17,2 |
| MT-Bench | 19,8 | 16,8 |
| HellaSwag | 40,9 | 38,9 |
| ARC (promedio) | 37,3 | 33,9 |
| PIQA | 66,3 | 64,0 |
| MMLU (cloze) | 29,3 | 28,3 |
| BBH (3-shot) | 28,2 | 25,2 |
| GSM8K (5-shot) | 1,4 | 1,4 |

Resultados del modelo base preentrenado:

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42,1 | 41,2 |
| ARC (promedio) | 43,9 | 42,4 |
| PIQA | 68,4 | 68,4 |
| MMLU (cloze) | 31,5 | 30,2 |
| CommonsenseQA | 33,9 | 32,7 |
| TriviaQA | 4,1 | 4,3 |
| Winogrande | 51,3 | 51,3 |
| OpenBookQA | 34,6 | 34,0 |
| GSM8K (5-shot) | 1,4 | 1,0 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bfloat16 (135M parametros x 2 bytes ≈ 270 MB de pesos, mas overhead de activaciones y cache KV).
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y en CPU.
- Ejecutable en navegador via Transformers.js con los pesos ONNX del repo.
- Opciones de despliegue: transformers, TRL CLI, Transformers.js, text-generation-inference (segun tags), llama.cpp/Ollama mediante conversion a GGUF (no incluida en el repo pero factible por tamano), ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en tiempo real incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolLM2-135M-Instruct (este) | 135M | 8k | Apache 2.0 | IFEval 29,9; MT-Bench 19,8 |
| SmolLM-135M-Instruct (predecesor) | 135M | no disponible | Apache 2.0 | IFEval 17,2; MT-Bench 16,8 |
| SmolLM2-360M-Instruct | 360M | no disponible | Apache 2.0 | Mayor capacidad, mas recursos |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible | Apache 2.0 | Soporta function calling |

## Limitaciones y advertencias

- El modelo entiende y genera principalmente en ingles; no soporta castellano de forma fiable.
- Puede producir contenido inexacto, logicamente inconsistente o con sesgos presentes en los datos de entrenamiento.
- Rendimiento muy bajo en matematicas y razonamiento (GSM8K 1,4; BBH 28,2), no apto para tareas analiticas complejas.
- Riesgo de alucinacion elevado por su tamano reducido; debe usarse como herramienta asistencial.
- Function calling no confirmado para la variante de 135M (la model card lo atribuye a la de 1.7B).
- Este repositorio concreto (ITLL) tiene 0 descargas y 0 likes; conviene verificar integridad de pesos frente al repositorio oficial.
- Licencia Apache 2.0 permite uso comercial, pero sin garantias del autor.
- No apto para produccion en tareas criticas sin verificacion humana.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ITLL/SmolLM2-135M-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset function calling: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de finetuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Framework de entrenamiento: https://github.com/huggingface/nanotron/tree/main
- Herramienta de evaluacion: https://github.com/huggingface/lighteval
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
