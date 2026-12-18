# kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF es una cuantizacion en formato GGUF de 4 bits (ROCmFP4) del modelo Qwen4-35B-A3B-Cyber, publicada por el usuario kingjones777. Se trata de una variante de la familia Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B. La edicion Cyber aplica una modificacion de rango 2 sobre 84 de los 1.466 tensores en BF16 del modelo base, reduciendo intencionadamente el comportamiento de rechazo ante peticiones de seguridad tecnica y ciberseguridad ofensiva.

La cuantizacion esta optimizada especificamente para hardware AMD "Strix Halo" (Ryzen AI Max+ 395, arquitectura gfx1151) con memoria unificada de 128 GiB, empleando la receta ROCmFP4 STRIX_LEAN con imatrix y cuantizacion hcq8/ssmf32. El modelo soporta vision (pipeline image-text-to-text), tool calling, razonamiento multi-paso y decodificacion especulativa mediante drafters MTP y DFlash2.

Su relevancia actual radica en que demuestra que un modelo MoE de 35B puede ejecutarse en hardware consumer de AMD con velocidades de generacion superiores a 110-127 tok/s y procesamiento de prompt de mas de 3.000 tok/s, gracias a la combinacion de cuantizacion agresiva, decodificacion especulativa y optimizaciones especificas para la arquitectura ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (configurado en los ejemplos de despliegue) |
| Tipos de cuantizacion | ROCmFP4 (4 bits), Q4_0, Q8_0 (para el drafter MTP), Q4_K_M (para el drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento computacional propio de un modelo mucho mas pequeno durante la inferencia. La variante Cyber parte de Qwen4-35B-A3B y aplica una edicion de rango 2 sobre 84 de sus 1.466 tensores en BF16, modificando el comportamiento de rechazo sin alterar la arquitectura subyacente.

La cuantizacion ROCmFP4 STRIX_LEAN se ha generado con imatrix y parametros hcq8/ssmf32, orientada a maximizar el rendimiento en GPUs AMD gfx1151 con memoria unificada. El modelo incorpora soporte para decodificacion especulativa mediante dos drafters: un drafter MTP (Multi-Token Prediction) derivado del archivo oficial Q8_0 de ggml-org con la cabeza de salida en ROCmFP4, y un drafter DFlash2 (AgentionAI, Q4_K_M) afinado para agentes. La seleccion entre ambos se realiza por longitud de prompt mediante la receta `--recipe auto` de Super Roc 0.26.0.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Capacidades de vision: el pipeline es image-text-to-text, por lo que acepta imagenes como entrada.
- Tool calling y function calling, con soporte verificado para llamadas requeridas y automaticas.
- Soporte de agentes: el drafter DFlash2 esta afinado especificamente para cargas de trabajo agenticas.
- Modo de razonamiento (thinking mode): la model card menciona que las pruebas se realizaron con "thinking off", lo que implica que el modelo soporta etiquetas think.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa con drafters MTP y DFlash2, con tasas de aceptacion del 73-91 % segun la longitud del prompt.
- Generacion de codigo, SQL, shell y prosa (verificado en las pruebas de code repair y prompts de codigo).

## Casos de uso

- Investigacion en seguridad defensiva: el modelo esta disenado para practicantes de seguridad que trabajan en evaluaciones autorizadas, reproduccion de exploits, ingenieria de deteccion y simulaciones de laboratorio, gracias a la reduccion intencionada de rechazos en prompts tecnicos de ciberseguridad.
- Generacion y reparacion de codigo en produccion: con soporte de tool calling y una tasa de generacion de 121,6 tok/s en tareas de code repair, puede integrarse en pipelines de CI/CD para sugerir parches y correcciones.
- Asistentes de desarrollo con vision: al aceptar imagenes como entrada, puede analizar capturas de pantalla, diagramas de arquitectura o errores visuales en entornos de desarrollo.
- Despliegue en hardware AMD consumer: optimizado para Ryzen AI Max+ 395 con 128 GiB de memoria unificada, permite ejecutar un modelo MoE de 35B en una maquina personal con velocidades superiores a 110 tok/s.
- Agentes autonomos multi-paso: el drafter DFlash2 afinado para agentes y el soporte de tool calling lo hacen adecuado para tareas que requieren planificacion y ejecucion de acciones encadenadas.
- Procesamiento de prompts largos: con 65.536 tokens de contexto y un prefill de mas de 3.100 tok/s, es viable para analisis de documentos extensos, revision de codigo en repositorios grandes o conversaciones multi-turno con historial largo.
- Simulaciones de laboratorio de ciberseguridad: para entornos controlados donde se necesita un modelo que no rechace sistematicamente peticiones tecnicas legitimas de seguridad.

## Benchmarks y rendimiento

Los datos de rendimiento proporcionados corresponden a mediciones de velocidad de inferencia en un Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada), no a benchmarks de calidad como MMLU o HumanEval.

| Prueba | Version 0.25.0 (MTP drafter) | Version 0.26.0 (--recipe auto) |
|---|---|---|
| Prompt 1.576 tokens: prefill / generacion | 3.202,1 / 95,5 tok/s | 3.293,8 / 118,7 tok/s |
| Prompt 13.394 tokens: prefill / generacion | 3.126,2 / 91,7 tok/s | 3.216,6 / 127,3 tok/s |
| Prompt 26.831 tokens: prefill / generacion | 3.095,3 / 99,5 tok/s | 3.183,0 / 127,0 tok/s |
| Code repair (6 prompts, generacion media) | 97,6 tok/s | 121,6 tok/s |

| Prueba comparativa (prompt 3.231 tokens, temperatura 0, cache fria) | Prefill | Generacion |
|---|---|---|
| Este archivo + overlay, Super Roc 0.25.0, MTP drafter | 3.401,9 tok/s | 111,6-111,7 tok/s |
| Qwen4 ROCmFP4 regular + overlay, Super Roc 0.25.0, MTP drafter | 3.398,5 tok/s | 106,1 tok/s |

Tasas de aceptacion de drafts: 75,2 % / 73,0 % en todas las peticiones del check servido (regular: 76,1 % / 75,0 %); 90,9 % en la peticion larga (regular: 88,1 %). La generacion con drafters produjo respuestas identicas byte a byte a las del mismo build sin drafter en 8 de 8 prompts greedy.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 37,3 GB, por lo que la inferencia requiere aproximadamente 37-40 GB de memoria. En hardware con memoria unificada (Ryzen AI Max+ 395 con 128 GiB) se comparte entre CPU y GPU.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151) con 128 GiB de memoria unificada, que es el hardware objetivo de esta cuantizacion. No se dispone de datos para GPUs NVIDIA.
- Cabe en GPU consumer: si, en el Ryzen AI Max+ 395. No se dispone de informacion sobre otras GPUs consumer.
- Opciones de despliegue: Super Roc (0.25.0 y 0.26.0), con soporte de receta `--recipe auto` y drafters MTP y DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque el formato GGUF es compatible con llama.cpp.
- Latencia y throughput: generacion de 91,7 a 127,3 tok/s segun longitud de prompt y version del motor; prefill de 3.095 a 3.401 tok/s; 121,6 tok/s en code repair.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (generacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-ROCmFP4 (este) | 35B totales / 3B activos | 65.536 tokens | 111,6-127,3 tok/s (Ryzen AI Max+ 395) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B ROCmFP4 regular | 35B totales / 3B activos | 65.536 tokens | 106,1 tok/s (mismo hardware) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Cyber (modelo base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (sergiogmn) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de modelos alternativos en el mismo hardware.

## Limitaciones y advertencias

- La edicion Cyber reduce intencionadamente el comportamiento de rechazo ante prompts de seguridad tecnica y ciberseguridad ofensiva. No debe desplegarse sin filtros a usuarios finales no confiables.
- No se han medido benchmarks de rechazo ni de prompts daninos para este archivo concreto; la equivalencia con el modelo del publicador solo se demuestra mediante la comprobacion de reconstruccion y la perplejidad en texto neutro.
- El usuario asume toda la responsabilidad por el uso y por las salidas generadas. Se recomienda anadir capas propias de seguridad, moderacion y prevencion de abuso antes de cualquier despliegue.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion.
- Limitaciones de idioma: no se dispone de informacion sobre los idiomas soportados.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, con obligacion de cumplir la legislacion aplicable.
- La cuantizacion ROCmFP4 esta optimizada para hardware AMD gfx1151; el rendimiento en otras arquitecturas no esta verificado.
- Los datos de rendimiento se midieron en un entorno concreto (Super Roc 0.25.0/0.26.0, cache fria, temperatura 0) y pueden variar en otros entornos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF del modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Drafter DFlash2: https://huggingface.co/agentionai/Qwen4-35B-A3B-DFlash2-GGUF
- Drafter DFlash2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF oficial Qwen4-35B-A3B: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
