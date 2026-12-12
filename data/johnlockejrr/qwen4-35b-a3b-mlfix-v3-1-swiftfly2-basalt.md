# johnlockejrr/Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt

## Resumen

Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario johnlockejrr para su uso con Basalt, un motor de inferencia local diseñado específicamente para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo combina la arquitectura Mixture-of-Experts (MoE) original de Qwen4 con dos adaptadores LoRA fusionados de forma estática: el Multilingual Fix v3.1 de LPFchan, que corrige fugas de chino simplificado y mezclas de alfabetos en más de 60 idiomas, y el LoRA dense-trunk de Swiftfly 2.0, orientado a mejorar el razonamiento.

La relevancia de este pack radica en que condensa en un único fichero de 34,4 GB todos los componentes necesarios para inferencia: pesos cuantizados, tokenizador, protocolo de chat, torre de visión, el drafter MTP propio del modelo y el drafter DFlash 2 de Swiftfly para decodificación especulativa. Está pensado para ejecutarse en una sola tarjeta Blackwell, incluyendo GPUs de 16 GB que mantienen los expertos que no caben en RAM del sistema. Soporta hasta 64 peticiones concurrentes y una ventana de contexto de hasta 1.048.576 tokens.

El modelo es multimodal (image-text-to-text), con capacidades de razonamiento configurable (off, low, high, xhigh), soporte de 18 idiomas declarados y licencia Apache 2.0. Requiere Basalt 0.7.0 o superior, lo que limita su portabilidad a otros motores de inferencia como vLLM o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (linear-attention) y torre de visión; drafter DFlash 2 y MTP para decodificación especulativa |
| Parámetros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantización | Expertos NVFP4; proyecciones densas int8; cabeza de salida int8; filas hyper-connection FP8; tabla n-gram IQ4_NL; drafter cuantizado (Q8_0 y BF16) |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único autocontenido, 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B oficial de Alibaba en BF16, incluyendo la actualización de pesos MTP del 7 de diciembre de 2026. Sobre esa base se fusionó el LoRA Multilingual Fix v3.1 (rango 37, alpha 37, escala 1.0) exclusivamente sobre `lm_head.weight`, y posteriormente el LoRA dense-trunk de Swiftfly 2.0 (rango 16, alpha 32, escala 1.0, 310 módulos sobre proyecciones de atención, atención lineal y expertos compartidos, sin tocar `lm_head`). Los expertos enrutados y la tabla n-gram permanecen sin modificar respecto al modelo original.

La cuantización sigue la receta de cuatro pasos de Basalt para Qwen4: expertos en NVFP4 sin `--expert-stats`, proyecciones densas en int8 (`--dense-i8 only`), cabeza en int8 con hyper-connections en FP8 (`--head-i8 --hc-fp8`) y consolidación en una sola copia (`--one-copy`). El drafter DFlash 2 de Swiftfly (~754 MB en BF16, adaptado de RadixArk/Qwen4-35B-A3B-Dflash2 sobre trazas de razonamiento) se almacena con proyecciones fc, atención y MLP en Q8_0, y convoluciones y selector en BF16; genera bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35 del modelo objetivo. La decodificación especulativa verifica los tokens redactados, por lo que la salida greedy es bit a bit idéntica con o sin drafting.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (off, low, high, xhigh).
- Procesamiento de imagen y texto (image-text-to-text), con imágenes de hasta 16.384 tokens fusionados.
- Procesamiento de vídeo con hasta 12.288 tokens por defecto (`--video-max-tokens` configurable hasta 262.144).
- Capacidades multilingües en 18 idiomas declarados, con corrección específica de fugas de chino simplificado, mezclas de alfabetos y slips de inglés no intencionados en más de 60 idiomas gracias al Multilingual Fix v3.1.
- Decodificación especulativa integrada mediante drafter DFlash 2 (por defecto en una tarjeta) o MTP (multi-tarjeta o `--drafter mtp`).
- Soporte de hasta 64 peticiones concurrentes.
- Protocolo de chat `qwen4` integrado en el fichero.
- API compatible con OpenAI y Anthropic a través del motor Basalt.
- No se especifica en la información disponible soporte explícito de tool calling o function calling nativo.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno en 18 idiomas con contexto de hasta 1.048.576 tokens, y el Multilingual Fix reduce fugas de chino simplificado y mezclas de alfabetos que degradan la calidad en ruso, ucraniano, griego o árabe.
- Análisis de documentos con imágenes: la torre de visión permite procesar hasta 16.384 tokens fusionados por imagen, útil para extracción de información de facturas, informes escaneados o capturas de pantalla en pipelines documentales.
- Procesamiento de vídeo para monitorización o análisis de contenido: con hasta 12.288 tokens por defecto (ampliable a 262.144), adecuado para resumir o describir secuencias de vídeo en entornos de análisis.
- Razonamiento asistido con esfuerzo configurable: el modo `xhigh` permite tareas de razonamiento complejo (análisis legal, diagnóstico técnico) donde se prioriza precisión sobre latencia, mientras que `off` sirve para generación rápida.
- Despliegue local en estación de trabajo Blackwell: al caber en una sola tarjeta de 32 GB (o 16 GB con expertos en RAM), es viable para equipos que necesitan inferencia privada sin depender de la nube.
- Servicio de inferencia concurrente: con hasta 64 peticiones simultáneas y API compatible con OpenAI y Anthropic, puede sustituir a endpoints comerciales en prototipos y entornos de desarrollo.
- Traducción y localización asistida: la combinación de multilingüismo nativo y el fix de fugas lo hace adecuado para traducción entre los 18 idiomas soportados, con especial cuidado en pares que involucran cirílico o griego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el autor del adaptador Multilingual Fix realizó ejecuciones pareadas, pero los datos numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 32 GB para cargar todos los expertos en una sola tarjeta Blackwell; en tarjetas de 16 GB los expertos que no caben se mantienen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120), incluida una sola tarjeta de 32 GB o de 16 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; el motor Basalt está diseñado para sm_120.
- Cabe en GPU consumer: sí, en tarjetas Blackwell de 16 GB con expertos en RAM; el rendimiento dependerá del ancho de banda de memoria del sistema.
- Opciones de despliegue: exclusivamente Basalt 0.7.0 o superior (motor propietario con API compatible con OpenAI y Anthropic). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa con DFlash 2 (bloques de 8 tokens, 7 nuevos por pasada) está orientada a reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | `.basalt` / Basalt | Hugging Face (364 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face (oficial) |
| Safasfly/Swiftfly-2.0-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | safetensors + LoRA | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA (rango 37) | no aplica | no disponible | PEFT | Hugging Face |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Dependencia total del motor Basalt 0.7.0 o superior: no es cargable en vLLM, llama.cpp, Ollama, TGI ni transformers estándar, lo que limita la portabilidad y la integración en infraestructuras existentes.
- Requiere hardware NVIDIA Blackwell (sm_120); no funciona en arquitecturas anteriores (Ampere, Hopper) según la información disponible.
- En tarjetas de 16 GB, los expertos que no caben residen en RAM del sistema, lo que degrada la latencia y el throughput de forma no cuantificada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan tasas de error ni evaluaciones de fidelidad.
- El Multilingual Fix se aplica solo sobre la cabeza de salida (`lm_head`), por lo que los sesgos y errores en capas internas del modelo base persisten.
- La model card no documenta sesgos conocidos, evaluación de seguridad ni filtros de contenido.
- El modelo tiene 364 descargas y 2 likes en el momento de la consulta, con autoría de un usuario individual; no hay validación independiente de la calidad del empaquetado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y los adaptadores fusionados podrían tener condiciones adicionales no detalladas en la información disponible.
- El contexto máximo de 1.048.576 tokens requiere configuración explícita (`--max-context`) y memoria KV adicional; el valor por defecto es 8.192.
- No se especifica soporte de tool calling o function calling nativo, lo que puede limitar su uso en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base del pack (Swiftfly 2.0): https://huggingface.co/Safasfly/Swiftfly-2.0-Qwen4-35B-A3B
- Adaptador Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusión del adaptador (crédito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Drafter DFlash 2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Write-up del Multilingual Fix: https://lost.plus/qwen4-lora?lang=en
