# dryson/redmask-coder-merged

## Resumen

`dryson/redmask-coder-merged` es un checkpoint fusionado de aproximadamente 9,65 mil millones de parámetros, publicado por el usuario dryson como alias heredado de la línea de modelos de codificación "redmask". Se genera al integrar el adaptador LoRA `dryson/redmask-coder` en su checkpoint base, cuyo nombre el autor declara no publicar de forma intencionada. El resultado es un modelo autónomo en formato BF16 safetensors que se carga directamente con `AutoModelForCausalLM.from_pretrained`, sin necesidad de aplicar adaptadores.

El modelo está orientado a generación de código, con especial énfasis en escenas de Three.js, escenas 3D "kawaii", instrucciones de Python y flujos "zet-v4". Los metadatos del Hub lo etiquetan como `qwen3_5` e `image-text-to-text`, aunque la model card lo describe únicamente como un modelo de generación de texto tipo CausalLM. Su relevancia es limitada: el propio autor advierte de que no es un modelo de codificación para producción y que la evaluación se redujo a dos prompts cortos, sin puntuaciones de benchmarks propias.

La licencia declarada es MIT, con la advertencia de que siguen aplicando las licencias del modelo base y del dataset de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (etiqueta de Hub `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo; evaluación realizada en 4-bit NF4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (sujeta a licencias del modelo base y del dataset) |
| Formato de pesos | safetensors (shards BF16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificarla como un transformer causal compatible con `transformers` y `AutoModelForCausalLM`. Los metadatos del Hub incluyen la etiqueta `qwen3_5` y la tarea `image-text-to-text`, pero la documentación del autor no confirma capacidades multimodales ni describe la arquitectura subyacente.

El entrenamiento consistió en ajuste por instrucciones sobre 5.000 ejemplos del dataset `dryson/redmask-coder-data`, que abarca escenas de Three.js, escenas 3D kawaii, instrucciones de Python y flujos zet-v4. Se realizaron 100 pasos de QLoRA con rango 32, alpha 64 y tasa de aprendizaje 5e-5, alcanzando una pérdida final de entrenamiento de aproximadamente 1,43. El checkpoint publicado es el resultado de fusionar ese adaptador LoRA con su modelo base, cuyo nombre el autor no revela.

## Capacidades

- Generación de texto y código en formato conversacional, con plantilla de chat (`apply_chat_template`).
- Generación de escenas de Three.js y escenas 3D kawaii, según los datos de ajuste.
- Generación de código Python e instrucciones relacionadas con flujos zet-v4.
- Razonamiento conversacional básico: la evaluación del autor muestra preámbulos de razonamiento coherentes, aunque sin código completo en 160 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidad multimodal: los metadatos del Hub indican `image-text-to-text`, pero la model card no la documenta y no disponible confirmación.

## Casos de uso

- Prototipado de escenas Three.js: el modelo puede generar código de escenas 3D básicas (por ejemplo, un cubo rotatorio) a partir de instrucciones en lenguaje natural, gracias al ajuste específico sobre escenas Three.js del dataset de entrenamiento.
- Exploración de escenas 3D estilizadas: su ajuste sobre escenas kawaii lo hace utilizable para generar borradores de código de escenas 3D con estética concreta, siempre con revisión manual posterior.
- Asistencia de código Python en entornos de experimentación: puede producir fragmentos de código Python para tareas acotadas, útil en cuadernos o pruebas internas donde no se exija fiabilidad de producción.
- Generación de ejemplos de flujos zet-v4: el ajuste incluye este tipo de flujos, por lo que sirve para generar plantillas o borradores de configuración que luego se validan a mano.
- Evaluación comparativa de modelos pequeños: al ser un checkpoint de ~9,65B en safetensors, puede usarse como referencia en experimentos de cuantización (BF16 frente a 4-bit NF4) y de fusión de LoRA.
- Educación y demostraciones: útil para ilustrar el proceso de fusión de un adaptador LoRA en su checkpoint base y la carga directa con `transformers` en entornos docentes.
- Base para ajuste adicional: al ser un modelo autónomo con licencia MIT declarada, puede servir como punto de partida para nuevos ajustes experimentales, verificando antes las licencias del modelo base no revelado.

## Benchmarks y rendimiento

El autor publica resultados con `lm-evaluation-harness` (0.4.14.dev0) en una única NVIDIA T4, con 100 ejemplos por tarea en las tareas "core" y 50 en las "expanded". Todos los modelos independientes se evaluaron en fp16 salvo `redmask-coder-merged`, cargado en 4-bit NF4. El error estándar estimado es de 0,04-0,07, por lo que diferencias inferiores a 0,05 no son significativas.

### Tareas core (n=100 por tarea, `acc_norm`)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-1-flash | 0,80 | 0,68 | 0,84 |

### Tareas ampliadas (n=50 por tarea)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl (menor es mejor) |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| zet-1.1-flash | 0,72 | 0,50 | 0,56 | 0,44 | 11,66 |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-1-flash | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |

Nota: la tabla publicada no incluye una fila específica para `redmask-coder-merged`; la fila `redmask-1-flash` corresponde al lanzamiento canónico al que apunta este alias. No se ejecutaron TerminalBench, DeepSWE, GSM8K ni HumanEval. Los resultados brutos están en el dataset `dryson/model-benchmarks`.

## Requisitos de hardware

- VRAM estimada: unos 19,3 GB para cargar los pesos BF16 completos (tamaño del repo), más memoria para el contexto y la caché KV; en cuantización 4-bit NF4, el uso de pesos baja aproximadamente a 5-6 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, con margen ajustado).
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en BF16 con contexto moderado; en cuantización 4-bit puede caber en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070), aunque el autor no publica mediciones de memoria.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado por el autor); vLLM, llama.cpp, Ollama y TGI no están documentados ni confirmados para este checkpoint.
- Latencia y throughput: no disponibles. La evaluación se realizó en una única NVIDIA T4 en 4-bit NF4 sin publicar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ARC-e / HellaSwag / PIQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redmask-coder-merged (este) | ~9,65B | no disponible | No evaluado por separado; el alias apunta a redmask-1-flash: 0,80 / 0,68 / 0,84 | MIT (sujeta a upstream) | Hugging Face |
| redmask-1-flash (lanzamiento canónico) | no disponible | no disponible | 0,80 / 0,68 / 0,84 | no disponible | Hugging Face |
| zet-1.1-flash | no disponible | no disponible | 0,78 / 0,65 / 0,73 | no disponible | Hugging Face |
| zet-1-granite-v4 | no disponible | no disponible | 0,77 / 0,58 / 0,73 | no disponible | Hugging Face |

La comparación se limita a los modelos de la misma familia publicados por el mismo autor, ya que no se dispone de datos de modelos externos en la información proporcionada. Las diferencias entre `redmask-1-flash` y `zet-1.1-flash` en estas tareas están dentro o cerca del margen de error declarado (0,04-0,07).

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo se evaluó solo con dos prompts cortos y que no se reclaman puntuaciones de benchmarks propios.
- La evaluación mostró preámbulos de razonamiento coherentes pero ningún código terminado en 160 tokens, lo que sugiere dificultad para completar tareas de código en ventanas de generación cortas.
- El autor declara que no es un modelo de codificación para producción y recomienda verificar cada comando y archivo generado.
- El nombre del checkpoint base no se publica, lo que impide auditar la procedencia de los pesos y las licencias aplicables más allá de la MIT declarada.
- La licencia MIT del checkpoint está sujeta a las licencias del modelo base y del dataset de origen, cuyos términos no se detallan.
- Los metadatos del Hub indican `qwen3_5` e `image-text-to-text`, pero la model card no documenta arquitectura ni capacidades multimodales; existe una discrepancia no resuelta.
- Los benchmarks publicados usan muestras pequeñas (50-100 ejemplos), con error estándar de 0,04-0,07, y no se ejecutaron GSM8K, HumanEval, TerminalBench ni DeepSWE.
- La fila `redmask-1.0` muestra un rendimiento anómalo (LAMBADA acc 0,00, perplejidad 4,41e6), lo que sugiere problemas de evaluación o de modelo en esa variante concreta.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/redmask-coder-merged
- Lanzamiento canónico: https://huggingface.co/dryson/redmask-1-flash
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/redmask-coder-data
- Resultados brutos de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
