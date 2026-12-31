# IteraCompute/IteraCoder-2B-v6

## Resumen

IteraCoder-2B-v6 es un modelo de lenguaje de 2.274 millones de parametros desarrollado por IteraCompute, especializado en generacion de codigo, razonamiento y uso de herramientas. Se construye como un ajuste fino incremental de IteraCoder-2B-v5, que a su vez deriva de Qwen3.5-2B, aplicando una receta denominada `hard_swe_distill_rlvr` (SFT + ORPO + RLVR con GRPO en linea). El modelo conserva de forma identica a nivel de bits el codificador visual (`model.visual.*`) y la cabeza de decodificacion especulativa (`mtp.*`) del modelo base multimodal, por lo que mantiene capacidad image-text-to-text.

El modelo resuelve el problema de obtener un agente de codigo compacto que combine generacion correcta de codigo con llamadas a herramientas fiables y una gestion eficiente del modo de razonamiento. Su relevancia radica en que mejora a Qwen3.5-2B en HumanEval+ (+9,10 puntos porcentuales) y HumanEval (+11,60 pp) reduciendo drasticamente la longitud de las etiquetas think (-73,1% de tokens) y elevando la tasa de cierre correcto de dichas etiquetas del 57,9% al 95,7%.

Se distribuye con licencia Apache-2.0, pesos en safetensors y soporte para transformadores, vLLM y endpoints compatibles, lo que facilita su despliegue en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B, con codificador visual y cabeza MTP de decodificacion especulativa |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el ecosistema IteraCompute menciona NVFP4, OCP MXFP4 y FP8 (128x128) como herramientas propias, sin confirmar cuantizaciones publicadas para este modelo |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-2B (transformador multimodal con torre visual y cabeza de prediccion multi-token para decodificacion especulativa). Los tensores correspondientes al codificador visual (`model.visual.*`) y a la cabeza especulativa (`mtp.*`) se copian sin modificar desde IteraCoder-2B-v5, preservando las capacidades multimodales originales. El ajuste se aplica sobre el tronco de lenguaje.

El entrenamiento sigue la receta `hard_swe_distill_rlvr` sobre el conjunto `ds_v5_abstention_mix`, compuesto por 1.525 ejemplos de SFT y 577 de ORPO, incluyendo 72 pares de abstencion de herramientas disjuntos de la evaluacion. Posteriormente se aplica un ciclo de aprendizaje por refuerzo con verificacion (KL-GRPO-RLVR) sobre un pool v5 en linea. Esta combinacion busca mejorar la capacidad de resolucion de problemas de codigo y reducir la verbosidad del modo de razonamiento sin degradar el uso correcto de herramientas.

## Capacidades

- Generacion de codigo en Python, validada con EvalPlus HumanEval y HumanEval+.
- Razonamiento con modo thinking controlable mediante etiquetas think (activado por defecto con `enable_thinking=True`).
- Uso de herramientas y function calling, evaluado en BFCL v3 con un AST score del 83,63%.
- Capacidad de abstencion: el modelo puede declinar llamar a una herramienta cuando la peticion es irrelevante (mejora de +10,0 pp en el split `irrelevance` de BFCL).
- Razonamiento de varios pasos con cadenas de razonamiento mas cortas y cierre fiable de las etiquetas think (95,7%).
- Capacidades multimodales de imagen a texto, heredadas del codificador visual de Qwen3.5-2B.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Autocompletado y generacion de codigo asistida en IDE: el modelo puede integrarse en extensiones de edicion para proponer funciones y corregir errores de Python, con una tasa HumanEval del 55,50% que lo hace util como asistente de baja latencia en GPU de consumo.
- Agentes de codigo con llamadas a herramientas: en un pipeline de CI/CD o un controlador de tareas, el modelo emite llamadas a funciones estructuradas con un score BFCL de 83,63%, pudiendo invocar comandos de compilacion, tests o APIs de revision.
- Gateways de function calling en produccion: gracias a la mejoria en el split `irrelevance` (88,8%), es adecuado para seleccionar entre decenas de herramientas y abstenerse cuando ninguna aplica, evitando llamadas erroneas.
- Razonamiento acotado en entornos con presupuesto de tokens: la reduccion del 73,1% en tokens de razonamiento lo hace rentable en desplegamientos con limites estrictos de longitud o coste por consulta.
- Sistemas de preguntas y respuestas sobre capturas de pantalla o diagramas: el codificador visual permite extraer texto o describir imagenes, y la torre de lenguaje puede responder sobre codigo visible en pantallas.
- Asistencia multilingue tecnica ingles-chino: para documentacion, comentarios de codigo y soporte a desarrolladores en esos dos idiomas.
- Modulos de transferencia de conocimiento con destilacion verificada: dado el ciclo SFT + ORPO + RLVR, puede servir como punto de partida para ajustes especificos de dominio con verificacion automatica.

## Benchmarks y rendimiento

| Benchmark | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v6 | Delta | Tokens think (base -> candidato) | Cierre de etiquetas think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 42,70% | 51,80% | +9,10 pp | 2128,5 -> 572,7 (-73,1%) | 57,9% -> 95,7% |
| EvalPlus HumanEval | 164 | 43,90% | 55,50% | +11,60 pp | no disponible | no disponible |
| BFCL v3 (AST tool-use) | 1240 | 83,39% | 83,63% | +0,24 pp | 167,0 -> 93,4 (-44,1%) | 99,7% -> 99,9% |

Desglose de BFCL v3 por split: `simple` 86,8% -> 83,2% (-3,5 pp); `multiple` 90,5% -> 88,5% (-2,0 pp); `parallel` 80,5% -> 80,0% (-0,5 pp); `parallel_multiple` 78,0% -> 77,0% (-1,0 pp); `irrelevance` 78,8% -> 88,8% (+10,0 pp).

Las evaluaciones se realizaron con decodificacion greedy determinista (`do_sample=False`), `max_new_tokens=4096`, vLLM en bfloat16 sobre NVIDIA A100-SXM4-80GB. No hay datos publicados de MMLU, GSM8K ni de benchmarks multi-turno en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 4,6-5 GB solo para pesos, mas cache KV; con cuantizacion 4 bits se puede reducir a unos 1,2-1,5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: NVIDIA A100-SXM4-80GB es la empleada en las evaluaciones oficiales con vLLM; tambien cabe con holgura en H100, L40S y similares.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en tarjetas de 8-12 GB mediante cuantizacion, aunque no se han publicado recetas especificas.
- Opciones de despliegue: transformers, vLLM (soportado explicitamente), endpoints compatibles con API OpenAI/Anthropic; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La reduccion de tokens think de 2128,5 a 572,7 en HumanEval+ implica aproximadamente un 73% menos de tokens generados por consulta en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval/HumanEval+ | BFCL v3 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| IteraCoder-2B-v6 | 2,27B | no disponible | 55,50% / 51,80% | 83,63% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | ~2B | no disponible | 43,90% / 42,70% | 83,39% | Apache-2.0 (segun la ficha) | Hugging Face |
| IteraCoder-2B-v5 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| IteraCoder-27B-v4 | 27B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion directa frente a Qwen3.5-2B muestra una mejoria clara en generacion de codigo (+11,60 pp en HumanEval) y una mejoria marginal en tool-use (BFCL) con una reduccion sustancial de tokens de razonamiento. No se dispone de numeros de otros modelos de 2B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de calidad en castellano.
- El benchmark de codigo se limita a Python y al conjunto HumanEval; no se han publicado resultados de LiveCodeBench ni MBPP+ en esta ficha.
- BFCL v3 reportado solo en splits de un turno; las pruebas multi-turno y de agentes en vivo estan pendientes, con lo que el rendimiento real en agentes puede diferir.
- Riesgo de alucinacion inherente a modelos de 2B: el score de abstencion es bueno (88,8% en `irrelevance`) pero un 11,2% de las consultas irrelevantes puede seguir produciendo llamadas erroneas.
- La longitud de contexto no esta publicada; no conviene asumir la del modelo base sin verificarla.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B impone condiciones adicionales que deben revisarse antes de redistribuir pesos.
- El modelo mantiene el codificador visual sin reentrenar; su calidad multimodal no ha sido evaluada en esta version.
- No se han publicado cuantizaciones oficiales, por lo que el despliegue en GPU de baja VRAM requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v6
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo previo IteraCoder-2B-v5: https://huggingface.co/IteraCompute/IteraCoder-2B-v5
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- Repositorio de la receta de entrenamiento: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de agent skills: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot (escritorio): https://iteracompute.com/harness/ y https://github.com/IteraCompute/IteraBot-Releases
