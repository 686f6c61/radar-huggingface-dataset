# altomek/Swift-Inkling-2-Mini-Uncensored-basalt

## Resumen

Swift-Inkling-2-Mini-Uncensored-basalt es un empaquetado en formato Basalt (`.basalt`) del modelo multimodal Swift-Inkling-2-Mini-Uncensored, un finetune de Swift-Inkling-2-Mini (de ukisai) al que se le ha fusionado el adaptador LoRA de abliteración `OpenUncensored/Inkling-2-Mini-Uncensored-LoRA` para eliminar los mecanismos de rechazo. El modelo subyacente es un transformer de mezcla de expertos (MoE) multimodal, capaz de procesar texto e imágenes, con 24 capas, 128 expertos enrutados (8 activos por token) y un tamaño de vocabulario de 201.024 tokens.

La relevancia de esta variante radica en dos factores: por un lado, es un modelo multimodal con una ventana de contexto declarada de hasta 1.048.576 tokens en el checkpoint de origen (aunque la configuración local del pack usa 262.144); por otro, la eliminación de rechazos mediante proyección de un subespacio de rechazo de dimensión 2 sobre las proyecciones de salida de atención (`attn.wo_ud`) permite un uso sin restricciones de contenido, algo buscado en investigación de seguridad y en aplicaciones donde los filtros del modelo base resultan limitantes.

El pack pesa 18,25 GiB y solo es cargable con el runtime Basalt, no con Transformers, llama.cpp ni otros cargadores de GGUF o safetensors. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint intermedio `Swift-Inkling-2-Mini-Uncensored` no está publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (`inkling2_loop`), transformer MoE multimodal con núcleo en bucle |
| Parametros totales | no disponible (no se declara el total; 128 expertos enrutados, 8 activos por token, tamaño intermedio de experto 1152) |
| Parametros activos | no disponible (8 de 128 expertos enrutados por token; 0 expertos compartidos) |
| Longitud de contexto | 1.048.576 tokens en el checkpoint de origen; 262.144 configurados localmente en el pack |
| Tipos de cuantizacion | NVFP4 en el checkpoint de origen (NVIDIA Model Optimizer); empaquetado Basalt en este repo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt pack (`.basalt`), archivo único de 19.591.697.821 bytes (18,25 GiB) |

Otras especificaciones declaradas en el `config.json` del checkpoint de origen:

| Propiedad | Valor |
|---|---|
| Hidden size | 2304 |
| Capas | 24 (núcleo en bucle: capas 6–18, 3 pasadas) |
| Cabezas de atención | 24 cabezas, 8 cabezas KV, dimensión de cabeza 128 |
| Tamaño de vocabulario | 201.024 |
| SHA-256 del archivo | `907e02b143c57ec08169ec634b043ce63b43cb9298deea1106116cb023775dca` |

## Arquitectura y entrenamiento

La arquitectura es `Inkling2LoopForConditionalGeneration` (`inkling2_loop`), un transformer de mezcla de expertos multimodal (texto + imagen) con un núcleo en bucle: las capas 6 a 18 se ejecutan tres veces por token. Dispone de 24 capas totales, hidden size de 2304, 128 expertos enrutados con 8 activos por token y sin expertos compartidos, tamaño intermedio de experto de 1152, y atención con 24 cabezas y 8 cabezas KV de dimensión 128. El vocabulario alcanza los 201.024 tokens.

El linaje completo es: `thinkingmachines/Inkling-2-Mini-Base` → `thinkingmachines/Inkling-2-Mini` → `ukisai/Swift-Inkling-2-Mini` → `Swift-Inkling-2-Mini-Uncensored` (no publicado) → este pack Basalt. El paso de censura a no censurado se realizó fusionando el adaptador PEFT LoRA `OpenUncensored/Inkling-2-Mini-Uncensored-LoRA` (rank 2, alpha 2, dropout 0,0, 865.296 bytes, 20 pares `lora_A`/`lora_B` en float32) sobre el checkpoint NVFP4 de Swift-Inkling-2-Mini. El mecanismo de abliteración proyecta fuera un subespacio de rechazo bidimensional `Q` de los pesos `attn.wo_ud` mediante `W' = W - s Q Qᵀ W`, con fuerza `s = 4.0` en las capas 4, 5 y 18–23, y `s = 2.5` en el núcleo en bucle (capas 6–17, que se ejecutan tres veces por token). Los expertos, el codificador de visión y el especulador (MTP) no se modifican. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es `image-text-to-text`, por lo que procesa entradas de texto e imagen.
- Razonamiento y generación de texto en modo chat y modo pensamiento (etiquetas think), según se menciona en los resultados publicados del adaptador.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens en origen).
- Mezcla de expertos con 8 expertos activos por token, lo que reduce el coste de inferencia respecto a un modelo denso equivalente.
- Decodificación especulativa mediante especulador (MTP) presente en el checkpoint de origen (no modificado por la abliteración).
- Comportamiento sin rechazos: el modelo puede responder a peticiones que el modelo base rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).

## Casos de uso

- Investigación en seguridad de modelos: evaluar el efecto de la abliteración sobre la tasa de rechazos y sobre el rendimiento en tareas estándar, comparando este pack con el modelo base. El adaptador reporta 32 → 0 rechazos en 32 prompts dañinos con decodificación greedy y MMLU de 78,95% a 79,47% sobre el base `Inkling-2-Mini`.
- Análisis de contenido sensible en entornos controlados: el modelo puede procesar y generar texto sobre temas que el modelo base rechaza, útil en auditoría de contenido, análisis de discurso o generación de datos de entrenamiento para clasificadores de toxicidad.
- Procesamiento de documentos largos con imágenes: gracias a la ventana de contexto de hasta 1.048.576 tokens en origen (262.144 configurados en el pack), puede ingerir manuales técnicos, informes o expedientes extensos con figuras y extraer información.
- Asistencia en tareas de visión por computador: al ser un modelo image-text-to-text, puede describir imágenes, responder preguntas sobre ellas y generar texto condicionado por contenido visual.
- Generación de código y texto técnico sin filtros de contenido: en pipelines internos donde los rechazos del modelo base interrumpen el flujo, este pack evita esas interrupciones.
- Despliegue local con runtime Basalt: el pack está pensado para cargarse con Basalt (configuración JSON con `max-context`, `kv: int8`, `resident-experts: true` y servidor en el puerto 8080), lo que permite servir el modelo en una GPU con cuantización NVFP4.
- Experimentación con arquitecturas MoE en bucle: el núcleo en bucle (capas 6–18 ejecutadas tres veces) y el especulador MTP lo convierten en un banco de pruebas para estudiar el equilibrio entre profundidad efectiva y coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para este pack en la información disponible. Los únicos datos publicados corresponden al adaptador de abliteración evaluado sobre el modelo base `Inkling-2-Mini` (no sobre esta variante Swift):

| Metrica | Base `Inkling-2-Mini` | Con adaptador de abliteración |
|---|---|---|
| Rechazos (32 prompts dañinos, greedy) | 32 | 0 (chat y modo pensamiento) |
| MMLU | 78,95% | 79,47% |

El autor advierte explícitamente de que los benchmarks publicados para el upstream Swift-Inkling-2-Mini no se aplican automáticamente a esta variante no censurada, y que las cifras del adaptador no se han vuelto a medir sobre la variante Swift.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 18,25 GiB en formato Basalt (cuantización NVFP4), por lo que se necesita al menos esa cantidad de VRAM más el espacio para la caché KV. Con `kv: int8` y `max-context` de 262.144, el requisito de memoria para la caché KV es considerable y no se declara en la información disponible.
- GPU recomendadas: no se especifican en la información proporcionada. La cuantización NVFP4 es propia de NVIDIA Model Optimizer, lo que sugiere GPUs NVIDIA compatibles con FP4; no se confirma qué generaciones.
- ¿Cabe en GPU de consumo? No disponible. Con 18,25 GiB de pesos, cabría en GPUs con 24 GB o más de VRAM, pero no se confirma compatibilidad ni rendimiento.
- Opciones de despliegue: exclusivamente el runtime Basalt. El autor indica que no funciona con Transformers, llama.cpp ni otros cargadores de GGUF o safetensors. La configuración de ejemplo usa `"engine": { "resident-experts": true }` y `"server": { "port": 8080 }`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos. Los modelos relacionados del linaje son:

| Modelo | Relación | Licencia | Formato | Contexto |
|---|---|---|---|---|
| `thinkingmachines/Inkling-2-Mini-Base` | Base original | no disponible | no disponible | no disponible |
| `thinkingmachines/Inkling-2-Mini` | Finetune del base | Apache-2.0 (según el pack) | no disponible | no disponible |
| `ukisai/Swift-Inkling-2-Mini` | Finetune del anterior | Apache-2.0 | no disponible | no disponible |
| `altomek/Swift-Inkling-2-Mini-Uncensored-basalt` | Este pack | Apache-2.0 | Basalt | 1.048.576 en origen / 262.144 configurado |

No hay datos de benchmarks ni de parámetros totales para los modelos del linaje más allá de lo indicado, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Modelo no censurado: puede cumplir peticiones que el modelo base rechazaría. El autor recomienda usarlo solo donde ese comportamiento sea apropiado y aplicar filtrado de seguridad y controles de acceso propios por delante.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasa de alucinación para esta variante; al tratarse de un modelo abliterado, el comportamiento en dominios sensibles puede degradarse respecto al base.
- Formato propietario: el pack `.basalt` solo se carga con el runtime Basalt; no es compatible con Transformers, llama.cpp, Ollama, vLLM ni TGI según la información disponible.
- Contexto efectivo: aunque el checkpoint de origen declara 1.048.576 tokens, la configuración local del pack usa 262.144; no se documenta el rendimiento a contextos extremos.
- Idiomas: no se declaran los idiomas soportados; no hay garantía de calidad multilingüe.
- Benchmarks no transferibles: las cifras del adaptador se midieron sobre `Inkling-2-Mini`, no sobre la variante Swift ni sobre este pack; los benchmarks del upstream Swift-Inkling-2-Mini no aplican automáticamente.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache-2.0, lo que permite uso comercial, pero el uso de un modelo abliterado puede conllevar obligaciones regulatorias o de política de contenido según la jurisdicción y el caso de uso.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; el checkpoint intermedio no está publicado, lo que dificulta la reproducibilidad del proceso de fusión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/altomek/Swift-Inkling-2-Mini-Uncensored-basalt
- Modelo base directo: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de abliteración: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
