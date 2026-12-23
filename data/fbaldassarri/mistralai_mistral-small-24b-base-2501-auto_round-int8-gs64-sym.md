# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int8-gs64-sym

## Resumen

Esta ficha describe una versión cuantizada a INT8 del modelo base `mistralai/Mistral-Small-24B-Base-2501`, publicada por el usuario `fbaldassarri`. Se trata de una cuantización de solo pesos (weight-only quantization, WoQ) realizada con el algoritmo SignRound de Intel AutoRound v0.17.0, con 8 bits, tamaño de grupo 64 y cuantización simétrica. El objetivo es reducir la huella de memoria del modelo original de 24 mil millones de parámetros para facilitar su despliegue en hardware Intel (CPU, iGPU Arc y NPU de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.

El modelo subyacente es un transformer causal de arquitectura Mistral, orientado a generación de texto y entrenado exclusivamente en inglés según los metadatos del repositorio. Al ser una versión cuantizada de un modelo base (no instruct), no incorpora plantilla de chat ni ajuste por instrucciones: debe utilizarse con texto crudo como continuación de prompt.

Su relevancia radica en que permite ejecutar un modelo de 24B en entornos con memoria limitada manteniendo un formato de pesos compatible con `transformers` y con el ecosistema de inferencia de Intel. La cuantización se calibró con 64 muestras, 200 iteraciones y secuencia de 256 tokens sobre CPU en `bfloat16`, con una duración registrada de aproximadamente 980 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Mistral), `model_type: mistral` |
| Parametros totales | 24B en el modelo base; 7.334.220.800 parámetros reportados en metadatos del Hub para este artefacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | INT8, WoQ (weight-only), group size 64, simétrica, método SignRound (AutoRound) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Mistral con 24 mil millones de parámetros. Esta publicación no reentrena el modelo: aplica una cuantización de solo pesos en la que las activaciones permanecen en `bfloat16` y los pesos se almacenan en INT8 con cuantización simétrica por grupos de 64 elementos. El algoritmo empleado es SignRound, implementado en Intel AutoRound v0.17.0, que optimiza los factores de escala mediante descenso de gradiente por signos (SignSGD) durante 200 iteraciones.

La calibración se realizó con 64 muestras de longitud 256, batch size 2 y dispositivo CPU, cargando el modelo en `torch.bfloat16`. La telemetría de reconstrucción por bloque (40 bloques) reporta una pérdida final media de 1e-05, con un máximo de 8e-05 en el bloque 39; la optimización SignSGD redujo la pérdida media por bloque en un factor de 1,81 respecto al redondeo directo (round-to-nearest). El bloque 39 aparece como el más degradado, con una mejora de solo 1,20×. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva y continuación de prompt (modelo base, sin formato de chat).
- Razonamiento y conocimiento general heredados del modelo base Mistral Small 24B.
- Generación de código y matemáticas como capacidades del modelo base, aunque no se documentan métricas específicas en esta ficha.
- Soporte multilingüe limitado: los metadatos declaran únicamente inglés.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- No se documentan capacidades de visión, audio ni agentes multi-paso.
- Inferencia optimizada para hardware Intel: CPU, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost en Core Ultra (OpenVINO).

## Casos de uso

- Continuación de texto y generación de documentos en inglés: al ser un modelo base, se usa con prompts crudos para completar párrafos, informes técnicos o borradores, aprovechando el conocimiento de un modelo de 24B con pesos INT8.
- Despliegue en equipos con CPU Intel sin GPU dedicada: la cuantización INT8 con group size 64 reduce el espacio de memoria frente a `bfloat16`, permitiendo ejecutar el modelo en estaciones de trabajo con RAM suficiente mediante intel-extension-for-pytorch.
- Inferencia en portátiles con Core Ultra y NPU: el artefacto está preparado para ejecutarse vía OpenVINO en la NPU AI Boost, lo que facilita prototipos locales de generación de texto con bajo consumo.
- Evaluación de calidad de cuantización: los indicadores por bloque permiten comparar la degradación introducida por INT8 frente al modelo original en tareas de perplejidad o generación, útil para validar pipelines de cuantización en producción.
- Base para ajuste fino posterior (fine-tuning) en entornos con recursos limitados: al mantener compatibilidad con `transformers` y safetensors, puede servir como punto de partida para adaptaciones con LoRA sobre el modelo cuantizado o como referencia para comparar con el modelo en `bfloat16`.
- Generación de código en pipelines internos: aunque no hay métricas publicadas, el modelo base de 24B puede integrarse en scripts de autocompletado o generación de fragmentos de código en inglés, siempre que se valide su calidad frente al modelo original.
- Reproducción de experimentos de cuantización: la model card incluye una receta completa con AutoRound y un pipeline de orquestación, útil para investigadores que quieran replicar la cuantización con los mismos hiperparámetros (bits=8, group_size=64, sym=True, nsamples=64, iters=200).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente incluye métricas internas de reconstrucción de AutoRound (pérdida por bloque), no evaluaciones estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al tratarse de pesos INT8 con group size 64, el almacenamiento de pesos ronda los 24 GB en el modelo base de 24B (los metadatos del Hub reportan 7.334.220.800 parámetros y un tamaño de repo de 28,7 GB, por lo que la huella real debe verificarse en el repositorio). Se recomienda al menos 32 GB de RAM o VRAM para cargar el modelo completo con overhead de activaciones en `bfloat16`.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD en la model card; el artefacto está orientado a CPU Intel, iGPU Arc y NPU Core Ultra. El pipeline de cuantización permite opcionalmente `--cuda` y `--rocm`, pero la inferencia documentada es para hardware Intel.
- Cabe en GPU consumer: no disponible como dato confirmado; con 24B en INT8, una GPU de 24 GB (por ejemplo RTX 4090) podría ser justa y requeriría verificación, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, intel-extension-for-pytorch para CPU/iGPU Arc, OpenVINO para NPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la model card, aunque el tag `text-generation-inference` aparece en los metadatos del Hub.
- Latencia y throughput: no disponibles. La cuantización tardó 58.819,5 s (980,3 min) en CPU, dato de calibración, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int8-gs64-sym` | 24B (base), 7.334.220.800 en metadatos | no disponible | INT8 WoQ, gs64, simétrica | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `mistralai/Mistral-Small-24B-Base-2501` | 24B | no disponible | `bfloat16` original | Apache 2.0 | Hugging Face (modelo oficial) |
| Otras cuantizaciones INT8 de Mistral Small 24B | 24B | no disponible | INT8 (AutoGPTQ, AWQ, etc.) | Apache 2.0 | no disponible en la información proporcionada |

La comparativa se limita al modelo base original y a la categoría genérica de cuantizaciones INT8; no se dispone de datos de rendimiento comparado ni de otras publicaciones concretas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no responde a instrucciones ni mantiene formato de chat; requiere prompts de continuación.
- Idioma limitado a inglés según los metadatos; el rendimiento en castellano no está garantizado.
- La cuantización INT8 introduce degradación: el bloque 39 muestra una pérdida de reconstrucción notablemente superior a la mediana (8e-05 frente a ~0), lo que puede afectar a la calidad en ciertas capas.
- No hay benchmarks publicados que permitan cuantificar la pérdida de calidad frente al modelo original en tareas downstream.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente también es Apache 2.0; conviene verificar los términos del modelo original de Mistral.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria.
- La model card declara `inference: false` en los metadatos, aunque incluye un ejemplo de uso con `transformers`; conviene verificar la compatibilidad real antes de desplegar.
- El pipeline de reproducción apunta a un repositorio externo (`git.epicdynamic.com`), no al repositorio oficial de Intel AutoRound; la reproducibilidad byte a byte no está garantizada fuera de ese entorno.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int8-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de cuantización: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
