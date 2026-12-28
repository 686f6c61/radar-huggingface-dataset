# eloperadorcosmico/GEMMA4-26b-mxfp4-IT-AB-QD.gguf

## Resumen
Variante personalizada de tipo MoE derivada de `google/gemma-4-26B-A4B-it`, publicada por el usuario eloperadorcosmico en formato GGUF. El modelo mantiene 25,23 miles de millones de parámetros totales, pero solo activa entre 3,8 y 4 mil millones por token (patrón A4B), lo que reduce el cálculo por token sin abandonar la capacidad del tronco completo. Ha sido ablitarado (se han eliminado las direcciones de rechazo) y purgado de sus proyectores multimodales de visión y audio para operar como modelo estrictamente textual.

Se distribuye en dos variantes cuantizadas: una versión `QD` de cuantización dinámica mixta (14,7 GB, ~4,66 BPW) y una versión `QE` de cuantización extrema con ajuste fino mediante imatrix (11,78 GB / 10,971 GiB, ~3,73 BPW) que cabe íntegramente en 12 GB de VRAM. La propuesta es relevante porque demuestra cómo un MoE de 26B puede ejecutarse en GPUs de consumo mediante rotación dinámica de expertos (`-ot` en llama.cpp), descargando los tensores `ffn_*_exps` a CPU/RAM mientras atención, embeddings y router permanecen en GPU.

Los idiomas declarados son español e inglés, y la licencia es Apache 2.0 sobre una base Gemma 4 que conviene verificar antes de producción. El repositorio suma 856 descargas y 0 likes en la fecha de consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, variante 26B-A4B de Gemma 4 |
| Parámetros totales | 25.233.142.046 (~25,23B) |
| Parámetros activos | ~3,8B–4B por token (A4B) |
| Longitud de contexto | No especificada en la ficha; los ejemplos de llama.cpp usan `-c 8192`, `-c 16384` y `-c 32768` |
| Tipos de cuantización | `QD`: MXFP4 en expertos, F32 en router y RMSNorm, Q8_0/Q6_K en atención y MLP compartido. `QE`: igual base más Q2_K guiado por imatrix en 23/30 bloques `ffn_gate_up_exps` |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 (modelo base: google/gemma-4-26B-A4B-it) |
| Formato de pesos | GGUF (dos archivos: `gemma4-26b-mxfp4-IT-AB-QD.gguf` de ~14,7 GB y `gemma4-26b-IT-AB-IMX-QE.gguf` de 11,78 GB) |

## Arquitectura y entrenamiento
Se trata de una arquitectura Mixture-of-Experts con 25,23B de parámetros totales y activación en torno a 4B por token. El autor no documenta detalles del entrenamiento original (no hay información sobre número de tokens, composición del dataset ni fases de RLHF/DPO en la información disponible). El trabajo propio del autor consiste en tres intervenciones: eliminación de los proyectores multimodales de visión/audio (`mmproj`) para dejar el modelo en modo texto, ablitar el modelo proyectando activaciones para neutralizar direcciones ortogonales de rechazo, y empaquetar los pesos en dos esquemas de cuantización con conservación selectiva de precisión en las capas críticas.

Las variantes `QD` y `QE` replican una estrategia de cuantización por capas: routers, escalas y RMSNorm en F32; atención crítica de capas `{0,5,11,17,23,29}` en Q8_0; MLP compartido en Q6_K/Q8_0; 30/30 tensores `ffn_down_exps` en MXFP4; 7/30 anclas de `ffn_gate_up_exps` en MXFP4. En el agresivo `QE`, los 23 bloques restantes de `ffn_gate_up_exps` bajan a Q2_K guiados por una imatrix estratificada, con una reducción de peso del 20,0 % (14,7 GB a 11,78 GB) y un test de coherencia extendido que mantiene 30/30 sin colapsos (Rep3 1,73 %).

La ejecución está pensada para llama.cpp con Flash Attention (`-fa`) y descarga selectiva de expertos por expresión regular (`-ot "\.ffn_.*_exps\.=CPU"`), de modo que los expertos se rotan entre RAM y CPU según los tokens activos.

## Capacidades
- Generación de texto y conversación multi-turno en español e inglés.
- Razonamiento multi-paso y análisis de textos largos, potenciado por el tronco de 25B pese a la activación de ~4B.
- Generación de código y respuesta técnica dentro de un modelo textual puro.
- Compatible con endpoints y servidores que cargan GGUF vía llama.cpp (`endpoints_compatible`, pipeline `text-generation`).
- Modo de ejecución híbrido GPU/CPU con rotación de expertos para GPUs de 6–16 GB.
- Versión ablitarada que reduce rechazos espurios conservando razonamiento y redacción.
- No dispone de visión ni audio (proyectores eliminados): capacidades estrictamente textuales.
- No consta soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso
- Inferencia local en estaciones con GPU de consumo: la variante QE cabe en 12 GB y permite ejecutar un 26B MoE en un equipo doméstico usando llama-server con `-ngl 99 -fa on`.
- Análisis y resumen de documentación larga en español: los ejemplos admiten contextos de 8.192 a 32.768 tokens, apto para informes, contratos o artículos técnicos extensos.
- Asistente de desarrollo de código en un equipo sin cluster: la activación de ~4B por token reduce coste por token, manteniendo la calidad del tronco grande.
- Sistemas de chat conversacional privado: al ser GGUF local, evita enviar datos a APIs externas y permite traducir entre español e inglés.
- Prototipado de rutas de razonamiento con expertos rotados: útil para experimentar con offloading selectivo de tensores y comparar `QD` frente a `QE` en términos de calidad y velocidad.
- Evaluación de cuantizaciones agresivas: sirve como referencia para estudiar cuánto degrada un esquema Q2_K guiado por imatrix frente a MXFP4 en un MoE real.
- Despliegue en servidores de laboratorio donde se prioriza minimizar ocupación de VRAM para coexistir con otros modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única medida reportada es el test de coherencia extendido del autor para la variante QE: 30/30 en coherencia y Rep3 de 1,73 %, sin colapsos. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la ficha.

## Requisitos de hardware
- VRAM para QE (11,78 GB / 10,971 GiB): cabe íntegramente en GPUs de 12 GB, como RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080 o RTX 4090.
- VRAM para QD (~14,7 GB): requiere 16 GB o más; encaja en RTX 4080 de 16 GB, RTX 4090 de 24 GB, A100 y H100.
- Modo rotación de expertos: funciona con 6–16 GB de VRAM más RAM del sistema, descargando `ffn_*_exps` a CPU mediante `-ot "\.ffn_.*_exps\.=CPU"`.
- Contextos largos: los ejemplos usan `-c 8192` y `-c 16384` con KV cache en `q8_0`; hasta 32.768 tokens con QD y 16 GB+.
- Despliegue recomendado: llama.cpp (`llama-server` y `llama-cli`) con Flash Attention. La ficha no menciona compatibilidad verificada con vLLM, Ollama, TGI ni motores CUDA alternativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| GEMMA4-26b-mxfp4-IT-AB-QD (QE) | 25,23B | ~4B | 8K–32K (ejemplos) | Apache 2.0 | GGUF | Sin benchmarks; coherencia 30/30 |
| google/gemma-4-26B-A4B-it | 25,23B | ~4B | No disponible | Apache 2.0 (según repo) | Safetensors | No disponible |
| Otras variantes GGUF cuantizadas de Gemma 4 26B-A4B | 25,23B | ~4B | No disponible | Apache 2.0 | GGUF | No disponible |

Las únicas alternativas claras detectadas son el modelo base de Google y otras conversiones GGUF del mismo checkpoint; no se han proporcionado datos de rendimiento ni de contexto para comparar de forma cuantitativa.

## Limitaciones y advertencias
- El proceso de abliteración modifica el comportamiento de rechazo del modelo; puede producir respuestas que un modelo alineado rechazaría y plantea riesgos de uso en producción.
- Al haber eliminado los proyectores multimodales, no hay capacidad de visión, audio ni entrada multiformato.
- Alcance de idiomas limitado a español e inglés.
- La variante QE comprime 23/30 bloques de expertos a Q2_K, lo que puede degradar la calidad en tareas específicas aunque el test de coherencia del autor pase.
- El modelo base pertenece a la familia Gemma 4; la licencia declarada en el repo es Apache 2.0, pero conviene verificar los términos del repositorio de Google antes de uso comercial.
- No hay benchmarks públicos ni evaluación independiente; el rendimiento real en producción no está validado.
- Riesgo de alucinación sin mitigaciones documentadas: no se indican técnicas de anclaje ni soporte de tool calling.
- El repo tiene 856 descargas y 0 likes, y la versión QD ocupa 14,7 GB, por lo que el requisito de VRAM/almacenamiento puede ser limitante en equipos modestos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/eloperadorcosmico/GEMMA4-26b-mxfp4-IT-AB-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de llama.cpp (motor de inferencia recomendado): no disponible en la información proporcionada.
- Paper técnico: no disponible en la información proporcionada.
- Demo o blog del autor: no disponibles en la información proporcionada.
