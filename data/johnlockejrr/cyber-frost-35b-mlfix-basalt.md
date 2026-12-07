# johnlockejrr/Cyber-Frost-35B-MLfix-Basalt

## Resumen

Cyber-Frost-35B-MLfix-Basalt es un paquete de pesos cuantizados para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. Lo publica el usuario johnlockejrr y deriva de Blackfrost-AI/Cyber-Frost-35B, a su vez una modificación de dominio de Qwen/Qwen4-35B-A3B orientada a ciberseguridad. Sobre esa base se ha fusionado el adaptador LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.0, un LoRA de rango 37 que actúa únicamente sobre la matriz de salida (lm_head.weight) para reducir filtraciones de caracteres Hanzi y mezclas de escritura entre idiomas.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B del modelo base. Incorpora torre de visión (pipeline image-text-to-text), cabezal MTP y un drafter de decodificación especulativa DFlash 2 empaquetado en el propio fichero. El contexto máximo declarado llega a 1.048.576 tokens mediante el parámetro --max-context, con un valor por defecto de 8.192.

La relevancia de este paquete es fundamentalmente de despliegue: un único fichero autocontenido de 34,4 GB (32,0 GiB) que incluye pesos, tokenizador, protocolo de chat, torre de visión, drafter MTP y drafter DFlash 2, pensado para ejecutarse en una sola tarjeta Blackwell de 32 GB o, con 16 GB, manteniendo en RAM del sistema los expertos que no caben. Soporta hasta 64 peticiones concurrentes y requiere Basalt 0.7.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision, cabezal MTP y drafter especulativo DFlash 2 |
| Parametros totales | 35B (nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | hasta 1.048.576 tokens (--max-context); por defecto 8.192 |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, cabeza de salida int8, filas hyper-connection FP8, tabla n-gram IQ4_NL, drafter cuantizado (Q8_0 y BF16) |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 idiomas declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | .basalt (fichero unico autocontenido para el motor Basalt) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de Qwen (familia Qwen4-35B-A3B) con 35B parámetros totales y unos 3B activos por token. El modelo base Cyber-Frost-35B parte del BF16 original de Qwen y aplica una modificación de pesos de dominio por parte de Blackfrost AI: se reescriben los escritores residuales de las capas 8 a 39 y se fusiona un LoRA de rango 32 sobre las proyecciones de atención y de experto compartido a escala 0,25, con las direcciones de rechazo proyectadas fuera. El cabezal MTP (31 tensores), la tabla n-gram (137 tensores) y la torre de visión (333 tensores) quedan byte a byte idénticos a Qwen en el maestro BF16.

Sobre ese modelo se aplica el Multilingual Fix v3.0, un LoRA de rango 37 con alpha 37 y escala 1,0 cuyo único objetivo es lm_head.weight. La fusión se realizó con merge_lora_lmhead.py y solo reescribió el shard model-00032-of-00033.safetensors; el resto de tensores de ese shard permaneció bit a bit idéntico. Se perdió aproximadamente un 0,51% del delta del adaptador por redondeo BF16 y cambió alrededor del 88,5% de los elementos de la cabeza. Basalt no carga adaptadores PEFT en tiempo de ejecución, por lo que el ajuste va horneado en el paquete.

La conversión a formato Basalt sigue la receta Qwen4 de cuatro pasos: expertos en NVFP4 sin --expert-stats, --dense-i8 only, --head-i8 --hc-fp8 con el drafter DFlash 2 y finalmente --one-copy. La decodificación especulativa usa DFlash 2 por defecto en una sola tarjeta (bloques de 8 tokens, 7 nuevos por pasada, a partir de las capas objetivo 19, 23, 27, 31 y 35) y el drafter MTP en modos multi-tarjeta; los tokens redactados se verifican, de modo que la salida greedy es idéntica bit a bit con o sin drafting.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto muy largo (hasta 1.048.576 tokens configurable).
- Capacidades de visión: pipeline image-text-to-text, imágenes de hasta 16.384 tokens fusionados y vídeo de 12.288 tokens por defecto (ampliable a 262.144 con --video-max-tokens).
- Especialización en ciberseguridad heredada del ajuste de dominio de Cyber-Frost.
- Capacidades multilingües en 18 idiomas declarados, con el Multilingual Fix v3.0 orientado a suprimir filtraciones de Hanzi y mezclas de escritura en más de 60 idiomas.
- Decodificación especulativa integrada mediante drafter DFlash 2 y drafter MTP, con verificación de tokens.
- Protocolo de chat qwen4 y parámetros de muestreo del checkpoint: temperatura 1,0, top-p 0,95, top-k 20.
- Modo de razonamiento configurable: la release de Cyber-Frost recomienda reasoning_effort: xhigh.
- Servicio concurrente de hasta 64 peticiones simultáneas mediante el motor Basalt.
- API compatible con OpenAI y Anthropic a través de Basalt.
- Soporte de caché KV en int8 mediante --kv int8 para reducir memoria.

## Casos de uso

- Análisis de seguridad y triaje de incidentes: el ajuste de dominio de Cyber-Frost sobre las capas 8 a 39 está orientado a tareas de ciberseguridad, por lo que el modelo puede emplearse para clasificar alertas, resumir informes de vulnerabilidades y asistir en la redacción de reglas de detección, con contexto largo para ingerir trazas extensas.
- Asistente de código en pipelines de CI/CD: el modelo base Qwen4-35B-A3B mantiene capacidades de generación de código y el paquete incluye protocolo de chat qwen4; puede integrarse tras la API compatible con OpenAI que expone Basalt para revisar diffs o generar pruebas.
- Procesamiento de documentación técnica multilingüe: con 18 idiomas declarados y el fix de filtraciones de escritura, es adecuado para traducir y resumir manuales técnicos en alemán, francés, japonés, coreano o ruso sin las mezclas de caracteres Hanzi que el adaptador corrige.
- Atención al cliente con contexto largo: la ventana de hasta 1.048.576 tokens permite mantener historiales de conversación muy extensos o adjuntar bases de conocimiento completas en una sola sesión, con hasta 64 peticiones concurrentes por tarjeta.
- Análisis de imágenes y vídeo en entornos locales: la torre de visión con hasta 16.384 tokens de imagen y 12.288 de vídeo permite describir capturas, diagramas de red o grabaciones de pantalla sin salir del hardware local, útil en entornos con requisitos de confidencialidad.
- Despliegue en estaciones de trabajo con una sola GPU Blackwell: al caber en una tarjeta de 32 GB con todos los expertos (o en 16 GB dejando parte en RAM), sirve para prototipado y evaluación de modelos MoE sin infraestructura de clúster.
- Investigación sobre cuantización NVFP4: el paquete es un caso práctico de conversión a NVFP4 con proyecciones densas int8 y drafter cuantizado, útil para estudiar compromisos entre precisión y memoria en GPUs sm_120.

## Benchmarks y rendimiento

La model card incluye cifras del adaptador Multilingual Fix v3.0, medidas por su autor en ejecuciones emparejadas sobre Qwen4-35B-A3B-UD-IQ3_S en llama.cpp, no sobre Cyber-Frost ni sobre este paquete Basalt:

| Medida | Stock UD-IQ3_S | + Multilingual Fix v3.0 |
|---|---:|---:|
| Filtraciones de inglés en alemán por 1.000 palabras | 1,79 | 0,64 |
| Filtraciones de inglés en otras lenguas latinas de la UE (FR, ES, PT, IT, NL, PL, CS, TR) | 5/13 | 0/14 |
| Términos ingleses justificados en prompts difíciles DE/FR | no disponible | 38/38 |
| Filtraciones de Hanzi en tailandés, tradicional taiwanés, coreano, japonés y griego | altas | 0 en esos conjuntos de retención |
| Todos los 24 grupos asiáticos, Hanzi | 48/271 | 0/269 |
| MMLU (300) | 79,0% | 78,7% |
| GSM8K (150) | 98,0% | 97,3% |
| MMLU-Pro (250) | 82,4% | 84,8% |
| Cambio de perplejidad en inglés y código | no disponible | +0,56% |

No se han publicado en la información disponible resultados de benchmarks del paquete Basalt en sí ni del modelo Cyber-Frost-35B completo.

## Requisitos de hardware

- GPU: una tarjeta NVIDIA Blackwell (sm_120). Con 32 GB caben todos los expertos; con 16 GB los expertos que no caben permanecen en RAM del sistema.
- VRAM estimada: el fichero ocupa 34,4 GB (32,0 GiB); en una tarjeta de 32 GB se ejecuta con todos los expertos residentes, y en 16 GB requiere respaldo en RAM del sistema.
- Caché KV: reducible con --kv int8 para disminuir el consumo de memoria en contextos largos.
- No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la información disponible; el motor está limitado a Blackwell sm_120.
- Despliegue: exclusivamente mediante el motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Concurrencia: hasta 64 peticiones simultáneas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyber-Frost-35B-MLfix-Basalt (este paquete) | 35B totales, ~3B activos | hasta 1.048.576 tokens | apache-2.0 | Solo formato .basalt para el motor Basalt |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales, ~3B activos | no disponible en la información | no disponible en la información | Pesos BF16 en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible en la información | no disponible en la información | Pesos originales en Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA de rango 37 | no aplica | no disponible en la información | Adaptador PEFT en Hugging Face |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada, salvo las cifras del adaptador frente al modelo stock en llama.cpp recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- El paquete solo es cargable por el motor Basalt 0.7.0 o superior y está restringido a GPUs NVIDIA Blackwell sm_120; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Las cifras de mejora multilingüe proceden de ejecuciones del autor del adaptador sobre Qwen4-35B-A3B-UD-IQ3_S en llama.cpp, no de este paquete ni de Cyber-Frost, por lo que no son directamente extrapolables.
- La fusión del LoRA perdió aproximadamente un 0,51% del delta por redondeo BF16; el efecto exacto sobre la calidad final no está cuantificado en la información disponible.
- Riesgo de alucinación: no se documenta en la información proporcionada; es un riesgo inherente a los modelos generativos y debe evaluarse en el dominio de ciberseguridad antes de usarlo en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen y del ajuste de dominio de Blackfrost AI antes de un uso comercial, ya que la información disponible no detalla sus licencias.
- El ajuste de dominio con direcciones de rechazo proyectadas fuera puede alterar el comportamiento del modelo ante solicitudes sensibles; no se documentan evaluaciones de seguridad específicas.
- El valor por defecto de contexto es 8.192 tokens; usar ventanas cercanas al millón de tokens requiere configurar --max-context y puede incrementar el consumo de memoria pese a --kv int8.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-MLfix-Basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Adaptador Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Artículo del adaptador: https://lost.plus/qwen4-lora?lang=en
