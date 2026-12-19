# Nanthasit/sakthai-context-0.5b-tools

## Resumen

`sakthai-context-0.5b-tools` es un modelo de lenguaje pequeno (SLM) de 494 millones de parametros, desarrollado por el usuario Nanthasit dentro de la familia SakThai. Se trata de un fine-tuning de `Qwen/Qwen2.5-0.5B-Instruct` orientado especificamente a tool calling y function calling en entornos con recursos muy limitados, con etiquetas que apuntan a despliegue en Raspberry Pi y dispositivos edge. El modelo se distribuye con pesos completos fusionados (merged) en formato safetensors y bajo licencia Apache 2.0.

Su relevancia practica reside en el nicho: modelos de menos de 1 GB capaces de seleccionar herramientas y emitir llamadas estructuradas sin necesidad de GPU dedicada. Segun los datos declarados por el autor, alcanza un 91,2 % de precision de seleccion de herramienta en su propio banco de evaluacion SakThai Bench v2, aunque la precision estricta de argumentos cae al 45,7 %, lo que delimita claramente su utilidad real.

El modelo figura marcado como **DEPRECATED** en su propia model card: el autor lo considera sustituido por versiones posteriores de la misma familia (`0.5b-tools-sft-v4`, `0.5b-tools-sft-v8` y `0.5b-merged-v8`). Para nuevos desarrollos conviene evaluar esas alternativas antes de adoptar esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 (494,03 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en el repo; el etiquetado incluye `ollama`, lo que sugiere conversion a GGUF, pero no se detallan niveles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos completos fusionados, repo de 1,0 GB; 968,3 MB segun la model card) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Libreria | transformers |
| Pipeline | text-generation |
| Estado | Deprecated / superseded |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de `Qwen2.5-0.5B-Instruct`: un transformer decoder-only denso con atencion causal estandar y 494 millones de parametros. No se ha publicado en la informacion disponible el detalle de capas, dimensiones ocultas, numero de cabezas de atencion ni la longitud de contexto nativa del base model; estos datos habria que consultarlos en la model card de Qwen2.5-0.5B-Instruct.

El entrenamiento consiste en un fine-tuning supervisado (SFT) sobre el modelo base, con fusion posterior de pesos (etiqueta `merged`), usando los datasets `Nanthasit/sakthai-combined-v7` (datos de entrenamiento) y `Nanthasit/sakthai-bench-v2` (evaluacion, 500 filas con scorer `multiset-selection-v2`). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La configuracion de inferencia recomendada por el autor es conservadora: temperatura 0,01, `top_p` 0,9 y `max_new_tokens` 256, lo que es coherente con una tarea de salida estructurada y determinista como el tool calling.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de la herramienta adecuada y emision de llamadas estructuradas, con soporte para argumentos.
- Respuestas directas sin invocacion de herramienta cuando la consulta no lo requiere (ejemplos de la model card: "Who wrote Romeo and Juliet?").
- Integracion con herramientas de busqueda web en el ejemplo de widget ("Search the web for latest AI news").
- Uso en modo agente de un solo paso: la evaluacion se centra en seleccion de herramienta y generacion de argumentos, no en planificacion multi-paso compleja.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- **Asistente de voz o chatbot en Raspberry Pi**: con 494 M de parametros y menos de 1 GB de pesos, el modelo cabe en dispositivos edge con 2-4 GB de RAM. Se usaria como capa de enrutamiento que decide que herramienta invocar (clima, busqueda, calculadora) en un asistente local sin conexion a la nube.
- **Enrutador de herramientas en pipelines de agentes pequenos**: dado un catalogo de funciones, el modelo selecciona la funcion correcta con un 91,2 % de precision declarada en SakThai Bench v2. Adecuado como primer nivel de un sistema jerarquico donde un modelo mayor solo se invoca si la seleccion es dudosa.
- **Automatizacion de consultas de solo lectura sobre APIs internas**: para funciones con pocos argumentos y bien tipados, el modelo puede generar la llamada JSON correspondiente. La precision de argumentos del 45,7 % exige validacion posterior y reintentos, por lo que encaja en flujos donde un fallo de argumento es recuperable.
- **Prototipado rapido de agentes en portatiles sin GPU**: al ser un modelo de 0,5 B, la inferencia en CPU con llama.cpp u Ollama es viable para desarrollo y pruebas de integracion de tool calling antes de escalar a modelos mayores.
- **Clasificacion de intencion con salida estructurada**: la tarea de seleccion de herramienta es funcionalmente equivalente a clasificar la intencion del usuario entre un conjunto cerrado de acciones, por lo que sirve para enrutado de tickets o peticiones en aplicaciones de bajo trafico.
- **Componente de un sistema multi-modelo con presupuesto de latencia ajustado**: en entornos donde el coste por token o la latencia importan, este modelo resuelve la mayoria de llamadas triviales y delega las complejas, reduciendo el uso de modelos de 7 B o superiores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card. Todos los valores proceden de SakThai Bench v2 (500 filas, scorer `multiset-selection-v2`) y estan marcados como `verified: false` en los metadatos del Hub.

| Metrica | Valor |
|---|---|
| Selection Accuracy | 91,2 |
| Arguments Accuracy | 45,7 |
| Strict Accuracy | 45,7 |
| Held-Out Tool Accuracy | 87,8 |
| Degenerate Outputs | 0 |

La lectura tecnica de estos numeros: el modelo identifica correctamente la herramienta en la gran mayoria de los casos (91,2 % en seleccion, 87,8 % en herramientas no vistas durante el entrenamiento), pero solo genera los argumentos exactos en el 45,7 % de las ocasiones. No se han publicado resultados en benchmarks estandar externos (MMLU, HumanEval, GSM8K, BFCL) para esta version concreta en la informacion disponible; la model card menciona BFCL v3 Non-Live AST para otras versiones de la familia (74,3 % para el 3B, 61,4 % para el 1.5B, 47,6 % para el `0.5b-merged-v8`), pero no para este modelo.

## Requisitos de hardware

- **VRAM estimada**: en precision completa (fp16/bf16) los pesos ocupan aproximadamente 1 GB; en cuantizacion de 8 bits, unos 500 MB; en 4 bits, unos 250-300 MB. La model card indica que el repo pesa 968,3 MB.
- **GPU recomendadas**: cualquier GPU con 2 GB o mas de VRAM es suficiente en fp16; no requiere A100, H100 ni RTX 4090. Una GTX 1650, RTX 3050 o incluso una iGPU con memoria compartida pueden ejecutarlo.
- **Consumer GPU**: si, cabe holgadamente en cualquier GPU consumer moderna e incluso en GPU integradas.
- **CPU y edge**: el etiquetado incluye `raspberry-pi` y `on-device`; con cuantizacion a 4 bits el modelo es viable en Raspberry Pi 4/5 con 4-8 GB de RAM, aunque la latencia dependera del backend.
- **Opciones de despliegue**: transformers (libreria declarada), Ollama (etiqueta explicita), llama.cpp mediante conversion a GGUF, y TGI (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`). vLLM es tecnicamente posible pero aporta poco a este tamano.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. Con 494 M de parametros en CPU moderna se espera una generacion interactiva para salidas cortas (256 tokens maximos segun la configuracion recomendada), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Estado |
|---|---|---|---|---|---|
| `sakthai-context-0.5b-tools` (este) | 494 M | No disponible | Si (SFT especifico) | Apache 2.0 | Deprecated |
| `sakthai-context-0.5b-merged-v8` | 0,5 B | No disponible | Si (BFCL v3 AST 47,6 %) | Apache 2.0 | Recomendado por el autor |
| `sakthai-context-1.5b-tools-sft-v3` | 1,5 B | No disponible | Si (BFCL v3 AST 61,4 %) | Apache 2.0 | Adapter LoRA |
| `sakthai-context-3b-merged-v3` | 3 B | No disponible | Si (BFCL v3 AST 74,3 %) | Apache 2.0 | Flagship de la familia |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494 M | No disponible en la informacion | Parcial (instruct general) | Apache 2.0 | Modelo base |

La comparativa natural es dentro de la propia familia SakThai: el autor recomienda migrar a `0.5b-tools-sft-v4`, `0.5b-tools-sft-v8` o `0.5b-merged-v8`, que reportan mejores resultados externos (47,6 % en BFCL v3 AST para el merged-v8). Frente al base `Qwen2.5-0.5B-Instruct`, este modelo sacrifica generalidad conversacional a cambio de un formato de tool calling mas fiable, a costa de una precision de argumentos baja. No se dispone de datos comparativos con otros SLM de tool calling (por ejemplo, variantes de SmolLM o Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo deprecado**: la propia model card lo marca como superseded y recomienda usar versiones posteriores de la familia. No deberia adoptarse en proyectos nuevos sin evaluar antes las alternativas.
- **Precision de argumentos baja**: el 45,7 % de precision estricta en argumentos implica que mas de la mitad de las llamadas generadas tendran argumentos incorrectos o incompletos en el banco del autor. En produccion es obligatorio validar esquemas y contemplar reintentos o fallback a un modelo mayor.
- **Solo ingles**: el campo `language` declara unicamente `en`; no hay evidencia de soporte multilingue y el nombre "sakthai" no implica soporte de tailandes en esta version.
- **Benchmarks auto-declarados**: los resultados provienen del banco propio del autor (SakThai Bench v2) y los metadatos del Hub los marcan como no verificados. No hay evaluacion independiente en BFCL ni en benchmarks estandar.
- **Riesgo de alucinacion**: como todo SLM de 0,5 B, la generacion de texto libre es debil; el modelo esta optimizado para salida estructurada, no para respuestas factuales extensas.
- **Contexto limitado**: no se documenta la longitud de contexto; en modelos de esta familia suele ser reducida, lo que restringe conversaciones multi-turno largas y catalogos de herramientas extensos.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales, pero al derivar de Qwen2.5 conviene conservar las atribuciones correspondientes.
- **Caveat de produccion**: el autor recomienda temperatura 0,01 para tool calling; valores mas altos degradaran la consistencia del formato de llamada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada 0.5B (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version recomendada 0.5B (adapter): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Version 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Version 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
