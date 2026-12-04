# CevaIP/Llama-2-7b-hf-W8A8-g128

## Resumen

Llama-2-7b-hf-W8A8-g128 es una version cuantizada en INT8 del modelo meta-llama/Llama-2-7b-hf, publicada por CevaIP (CEVA) como artefacto de entrada para su flujo de despliegue en hardware NeuPro-M. La cuantizacion se ha realizado con la herramienta propietaria CEVA LiteML (formato de checkpoint 2.0) mediante cuantizacion round-to-nearest (RTN) con escalas de activacion calibradas, pesos simetricos INT8 en grupos de 128 y activaciones simetricas dinamicas INT8 en grupos de 128.

El modelo conserva la arquitectura original de Llama 2 (transformer decoder-only denso, 6.738.415.680 parametros reales en safetensors) y mantiene en float16 las partes sensibles a la precision: embeddings, capas de normalizacion y cache KV. El checkpoint contiene 289 capas cuantizadas y el repositorio ocupa 7,0 GB. Su proposito no es servir como modelo generalista en la nube, sino como paso intermedio reproducible dentro de la cadena de exportacion a ONNX QDQ y compilacion con el compilador de grafos de CEVA para inferencia en el acelerador NeuPro-M.

La relevancia practica es acotada pero clara: ofrece una receta reproducible (recipe.yaml incluido) y una evaluacion de recuperacion de precision frente al modelo base, con una perdida de perplejidad de solo +1,7% en wikitext-2 y una recuperacion del 99-100% en tareas de lm-evaluation-harness. Es util para equipos que integren Llama 2 en silicio de borde con NeuPro-M y necesiten verificar la perdida de calidad antes de compilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2), cuantizado INT8 W8A8-g128 |
| Parametros totales | 6.738.415.680 (dato real de safetensors) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; el export ONNX usa `--context_len` configurable (ejemplo con 2048) y la evaluacion se hace con ventanas de 1024 tokens |
| Tipos de cuantizacion | INT8 pesos simetricos grupo 128 con escalas float16; activaciones INT8 simetricas dinamicas grupo 128; lm_head INT8 simetrico por canal; embeddings, norms y KV cache en float16 |
| Idiomas soportados | No disponible (el modelo base Llama 2 esta entrenado mayoritariamente en ingles; la model card no declara idiomas) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (checkpoint LiteML formato 2.0); exportable a ONNX QDQ opset 21 |

## Arquitectura y entrenamiento

El modelo no se ha entrenado: es una cuantizacion post-entrenamiento (PTQ) del checkpoint meta-llama/Llama-2-7b-hf. La arquitectura subyacente es el transformer decoder-only de Llama 2 con 7B parametros, attention multi-cabeza con RoPE, normalizacion RMSNorm y SwiGLU en el MLP. La cuantizacion usa round-to-nearest (RTN) para pesos con escalas simetricas por grupo de 128 canales, y activaciones simetricas dinamicas por grupo de 128. Los productos de atencion `matmul_qkt` y `matmul_pv` no cuantizan pesos pero si activaciones (dinamicas por cabeza y token en qkt; estaticas por tensor en pv). `lm_head` usa pesos INT8 por canal y activaciones estaticas por tensor. Embeddings, capas de normalizacion y cache KV permanecen en float16.

La calibracion se realizo con el 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens, usando CEVA GenAI Model Factory 0.8.0 y LiteML 30.5.0. El checkpoint resultante (289 capas cuantizadas) es la entrada del flujo NeuPro-M: exportacion a un unico grafo ONNX QDQ con longitud de secuencia simbolica y cache KV estatica dimensionada en `--context_len`, seguida de compilacion con el compilador de grafos de CEVA. No hay innovaciones de decodificacion especulativa ni atencion lineal; la contribucion tecnica es la receta de cuantizacion y la integracion con el compilador de hardware.

## Capacidades

- Generacion de texto autoregresiva en ingles (heredadas de Llama 2 7B).
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y matematicas a nivel de modelo base de 7B.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues no declaradas; el modelo base esta principalmente en ingles.
- No tiene modo thinking, vision ni audio.
- Capacidad operativa clave: exportacion a ONNX QDQ para despliegue en NeuPro-M.

## Casos de uso

- Despliegue en silicio de borde con NeuPro-M: el checkpoint se exporta a ONNX QDQ y se compila con el compilador de CEVA para ejecutar Llama 2 7B en el acelerador con pesos INT8 y cache KV en float16, reduciendo el ancho de banda de memoria frente al modelo en float16.
- Verificacion de perdida de precision antes de compilar: el equipo puede ejecutar `genai-evaluate` sobre este checkpoint y comparar perplejidad y tareas de lm-evaluation-harness con el modelo base para decidir si la cuantizacion es aceptable para su producto.
- Generacion de texto embebida en dispositivos: al caber en un repo de 7,0 GB y mantener embeddings y KV cache en float16, es apto para asistentes locales con contexto moderado (1024-2048 tokens) en hardware NeuPro-M.
- Reproduccion de la receta de cuantizacion: el `recipe.yaml` incluido permite regenerar el checkpoint con la misma calibracion (10% de wikitext-2, ventanas de 1024) y auditar resultados con las versiones exactas de las herramientas.
- Base para experimentos de cuantizacion PTQ: sirve como referencia de recuperacion de precision (perplejidad +1,7%, recuperacion 99-100% en tareas de eleccion multiple) para comparar otras recetas W8A8.
- Evaluacion de integracion con transformers y TGI: al estar etiquetado como `text-generation-inference` y `endpoints_compatible`, se puede cargar con la integracion de LiteML en transformers para pruebas de pipeline antes del paso a hardware.

## Benchmarks y rendimiento

| Benchmark | Metrica | Llama-2-7b-hf (base) | W8A8-g128 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 6,098 | 6,201 | +1,7% (cambio relativo) |
| arc_easy | acc_norm | 73,78 | 74,37 | 100,8% |
| hellaswag | acc_norm | 76,17 | 76,19 | 100,0% |
| piqa | acc | 78,13 | 77,86 | 99,7% |
| openbookqa | acc_norm | 44,00 | 43,60 | 99,1% |
| winogrande | acc | 69,30 | 68,59 | 99,0% |

Perplejidad medida en el split de test completo de wikitext-2-raw-v1 con ventanas no solapadas de 1024 tokens. Exactitudes en porcentaje con lm-evaluation-harness, cada tarea con su numero de shots por defecto. La recuperacion es la puntuacion de este modelo como proporcion de la del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7,0 GB; en GPU la carga en transformers requiere aproximadamente 7-8 GB para pesos mas overhead de activaciones y cache KV en float16, lo que crece con la longitud de contexto.
- GPU recomendadas: para evaluacion en transformers, una RTX 4090 (24 GB) o A100/H100 son suficientes; el objetivo real de despliegue es el acelerador CEVA NeuPro-M, no GPU.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) para contexto moderado.
- Opciones de despliegue: transformers con la integracion `liteml.ailabs_liteml.hf` importada antes de `from_pretrained`; exportacion a ONNX QDQ con `genai-export` y compilacion con el compilador de grafos de CEVA para NeuPro-M; etiquetado como compatible con text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Llama-2-7b-hf-W8A8-g128 | 6,74B | configurable en export (ej. 2048) | INT8 W8A8-g128 | llama2 | Hugging Face, 4 descargas |
| meta-llama/Llama-2-7b-hf | 6,74B | 4096 | float16 | llama2 | Hugging Face, ampliamente usado |
| Otras cuantizaciones W8A8 de Llama 2 7B | 6,74B | 4096 | INT8 W8A8 | llama2 | Variables segun autor |

La comparativa con otras recetas W8A8 concretas no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medible es la perdida de perplejidad (+1,7%) y la recuperacion del 99-100% en tareas de eleccion multiple, a cambio de un checkpoint INT8 orientado a compilacion en NeuPro-M.

## Limitaciones y advertencias

- Requiere LiteML instalado y su integracion de HuggingFace importada antes de `from_pretrained`; sin ello el checkpoint no carga en transformers.
- El checkpoint esta pensado como entrada del flujo NeuPro-M; su uso fuera de ese flujo (por ejemplo, en vLLM o llama.cpp) no esta documentado y puede no ser compatible.
- Hereda los sesgos y el riesgo de alucinacion de Llama 2 7B; no se ha realizado un ajuste adicional.
- Capacidades multilingues no declaradas; el modelo base esta principalmente en ingles.
- La cuantizacion introduce una perdida medible de calidad: perplejidad +1,7% y recuperacion de hasta el 99,0% en winogrande.
- Los numeros de evaluacion dependen de las versiones exactas de las herramientas (GenAI Model Factory 0.8.0 y LiteML 30.5.0); otras versiones pueden dar resultados distintos.
- Licencia llama2: el uso comercial esta sujeto a los terminos de la Llama 2 Community License, incluidos los requisitos de atribucion ("Built with Llama") y las restricciones de la licencia.
- El soporte se ofrece "as is" para evaluacion en NeuPro-M; los terminos de soporte se gestionan con un representante de CEVA.
- Solo 4 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Llama-2-7b-hf-W8A8-g128
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Licencia Llama 2: incluida en el repositorio como `LICENSE`
