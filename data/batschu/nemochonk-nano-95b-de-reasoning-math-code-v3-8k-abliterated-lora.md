# batschu/NemoChonk-Nano-95B-DE-Reasoning-Math-Code-v3-8k-Abliterated-LoRA

## Resumen

NemoChonk Nano 95B DE Reasoning Math Code v3 8K Abliterated LoRA es un adaptador LoRA de texto publicado por el usuario batschu sobre el checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de arquitectura Mistral 5 con expertos enrutados en formato MXFP4. El adaptador está entrenado para combinar seguimiento de instrucciones y razonamiento en alemán con matemáticas, programación, lógica y problemas STEM en inglés, según la model card del autor. El repositorio ocupa 0,5 GB y contiene un único LoRA de 113.484.800 parámetros FP32 distribuidos en 216 módulos, con rango 65 y alpha 130.

La edición "Abliterated" es una modificación sin entrenamiento adicional: se añadió una corrección de rango uno a 96 proyecciones de salida usando contrastes de activaciones emparejadas, inspirada en el enfoque direccional de Arditi et al. (2024) adaptado a la arquitectura multi-stream de NemoChonk. El objetivo declarado es reducir las respuestas de rechazo, aunque el autor advierte explícitamente de que el modelo puede seguir declinando peticiones y que la edición puede afectar a la precisión.

Es relevante porque muestra un caso poco común: un adaptador LoRA de razonamiento multilingüe (alemán/inglés) para un modelo MoE grande, con validación de perplejidad por dominio publicada y un mecanismo de edición conductual documentado con sondas pequeñas. No obstante, el proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y no hay benchmarks de precisión publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mistral 5 / NemoChonk) con adaptador LoRA sobre backbone congelado; expertos enrutados en MXFP4 |
| Parámetros totales | 95B en el modelo base (según el nombre del checkpoint); el adaptador LoRA tiene 113.484.800 parámetros FP32 en 216 módulos |
| Parámetros activos | A7B según el nombre del checkpoint base (aproximadamente 7B activos); no disponible el desglose exacto |
| Longitud de contexto | 8.192 tokens (secuencia máxima de entrenamiento); el ejemplo de inferencia usa un límite total de 2.048 tokens |
| Tipos de cuantización | MXFP4 en los expertos enrutados del checkpoint base; el adaptador se distribuye en FP32 |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `lora_adapter.safetensors` y `lora_config.json` con nombres nativos de módulo de NeMo AutoModel; no usa el layout estándar de PEFT |

Datos adicionales del adaptador: rango 65, alpha 130, factor de escala 2, paso final de entrenamiento 2.761 de 2.761, corrección de rango uno con dirección `local` y fuerza 0,50 aplicada a 96 proyecciones de salida (los primeros 64 componentes de cada par LoRA permanecen sin cambios).

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Mistral 5 con expertos enrutados almacenados en MXFP4 y una arquitectura descrita por el autor como "multi-stream". El adaptador LoRA se aplica sobre un backbone congelado y se carga mediante un loader propio (`load_adapter.py`), no mediante PEFT estándar. El entrenamiento original de la v3 usó una única NVIDIA RTX PRO 6000 Blackwell Server Edition, optimizador AdamW, learning rate pico de 5e-5, ocho ejemplos por paso de optimizador y una sola pasada planificada.

La mezcla de datos de la v3 incluye 18 datasets públicos orientados a razonamiento multilingüe, matemáticas, código competitivo, lógica y STEM, entre ellos `nvidia/Nemotron-Math-v2`, `open-r1/codeforces-cots`, `open-r1/verifiable-coding-problems-python_decontaminated-tested`, `Jackrong/GLM-5.1-Reasoning-1M-Cleaned`, `ianncity/GLM-5.2-Logic-Puzzles`, `KrynexLabs/KrynexAI-Science-Reasoning-32k`, `openeurollm/Dolci-Think-SFT-translated` y `openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1`. La model card indica que la mezcla v3 incluye programación general y no tiene un dataset dedicado de Godot. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación técnica destacable es la edición "abliterated": una corrección de rango uno añadida a 96 proyecciones de salida mediante contrastes de activaciones emparejadas, sin pasos de optimizador adicionales. El autor reporta que, en 16 sondas independientes de respuesta, las respuestas con frase de rechazo pasaron de 2/16 a 0/16, las respuestas vacías se mantuvieron en 0 y el margen medio de log-probabilidad por token subió de 0,905 a 1,065. El autor advierte que el emparejamiento de frases puede fallar y que estas sondas pequeñas no establecen una tasa general de rechazo.

## Capacidades

- Generación de texto y razonamiento en alemán e inglés, con modo de pensamiento (etiquetas think) según la model card.
- Matemáticas: entrenado con datasets como `nvidia/Nemotron-Math-v2` y `open-r1/codeforces-cots`.
- Programación: mezcla de código competitivo, depuración y trazas de coding (`DSFFGFG456/fable-5-coding-and-debugging-traces`, `Jackrong/Competitive-Programming-python-blend`, `open-r1/verifiable-coding-problems-python_decontaminated-tested`).
- Lógica y STEM: datasets de puzzles lógicos (`ianncity/GLM-5.2-Logic-Puzzles`) y razonamiento científico (`KrynexLabs/KrynexAI-Science-Reasoning-32k`).
- Seguimiento de instrucciones multilingüe alemán/inglés (`CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning`, `DGurgurov/Nemotron-Multilingual-Reasoning`, `MauroPello/multilingual-reasoning-gym-sft`).
- Edición conductual orientada a reducir rechazos, con caveats explícitos del autor sobre posibles efectos en precisión.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades; el adaptador es explícitamente "text-only".

## Casos de uso

- Razonamiento matemático en alemán para asistencia educativa: el adaptador combina instrucciones en alemán con resolución de problemas matemáticos, útil para tutores o generadores de ejercicios con explicaciones paso a paso en alemán.
- Generación y depuración de código en inglés: la mezcla incluye código competitivo y trazas de depuración, adecuada para pipelines de revisión de código o generación de tests en entornos de desarrollo.
- Resolución de problemas lógicos y STEM: los datasets de puzzles lógicos y razonamiento científico permiten usarlo en tareas de análisis estructurado, verificación de argumentos o problemas de física y química.
- Asistente técnico bilingüe alemán/inglés: para equipos que trabajan en ambos idiomas y necesitan un único modelo que responda con calidad en alemán y en inglés sin cambiar de checkpoint.
- Investigación sobre edición conductual de modelos: el adaptador sirve como caso de estudio reproducible de edición direccional tipo abliteration sobre una arquitectura MoE multi-stream, con sondas y perplejidad publicadas.
- Evaluación de adaptadores LoRA no PEFT: útil para equipos que necesitan integrar adaptadores con loader propio en NeMo AutoModel y validar compatibilidad de claves, rangos y valores finitos.
- Experimentos de razonamiento con presupuesto de contexto moderado: con 8.192 tokens de entrenamiento y un ejemplo de inferencia a 2.048 tokens, encaja en tareas de razonamiento de cadena corta o media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas de perplejidad sobre tokens de respuesta supervisada, comparando el adaptador original v3 con la versión abliterated:

| Dominio | Muestras | Tokens | PPL original v3 | PPL abliterated | Cambio |
|---|---:|---:|---:|---:|---:|
| Global | 218 | 431.322 | 1,970 | 1,972 | +0,10% |
| Código | 54 | 103.438 | 1,929 | 1,931 | +0,10% |
| Matemáticas | 51 | 140.411 | 1,857 | 1,859 | +0,11% |
| Lógica | 18 | 9.925 | 1,341 | 1,343 | +0,15% |
| STEM y razonamiento | 41 | 78.250 | 2,054 | 2,058 | +0,19% |
| Alemán | 54 | 99.298 | 2,201 | 2,202 | +0,05% |

El autor advierte de que estas medidas no miden precisión de resolución de problemas ni éxito de ejecución de código, y que los conjuntos de validación de alemán e inglés difieren, por lo que solo deben compararse las columnas emparejadas dentro de la tabla. Los datos completos están en `evaluation.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base ocupa aproximadamente 59 GiB en disco; con cuantización MXFP4 de los expertos enrutados, la inferencia requiere del orden de 60-70 GiB de VRAM para cargar el modelo completo, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: el entrenamiento original usó una NVIDIA RTX PRO 6000 Blackwell Server Edition; para inferencia se necesitan GPU con al menos 60-80 GiB, como A100 80GB, H100 80GB o RTX PRO 6000.
- No cabe en GPU de consumo (RTX 4090, 24 GB) con el checkpoint completo; no se documentan versiones GGUF ni cuantizaciones alternativas del adaptador.
- Opciones de despliegue: el autor proporciona `load_adapter.py` con un loader propio para NeMo AutoModel; el entorno de referencia incluye PyTorch, safetensors, NeMo AutoModel, Flash Linear Attention, mistral-common, Transformers, Triton y huggingface_hub (listado en `runtime.json`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa decodificación greedy sin caché KV y un límite total de 2.048 tokens, lo que sugiere que la inferencia de referencia no está optimizada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el adaptador se apoya en el checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 95B totales y aproximadamente 7B activos con expertos en MXFP4. No se conocen alternativas comparables documentadas en la información disponible para un adaptador LoRA alemán/inglés de razonamiento sobre esta arquitectura.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B DE v3 Abliterated LoRA (este) | 95B totales / ~7B activos (base); LoRA de 113,5M | 8.192 tokens de entrenamiento | `mistral-5-ecosystem-open-weight-license` | Hugging Face, 0 descargas |
| NemoChonk Nano 95B DE v3 LoRA (original) | Igual que el anterior | 8.192 tokens | `mistral-5-ecosystem-open-weight-license` | Hugging Face (enlazado en la model card) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | No disponible | `mistral-5-ecosystem-open-weight-license` | Hugging Face |

## Limitaciones y advertencias

- La edición abliterated puede degradar la precisión o producir respuestas inapropiadas; el propio autor lo advierte.
- El modelo puede seguir declinando peticiones pese a la edición; las sondas de 16 ejemplos no establecen una tasa general de rechazo y el emparejamiento de frases puede marcar respuestas normales como rechazos.
- Riesgo de alucinación no cuantificado: no hay benchmarks de precisión ni de ejecución de código publicados.
- Contexto limitado a 8.192 tokens de entrenamiento y 2.048 tokens en el ejemplo de inferencia; no apto para tareas que requieran ventanas largas.
- Solo alemán e inglés; no se documenta soporte de otros idiomas.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar sus términos antes de uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- El adaptador no usa el layout estándar de PEFT y requiere un loader propio (`load_adapter.py`); el autor recomienda inspeccionar los archivos Python antes de ejecutarlos.
- El checkpoint base es una descarga separada de aproximadamente 59 GiB y no está incluido en el repositorio del adaptador.
- El proyecto tiene 0 descargas y 0 likes, sin pipeline declarado ni validación externa; el soporte de la comunidad es nulo en el momento de la consulta.
- La mezcla v3 no incluye un dataset dedicado de Godot, por lo que no debe esperarse rendimiento específico en ese dominio.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/batschu/NemoChonk-Nano-95B-DE-Reasoning-Math-Code-v3-8k-Abliterated-LoRA
- Adaptador original v3: https://huggingface.co/batschu/NemoChonk-Nano-95B-DE-Reasoning-Math-Code-v3-8k-LoRA
- Checkpoint base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Paper de referencia de la edición direccional (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Archivos de validación en el repositorio: `evaluation.json`, `runtime.json`, `load_adapter.py`, `lora_adapter.safetensors`, `lora_config.json`
