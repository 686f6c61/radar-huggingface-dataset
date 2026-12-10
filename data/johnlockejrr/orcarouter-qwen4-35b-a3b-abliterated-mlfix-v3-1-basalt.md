# johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt

## Resumen

Este paquete es una conversión cuantizada del modelo Qwen4-35B-A3B en su variante "abliterated" (alineamiento de seguridad reducido) publicada por el usuario johnlockejrr. El modelo base es orcarouter/Qwen4-35B-A3B-abliterated, sobre el que se ha integrado el adaptador Multilingual Fix v3.1 de LPFchan en la capa de salida (lm_head) para reducir fugas de caracteres chinos y errores de mezcla de alfabetos en más de 60 idiomas.

Arquitectónicamente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidades de visión y texto (pipeline image-text-to-text). Soporta una ventana de contexto de hasta 1.048.576 tokens y está empaquetado en un único fichero del motor de inferencia Basalt, diseñado para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

Su relevancia actual radica en tres factores: la cuantización NVFP4 de los expertos que permite ejecutarlo en una sola tarjeta Blackwell de 32 GB, la inclusión de dos drafters de decodificación especulativa (MTP propio y DFlash 2 de RadixArk) que aceleran la generación sin alterar la salida, y la corrección multilingüe integrada que mitiga uno de los problemas conocidos de la familia Qwen en idiomas no chinos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión; decodificación especulativa con MTP y DFlash 2 |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto 8.192; configurable con `--max-context`) |
| Tipos de cuantización | Expertos NVFP4; proyecciones densas int8; cabeza de salida int8; hiperconexiones FP8; tabla n-gram IQ4_NL; drafter Q8_0 |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 declarados; el adaptador multilingüe cubre más de 60) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único autocontenido, 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, lo que permite un cómputo por token relativamente bajo a cambio de un footprint de memoria elevado. Incluye una torre de visión que procesa imágenes de hasta 16.384 tokens fusionados y vídeo de hasta 12.288 tokens por defecto (ampliable a 262.144). El proceso de "abliteration" del modelo fuente proyecta fuera del espacio residual un subespacio de rechazo tridimensional, reduciendo sustancialmente el alineamiento de seguridad original.

Sobre esa base, el autor aplicó el adaptador Multilingual Fix v3.1 (LoRA de rango 37, alpha 37, escala 1.0) exclusivamente sobre `lm_head.weight`, fusionándolo en el shard `model-00032-of-00033.safetensors`. El adaptador es un ajuste sin entrenamiento adicional del modelo completo cuyo objetivo es amortiguar las fugas de hanzi simplificado, las mezclas de alfabetos y las apariciones injustificadas de palabras en inglés en idiomas no ingleses. La conversión final a formato Basalt sigue la receta Qwen4 en cuatro pasos: expertos NVFP4 sin estadísticas de experto, proyecciones densas en int8, cabeza de salida int8 con hiperconexiones FP8, y empaquetado en una sola copia. El paquete integra además el drafter DFlash 2 de RadixArk (0,8 GB en BF16, almacenado con proyecciones Q8_0), que propone bloques de 7 tokens por pasada a partir de las capas 19, 23, 27, 31 y 35 del modelo objetivo.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y análisis de contenido gráfico.
- Procesamiento de vídeo con ventana de tokens configurable (12.288 por defecto, hasta 262.144).
- Capacidades multilingües en 18 idiomas declarados, con corrección específica de fugas de hanzi y mezclas de alfabeto en más de 60 lenguas.
- Decodificación especulativa integrada: drafter MTP propio y DFlash 2, con verificación de tokens que garantiza salida bit a bit idéntica a la decodificación sin drafting en modo greedy.
- Modo de cuantización de caché KV en int8 (`--kv int8`) para reducir el consumo de memoria del contexto.
- Compatibilidad con las API de OpenAI y Anthropic a través del motor Basalt, lo que facilita la integración en herramientas existentes.
- Hasta 64 peticiones concurrentes por tarjeta según el motor Basalt.

## Casos de uso

- Investigación de mecanismos de rechazo y red-teaming: el modelo, al tener el alineamiento de seguridad reducido mediante abliteration, sirve para estudiar qué peticiones acepta o rechaza un modelo alineado frente a uno no alineado, y para analizar los patrones de refusal en entornos controlados de laboratorio.
- Atención al cliente multilingüe: con 18 idiomas declarados y el fix multilingüe integrado, puede gestionar conversaciones multi-turno en ruso, árabe, tailandés o griego sin las fugas de caracteres chinos típicas de la familia Qwen, manteniendo contexto largo gracias a la ventana de hasta 1M tokens.
- Análisis de documentos e imágenes en pipelines de extracción: la torre de visión permite procesar capturas, diagramas o formularios escaneados junto a texto, útil en digitalización de archivos o verificación documental.
- Procesamiento de vídeo para moderación o resumen: con `--video-max-tokens` ampliable a 262.144, puede analizar secuencias largas y generar descripciones o resúmenes de contenido audiovisual.
- Despliegue local en estación de trabajo con GPU Blackwell: al caber en una tarjeta de 32 GB (o en una de 16 GB manteniendo expertos en RAM del sistema), permite prototipar asistentes privados sin depender de la nube.
- Generación asistida en entornos de investigación lingüística: el adaptador multilingüe, con métricas de reducción de fugas (de 69 a 4 palabras inglesas sueltas en cirílico; de 48/271 a 0/269 grupos de hanzi en 24 grupos asiáticos), lo hace adecuado para experimentos de calidad lingüística comparada.
- Servicio de inferencia compatible con OpenAI/Anthropic: al exponer una API estándar, puede sustituir a proveedores cloud en aplicaciones existentes sin reescribir el cliente, con hasta 64 peticiones concurrentes.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al adaptador Multilingual Fix, medidos por su autora sobre `Qwen4-35B-A3B-UD-IQ3_S` en llama.cpp, no sobre el paquete Basalt ni sobre el modelo abliterated en BF16. Se incluyen como referencia del efecto del adaptador, no como rendimiento de este fichero.

| Medida | Stock UD-IQ3_S | + Multilingual Fix |
|---|---:|---:|
| Fugas de inglés en alemán / 1.000 palabras (v3.0) | 1,79 | 0,64 |
| Otras fugas de inglés en latín UE (v3.0) | 5/13 | 0/14 |
| Palabras inglesas sueltas en cirílico (v3.1) | 69 | 4 |
| Empalmes de alfabetos mixtos (v3.1 cirílico/griego) | 6 | 1 |
| Términos ingleses justificados en prompts difíciles DE/FR | — | 38/38 |
| Fugas de hanzi en tailandés, tradicional TW, coreano, japonés y griego | altas | 0 en esos held-outs |
| Todos los 24 grupos asiáticos · hanzi | 48/271 | 0/269 |
| MMLU (300) | 79,0 % | 78,7 % |
| GSM8K (150) | 98,0 % | 97,3 % |
| MMLU-Pro (250) | 82,4 % | 84,8 % |
| Cambio de perplejidad en inglés/código (v3.1) | — | +0,75 % |

No se han publicado resultados de benchmarks del paquete Basalt completo ni del modelo abliterated en la información disponible.

## Requisitos de hardware

- VRAM estimada: 32 GB para cargar todos los expertos en una sola tarjeta Blackwell; en tarjetas de 16 GB los expertos que no caben se mantienen en RAM del sistema (con la consiguiente penalización de latencia).
- GPU recomendadas: NVIDIA Blackwell (sm_120), es decir, RTX 50xx, RTX PRO Blackwell o B200. El motor Basalt está diseñado específicamente para esta arquitectura.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 16 GB o 32 GB; no está soportado en arquitecturas anteriores (no se menciona compatibilidad con Ampere o Ada).
- Opciones de despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Concurrencia: hasta 64 peticiones simultáneas por tarjeta según el motor.
- Latencia y throughput: no disponibles. La decodificación especulativa (DFlash 2 por defecto en una tarjeta, MTP en multi-tarjeta) está pensada para acelerar la generación, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Basalt) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Fichero `.basalt`, motor Basalt | Cuantización NVFP4, visión, abliterated, fix multilingüe |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base en BF16, sin fix multilingüe ni cuantización |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo original con alineamiento de seguridad completo |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA (rango 37) | no aplica | no disponible | Hugging Face | Solo adaptador; requiere fusión con el modelo base |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Alineamiento de seguridad sustancialmente reducido: el modelo aceptará muchas peticiones que el Qwen4-35B-A3B original rechazaría. Está pensado para investigación, red-teaming y estudio de mecanismos de rechazo, no para despliegue directo sin capas de seguridad adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual para este paquete; como todo modelo generativo, puede producir información incorrecta con aparente seguridad.
- Dependencia de hardware: el formato `.basalt` y el motor Basalt solo funcionan en GPUs NVIDIA Blackwell (sm_120). No es portable a otras arquitecturas ni a otros motores de inferencia sin reconversión.
- En tarjetas de 16 GB, la parte de expertos que no cabe en VRAM se aloja en RAM del sistema, lo que degrada la latencia de forma significativa.
- El fix multilingüe se aplicó solo sobre `lm_head.weight`; no corrige problemas de razonamiento o conocimiento en esos idiomas, únicamente las fugas de script y las apariciones injustificadas de inglés.
- Los benchmarks del adaptador se midieron sobre una cuantización distinta (UD-IQ3_S en llama.cpp) y no sobre este paquete, por lo que no son trasladables directamente.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario; los autores declinan responsabilidad sobre las salidas.
- El modelo declara 18 idiomas, pero la calidad fuera de inglés, chino y los principales idiomas europeos y asiáticos no está cuantificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Multilingual Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Artículo y demos del adaptador: https://lost.plus/qwen4-lora?lang=en
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Discusión del adaptador (créditos): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
