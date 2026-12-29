# Ghost776/DeepSeek-V4.1-Flash-1017-Compact-Coder-192E

## Resumen

DeepSeek-V4.1-Flash-1017-Compact-Coder-192E es una versión podada y cuantizada en GGUF del modelo DeepSeek-V4.1-Flash-1017 (763B de parámetros, arquitectura MoE con 40 capas y 384 expertos enrutados por capa), publicada por el usuario Ghost776 y orientada específicamente a tareas de código y comportamiento agéntico. La modificación principal consiste en una poda de expertos (expert pruning) mediante puntuación REAP: se conservan 192 de los 384 expertos enrutados por capa y se eliminan el resto, sin reentrenamiento ni recuantización posterior.

El resultado es un modelo de 476,66 mil millones de parámetros totales (metadatos del Hub) empaquetado en 3 shards GGUF con cuantización UD-IQ2_XXS, construido a partir del build de Unsloth, y que incluye la tabla Engram como shard final auto-detectado. Es relevante para desarrolladores con hardware limitado que quieran ejecutar inferencia de un MoE de gran tamaño en modo híbrido GPU+CPU y centrado en código, aunque el autor advierte que la poda sacrifica calidad generalista y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados por capa en el modelo base) |
| Parametros totales | 476.664.407.664 (según metadatos del Hub); modelo base de 763B |
| Parametros activos | No disponible (top-6 expertos enrutados por token por defecto; opción de top-5) |
| Longitud de contexto | No disponible de forma específica; el ejemplo de ejecución emplea `-c 32768` (32.768 tokens) |
| Tipos de cuantizacion | UD-IQ2_XXS (aproximadamente 2 bpw); tabla Engram en IQ4_NL |
| Idiomas soportados | No disponibles (el autor advierte de degradación en chat no inglés y traducción) |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards, divididos con patrón `-0000X-of-00003`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de DeepSeek-V4.1-Flash-1017: 40 capas con 384 expertos enrutados cada una y una tabla Engram de n-gramas. La modificación realizada es exclusivamente estructural: se conservan 192 de los 384 expertos enrutados por capa mediante una lista de conservación (keep-list) calculada con puntuación REAP `mean g_e*||f_e||` sobre estadísticas de routing de un conjunto de calibración de código (`reap-codezh.json`) y generalista (`reap-calib-all.json`). Concretamente, se mantienen los 176 expertos mejor puntuados en código por capa más 16 expertos generalistas de reserva, que sustituyen al mismo número de expertos de código peor clasificados.

El proceso de construcción es un troceado de expertos byte a byte (streaming byte-exact expert slicing) sobre el build GGUF UD-IQ2_XXS de Unsloth, sin reentrenamiento ni recuantización; las filas del router (`ffn_gate_inp`) y los sesgos de selección (`exp_probs_b(_vl)`) se recortan para ajustarse al nuevo número de expertos. El enrutamiento por token mantiene el top-6 del modelo base, con un conmutador opcional en tiempo de ejecución para top-5 mediante `--override-kv deepseek41.expert_used_count=int:5`. La tabla Engram se monta como el último shard del conjunto y se detecta automáticamente al cargar. El autor declara verificación estructural y byte-exact contra los shards originales: 960 bloques de expertos podados y 5 tensores de shard completo hasheados, con 0 errores en las comprobaciones de tensores, offsets y conteos.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`), con plantilla de chat incluida desde los metadatos GGUF.
- Programación y tareas de código: es el dominio objetivo de la poda de expertos.
- Comportamiento agéntico y razonamiento multi-paso, también objetivo explícito de la poda.
- Enrutamiento MoE configurable: top-6 expertos activos por token por defecto y conmutador opcional a top-5.
- Soporte de la tabla Engram de n-gramas integrada en el conjunto de shards (carga automática).
- Capacidades visuales/multimodales: reducidas o desactivadas, ya que el proyector `mmproj` no se incluye en el repositorio.
- Capacidades multilingües: degradadas según el propio autor (prosa, chat no inglés y traducción sufren pérdida medible).
- Tool calling / function calling: no se documenta de forma explícita en la información disponible.

## Casos de uso

- Asistencia de código en editor o IDE: el modelo puede completar y explicar código en local sobre hardware con 86,7 GB de pesos transformer más la tabla Engram opcional en disco, adecuado para equipos con GPU de consumo y RAM abundante.
- Generación de código en producción con pipelines de CI/CD: al ser un GGUF compatible con llama.cpp, puede invocarse desde scripts de revisión de código o generación de tests sin depender de API externa.
- Agentes de desarrollo automatizados: el comportamiento agéntico es uno de los dominios preservados por la poda, por lo que encaja en tareas de edición de ficheros, ejecución de comandos y bucles de corrección multi-paso.
- Estudio de poda de expertos y routing MoE: la publicación de `keeplist.json` con los IDs exactos por capa y su procedencia permite reproducir y comparar metodologías REAP frente a la lista alternativa del repositorio ISTA-DASLab.
- Evaluación de cuantizaciones extremas (~2 bpw): útil para investigadores que midan la degradación de calidad de un MoE grande al bajar a UD-IQ2_XXS y podar la mitad de los expertos.
- Despliegue local con `llama-server` para pruebas de integración: el shard de la tabla Engram se carga automáticamente y se puede iniciar con `-ngl 0` en GPUs pequeñas para inferencia híbrida GPU+CPU.
- Experimentación con `--override-kv` para top-5 expertos: útil para caracterizar el compromiso entre latencia, memoria y calidad de routing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara únicamente verificaciones estructurales y byte-exact (960 bloques de expertos podados hasheados, 5 tensores de shard completo hasheados, 0 errores en comprobaciones de tensores, offsets y conteos) y una sección de hardware probado que aparece truncada en la información disponible.

## Requisitos de hardware

- Pesos transformer: 86,7 GB; tabla Engram: 110,6 GB adicional (se leen pocas filas por token y puede residir en disco con streaming SSD).
- El autor indica que el conjunto está dimensionado para inferencia híbrida GPU+CPU a ~2 bpw.
- Recomendación inicial del autor: usar `-ngl 0` en GPUs pequeñas (la lista de hardware probado de la model card aparece truncada en la información disponible).
- GPU recomendadas: no especificadas en la información disponible. Por volumen de pesos, un despliegue completo en VRAM requiere GPU de clase servidor (A100/H100 de 80 GB o superiores no bastan para los pesos transformer de 86,7 GB más Engram); no cabe íntegro en GPUs de consumo como la RTX 4090.
- Opciones de despliegue: llama.cpp con `llama-server`, builds b12233+ para carga de Engram (`--ple`, PR #31185) y PR #30817 para tablas MXFP8; builds recientes (b13735+) verificados para la arquitectura DeepSeek-V4.1. El conjunto no necesita la bandera `--ple` porque la tabla Engram es el shard final.
- Ejemplo de ejecución del autor: `llama-server -m ...-00001-of-00003.gguf -c 32768 -ngl 0 -fa on`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Compact-Coder-192E (este) | 476,66B (metadatos Hub); 192/384 expertos por capa | No documentado; ejemplo con 32.768 tokens | Código y agéntico, poda REAP, GGUF UD-IQ2_XXS | MIT | Hugging Face (autor Ghost776) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 763B MoE | No disponible | Modelo completo generalista | MIT | Hugging Face (deepseek-ai) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF | No disponible | No disponible | Poda RCO alternativa, orientada a código | MIT | Hugging Face (ISTA-DASLab) |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | 763B (sin poda) | No disponible | Cuantizaciones GGUF completas (UD-IQ2_XXS y otras) | MIT | Hugging Face (Unsloth) |

## Limitaciones y advertencias

- No es el modelo base: la poda de expertos intercambia calidad generalista por capacidad en código; el propio autor advierte de degradación medible en prosa, chat no inglés y traducción.
- Capacidades visuales/multimodales reducidas o desactivadas: el proyector `mmproj` no está incluido en el repositorio.
- Riesgo de alucinación: no hay datos de evaluación publicados que lo cuantifiquen, por lo que debe validarse en el dominio de destino antes de producción.
- Cuantización extremadamente agresiva (~2 bpw) que puede degradar la precisión adicionalmente respecto a cuantizaciones mayores.
- Requisitos de memoria elevados pese a la poda: 86,7 GB de pesos transformer más 110,6 GB de tabla Engram (con streaming SSD como mitigación); no cabe en GPU de consumo individual.
- Requiere versiones recientes de llama.cpp (b12233+ para Engram, b13735+ verificada para DeepSeek-V4.1); builds antiguos pueden fallar al cargar.
- El recuento de expertos por capa es global en llama.cpp, por lo que el modelo asume 192 expertos uniformes por capa.
- Licencia MIT: sin restricciones de uso comercial conocidas, pero la responsabilidad sobre la calidad degradada es del usuario.
- Modelo con 0 descargas y 1 like en el Hub en el momento de los datos: sin validación comunitaria extensa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Ghost776/DeepSeek-V4.1-Flash-1017-Compact-Coder-192E
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017 (revisión `08c8657f02291e11b6f6b63e0e16014f8e748518`)
- Build GGUF de origen: unsloth/DeepSeek-V4.1-Flash-1017-GGUF (revisión `dfcee0ec8d6b874c6663eca0fc55d90ab32534c8`)
- Dataset de calibración de poda: dataset:cliecy/DeepSeek-V4.1-Flash-1017-pruning-eval (revisión `c77d9fca90d14fe858d32af08d519f000d49caef`)
- Keep-list alternativa de comparación: ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF (revisión `dbc771c5553d03c9539037bba2fd7805ad8c4501`)
- Ficheros del repositorio: `expert-selection/keeplist.json`, `chat_template.jinja`, `RUN-EXAMPLES.md`
- Referencias de llama.cpp citadas en la model card: PR #31185 (`--ple` Engram) y PR #30817 (tablas MXFP8)
