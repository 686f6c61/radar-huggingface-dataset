# johnlockejrr/Qwen4-35B-A3B-Cyber-Basalt

## Resumen

Qwen4-35B-A3B-Cyber-Basalt es un empaquetado en un unico fichero del modelo sergiogmn/Qwen4-35B-A3B-Cyber, orientado a ciberseguridad y red-teaming autorizado, al que se ha fusionado la LoRA Qwen4-35B-A3B-Multilingual-Fix v3.2 sobre lm_head.weight. Lo publica el usuario johnlockejrr y esta disenado para ejecutarse con Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

El modelo es un MoE de 35B de parametros totales con 3B activos, multimodal (image-text-to-text) y con una ventana de contexto configurable de hasta 1.048.576 tokens. El pack incluye pesos, tokenizer, protocolo de chat qwen4, torre de vision, un drafter MTP propio y el drafter DFlash 2 de Cyber-Frost, todo cuantizado en un unico fichero de 34,4 GB (32,0 GiB).

Su relevancia radica en combinar tres cosas poco frecuentes: una cuantizacion mixta NVFP4/int8/FP8 disenada para caber en una sola tarjeta Blackwell de 32 GB, decodificacion especulativa verificada (la salida greedy es identica con o sin drafting) y un parche multilingue que reduce fugas de chino simplificado y mezclas de alfabetos en mas de 60 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (expertos NVFP4 calibrados, proyecciones densas int8, cabeza de salida int8, filas hyper-connection FP8) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1.048.576 tokens (--max-context, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), IQ4_NL (tabla n-gram), int8 (densas y cabeza), FP8 (hyper-connection), drafter cuantizado (Q8_0 en fc/attention/MLP, BF16 en convoluciones y selector) |
| Idiomas soportados | en, es, zh, ko, ja, de, fr, pt, it, nl, pl, ru, uk, el, ar, he, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico .basalt de 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35B de parametros totales y 3B activos, derivado de la familia Qwen4, con soporte de vision (pipeline image-text-to-text) y una ventana de contexto que puede escalarse hasta 1.048.576 tokens mediante --max-context. Las imagenes admiten hasta 16.384 tokens fusionados y el video 12.288 por defecto (configurable hasta 262.144 con --video-max-tokens).

Sobre el checkpoint BF16 original de sergiogmn/Qwen4-35B-A3B-Cyber se aplico una LoRA de rango 37 y alpha 37 (escala 1.0) entrenada sin entrenamiento adicional sobre lm_head.weight, correspondiente al adaptador Multilingual-Fix v3.2 de LPFchan. Este adaptador amortigua fugas de chino simplificado (Hanzi), mezclas de alfabetos y deslices injustificados de palabras en ingles en mas de 60 idiomas, preservando ingles, codigo, chino simplificado y prestamos legitimos. La v3.2 corrige 1.099 tokens de chino simplificado que se colaban en detectores de chino tradicional/HKSCS.

La cuantizacion se realizo en cuatro pasos con la receta Qwen4 Basalt: estadisticas de entrada de expertos recogidas con vLLM sobre smoltalk/aya/sc2, cuantizacion NVFP4 calibrada de expertos, int8 en proyecciones densas, int8 en cabeza y FP8 en hyper-connection, con el drafter DFlash 2 apuntado. La decodificacion especulativa usa un bloque de 8 tokens (7 nuevos por pasada) desde las capas objetivo 19, 23, 27, 31 y 35, con verificacion de tokens redactados para garantizar salida identica a la del modelo sin drafting.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas en 18 idiomas declarados.
- Vision y video: procesamiento de imagenes (hasta 16.384 tokens fusionados) y video (12.288 tokens por defecto, hasta 262.144).
- Razonamiento multi-paso y comportamiento de agente via protocolo de chat qwen4.
- Soporte de tool calling / function calling a traves de la API compatible con OpenAI y Anthropic de Basalt.
- Capacidades de ciberseguridad y red-teaming autorizado: el checkpoint BF16 fuente reduce intencionadamente el rechazo en prompts tecnicos de seguridad ofensiva para evaluaciones autorizadas, reproduccion de exploits, ingenieria de deteccion y simulaciones de laboratorio.
- Capacidades multilingues mejoradas con el parche Multilingual-Fix v3.2 (dampening de fugas de chino simplificado y mezclas de alfabetos).
- Decodificacion especulativa integrada (drafter DFlash 2 y drafter MTP propio).
- Modo de cuantizacion de KV cache con --kv int8.

## Casos de uso

- Red-teaming autorizado y evaluacion de seguridad ofensiva: el modelo esta ajustado para reproducir exploits y tecnicas de ataque en entornos de laboratorio, con rechazo reducido en prompts tecnicos de seguridad. Adecuado para equipos con autorizacion explicita y sandbox aislado.
- Ingenieria de deteccion: generacion y refinamiento de reglas Sigma, YARA, Suricata y firmas de deteccion a partir de descripciones de amenazas, aprovechando el conocimiento de seguridad del checkpoint base.
- Analisis de imagenes de capturas de pantalla o diagramas de red: la torre de vision permite extraer informacion de capturas de terminal, paneles de herramientas o diagramas de infraestructura para documentar hallazgos.
- Atencion al cliente automatizada multilingue: la ventana de 1.048.576 tokens y el parche multilingue permiten conversaciones multi-turno con contexto largo en 18 idiomas, aunque el modelo no deberia exponerse sin filtros a usuarios no confiables.
- Asistente de codigo en pipelines de CI/CD: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en flujos automatizados de revision de codigo y generacion de parches, con decodificacion especulativa para reducir latencia.
- Analisis de documentos tecnicos largos: con contexto escalable a un millon de tokens, el modelo puede procesar manuales de seguridad, informes de auditoria o repositorios completos en una sola pasada.
- Generacion de codigo en produccion: el modelo base Qwen4 tiene buen rendimiento en codigo y el pack mantiene el formato de chat qwen4, integrándose en herramientas tipo IDE o agentes de codigo mediante la API local de Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 32,0 GiB para cargar todos los expertos en una sola tarjeta Blackwell; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120) de 32 GB para ejecucion completa en GPU; tarjetas Blackwell de 16 GB con offload parcial de expertos a RAM.
- Cabe en GPU consumer: si, en tarjetas Blackwell (arquitectura sm_120) de 16 GB o 32 GB segun el modo de offload.
- Opciones de despliegue: Basalt 0.7.0 o posterior (motor especifico del pack, con API compatible con OpenAI y Anthropic). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato .basalt.
- Latencia y throughput: no disponible. Se conoce que Basalt admite hasta 64 peticiones concurrentes y que la decodificacion especulativa con DFlash 2 redacta bloques de 8 tokens (7 nuevos por pasada) desde las capas 19, 23, 27, 31 y 35. El modo multi-tarjeta usa el drafter MTP por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-Basalt | 35B totales / 3B activos | Hasta 1.048.576 tokens | Si (imagen y video) | Apache 2.0 | Fichero .basalt para Basalt |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 (segun base) | Checkpoint BF16 en Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA rango 37 sobre lm_head | No aplica | No aplica | No disponible | Adaptador PEFT en Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | Drafter especulativo | No aplica | No aplica | No disponible | Drafter DFlash 2 en Hugging Face |

## Limitaciones y advertencias

- El checkpoint fuente reduce intencionadamente el rechazo en prompts de seguridad ofensiva y no anade guardrails. No debe desplegarse sin filtros a usuarios finales no confiables.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de 3B activos en tareas de seguridad, puede generar tecnicas o comandos plausibles pero incorrectos.
- El pack solo es ejecutable con Basalt 0.7.0 o posterior sobre GPU NVIDIA Blackwell (sm_120); no hay evidencia de compatibilidad con otros motores ni con GPU no Blackwell.
- En tarjetas de 16 GB, el offload de expertos a RAM penaliza la latencia de forma no cuantificada.
- La cuantizacion NVFP4/int8/FP8 puede degradar precision frente al BF16 original; no se han publicado evaluaciones comparativas.
- El parche multilingue se aplica solo sobre lm_head.weight; no corrige problemas de idioma en otras capas.
- La licencia Apache 2.0 cubre el pack, pero el uso de capacidades de red-teaming debe cumplir la legislacion aplicable y contar con autorizacion explicita.
- El modelo no esta disenado para uso clinico, legal o financiero sin supervision humana.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Cyber-Basalt
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Articulo del adaptador multilingue: https://lost.plus/qwen4-lora?lang=en
- Discusion del adaptador (credito a StevenFace): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/7
- Apoyo al autor: https://ko-fi.com/johnlockejrr
