# mr-andrey-isachenko/small-model-lab

## Resumen

`mr-andrey-isachenko/small-model-lab` es el repositorio paraguas del proyecto Tenet Lab (antes Small Model Lab, CLI `sml`), un trabajo de investigación aplicada sobre modelos de lenguaje pequenos orientado a razonamiento de incidentes en pipelines de datos. El repositorio actua como checkpoint de referencia (`sml-nano`) para pruebas reproducibles y compatibilidad con `transformers`, e incluye la configuracion, el tokenizador, los pesos en safetensors y los artefactos de la tecnica de cirugia de subespacios denominada Lancet.

La familia Tenet se construye mediante ajuste fino sobre modelos abiertos de terceros: Qwen2.5-3B-Instruct, Llama-3.1-8B-Instruct y Mistral-Nemo-Instruct-2407, dando lugar a los checkpoints Tenet-3B, Tenet-8B y Tenet-12B. El objetivo declarado es reducir el "slop" (verbosidad y respuestas genericas) y los rechazos falsos sin degradar el razonamiento, combinando proyeccion bi-subespacial (Lancet) con aprendizaje por refuerzo con recompensas verificables (GRPO) en entornos de herramientas SQL sobre DuckDB.

Su relevancia actual radica en que propone un pipeline completo y reproducible (kernels Triton propios, entorno RL con inyeccion de fallos contrafactuales, destilacion por rechazo y cuantizacion FP8 segura) para un caso de uso acotado y verificable: el diagnostico de incidentes en pipelines de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer compatible con Llama/Qwen: RMSNorm, RoPE, GQA, SwiGLU, enmascarado causal intra-documento y KV-cache |
| Parametros totales | 16.384 segun metadatos del Hub para el checkpoint de referencia; los modelos base declarados son de 3B, 8B y 12B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (etiqueta `fp8`); el proyecto publica GGUFs compactos en la organizacion `tenet-lab` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `lancet_basis.safetensors`) |

## Arquitectura y entrenamiento

El componente de pretraining propio (Sprint 1, "Phase I Lean") es un decoder transformer moderno con RMSNorm, RoPE, atencion con query grouping (GQA), activacion SwiGLU, enmascarado causal dentro del documento y KV-cache. Incorpora kernels `@triton.jit` propios y fusionados para RMSNorm, SwiGLU y CrossEntropy troceada (forward y backward), validados frente a los logits de OpenAI `gpt2` (124M) con una tolerancia inferior a 1e-4. El entrenamiento usa un tokenizador BPE de 32k y `FineWeb-Edu` con 4.0B de tokens bajo un calendario Warmup-Stable-Decay, mas una rama de cooldown optima segun Chinchilla de 1.5B de tokens.

Sobre los modelos abiertos de 1.5B a 3B se realiza una comparativa controlada entre prompting, RAG hibrido, LoRA/SFT y destilacion por muestreo de rechazo con un profesor de 30B o mas, gestionada mediante una pasarela a OpenRouter. El ajuste posterior emplea GRPO con recompensas verificables en un entorno multi-turno (`StatefulToolEnv`, compatible con `verifiers`) construido sobre dbt Core, DuckDB y sqlglot, con herramientas MCP aisladas, inyeccion contrafactual de fallos multi-semilla (`product_bug`, `data_pipeline_artifact`, `mix_shift` mas factores de confusion) y una rubrica multiplicativa con compuertas: `R_total = R_outcome · R_evidence · R_process`. La innovacion diferencial es Lancet, una cirugia de subespacios bi-proyectada que, segun la model card, elimina slop y rechazos falsos sin dano colateral en el razonamiento ni degradacion en FP8; el repositorio incluye tambien fusion TIES y cirugia de shards en streaming con diferencias maximas absolutas reportadas de 7.45e-9 y 0.0.

## Capacidades

- Generacion de texto conversacional en ingles con etiquetas think cuando la model card las menciona.
- Razonamiento de incidentes en pipelines de datos: diagnostico de fallos en modelos dbt y consultas sobre DuckDB.
- Uso de herramientas (tool calling) en entornos multi-turno con herramientas MCP aisladas.
- Generacion y depuracion de SQL mediante sqlglot, con verificacion ejecutable de resultados.
- Razonamiento multi-paso dentro de un bucle de agente con estado persistente (`StatefulToolEnv`).
- Aprendizaje por refuerzo con recompensas verificables (GRPO) como parte del pipeline de entrenamiento, no como capacidad de inferencia.
- Cuantizacion FP8 y variantes compactas GGUF para despliegue en GPU de 4 a 16 GB y Mac.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.

## Casos de uso

- Diagnostico automatizado de incidentes en pipelines de datos: el modelo se integra en el entorno `StatefulToolEnv` para inspeccionar modelos dbt, lanzar consultas SQL sobre DuckDB y localizar la causa raiz de un fallo, con recompensas que exigen evidencia verificable y no solo una respuesta plausible.
- Agente de depuracion SQL en produccion: genera consultas con sqlglot, las ejecuta contra el almacen y corrige errores de sintaxis o de logica en varios turnos, aprovechando la rubrica de proceso para no dar por buena una consulta que no se ejecuta.
- Clasificacion y triaje de alertas de calidad de datos: el modelo distingue entre `product_bug`, `data_pipeline_artifact` y `mix_shift`, incluyendo factores de confusion inyectados durante el entrenamiento, lo que reduce falsos positivos en la cola de alertas.
- Asistente interno de operaciones con rechazo controlado: el ajuste con Lancet y GRPO busca eliminar rechazos falsos en consultas legitimas de operadores, manteniendo la negativa ante peticiones fuera de dominio.
- Despliegue en el borde o en equipos de analistas: las variantes GGUF compactas publicadas (desde 2.6 GiB en Qwen3.5-4B hasta 10.1 GiB en Qwen4-16B) permiten ejecutar el asistente en GPU de consumo o en Mac sin conexion, con `tenet audit` en modo air-gapped.
- Evaluacion comparativa de tecnicas de ajuste: el repositorio sirve como banco reproducible para medir prompting frente a RAG, LoRA/SFT y destilacion por rechazo sobre el mismo entorno de tareas, util para equipos que eligen estrategia de adaptacion.
- Generacion de informes post-incidente: a partir de la traza de herramientas y de las consultas ejecutadas, el modelo redacta un resumen estructurado con evidencia citada, apoyandose en la recompensa de evidencia del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark propio, `SecGym-Eval`, y el dataset `Tenet-Unslop-Arena-Bench`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de tareas comparables en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint de referencia declara 16.384 parametros en los metadatos del Hub, lo que sugiere un modelo de prueba muy reducido. Para los modelos base de la familia, el orden de magnitud seria el habitual de 3B a 12B en FP16 o BF16 (aproximadamente 6 a 24 GB), aunque no se confirma en la informacion disponible.
- GPU recomendadas: no disponible. El proyecto publica un notebook de Colab orientado a una T4 y referencias a GPU de 4 a 16 GB para las variantes compactas.
- GPU de consumo: si, segun la model card, mediante las variantes GGUF compactas (4 a 16 GB de GPU o Mac).
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama a traves de los GGUFs de la organizacion `tenet-lab`, y la CLI propia `tenet-lab` (`pip install -U tenet-lab`) con los comandos `tenet fit`, `tenet inspect` y `tenet compact`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| small-model-lab (Tenet) | 16.384 en el checkpoint de referencia; bases de 3B, 8B y 12B | no disponible | Ajuste con Lancet y GRPO para razonamiento de incidentes SQL | Apache-2.0 | Hugging Face, PyPI, GitHub |
| Qwen2.5-3B-Instruct | 3B | no disponible en la informacion | Instruct generalista | Apache-2.0 (segun el modelo base) | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | no disponible en la informacion | Instruct generalista | Licencia comunitaria de Llama 3.1 | Hugging Face |
| Mistral-Nemo-Instruct-2407 | 12B | no disponible en la informacion | Instruct generalista | Apache-2.0 (segun el modelo base) | Hugging Face |

La comparativa es estructural: los tres modelos base son generalistas, mientras que Tenet se especializa en un dominio estrecho con recompensas verificables. No hay datos de rendimiento en la informacion disponible para comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo declara ingles, por lo que su comportamiento en castellano no esta caracterizado.
- Riesgo de alucinacion: el diseno con recompensas verificables y rubrica de evidencia reduce el riesgo en el dominio de incidentes SQL, pero no hay evaluacion publicada de alucinacion fuera de ese dominio.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el soporte multilingue es inexistente segun los metadatos.
- Restricciones de licencia: el repositorio es Apache-2.0, pero los checkpoints derivados de Llama-3.1-8B-Instruct heredan la licencia comunitaria de Llama 3.1, con sus condiciones de uso comercial y de atribucion.
- Caveats para produccion: el repositorio se presenta como proyecto de investigacion con sprints y checkpoints de referencia; el contenido de la model card incluye afirmaciones de rendimiento no verificadas de forma independiente y cifras de diferencias numericas internas (7.45e-9, 0.0) que conviene reproducir antes de adoptarlas.
- Los metadatos del Hub declaran 16.384 parametros y un tamano de repositorio de 0.0 GB, lo que resulta coherente con un checkpoint de prueba y no con un modelo listo para produccion; para uso real habria que acudir a los checkpoints Tenet-3B, Tenet-8B o Tenet-12B.
- El entrenamiento depende de una pasarela a OpenRouter para la destilacion con profesor, lo que introduce una dependencia externa en la reproducibilidad del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/small-model-lab
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Benchmark SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval y https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Coleccion Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Organizacion Tenet Lab en Hugging Face: https://huggingface.co/tenet-lab
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Datasets: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor, https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench, https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Modelos base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct, https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct, https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
