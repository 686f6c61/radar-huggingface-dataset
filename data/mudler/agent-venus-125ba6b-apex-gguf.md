# mudler/Agent-Venus-125BA6B-APEX-GGUF

## Resumen
Agent-Venus-125BA6B-APEX-GGUF es una recopilación de cuantizaciones GGUF del modelo inclusionAI/Agent-Venus-125BA6B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 179.551.050.368 parámetros totales según los metadatos del Hub, publicada por mudler / equipo LocalAI bajo el proyecto APEX. El problema que resuelve es doble: permite ejecutar un modelo de ese tamaño fuera de infraestructura de centro de datos y aprovecha el esquema de precisiones por tensor y por capa de APEX para conservar calidad en las proyecciones críticas (atención, estado-espacio y expertos compartidos) mientras reduce el resto. La relevancia inmediata es que se trata de una preview sin evaluar: los ficheros están pensados para usuarios que quieran probar el modelo en llama.cpp con soporte `qwen4exp`, no como referencia de calidad. Una versión sin cuantizar del modelo base está en https://huggingface.co/inclusionAI/Agent-Venus-125BA6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con bloques state-space; perfil de capas compatible con `qwen4exp` en llama.cpp. Incluye bloque de multi-token-prediction y tabla n-gram por capa |
| Parametros totales | 179.551.050.368 (metadatos Hub); el nombre del repo indica 125B activos (dato del nombre, no confirmado en metadatos) |
| Parametros activos | 125B6B según el nombre del repo (no confirmado) |
| Longitud de contexto | No indicada; el ejemplo de ejecución usa `-c 32768` (32.768 tokens); no se ha verificado contexto largo |
| Tipos de cuantizacion | APEX por rol y capa: Q6_K, Q5_K, Q5_1, Q5_0, IQ4_XS, IQ4_NL, IQ3_S, IQ3_XXS, IQ2_S, Q8_0; tabla n-gram en IQ4_NL fijo (28,8 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | GGUF (llama.cpp estándar, sin runtime propietario) |

Ficheros publicados:

| Fichero | Tamaño (GB) | Routed experts, gate y up | Routed experts, down |
|---|---:|---|---|
| Agent-Venus-125BA6B-APEX-I-Balanced.gguf | 121,53 | Q6_K en primer y último bloque, Q5_K entre medias | Q5_1 en los bordes, Q5_0 en medio |
| Agent-Venus-125BA6B-APEX-I-Quality.gguf | 110,97 | Q6_K en bordes, Q5_K cerca de bordes, IQ4_XS en el centro | Q5_1 en bordes, Q5_0 cerca, IQ4_NL en centro |
| Agent-Venus-125BA6B-APEX-I-Compact.gguf | 95,31 | IQ3_S en bloques 0-38, IQ4_XS en bloques 39-47 | Q5_0 en bordes, IQ4_NL en centro |
| Agent-Venus-125BA6B-APEX-I-Mini.gguf | 87,29 | IQ2_S en bloques 0-9, IQ3_XXS en bloques 10-47 | IQ4_NL en todos los bloques |

Tamaño total del repo: 415,1 GB.

## Arquitectura y entrenamiento
El modelo base es un MoE de gran escala (179.551.050.368 parámetros totales en metadatos) que además de expertos enrutados incluye expertos compartidos, tensores de atención y tensores state-space, un bloque de multi-token-prediction y una tabla n-gram por capa. El modelo es de razonamiento (puede "pensar" antes de responder, según la model card) y su chat template propio se debe cargar con `--jinja`. No se dispone de datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada; esos datos corresponderían a la model card de inclusionAI/Agent-Venus-125BA6B.

La aportación de esta recopilación es la metodología APEX de cuantización selectiva por rol de tensor y capa: los tensores de atención y state-space permanecen en Q6_K o Q8_0 (Q4_K para los pequeños `ssm_beta_alpha` en las variantes menores), los expertos compartidos se mantienen en Q8_0 y solo los expertos enrutados se degradan según el nivel. Las variantes `I-` emplean una importance matrix calculada sobre el modelo BF16 con un conjunto de calibración mixto (texto general, chat, código, matemáticas y texto de tool calls). Dos componentes quedan fuera de la matriz de importancia: la tabla n-gram (es una búsqueda por fila, no un producto matricial) y el bloque de multi-token-prediction. La proyección down de los expertos tiene 640 columnas, por lo que solo admiten tipos con bloques de 32 elementos y no pueden bajar de aproximadamente 4,5 bits por peso: de ahí que la variante más pequeña siga pesando 87 GB. Todos los tipos son estándar de llama.cpp y los ficheros cargan sin runtime custom.

## Capacidades
- Generación de texto conversacional (tag `conversational` en el repositorio).
- Modo razonamiento/thinking: el modelo puede deliberar antes de responder; la model card menciona etiquetas think en el chat template.
- Tool calling: se comprobó un petición de tool call a través de `llama-server --jinja` con respuesta normal.
- Cálculo matemático y texto de tool calls incluidos en el conjunto de calibración, lo que sugiere cobertura de esas tareas (no evaluada).
- Multi-token prediction: el bloque está presente en todos los ficheros, aunque no se ha verificado su aceptación.
- Capacidad multimodal: no. Es una release solo de texto; no se incluye `mmproj`, por lo que no hay entrada de imagen.
- Idiomas: no se especifican en la información disponible.

## Casos de uso
- Asistente conversacional multi-turno en local: los ficheros cargan en llama.cpp con chat template `--jinja` y admiten ventanas de 32.768 tokens en el ejemplo de la model card, suficiente para mantener historiales largos de conversación.
- Agentes con tool calling: la verificación de `llama-server --jinja` devolviendo una tool call correcta permite integrar el modelo en orquestadores de agentes que necesiten llamar a funciones externas (APIs, buscadores, ejecutores de código).
- Razonamiento con paso previo de "pensamiento": útil en tareas de resolución de problemas donde el modelo debe deliberar antes de emitir la respuesta final; el chat template del modelo base gestiona ese modo.
- Razonamiento matemático asincrónico: el conjunto de calibración incluye matemáticas y el modelo es de razonamiento; puede usarse como asistente de resolución paso a paso en entornos de investigación sin acceso a la nube.
- Generación de código dentro de pipelines de desarrollo: la calibración incluye código y los ficheros pueden servir como backend de autocompletado o explicación de código en herramientas locales que consuman llama.cpp.
- Inferencia de exploración en estación de trabajo de gran capacidad: la variante Mini (87,29 GB) es la menor entrada para probar el modelo base antes de decidir si se pasa a la versión BF16 o a hardware superior.
- Evaluación comparativa de esquemas de cuantización APEX: las cuatro variantes (Balanced, Quality, Compact, Mini) permiten a un equipo de infraestructura medir empíricamente el compromiso entre tamaño y calidad, ya que la propia model card advierte de que no hay datos de perplejidad ni KL disponibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que es una preview sin evaluar: no hay perplejidad, KL-divergence, calidad de tarea ni velocidad medidos, y que los nombres de los niveles no son jerarquías de calidad. Lo único verificado es que cada fichero tiene 1086 tensores, que los tipos coinciden con los que reporta `llama-quantize` en dry run, que carga en llama.cpp en CPU, produce una respuesta coherente y una tool call normal. No se ha comprobado calidad de salida, velocidad en GPU, aceptación de multi-token-prediction ni contexto largo.

## Requisitos de hardware
- VRAM estimada para inferencia: como mínimo el tamaño del fichero más contexto y buffers. De 87,29 GB (Mini) hasta 121,53 GB (Balanced) solo en pesos.
- GPU recomendadas: no se indica ninguna; por tamaño encajan GPUs de 96 GB o más (H100 80 GB no alcanza las variantes mayores sin offload; A100 80 GB ídem; B200/GB200 o configuraciones multi-GPU son las candidatas para el peso completo). El ejemplo oficial es de CPU con `-ngl 99` y `-c 32768` como mera guía.
- ¿Cabe en consumer GPU? No: el fichero más pequeño es de 87,29 GB y supera a cualquier RTX 4090 (24 GB) o GPU consumer individual; requeriría sharding en varias GPUs o combinación de GPU con memoria del sistema/CPU.
- Opciones de despliegue: llama.cpp (build con soporte `qwen4exp` fusionado en agosto de 2026), `llama-server` con `--jinja`; no hay runtime propietario. Compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput: no disponibles; no se ha medido velocidad en GPU.

## Comparativa con modelos similares
No hay datos de benchmarks del modelo base ni de estas cuantizaciones en la información proporcionada, por lo que solo se pueden comparar características estructurales. Como alternativas de la misma categoría de MoE grande y texto-only, se pueden considerar otros modelos de razonamiento de escala similar, pero no dispongo de especificaciones contrastadas de esos modelos en la información de esta búsqueda.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B APEX GGUF (este) | 179,55 B totales (125B activos según nombre) | No especificado; ejemplo a 32.768 | Qwen Community License 1.0 | GGUF (4 variantes) | Sin evaluar |
| inclusionAI/Agent-Venus-125BA6B | Igual que el anterior | No disponible | Qwen Community License 1.0 | Safetensors (BF16) | No disponible |
| Alternativas de MoE grande | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es una preview sin evaluar: no hay perplejidad, KL-divergence, calidad de tarea ni velocidad. No usar como referencia de calidad ni asumir que los niveles Balanced/Quality/Compact/Mini tienen una calidad decreciente en ese orden.
- Solo texto: no hay `mmproj`, por lo que no admite entrada de imagen.
- Licencia Qwen Community License 1.0: hay que leerla antes de uso comercial; es una licencia de la familia Qwen con condiciones propias, no permisiva al estilo Apache 2.0 o MIT. El modelo base y esta cuantización comparten licencia.
- Requisitos de memoria elevados: la variante más pequeña pesa 87,29 GB, lo que excluye GPUs consumer individuales y exige configuración multi-GPU o desalojo a memoria del sistema.
- La matriz de importancia no cubre la tabla n-gram ni el bloque de multi-token-prediction; la tabla n-gram ocupa 28,8 GB fijos en IQ4_NL en todas las variantes.
- Los expertos down-projection no pueden bajar de ~4,5 bits por peso (640 columnas), lo que fija un suelo de tamaño.
- Capacidades de contexto largo no verificadas; el ejemplo usa 32.768 tokens.
- Idiomas soportados no documentados; sesgos no documentados.
- Riesgo de alucinación típico de modelos de razonamiento no evaluados; sin datos de calibrar.
- Requiere un build de llama.cpp con soporte `qwen4exp` (fusionado en agosto de 2026); builds antiguos no cargarán el modelo.
- El modelo base puede emitir razonamiento antes de responder (etiquetas think en el chat template); las aplicaciones deben gestionar ese modo y, si procede, filtrar el bloque de pensamiento.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/mudler/Agent-Venus-125BA6B-APEX-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- Equipo LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Checksums sha256 (de la model card):
  - I-Balanced: `340f89c18b8f6d30186cb991b396b6656ff973fe6b29aa0aa4f343c5fff173cf`
  - I-Quality: `9e3e0a19b05f34efbcc24a4b6712532311a2b7a736d5214a9c024db1653a7335`
  - I-Compact: `f934f407bbac68be2e6878ccec4323b52083d58109d75b6870fc1e3f1b2d900f`
  - I-Mini: `33a4fe4e16b9791cdbe491931e3aa5bb7dc6f657228a79b756003bb2cc67f76c`
