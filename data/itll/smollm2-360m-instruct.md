# ITLL/SmolLM2-360M-Instruct

## Resumen

SmolLM2-360M-Instruct es la variante instruida del modelo de lenguaje compacto de 360 millones de parametros de la familia SmolLM2, desarrollada originalmente por Hugging Face (HuggingFaceTB) y redistribuida en este repositorio por el usuario ITLL. Esta disenado para ejecutarse en dispositivos con recursos muy limitados, incluidos navegadores mediante Transformers.js y CPUs sin GPU dedicada, resolviendo tareas de generacion de texto conversacional, reescritura, resumen y respuesta a instrucciones en entornos de borde.

El modelo parte del checkpoint base SmolLM2-360M (361.821.120 parametros) y se ha ajustado mediante supervised fine-tuning (SFT) seguido de Direct Preference Optimization (DPO) sobre UltraFeedback. Su relevancia actual radica en que ofrece un equilibrio entre calidad de seguimiento de instrucciones (41,0 en IFEval, por delante de Qwen2.5-0.5B-Instruct con 31,6) y un tamano lo bastante reducido como para desplegarse en hardware de consumo, telefonos o incluso en el navegador.

La arquitectura es un transformer decoder-only de tipo Llama, con pesos en safetensors y exportaciones ONNX, licencia Apache 2.0 y soporte exclusivo de ingles. El repositorio ocupa 4,7 GB por incluir multiples formatos de pesos y artefactos de entrenamiento (TensorBoard).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 361.821.120 (aproximadamente 360M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existen exportaciones ONNX y ponderaciones en safetensors; el repo base incluye variantes cuantizadas segun los tags) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX (y compatible con Transformers.js) |

## Arquitectura y entrenamiento

SmolLM2-360M-Instruct es un transformer decoder-only denso de 360 millones de parametros, sucesor de SmolLM1. El modelo base se preentreno sobre 4 billones (4 trillion) de tokens procedentes de una combinacion diversa de datasets: FineWeb-Edu, DCLM, The Stack y nuevos datasets filtrados curados por Hugging Face. La version instruct se obtuvo mediante SFT con una mezcla de datasets publicos y propios (smol-smoltalk), seguida de DPO sobre UltraFeedback. El modelo instruct soporta tareas como reescritura de texto, resumen y function calling (esta ultima documentada especificamente para la variante de 1.7B, no para la de 360M).

Como innovaciones destacables, la familia SmolLM2 introduce mejoras significativas frente a SmolLM1 en seguimiento de instrucciones, conocimiento y razonamiento, manteniendo un perfil de consumo apto para ejecucion on-device. El codigo de preentrenamiento, postentrenamiento, evaluacion e inferencia local esta disponible en el repositorio oficial de Hugging Face (github.com/huggingface/smollm), y las recetas de ajuste en el alignment-handbook. Las evaluaciones se realizaron con lighteval en modo zero-shot salvo indicacion contraria.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Seguimiento de instrucciones (IFEval promedio de 41,0 en la version 360M-Instruct).
- Reescritura de texto y resumen, gracias a los datasets de Argilla empleados en el ajuste.
- Razonamiento basico y respuesta a preguntas de sentido comun y conocimiento general (MMLU cloze 32,8; ARC 43,7; HellaSwag 52,1).
- Soporte de function calling documentado para la variante de 1.7B; no confirmado para la de 360M en la informacion disponible.
- Ejecucion en navegador mediante Transformers.js (pipeline de text-generation).
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- Capacidades multilingues: limitadas al ingles; el modelo "principalmente entiende y genera contenido en ingles" segun su model card.

## Casos de uso

- Asistentes conversacionales en el navegador: el modelo puede ejecutarse integramente en cliente con Transformers.js y ONNX, gestionando turnos de conversacion simples sin enviar datos a un servidor, lo que reduce latencia y preserva la privacidad.
- Clasificacion y enrutado de tickets de soporte: con 360M de parametros y respuesta rapida en CPU, es adecuado para etiquetar y priorizar incidencias en pipelines de atencion al cliente en ingles.
- Generacion de resumenes de documentos cortos: su entrenamiento en tareas de resumen permite condensar correos, notas o articulos breves en entornos con restricciones de memoria.
- Reescritura y correccion de estilo: util para normalizar textos generados por usuarios (por ejemplo, descripciones de producto o comentarios) en aplicaciones web ligeras.
- Prototipado rapido de aplicaciones de IA generativa: sirve como modelo de referencia para validar pipelines de inferencia (vLLM, llama.cpp, Ollama, Transformers.js) antes de escalar a modelos mayores.
- Educacion y demostraciones on-device: permite mostrar conceptos de LLM, plantillas de chat y ajuste fino en portatiles modestos o Raspberry Pi, dado su reducido consumo de memoria.
- Filtrado y moderacion preliminar de contenido en ingles: tareas de clasificacion textual de baja complejidad donde no se requiere razonamiento profundo.

## Benchmarks y rendimiento

Resultados del modelo base preentrenado (zero-shot salvo indicacion):

| Metrica | SmolLM2-360M | Qwen2.5-0.5B | SmolLM-360M |
|---|---:|---:|---:|
| HellaSwag | 54,5 | 51,2 | 51,8 |
| ARC (promedio) | 53,0 | 45,4 | 50,1 |
| PIQA | 71,7 | 69,9 | 71,6 |
| MMLU (cloze) | 35,8 | 33,7 | 34,4 |
| CommonsenseQA | 38,0 | 31,6 | 35,3 |
| TriviaQA | 16,9 | 4,3 | 9,1 |
| Winogrande | 52,5 | 54,1 | 52,8 |
| OpenBookQA | 37,4 | 37,4 | 37,2 |
| GSM8K (5-shot) | 3,2 | 33,4 | 1,6 |

Resultados del modelo instruct:

| Metrica | SmolLM2-360M-Instruct | Qwen2.5-0.5B-Instruct | SmolLM-360M-Instruct |
|---|---:|---:|---:|
| IFEval (promedio prompt/inst) | 41,0 | 31,6 | 19,8 |
| MT-Bench | 3,66 | 4,16 | 3,37 |
| HellaSwag | 52,1 | 48,0 | 47,9 |
| ARC (promedio) | 43,7 | 37,3 | 38,8 |
| PIQA | 70,8 | 67,2 | 69,4 |
| MMLU (cloze) | 32,8 | 31,7 | 30,6 |
| BBH (3-shot) | 27,3 | 30,7 | 24,4 |
| GSM8K (5-shot) | 7,43 | 26,8 | 1,36 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en fp16/bf16 (unos 724 MB de pesos) segun el tamaño de 360M; en cuantizacion int8 cabe en torno a 400-500 MB, y en int4 alrededor de 250-350 MB (estimaciones basadas en el numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; adecuada para RTX 3060, RTX 4060, T4, L4 o incluso GPUs integradas. En A100/H100 no tiene sentido su uso por desaprovechamiento de capacidad, salvo pruebas masivas por lotes.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna; tambien corre en CPU (por ejemplo, `device="cpu"` en Transformers o via `trl chat --device cpu`) y en navegador mediante Transformers.js.
- Opciones de despliegue: Transformers (PyTorch), Transformers.js (navegador/Node), text-generation-inference (tag presente en el repositorio), vLLM, llama.cpp y Ollama mediante conversion a GGUF (no se proporcionan pesos GGUF en este repositorio). Incluye artefactos ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | IFEval (instruct) | MT-Bench | GSM8K (5-shot, base) | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SmolLM2-360M-Instruct | 360M | No disponible | Apache 2.0 | 41,0 | 3,66 | 3,2 | Hugging Face, ONNX, Transformers.js |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | Ver licencia de Qwen (no disponible en esta ficha) | 31,6 | 4,16 | 33,4 | Hugging Face |
| SmolLM-360M-Instruct | 360M | No disponible | Apache 2.0 | 19,8 | 3,37 | 1,6 | Hugging Face |

## Limitaciones y advertencias

- Idiomas: el modelo esta entrenado principalmente en ingles; su rendimiento en castellano no esta documentado y previsiblemente sera limitado.
- Alucinacion: la model card advierte de que el contenido generado puede no ser factualmente preciso ni logicamente consistente.
- Sesgos: el modelo puede reproducir sesgos presentes en los datos de entrenamiento, segun la propia model card.
- Razonamiento matematico: el rendimiento en GSM8K es muy bajo (7,43 en instruct, 3,2 en base), por lo que no es adecuado para tareas aritmeticas complejas.
- Function calling: documentado para la version de 1.7B; no confirmado para la de 360M.
- Longitud de contexto: no disponible; debe verificarse antes de usar en conversaciones largas.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; revisar las condiciones del repositorio ITLL (0 descargas y 0 likes en el momento de la consulta, lo que sugiere un espejo sin validacion comunitaria).
- Repositorio de terceros: el alojamiento en ITLL no es el oficial de Hugging Face; en produccion se recomienda validar el checkpoint contra el repositorio original HuggingFaceTB/SmolLM2-360M-Instruct.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ITLL/SmolLM2-360M-Instruct
- Repositorio oficial del modelo: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Paper: https://arxiv.org/abs/2502.02737
- Repositorio de codigo: https://github.com/huggingface/smollm
- Alignment handbook (recetas de ajuste): https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset de function calling (Argilla): https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Libreria de evaluacion: https://github.com/huggingface/lighteval
- Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
