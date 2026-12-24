# IteraCompute/IteraCoder-9B-v3

## Resumen

IteraCoder-9B-v3 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B desarrollado por IteraCompute, orientado a tareas de ingenieria de software (SWE), generacion de codigo, razonamiento adaptativo y uso estructurado de herramientas (tool calling). El modelo parte de una arquitectura multimodal de tipo transformer con vision encoder y cabecera de decodificacion especulativa Multi-Token Prediction (MTP) heredada del modelo base, y aplica un post-entrenamiento en dos fases (LoRA SFT + ORPO) sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO.

La propuesta principal es reducir la sobrecarga de razonamiento (etiquetas think) en tareas sencillas mientras se mantiene el razonamiento profundo en problemas complejos de SWE y algoritmia. Segun la model card, esto se traduce en una reduccion media del 36.5% en tokens de razonamiento y un 57.1% en tareas de la capa "fast", con un 100% de exactitud en uso estructurado de herramientas y mejoras notables en tareas ejecutables y matematicas segun su evaluacion interna de 36 tareas.

El modelo se distribuye bajo licencia Apache 2.0, con variantes en BF16, NVFP4 (FP8) y GGUF (OCP MXFP4), y conserva intactos el codificador visual y los pesos de decodificacion especulativa MTP mediante un merge directo sobre los shards safetensors en lugar de un export estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-9B), con vision encoder y cabecera MTP de decodificacion especulativa |
| Parametros totales | 9B (segun nombre del modelo y modelo base; el recuento de parametros de la ficha no esta verificado) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde a la del modelo base Qwen3.5-9B, no confirmada) |
| Tipos de cuantizacion | BF16 (original, 17.98 GiB), NVFP4 W4A16 (variante FP8), OCP MXFP4 (variante GGUF) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16: 775 tensores, 17.98 GiB), GGUF; repositorio de 19.3 GB |

## Arquitectura y entrenamiento

IteraCoder-9B-v3 deriva del modelo Qwen/Qwen3.5-9B (commit c202236235762e1c871ad0ccb60c8ee5ba337b9a) y hereda su arquitectura multimodal: columna troncal linguistica (200 proyecciones, segun la model card) mas un vision encoder con 333 tensores model.visual.* y una cabecera de prediccion multi-token (15 tensores mtp.*) para decodificacion especulativa. El post-entrenamiento aplica LoRA (r=16, alpha=16) exclusivamente sobre las proyecciones del troncal linguistico, y los deltas se integran directamente sobre los shards safetensors originales, evitando el comportamiento de merge_and_unload().save_pretrained() de transformers que elimina los pesos mtp.* no instanciados.

El entrenamiento se divide en dos fases: LoRA SFT sobre 1365 ventanas supervisadas y ORPO (Odds Ratio Preference Optimization) sobre 505 pares contrastivos orientados a eficiencia de longitud, usando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La estrategia "adaptive-reasoning" busca cerrar la etiqueta think de forma temprana en acciones sencillas de un solo paso y mantener razonamiento estructurado en correcciones de bugs SWE y problemas algoritmicos multi-restriccion. La model card reporta que este diseno reduce los tokens de razonamiento sin degradar las capacidades multimodales ni la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento adaptativo: cierre temprano de etiquetas think en tareas de un paso y razonamiento extendido en tareas complejas.
- Generacion y correccion de codigo, con enfasis en tareas de SWE (bug fixing con ejecucion de tests unitarios en subproceso).
- Uso estructurado de herramientas (tool calling) con esquema OpenAI: 12 tareas de la evaluacion interna con 100% de exactitud reportada.
- Function calling y soporte de agentes multi-paso, segun las etiquetas del modelo (swe-agent, tool-use, function-calling).
- Capacidades multimodales (image-text-to-text) gracias al codificador visual heredado del modelo base.
- Razonamiento matematico cuantitativo y sistemas/algortimia: la model card reporta 58.3% en el bloque de 12 tareas correspondientes (frente al 8.3% del base).
- Decodificacion especulativa MTP intacta, lo que permite acelerar la inferencia cuando el runtime la soporta.
- Idiomas: ingles y chino; no se declara soporte para otros idiomas, incluido el espanol.

## Casos de uso

- Agentes de reparacion de bugs en repositorios: el modelo puede recibir un issue, inspeccionar ficheros y proponer parches ejecutables, con razonamiento profundo en tareas complejas (295.3 tokens de razonamiento medios en la capa deep segun la model card).
- Automatizacion de CI/CD con tool calling: integrado en pipelines que invocan herramientas externas via esquema OpenAI (100% de exactitud en las 12 tareas de tool use medidas), permite acoplar el modelo a ejecutores de tests y gestores de repositorios.
- Asistentes de codigo en IDE con modo dual rapido/profundo: el cierre temprano de think en tareas de un paso (124 tokens medios frente a 289.1 del base) reduce la latencia medianamente, con una mejora de 1.26x en latencia media por peticion segun la model card.
- Revision automatizada de pull requests con contexto de imagen: al conservar el vision encoder, puede analizar capturas de interfaz o diagramas adjuntos junto con el diff de codigo, algo que las variantes solo-texto no pueden hacer.
- Razonamiento matematico y de sistemas en entornos de desarrollo: tareas de modelado de sistemas, calculo de complejidad y problemas cuantitativos, con un 58.3% de acierto en el bloque correspondiente de la evaluacion interna.
- Despliegue edge o en servidor con cuantizacion: las variantes NVFP4 (W4A16, orientada a Blackwell) y GGUF MXFP4 (multiplataforma) permiten ejecutar el modelo en hardware de menor capacidad de memoria, manteniendo la cabecera MTP.
- Evaluacion comparativa de agentes: util como baseline para investigacion en control de presupuesto de razonamiento (tokens think) en pipelines agenticos, gracias al dataset y codigo de entrenamiento publicados.

## Benchmarks y rendimiento

La model card reporta resultados en su evaluacion determinista interna (IteraCoder-36-Deterministic-Eval-v1), con do_sample=False, max_new_tokens=512 y thinking activado por defecto, sobre 36 tareas no vistas separadas en tres bloques de 12:

| Metric | Qwen/Qwen3.5-9B (base) | IteraCoder-9B-v3 | Cambio |
|---|---:|---:|---:|
| Pass@1 / exactitud global (36 tareas) | 41.7% | 72.2% | +30.6 pp |
| Tool-use estructurado (12 tareas) | 100.0% | 100.0% | +0.0 pp |
| Python ejecutable y bug fixing SWE (12 tareas) | 16.7% | 58.3% | +41.7 pp |
| Matematicas de sistemas y algoritmicas (12 tareas) | 8.3% | 58.3% | +50.0 pp |
| Tokens think medios (todas las tareas) | 359.8 | 228.7 | -36.5% |
| Tokens think medios (capa fast) | 289.1 | 124.0 | -57.1% |
| Tokens think medios (capa deep SWE/algo) | 404.8 | 295.3 | presupuesto quirurgico |
| Latencia media por peticion | 31.03 s | 24.71 s | 1.26x mas rapido |

No se han publicado en la informacion disponible resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan 17.98 GiB; con overhead de contexto y KV cache, se requiere aproximadamente una GPU de 24 GB o superior (el calculo exacto de VRAM no se detalla en la ficha).
- Variantes cuantizadas: NVFP4 W4A16 (repo IteraCoder-9B-v3-FP8) y GGUF OCP MXFP4 (repo IteraCoder-9B-v3-GGUF), pensadas para reducir la huella de memoria; el tamano exacto de estas variantes no esta disponible.
- GPUs recomendadas: no se especifican en la informacion; NVFP4 esta orientada a NVIDIA Blackwell. Para BF16 se asume hardware tipo A100/H100 o consumidoras con 24 GB o mas, aunque esto no lo confirma el autor.
- Despliegue: compatible con la libreria transformers (etiqueta endpoints_compatible), con GGUF para llama.cpp/Ollama y con cuantizacion GGUF para vLLM; vLLM/TGI para BF16 son opciones razonables pero no se confirman en la ficha.
- Latencia: con latencia media por peticion de 24.71 s frente a 31.03 s del base en la evaluacion interna (36 tareas, max_new_tokens=512), y ganancia por decodificacion especulativa MTP cuando el runtime la soporta. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-9B-v3 | 9B | no disponible | 72.2% en IteraCoder-36; 100% tool use | Apache 2.0 | HF (BF16, NVFP4, GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 41.7% en IteraCoder-36 | Apache 2.0 | HF |
| Qwen2.5-Coder-7B / 14B | 7B / 14B | no disponible en esta ficha | no disponible | Apache 2.0 | HF |
| DeepSeek-Coder-V2-Lite | ~16B (MoE, 2.4B activos) | 128K en fuentes publicas | no disponible en esta ficha | Licencia DeepSeek | HF |

No se dispone de resultados comparativos en benchmarks publicos estandar contra estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados son propiedad del autor (evaluacion interna de 36 tareas); no se publican resultados en benchmarks publicos independientes como HumanEval, MMLU o SWE-bench.
- Soporte de idiomas limitado a ingles y chino; no se declara rendimiento en espanol ni en otros idiomas.
- Riesgo de alucinacion inherente a modelos de 9B en generacion de codigo y razonamiento; se recomienda verificar con ejecucion de tests.
- La ficha advierte que el recuento de parametros no esta verificado; el tamano de los pesos no debe inferirse del nombre del modelo.
- La longitud de contexto y el tamano de las variantes cuantizadas no se detallan en la informacion disponible.
- El rendimiento de la decodificacion especulativa MTP depende de que el runtime de inferencia soporte la cabecera mtp.*, lo que no ocurre en todas las herramientas (llama.cpp, por ejemplo, podria no aprovecharla).
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen3.5-9B; deben revisarse las condiciones hereditarias del modelo base para uso comercial.
- La evaluacion usa thinking activado por defecto y max_new_tokens=512; resultados fuera de esas condiciones no estan medidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Variante NVFP4 (FP8): https://huggingface.co/IteraCompute/IteraCoder-9B-v3-FP8
- Variante GGUF (OCP MXFP4): https://huggingface.co/IteraCompute/IteraCoder-9B-v3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio de codigo de entrenamiento y evaluacion en GitHub: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Web de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop (asistente): https://iteracompute.com/harness/
