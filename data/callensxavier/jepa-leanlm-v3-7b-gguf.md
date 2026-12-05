# callensxavier/jepa-leanlm-v3-7b-gguf

## Resumen

JEPA-LeanLM v3 es un modelo de 7.615.616.512 parámetros (7,6B) derivado de Qwen/Qwen2.5-Coder-7B-Instruct y distribuido en formato GGUF para su uso con Ollama. Lo desarrolla el usuario callensxavier y está orientado específicamente a la demostración automática de teoremas en Lean 4 (versión 4.34.1), con un enfoque declarado en verificación formal de código y matemáticas. No es un modelo de propósito general entrenado desde cero, sino un ajuste fino del modelo base de Qwen con una metodología que el autor denomina "Dual-Prose ker(V_0)".

La propuesta técnica del autor se apoya en el entrenamiento dentro del espacio nulo ortogonal P_0 = I - V_0^T V_0, con el objetivo declarado de evitar el olvido catastrófico y preservar las capacidades de prosa general del modelo base. El autor menciona un conjunto de 26 teoremas Lean (T1–T26) sin `sorry` y un resultado de 3,00x sobre el modelo base en MiniF2F-Test, si bien estos datos provienen únicamente de la model card y no han podido contrastarse con benchmarks independientes.

El modelo se publica con licencia dual apache-2.0-and-agpl-3.0 y un único artefacto cuantizado Q4_K_M. La relevancia actual radica en su enfoque de bucle de verificación determinista de dos turnos, que combina generación de código con la ejecución de verificadores externos (Lean, pytest, cargo test, entre otros) y la realimentación del rastro de ejecución en un segundo turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único artefacto publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-agpl-3.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer denso de 7,6B parámetros, y se distribuye como GGUF cuantizado en Q4_K_M. El autor describe un ajuste fino con GRPO (Group Relative Policy Optimization) sobre un kernel P_0, correspondiente al proyector ortogonal del espacio nulo de V_0, con el objetivo declarado de preservar las capacidades de prosa general del modelo base durante el entrenamiento especializado en Lean 4. El proceso se apoya en un conjunto de 26 teoremas Lean (T1–T26) sin `sorry`.

La innovación declarada es el bucle de verificación determinista de dos turnos: en el primer turno el modelo genera una propuesta (por ejemplo, una prueba Lean o código), y en el segundo turno recibe el rastro de ejecución de un verificador externo (`lake env lean`, `pytest`, `cargo test`, `gcc -fsanitize=address,undefined`, rusty-SUNDIALS, BioPython/GUDHI, Qiskit/Stim) para corregir o refinar la salida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles del pipeline de RLHF/DPO más allá de la mención a GRPO.

## Capacidades

- Generación de pruebas formales en Lean 4 (versión 4.34.1) orientadas a demostración automática de teoremas.
- Razonamiento matemático y verificación formal de código, con soporte declarado para el bucle de verificación de dos turnos.
- Generación de código y corrección guiada por rastro de ejecución de verificadores externos (pytest, cargo test, gcc con sanitizers, entre otros).
- Integración con herramientas de verificación científica y de dominios específicos: rusty-SUNDIALS, BioPython/GUDHI y Qiskit/Stim.
- Capacidades de prosa general presumiblemente preservadas según la metodología del espacio nulo, aunque no se documentan evaluaciones al respecto.
- Soporte de conversación multi-turno (etiqueta `conversational` en Hugging Face).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo genera pruebas y las valida con `lake env lean` en el segundo turno del bucle de verificación, lo que permite iterar hasta obtener una prueba aceptada por el comprobador.
- Asistencia a investigación formal en matemáticas: apoyo a la formalización de lemmas y teoremas en proyectos Lean, aprovechando la especialización declarada en la versión 4.34.1 del lenguaje.
- Verificación de código en pipelines de CI/CD: uso del bucle de dos turnos con `pytest` o `cargo test` para generar y corregir tests automáticamente a partir del rastro de fallos.
- Análisis de seguridad de código C/C++: integración con `gcc -fsanitize=address,undefined` para detectar y corregir errores de memoria en un segundo turno guiado por el sanitizer.
- Verificación de circuitos cuánticos: uso con Qiskit/Stim para generar y validar circuitos, aprovechando el soporte declarado para estas herramientas.
- Análisis de datos biológicos y topológicos: aplicación con BioPython/GUDHI para generar y verificar código de análisis en dominios científicos.
- Despliegue local en entornos con recursos limitados: al distribuirse como GGUF Q4_K_M de 4,7 GB, puede ejecutarse con Ollama en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

El autor declara un resultado de 3,00x sobre el modelo base en MiniF2F-Test, pero no se han publicado tablas detalladas de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se han podido verificar de forma independiente los resultados declarados.

| Benchmark | Resultado declarado | Referencia |
|---|---|---|
| MiniF2F-Test | 3,00x sobre el modelo base | Model card del autor (no verificado) |

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 5-6 GB, considerando el tamaño del repositorio de 4,7 GB y el overhead de contexto y KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM en cuantización Q4_K_M.
- Opciones de despliegue: Ollama (soporte nativo mediante `ollama run hf.co/callensxavier/jepa-leanlm-v3-7b-gguf`), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI requerirían convertir a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| JEPA-LeanLM v3 | 7,6B | no disponible | Lean 4 / verificación formal | apache-2.0-and-agpl-3.0 | GGUF Q4_K_M |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 128K (según model card del base) | Código general | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Prover (familia) | variable | no disponible | Demostración formal Lean | no disponible | safetensors |
| Goedel-Prover (familia) | variable | no disponible | Demostración formal Lean | no disponible | safetensors |

La comparación con modelos especializados en demostración formal como DeepSeek-Prover o Goedel-Prover no puede completarse con datos verificables, ya que no se dispone de resultados de benchmarks independientes para JEPA-LeanLM v3.

## Limitaciones y advertencias

- Los resultados declarados (3,00x en MiniF2F-Test, cero `sorry` en T1–T26) provienen exclusivamente de la model card del autor y no se han verificado de forma independiente.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, sin evidencia de uso por parte de la comunidad.
- La licencia dual apache-2.0-and-agpl-3.0 es poco habitual y puede imponer obligaciones de copyleft (AGPL) en despliegues en red; conviene revisar los términos antes de uso comercial.
- Solo se publica una cuantización Q4_K_M, lo que limita el ajuste de precisión y rendimiento según el hardware.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva del ajuste, lo que dificulta planificar su uso en producción.
- Riesgo de alucinación en la generación de pruebas Lean no verificadas: el bucle de verificación de dos turnos mitiga parcialmente este riesgo, pero requiere infraestructura externa de verificación.
- La terminología empleada en la model card (JEPA, HiveMind, Dual-Prose, ker(V_0)) no se corresponde con literatura estándar ampliamente validada, por lo que conviene tratar las afirmaciones con cautela.
- No se dispone de información sobre sesgos conocidos del ajuste ni sobre evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/callensxavier/jepa-leanlm-v3-7b-gguf
- Repositorio de adaptadores y recibos: https://huggingface.co/callensxavier/jepa-leanlm-v3
- Archivo Zenodo v2.0.0: https://doi.org/10.5281/zenodo.24868986
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Paper LLM-JEPA (referencia genérica sobre JEPA en LLMs): https://arxiv.org/abs/2509.14252
