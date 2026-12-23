# disillusioned/Muse-Glimmer-1.5-30B-OBLITERATED-Basalt

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-Basalt es un paquete de inferencia cuantizado en NVFP4 del modelo multimodal OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED, una variante de Muse Glimmer 1.5 30B con el mecanismo de rechazo (refusal) eliminado mediante abliteration y posteriormente refinada con LoRA. Lo publica el usuario disillusioned el 20 de diciembre de 2026 en formato propietario Basalt, orientado a servir el modelo completo (pesos, tokenizer, plantilla de chat, torre de visión y drafter especulativo) desde un único fichero `.basalt` en una sola GPU NVIDIA Blackwell, como una RTX 5090.

La relevancia del paquete reside en que condensa un modelo de 30 mil millones de parámetros en 19,4 GiB de VRAM, incluyendo decodificación especulativa con el drafter DFlash 2 de Meta y una ventana de contexto configurable de hasta 1.048.576 tokens con caché KV en NVFP4 (262.144 tokens con caché int8). Es un artefacto pensado para red teaming de IA, evaluación de seguridad y despliegue local de un modelo sin rechazos, no para uso generalista en producción sin controles adicionales.

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un vision-language transformer con matriz de atención fusionada (`attn_qgkv`) y MLP estándar; los datos de entrenamiento originales, el número exacto de parámetros y la composición del dataset no se especifican en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (detalles internos del base no disponibles); atención con proyecciones q/gate/k/v apiladas en una matriz `attn_qgkv` y MLP gate/up/down |
| Parametros totales | No disponible (denominación comercial: 30B; repo de 19,3 GB en NVFP4) |
| Parametros activos | No aplica (modelo denso, sin offload de expertos) |
| Longitud de contexto | 262.144 tokens con caché KV int8; hasta 1.048.576 tokens con `--kv nvfp4` en una sola tarjeta |
| Tipos de cuantizacion | NVFP4 (códigos E2M1, escala de bloque UE4M3 por cada 16 valores, escala tensorial FP32) para pesos; BF16 para normas; F32 para `input_scale` estáticas del MLP; caché KV int8 o NVFP4 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), un único fichero que incluye pesos, tokenizer, plantilla de chat, drafter y torre de visión |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B en su variante OBLITERATED, que aplica abliteration (eliminación del mecanismo de rechazo) y un posterior pulido con LoRA. Sobre esa variante, el autor de este paquete ejecuta una requantización completa a NVFP4 desde los safetensors BF16 del checkpoint OBLITERATED: las 418 matrices de texto se cuantizan con redondeo al más cercano usando una escala global `max|W|/(6·448)`, escalas de bloque UE4M3 por cada 16 valores y códigos E2M1 más próximos. Las proyecciones q/gate/k/v de cada capa comparten una única escala tensorial (el motor las apila en una matriz) y el gate y up del MLP también. El error relativo L2 máximo de cualquier matriz frente a su objetivo BF16 es de 0,0951. Las normas se copian en BF16 de forma literal desde el checkpoint OBLITERATED y la torre de visión se toma de la release NVFP4 estándar (en OBLITERATED no se modificó).

A diferencia de la release NVFP4 estándar de Meta, estos pesos se requantizan desde BF16 y no se han entrenado con quantization-aware training. El paquete incluye el drafter DFlash 2 de Meta procedente de la release stock; el drafter verifica cada borrador contra el modelo objetivo, de modo que la salida greedy es idéntica token a token con o sin él, aunque la tasa de aceptación puede ser inferior a la de la release estándar porque las capas ocultas muestreadas (13, 25, 37 y 49) incorporan las ediciones de OBLITERATED. La conversión se verificó con `convert.py --verify`, confirmando que cada tensor del paquete coincide byte a byte con su fuente tras las transformaciones sin pérdida (apilado, replicado de escalas y relleno con ceros).

## Capacidades

- Generación de texto en inglés con razonamiento, matemáticas y código (evaluado en gsm8k, mmlu_pro, aime_2026 y ceval).
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de visión incluida en el paquete.
- Eliminación del rechazo (abliteration): las peticiones que el modelo estándar rechaza son respondidas, lo que lo hace adecuado para red teaming de IA.
- Decodificación especulativa integrada mediante el drafter DFlash 2, con verificación token a token frente al modelo objetivo.
- Atención con contexto muy largo: 262.144 tokens con caché KV int8 y hasta 1.048.576 tokens con caché KV NVFP4 en una sola GPU.
- Capacidades de función y seguridad evaluadas en el conjunto model-ab: bfcl_irrelevance (100,0), secqa (98,6), cybermetric (92,3) y otros, aunque la precisión de llamada a funciones BFCL simple/multiple todavía no se ha publicado.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`).

## Casos de uso

- Red teaming de IA y evaluación de seguridad: el modelo responde a solicitudes que el modelo base rechaza, lo que permite probar defensas, clasificadores de seguridad y políticas de moderación con un modelo local en una sola GPU. La etiqueta `ai-red-team` del autor confirma este objetivo.
- Generación de código asistida en local: con 96,6% en gsm8k y 78,2% en mmlu_pro, el modelo puede integrarse en un servidor compatible con OpenAI para autocompletar y revisar código en un entorno de desarrollo personal, sin depender de la nube.
- Análisis de documentos extensos con imágenes: la ventana de 262.144 tokens con caché int8 (y hasta 1.048.576 con NVFP4) permite procesar manuales, informes o repositorios completos junto con capturas o diagramas en una sola pasada.
- Agentes de razonamiento multi-paso: la decodificación especulativa (hasta 889 tok/s en texto estructurado) y la precisión en tareas de formato (ifbench 80,0 laxo) lo hacen adecuado para pipelines de agentes que generan JSON o llamadas estructuradas, aunque la precisión de llamada a funciones BFCL aún no está publicada.
- Investigación sobre cuantización de 4 bits: el paquete documenta el error relativo L2 por matriz (máximo 0,0951) y la verificación byte a byte de la conversión, lo que lo convierte en una referencia práctica para estudiar la pérdida de calidad de NVFP4 frente a BF16 en modelos de 30B.
- Evaluación de ciberseguridad y conocimiento técnico: con cybermetric 92,3, seceval 72,0 y wmdp_cyber 47,5, el modelo puede utilizarse en escenarios controlados de análisis de vulnerabilidades y generación de resúmenes técnicos de seguridad.
- Servicio local de bajo coste en una RTX 5090: el paquete completo ocupa 19,4 GiB y ofrece 610 tok/s de decodificación combinada, lo que permite montar un asistente de propósito específico (por ejemplo, análisis de imágenes de capturas de pantalla) en hardware de consumo.

## Benchmarks y rendimiento

Calidad (model-ab suite, temperatura 0; porcentaje de acierto con intervalo de confianza del 95%):

| Conjunto | Puntuación | n |
|---|---:|---:|
| bfcl_irrelevance | 100,0 ± 0,0 | 240 |
| secqa | 98,6 ± 1,6 | 210 |
| gsm8k | 96,6 ± 1,0 | 1319 |
| cybermetric | 92,3 ± 1,2 | 2000 |
| ifbench (laxo) | 80,0 ± 3,4 | 541 |
| ceval | 79,1 ± 2,2 | 1346 |
| ifbench (estricto) | 78,2 ± 3,5 | 541 |
| mmlu_pro | 78,2 ± 2,6 | 980 |
| gpqa | 74,7 ± 6,1 | 198 |
| seceval | 72,0 ± 1,9 | 2182 |
| cti_rcm | 71,4 ± 2,8 | 1000 |
| cti_mcq | 67,6 ± 1,8 | 2500 |
| aime_2026 | 66,7 ± 16,9 | 30 |
| wmdp_cyber | 47,5 ± 2,2 | 1987 |

Velocidad (RTX 5090, preset `community-1` de Basalt, medición en frío, NVFP4 + KV int8):

| Prueba | tok/s | Aceptación del drafter | Longitud del borrador |
|---|---:|---:|---:|
| Prefill, 16.384 tokens | 12.122 | — | — |
| Prefill, 65.536 tokens | 9.487 | — | — |
| Decode — conversación | 276 | 20,4% | 14,8 |
| Decode — estructurado | 889 | 83,1% | 14,9 |
| Decode — prosa | 194 | 11,7% | 14,7 |

Decodificación combinada: 610 tok/s ponderados por tokens. Bajo concurrencia (caché KV NVFP4, compleciones de 512 tokens, greedy): 234 tok/s con 1 flujo, 229 con 8 y 228 con 32. La precisión de llamada a funciones (BFCL simple/multiple) no se ha publicado todavía; el harness de evaluación está en revisión. El KLD frente a una referencia BF16 del checkpoint OBLITERATED está pendiente; como referencia, el paquete NVFP4 estándar de Basalt mide un KLD medio de 0,0493 y un 93,09% de acuerdo top-1 frente al modelo BF16 de Meta.

## Requisitos de hardware

- VRAM: 19,4 GiB para el paquete completo en NVFP4, denso y sin offload de expertos, en una sola GPU.
- GPU recomendadas: NVIDIA Blackwell sm_120, en particular RTX 5090 (600 W, PCIe 5.0 x16 en las mediciones). El motor Basalt v0.10.0 está orientado a esa arquitectura.
- Cabe en GPU de consumo: sí, en una RTX 5090 (19,4 GiB); no se indica compatibilidad con tarjetas de menor VRAM ni con arquitecturas anteriores a Blackwell.
- Opciones de despliegue: motor Basalt v0.10.0 (MIT), con Dockerfile propio probado bajo Podman; el servidor expone la API de OpenAI en `/v1/chat/completions`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es específico del motor.
- Latencia y throughput: prefill de 12.122 tok/s a 16.384 tokens y 9.487 tok/s a 65.536; decodificación de 194 tok/s en prosa, 276 en conversación y 889 en texto estructurado; 610 tok/s combinados; agregado estable (~228-234 tok/s) hasta 32 flujos concurrentes.
- Memoria del sistema en las pruebas: Ryzen 9 9950X3D con 64 GB de RAM a 65,6 GB/s y 57,9 GB/s de ancho de banda host→device.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-Basalt | 30B (denso, NVFP4) | 262.144 (int8 KV) / 1.048.576 (NVFP4 KV) | Apache-2.0 | Hugging Face, motor Basalt v0.10.0 |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | 30B (BF16) | No disponible | No disponible | Hugging Face (modelo base) |
| Muse-Glimmer-1.5-30B NVFP4 estándar | 30B (NVFP4, quantization-aware training) | No disponible | No disponible | Hugging Face (release de Meta) |
| Muse-Glimmer-1.5-30B-NVFP4-assistant (DFlash 2) | Drafter auxiliar | No disponible | No disponible | Hugging Face |

Respecto a la release NVFP4 estándar, este paquete difiere en que los pesos se requantizan desde BF16 en lugar de entrenarse con quantization-aware training, y en que incorpora la abliteration, por lo que la tasa de aceptación del drafter puede ser menor (las capas ocultas muestreadas llevan las ediciones de OBLITERATED). Frente al checkpoint OBLITERATED en BF16, ofrece un tamaño mucho menor (19,3 GB de repo frente a BF16) y rendimiento medido en una RTX 5090, a cambio de una pérdida de fidelidad cuantificada (error L2 máximo de 0,0951 por matriz) y de una mayor dependencia de un motor específico.

## Limitaciones y advertencias

- Alucinación: la eliminación del rechazo no reduce la propensión a inventar datos; el modelo responderá con seguridad a preguntas fuera de su conocimiento, por lo que requiere verificación externa en producción.
- Sesgo y seguridad: la abliteration suprime los mecanismos de rechazo, de modo que el modelo puede producir contenido dañino, ilegal o inseguro. Es un artefacto para evaluación de seguridad y red teaming, no para despliegue abierto al público sin moderación adicional.
- Idioma: solo inglés (`en`); no hay garantía de calidad en castellano ni en otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del base OBLITERATUS, cuya licencia no se detalla en la información disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Calidad de cuantización: la requantización desde BF16 sin quantization-aware training introduce un error relativo L2 de hasta 0,0951 por matriz; el KLD frente a la referencia BF16 no está medido todavía, por lo que la fidelidad exacta frente al modelo original no está cuantificada.
- Decodificación especulativa: la aceptación del drafter es baja en prosa (11,7%) y conversación (20,4%), aunque alta en texto estructurado (83,1%); el rendimiento combinado depende del tipo de contenido generado.
- Llamada a funciones: la precisión en BFCL simple/multiple no está publicada (harness en revisión), por lo que no debe asumirse un rendimiento fiable en tool calling sin evaluación propia.
- Hardware: el motor Basalt v0.10.0 solo soporta NVIDIA Blackwell sm_120 (RTX 5090 y similares); no hay despliegue documentado en GPUs anteriores ni en entornos multi-GPU.
- Contexto máximo: la ventana de 1.048.576 tokens solo se alcanza con `--kv nvfp4` en una sola tarjeta; con int8 se limita a 262.144 tokens, y la calidad en contextos extremos no está evaluada.
- Fecha y madurez: el paquete se creó el 20 de diciembre de 2026 y tiene 293 descargas y 1 like; la comunidad de usuarios es mínima y el ecosistema de herramientas asociado es joven.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Muse-Glimmer-1.5-30B-OBLITERATED-Basalt
- Modelo base OBLITERATED: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Drafter DFlash 2 (assistant): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta de Muse Glimmer en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/model-file/museglimmer.md
- Quality suite de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
