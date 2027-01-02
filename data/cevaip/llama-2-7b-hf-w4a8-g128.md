# CevaIP/Llama-2-7b-hf-W4A8-g128

## Resumen

Llama-2-7b-hf-W4A8-g128 es una version cuantizada del modelo base meta-llama/Llama-2-7b-hf, publicada por CevaIP (CEVA) mediante su herramienta CEVA LiteML. La cuantizacion aplica pesos en INT4 simetrico con grupos de 128 y activaciones en INT8 simetricas dinamicas (esquema W4A8-g128), con rotacion y GPTQ como metodos de cuantizacion, y calibracion sobre el 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens.

El modelo no es una nueva arquitectura: mantiene la arquitectura transformer decoder-only de Llama-2-7b con 7.000 millones de parametros, pero sus pesos se almacenan en un formato LiteML 2.0 con 289 capas cuantizadas. Su proposito es servir como entrada al flujo NeuPro-M de CEVA: exportacion a grafos QDQ ONNX por etapas (prompt, decode y lm_head_decode) y compilacion posterior con el compilador de grafos de CEVA para despliegue en hardware NeuPro-M.

Es relevante porque ofrece una reduccion de precision verificada con benchmarks reproducibles (perdida de entre 0,60 y 2,20 puntos porcentuales en tareas de lm-evaluation-harness y un aumento del 3,6% en perplejidad sobre wikitext-2), lo que permite evaluar el impacto real de la cuantizacion INT4/INT8 antes de compilar a hardware. El repositorio ocupa 7,6 GB y las descargas registradas son 126.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2), cuantizado W4A8-g128 |
| Parametros totales | 7.000 millones (3.500.412.992 parametros registrados en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; la exportacion ONNX usa `--context_len 1024` y la evaluacion se realiza en ventanas de 1024 tokens |
| Tipos de cuantizacion | Pesos INT4 simetricos, grupo 128, escalas float32; activaciones INT8 simetricas dinamicas, grupo 128; `lm_head` INT8 simetrico por canal con activaciones INT8 estaticas por tensor; embeddings, normas y KV cache en float16 |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (checkpoint LiteML formato 2.0, 289 capas cuantizadas); exportable a QDQ ONNX |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer decoder-only de Llama-2-7b-hf de Meta. No se ha reentrenado: el proceso es de cuantizacion post-entrenamiento con GPTQ y rotacion, calibrado con el 10% de wikitext-2-raw-v1 (split de entrenamiento) en ventanas de 1024 tokens. Las capas de atencion `matmul_qkt` y `matmul_pv` mantienen los pesos sin cuantizar, con activaciones INT8 simetricas dinamicas por cabeza y token, mientras que el resto de pesos lineales se almacenan en INT4 simetrico por grupo de 128. El `lm_head` se cuantiza a INT8 por canal. Los embeddings, las capas de normalizacion y la KV cache permanecen en float16.

La innovacion tecnica principal es el flujo de despliegue asociado: el checkpoint se genera con CEVA GenAI Model Factory 0.10.0 y LiteML 30.8.0, y puede exportarse a un grafo QDQ ONNX por etapa (prompt y decode de todas las capas decoder, y lm_head_decode con la normalizacion final) con GenAI Model Factory 0.18.0 o superior. Esa division por etapas esta pensada para la compilacion con el compilador de grafos de CEVA y su ejecucion en NeuPro-M. La carga del modelo requiere LiteML instalado y la importacion de su integracion con HuggingFace antes de `from_pretrained`.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas no documentados en la ficha).
- Razonamiento y respuesta a preguntas evaluados en tareas de lm-evaluation-harness: arc_easy, hellaswag, piqa, openbookqa y winogrande.
- Codigo y matematicas: capacidades heredadas de Llama-2-7b-hf; no se documentan resultados especificos de HumanEval ni GSM8K en la informacion disponible.
- Exportacion a QDQ ONNX por etapas (prompt, decode, lm_head_decode) para compilacion en NeuPro-M.
- Integracion con el ecosistema transformers y text-generation-inference (tag `endpoints_compatible`).
- No se documentan soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizacion en pipeline de desarrollo: usar el checkpoint para medir la perdida de calidad (perplejidad y tareas de lm-evaluation-harness) frente al modelo float antes de fijar una receta de cuantizacion para produccion.
- Despliegue en NeuPro-M: exportar los grafos QDQ ONNX con `genai-export --stages --context_len 1024` y compilarlos con el compilador de CEVA para ejecutar Llama-2-7b en hardware NeuPro-M con pesos INT4 y activaciones INT8.
- Generacion de texto en servidores de inferencia: cargar el modelo con transformers y LiteML para servir completaciones de hasta 1024 tokens de contexto, con la ventaja de un checkpoint de 7,6 GB frente al modelo float.
- Prototipado de asistentes conversacionales: conversaciones multi-turno acotadas a ventanas de 1024 tokens, aprovechando la reduccion de memoria del formato W4A8-g128.
- Validacion de precision en tareas de comprension y sentido comun: ejecutar las tareas arc_easy, hellaswag, piqa, openbookqa y winogrande con lm-evaluation-harness para comparar la degradacion de cada tarea antes de aceptar el modelo en un flujo de decision.
- Reproduccion de resultados: replicar la receta incluida (`recipe.yaml`) con `genai-quantize` para regenerar el checkpoint y verificar los numeros publicados con las versiones exactas de las herramientas.

## Benchmarks y rendimiento

| Benchmark | Metrica | meta-llama/Llama-2-7b-hf | CevaIP/Llama-2-7b-hf-W4A8-g128 | Cambio |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 6.098 | 6.320 | +3,6% |
| arc_easy | acc_norm, % (mayor es mejor) | 73,78 | 72,98 | -0,80 puntos |
| hellaswag | acc_norm, % (mayor es mejor) | 76,17 | 75,08 | -1,09 puntos |
| piqa | acc, % (mayor es mejor) | 78,13 | 77,53 | -0,60 puntos |
| openbookqa | acc_norm, % (mayor es mejor) | 44,00 | 41,80 | -2,20 puntos |
| winogrande | acc, % (mayor es mejor) | 69,30 | 68,43 | -0,87 puntos |

La perplejidad se mide sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens. Las precisiones provienen de lm-evaluation-harness con el numero de shots por defecto de cada tarea. Los resultados se obtuvieron con CEVA GenAI Model Factory 0.10.0 y LiteML 30.8.0; otras versiones pueden producir numeros distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,6 GB en disco; embeddings, normas y KV cache se mantienen en float16, por lo que el consumo en memoria es superior al tamano de los pesos cuantizados. No se publica una estimacion de VRAM en la informacion disponible.
- GPU recomendadas: no disponible. El modelo esta destinado a evaluacion en CEVA NeuPro-M y no se documentan GPU concretas (A100, H100, RTX 4090 u otras).
- Compatibilidad con GPU consumer: no disponible; no se documenta si cabe en una RTX 4090 u otra GPU consumer.
- Opciones de despliegue: transformers con LiteML (integracion importada antes de `from_pretrained`, revision `v2`), text-generation-inference (tag `endpoints_compatible`) y exportacion a QDQ ONNX por etapas para el compilador de CEVA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI mas alla de los tags del repositorio.
- Latencia y throughput: no disponible; no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meta-llama/Llama-2-7b-hf | 7.000 millones | no disponible en la ficha | 6,098 | llama2 | Hugging Face |
| CevaIP/Llama-2-7b-hf-W4A8-g128 | 7.000 millones (pesos INT4/INT8) | 1024 en evaluacion y exportacion ONNX | 6,320 | llama2 | Hugging Face |
| Otras cuantizaciones de Llama-2-7b | no disponible | no disponible | no disponible | llama2 | no disponible |

No se dispone de datos de otras cuantizaciones comparables en la informacion proporcionada; la unica comparativa documentada es frente al modelo base float.

## Limitaciones y advertencias

- Degradacion medida frente al modelo base: +3,6% de perplejidad en wikitext-2 y perdidas de entre 0,60 y 2,20 puntos porcentuales en las cinco tareas evaluadas; openbookqa es la tarea mas afectada (-2,20 puntos).
- Riesgo de alucinacion heredado de Llama-2-7b; la cuantizacion puede amplificarlo en tareas de conocimiento (como refleja openbookqa).
- Contexto acotado: la evaluacion y el ejemplo de exportacion ONNX usan 1024 tokens; no se documenta una longitud de contexto mayor para este checkpoint.
- Idiomas soportados no documentados; el modelo base Llama-2 esta orientado principalmente al ingles.
- La carga requiere LiteML instalado e importado antes de `from_pretrained`; sin esa dependencia el checkpoint no se puede usar con transformers estandar.
- Los numeros de benchmarks dependen de las versiones de las herramientas (GenAI Model Factory 0.10.0 y LiteML 30.8.0); otras versiones pueden dar resultados distintos.
- La exportacion ONNX requiere CEVA GenAI Model Factory 0.18.0 o posterior.
- Licencia `llama2` heredada de meta-llama/Llama-2-7b-hf: el uso comercial esta sujeto a los terminos de la licencia de Llama 2 y a la politica de uso aceptable de Meta; el texto de la licencia esta en `LICENSE` y la atribucion en `NOTICE`.
- Soporte limitado: el modelo se ofrece tal cual para evaluacion en CEVA NeuPro-M, y las condiciones de soporte se gestionan a traves de un representante de CEVA.
- No se documentan resultados de benchmarks de codigo o matematicas (HumanEval, GSM8K) para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Llama-2-7b-hf-W4A8-g128
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
