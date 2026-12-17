# johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt

## Resumen

Cyber-Frost-35B-MLfix-v3.1-Basalt es un paquete de inferencia autocontenido para el modelo Cyber-Frost-35B, un modelo de lenguaje y vision de tipo MoE (Mixture of Experts) orientado a ciberseguridad y multilingue, desarrollado por Blackfrost-AI y empaquetado por el usuario johnlockejrr. El paquete integra pesos, tokenizador, protocolo de chat, torre de vision y dos borradores de decodificacion especulativa (MTP y DFlash 2) en un unico archivo de 34,4 GB (32,0 GiB) disenado para ejecutarse en GPUs NVIDIA Blackwell (sm_120) mediante el motor Basalt, compatible con las APIs de OpenAI y Anthropic.

El modelo base parte de la familia Qwen4 (arquitectura MoE, tag `qwen4`) y ha sido modificado con el adaptador Multilingual Fix v3.1 de LPFchan, un LoRA de rango 37 fusionado exclusivamente en `lm_head.weight` que reduce las fugas de caracteres Hanzi y las mezclas de alfabetos en mas de 60 idiomas. El resultado es un modelo capaz de procesar texto e imagen/video con una ventana de contexto de hasta 1.048.576 tokens, cuantizado a NVFP4 en los expertos e int8 en las proyecciones densas, pensado para despliegues locales con requisitos de VRAM reducidos (16-32 GB).

Su relevancia actual radica en la combinacion de un modelo MoE de 35B con cuantizacion agresiva (NVFP4) y decodificacion especulativa integrada, lo que permite ejecutar un modelo de esta escala en una sola tarjeta Blackwell de 16 o 32 GB con hasta 64 peticiones concurrentes, algo poco habitual en modelos de su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4, con torre de vision y decodificacion especulativa (MTP + DFlash 2) |
| Parametros totales | 35B (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No disponible (tag `qwen4`, posible variante A3B segun el adaptador base, pero no confirmado para este paquete) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 en expertos, int8 en proyecciones densas y cabeza de salida, FP8 en filas de hyper-connection, Q8_0/BF16 en el borrador DFlash 2, IQ4_NL en tabla n-gram |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 idiomas declarados; el fix multilingue cubre mas de 60) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo unico `.basalt` (34,4 GB / 32,0 GiB), libreria `basalt` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de la familia Qwen4, con expertos cuantizados a NVFP4 mediante minimos cuadrados y proyecciones densas en int8. Incluye una torre de vision para tareas image-text-to-text y soporta entrada de video (hasta 12.288 tokens por defecto, configurable hasta 262.144) e imagen (hasta 16.384 tokens fusionados). El paquete incorpora dos mecanismos de decodificacion especulativa: el borrador MTP oficial de Alibaba (actualizado el 7 de diciembre de 2026, commit `e45bb95`) y el borrador DFlash 2 de Blackfrost-AI, que genera bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35 del modelo objetivo. Los tokens redactados se verifican, por lo que la salida greedy es bit a bit identica con o sin drafting.

El proceso de construccion parte del checkpoint BF16 de Blackfrost-AI/Cyber-Frost-35B con la actualizacion MTP de Alibaba, al que se fusiona el LoRA Multilingual Fix v3.1 (rango 37, alpha 37, escala 1.0) unicamente en `lm_head.weight`. Despues se convierte con la receta Qwen4 de Basalt en cuatro pasos: expertos NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8` con el borrador DFlash 2 y `--one-copy`. El adaptador Multilingual Fix es un LoRA sin entrenamiento adicional (training-free) que amortigua fugas de chino simplificado, mezclas de alfabetos y apariciones injustificadas de palabras en ingles; la version v3.1 refuerza la supresion de ingles en ruso, ucraniano, bulgaro, kazajo y griego, elimina caracteres arcaicos de eslavo eclesiastico del detector cirilico y bloquea tokens de glifo roto (U+FFFD).

## Capacidades

- Generacion de texto y razonamiento en 18 idiomas declarados, con soporte multilingue ampliado a mas de 60 mediante el fix de `lm_head`.
- Comprension de imagen y video (pipeline `image-text-to-text`), con hasta 16.384 tokens fusionados por imagen y 12.288 por video (ampliable a 262.144).
- Enfoque especializado en ciberseguridad (tag `cybersecurity`).
- Decodificacion especulativa integrada con dos borradores (MTP y DFlash 2), con salida verificada bit a bit en modo greedy.
- Modo de razonamiento configurable mediante `reasoning_effort` (el release de Cyber-Frost recomienda `xhigh`).
- Soporte de hasta 64 peticiones concurrentes en una sola tarjeta Blackwell.
- Compatibilidad con APIs de OpenAI y Anthropic a traves del motor Basalt.
- Cache KV cuantizable a int8 (`--kv int8`) para reducir memoria.
- No se menciona explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de seguridad y triaje de incidentes: el modelo puede procesar informes extensos, logs y capturas de pantalla gracias a su contexto de hasta 1.048.576 tokens y su capacidad de vision, lo que permite correlacionar texto e imagen en una misma sesion de analisis.
- Atencion al cliente multilingue: con 18 idiomas declarados y el fix que reduce fugas de caracteres entre alfabetos, es adecuado para conversaciones multi-turno en entornos con usuarios de distintas lenguas, manteniendo coherencia de idioma en respuestas largas.
- Procesamiento de documentos tecnicos con imagenes: la combinacion de contexto largo y torre de vision permite extraer informacion de manuales, diagramas y capturas dentro de un mismo flujo, con hasta 16.384 tokens por imagen.
- Despliegue local en estaciones de trabajo con GPU Blackwell: al caber en tarjetas de 16 GB (con expertos en RAM del sistema) o 32 GB (todos los expertos en VRAM), es viable para entornos con requisitos de privacidad donde no se puede usar un servicio en la nube.
- Servicio de inferencia de alta concurrencia: Basalt soporta hasta 64 peticiones simultaneas en una sola tarjeta, lo que permite montar un endpoint compatible con OpenAI/Anthropic para equipos internos sin infraestructura de cluster.
- Generacion asistida con baja latencia: la decodificacion especulativa con DFlash 2 (bloques de 8 tokens, 7 nuevos por pasada) reduce el coste por token en generacion autoregresiva, util en aplicaciones interactivas donde la latencia percibida es critica.
- Analisis de video para vigilancia o revision de contenido: con hasta 262.144 tokens de video configurables, puede resumir o etiquetar secuencias largas en un unico pase.

## Benchmarks y rendimiento

Los unicos datos numericos disponibles provienen del adaptador Multilingual Fix y fueron medidos por su autor sobre `Qwen4-35B-A3B-UD-IQ3_S` en llama.cpp, no sobre Cyber-Frost ni sobre este paquete Basalt:

| Medida | Stock UD-IQ3_S | + Multilingual Fix |
|---|---:|---:|
| Fugas de ingles en aleman / 1.000 palabras (v3.0) | 1,79 | 0,64 |
| Fugas de ingles en otras lenguas latinas EU (v3.0) | 5/13 | 0/14 |
| Palabras inglesas sueltas en cirilico (v3.1) | 69 | 4 |
| Empalmes de alfabetos mixtos (v3.1 cirilico/griego) | 6 | 1 |
| Terminos ingleses justificados en prompts dificiles DE/FR | — | 38/38 |
| Fugas de Hanzi en tailandes, tradicional TW, coreano, japones y griego | alto | 0 en los held-outs |
| Todos los 24 grupos asiaticos · Hanzi | 48/271 | 0/269 |
| MMLU (300) | (dato truncado en la model card) | (dato truncado en la model card) |

No se han publicado resultados de benchmarks del modelo Cyber-Frost-35B ni de este paquete Basalt en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 34,4 GB (32,0 GiB). En una tarjeta Blackwell de 32 GB caben todos los expertos en VRAM; en una de 16 GB, los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120), en configuracion de una sola tarjeta de 16 GB o 32 GB. No se mencionan otros modelos de GPU compatibles.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 16 GB o 32 GB (por ejemplo, RTX 50 series con sm_120), con la salvedad de que en 16 GB parte de los expertos se descargan a RAM.
- Opciones de despliegue: motor Basalt 0.7.0 o superior (https://github.com/jesdga95/basalt), con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: no se publican cifras concretas. Se indica soporte de hasta 64 peticiones concurrentes y decodificacion especulativa con DFlash 2 (bloques de 8, 7 nuevos por pasada) o MTP.
- Cache KV: configurable a int8 con `--kv int8` para reducir memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-MLfix-v3.1-Basalt | 35B (MoE) | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face, formato `.basalt` | Especializado en ciberseguridad, vision, multilingue, solo Basalt/Blackwell |
| Blackfrost-AI/Cyber-Frost-35B | 35B (MoE) | No disponible | No disponible en la informacion | Hugging Face | Modelo base BF16 del que deriva este paquete |
| Qwen/Qwen4-35B-A3B | 35B (MoE, A3B) | No disponible | No disponible en la informacion | Hugging Face | Modelo stock sobre el que se construyo el adaptador Multilingual Fix |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA (rango 37) | No aplica | No disponible en la informacion | Hugging Face | Adaptador que este paquete fusiona en `lm_head.weight` |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete `.basalt` solo se ejecuta con el motor Basalt y requiere GPUs NVIDIA Blackwell (sm_120). No es portable a otros motores ni a GPUs anteriores sin reconversion.
- Dependencia de version: requiere Basalt 0.7.0 o superior.
- Contexto por defecto reducido: aunque soporta hasta 1.048.576 tokens, el valor por defecto es 8.192, por lo que hay que configurar `--max-context` explicitamente para aprovechar ventanas largas.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasas de alucinacion para este modelo.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Blackfrost-AI/Cyber-Frost-35B y del adaptador Multilingual Fix, cuyas licencias no se detallan en la informacion proporcionada.
- El adaptador Multilingual Fix fue validado sobre Qwen4-35B-A3B-UD-IQ3_S en llama.cpp, no sobre este paquete Basalt; las cifras de mejora no son extrapolables directamente.
- Los borradores de decodificacion especulativa (MTP y DFlash 2) anaden complejidad de despliegue; se puede desactivar con `--spec 0`.
- En tarjetas de 16 GB, la descarga de expertos a RAM del sistema puede degradar la latencia de forma significativa.
- El modelo esta orientado a ciberseguridad, pero no se documentan garantias de robustez frente a prompts adversarios ni de cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Borrador DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Adaptador Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion del adaptador (credito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Motor Basalt: https://github.com/jesdga95/basalt
- Articulo del adaptador: https://lost.plus/qwen4-lora?lang=en
