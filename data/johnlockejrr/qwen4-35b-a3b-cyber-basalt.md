# johnlockejrr/Qwen4-35B-A3B-Cyber-Basalt

## Resumen

Qwen4-35B-A3B-Cyber-Basalt es un empaquetado de inferencia local del modelo Qwen4-35B-A3B-Cyber, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, con ventana de contexto de hasta 1.048.576 tokens y torre de vision. Lo publica el usuario johnlockejrr como un unico fichero autocontenido para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo parte del checkpoint de sergiogmn/Qwen4-35B-A3B-Cyber, que a su vez deriva del Qwen4-35B-A3B de Alibaba con una edicion direccional orientada a ciberseguridad ofensiva y red-teaming autorizado.

La aportacion especifica de este empaquetado es doble. Por un lado, integra el adaptador Multilingual Fix v3.2 de LPFchan fusionandolo unicamente en la matriz `lm_head.weight`, lo que reduce las filtraciones de chino simplificado y las mezclas de alfabetos en mas de 60 idiomas. Por otro, cuantiza todos los tensores a formatos de baja precision (expertos NVFP4 calibrados, proyecciones densas int8, cabeza de salida int8, filas de hiperconexion FP8) y anade dos drafters de decodificacion especulativa: el MTP propio del modelo y el DFlash 2 de Cyber-Frost.

El resultado es un fichero de 34,4 GB (32,0 GiB) que cabe en una sola tarjeta Blackwell de 32 GB con todos los expertos en VRAM, o en una de 16 GB manteniendo en RAM del sistema los expertos que no entran. Es relevante porque demuestra el despliegue de un MoE de 35B con contexto de un millon de tokens y vision sobre hardware de consumo profesional, manteniendo la salida greedy identica con y sin decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (attention + linear-attention), torre de vision y MTP integrado |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 calibrados, tabla n-grama IQ4_NL, proyecciones densas int8, cabeza de salida int8, filas de hiperconexion FP8, drafter cuantizado (Q8_0 y BF16) |
| Idiomas soportados | en, es, zh, ko, ja, de, fr, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 declarados; el adaptador Multilingual Fix cubre mas de 60) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero `.basalt` propietario del motor Basalt (no safetensors ni GGUF) |
| Tamano del fichero | 34,4 GB (32,0 GiB) |
| SHA-256 | `e78d840e3e3775e1b1b0ba2b68ca42b0e8fb5a298fd383906d6fccce89b86479` |
| Version minima del motor | Basalt 0.7.0 |
| Protocolo de chat | `qwen4` |
| Sampling por defecto | temperature 1.0, top-p 0.95, top-k 20 |
| Imagenes y video | Imagenes hasta 16.384 tokens fusionados; video 12.288 por defecto, hasta 262.144 |
| Peticiones concurrentes | Hasta 64 |

## Arquitectura y entrenamiento

La base es el Qwen4-35B-A3B de Alibaba: un transformer de mezcla de expertos con 35B de parametros totales y 3B activos, atencion hibrida que combina capas de atencion completa con capas de atencion lineal, contexto nativo de un millon de tokens y torre de vision para entrada image-text-to-text. Sobre esa base, sergiogmn/Qwen4-35B-A3B-Cyber aplica una edicion direccional de tipo block-writer con proyeccion de rango 2 sobre los ejes de rechazo `[off, low]`, ortogonalizada contra los principales componentes principales de codigo. Esa edicion se hornea en las capas 8 a 36 con escala 1.55 sobre las proyecciones de salida de atencion y atencion lineal, el down del experto compartido y el down de los expertos enrutados, manteniendo intacto `lm_head`. El objetivo declarado es reducir el rechazo en peticiones tecnicas de seguridad y ciberataque ofensivo para evaluaciones autorizadas, sin anadir guardarrailes adicionales.

El empaquetado Basalt parte de ese checkpoint en BF16 y fusiona el adaptador LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2 (rango 37, alpha 37, escala 1.0, solo `lm_head`) mediante la suma aditiva `W + BA`. Despues recoge estadisticas de entrada de expertos con `qwen4_expert_stats.py` sobre los datasets smoltalk, aya y sc2, y convierte el arbol en cuatro pasos: expertos NVFP4 calibrados con `--expert-device cuda` y tabla `--ple-q iq4_nl`, proyecciones densas a int8, cabeza a int8 con hiperconexiones FP8 y drafter Cyber-Frost DFlash 2, y finalmente `--one-copy`. La decodificacion especulativa usa dos drafters: DFlash 2 por defecto en una tarjeta (bloques de 8 tokens, 7 nuevos por pasada, desde las capas objetivo 19, 23, 27, 31 y 35) y el MTP propio en modos multi-tarjeta. Los tokens redactados se verifican, de modo que la salida greedy es bit a bit identica con o sin drafting.

## Capacidades

- Generacion de texto, razonamiento multi-paso y matematicas sobre contextos de hasta un millon de tokens.
- Generacion y analisis de codigo, incluyendo reproduccion de exploits y deteccion de vulnerabilidades en entornos de laboratorio.
- Vision y video: procesa imagenes de hasta 16.384 tokens fusionados y video de hasta 262.144 tokens.
- Capacidades multilingues en 18 idiomas declarados, con el adaptador Multilingual Fix reduciendo filtraciones de chino simplificado y mezclas de alfabetos en mas de 60 idiomas.
- Modo de investigacion de seguridad: el checkpoint fuente reduce deliberadamente el rechazo en peticiones tecnicas de ciberseguridad ofensiva y red-teaming autorizado.
- Decodificacion especulativa con verificacion (DFlash 2 y MTP) que acelera la generacion sin alterar la salida greedy.
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI y Anthropic que expone Basalt.
- Hasta 64 peticiones concurrentes por instancia.
- Cache KV cuantizable a int8 con `--kv int8`.

## Casos de uso

- Red-teaming autorizado: el modelo reproduce y analiza tecnicas de explotacion en laboratorios controlados gracias a la edicion direccional que reduce el rechazo en peticiones tecnicas de seguridad, sin necesidad de jailbreaks adicionales.
- Ingenieria de deteccion: genera y revisa reglas de deteccion, firmas y consultas SIEM sobre contextos largos de hasta un millon de tokens, lo que permite cargar logs extensos o documentacion completa de una infraestructura.
- Analisis de codigo en produccion: con tool calling y contexto masivo puede integrarse en pipelines de CI/CD para revisar diffs, sugerir parches y detectar patrones inseguros en repositorios completos.
- Atencion al cliente multilingue: el adaptador Multilingual Fix mantiene coherencia de escritura en mas de 60 idiomas, evitando filtraciones de caracteres chinos en respuestas en espanol, arabe o tailandes, lo que lo hace adecuado para conversaciones multi-turno con contexto largo.
- Asistente de documentacion tecnica con imagenes: la torre de vision permite procesar diagramas de arquitectura, capturas de pantalla y esquemas de red junto con texto para generar explicaciones o auditorias.
- Analisis de video para vigilancia o monitorizacion: el soporte de video de hasta 262.144 tokens permite resumir secuencias largas en tareas de supervision o revision de incidentes.
- Despliegue local en estaciones de trabajo Blackwell: una unica tarjeta de 32 GB ejecuta el modelo completo con todos los expertos en VRAM, util para equipos que no pueden enviar datos a la nube por requisitos de confidencialidad.
- Evaluacion comparativa de modelos de seguridad: sirve como referencia de un MoE abliterado de 35B para medir tasas de rechazo y calidad tecnica frente a modelos con guardarrailes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras emparejadas del adaptador Multilingual Fix corresponden a un GGUF de Qwen4-35B-A3B en llama.cpp y no son puntuaciones de este empaquetado ni del checkpoint Cyber. No se dispone de datos de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada: 32 GB para cargar los 32,0 GiB del fichero con todos los expertos en una sola tarjeta Blackwell; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell (sm_120); el motor Basalt esta disenado especificamente para esa arquitectura. No se mencionan modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 16 GB o 32 GB, con la salvedad del volcado de expertos a RAM en el caso de 16 GB.
- Opciones de despliegue: exclusivamente Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con este fichero `.basalt`.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificacion especulativa con DFlash 2 o MTP acelera la generacion y que la salida greedy es identica con drafting activado o desactivado.
- Concurrencia: hasta 64 peticiones simultaneas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-Basalt | 35B | 3B | 1.048.576 | Si | Apache 2.0 | `.basalt` |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B | 3B | 1.048.576 | Si | no disponible | BF16 (Hugging Face) |
| Qwen/Qwen4-35B-A3B | 35B | 3B | 1.048.576 | Si | no disponible | safetensors |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador | no aplica | no aplica | no aplica | no disponible | PEFT |

Los tres primeros comparten arquitectura y tamano; las diferencias estan en la edicion de rechazo (Cyber), la fusion del adaptador multilingue y la cuantizacion NVFP4/int8 propia de Basalt. No se dispone de datos de rendimiento comparado entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint fuente reduce intencionadamente el rechazo en peticiones de seguridad ofensiva y no anade guardarrailes. No debe desplegarse sin filtrado a usuarios finales no confiables.
- Riesgo elevado de uso dual: la capacidad de reproducir exploits y tecnicas de ataque exige controles de acceso y registro de auditoria en produccion.
- El modelo solo se ejecuta con el motor Basalt sobre GPUs NVIDIA Blackwell; no hay portabilidad a otras plataformas ni formatos estandar como GGUF o safetensors.
- La cuantizacion NVFP4 de los expertos y la int8 de las proyecciones densas pueden introducir degradacion respecto al checkpoint BF16 original; no se han publicado metricas de esa perdida.
- El adaptador Multilingual Fix se ha fusionado solo en `lm_head`; su efecto se limita a la capa de salida y no corrige sesgos o filtraciones en capas internas.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad independientes.
- El contexto maximo de 1.048.576 tokens requiere ajustar `--max-context` y puede implicar un consumo de memoria KV considerable; `--kv int8` mitiga parcialmente ese coste.
- El modelo se publico el 10 de diciembre de 2026 con 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria significativa.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Cyber-Basalt
- Modelo base Cyber: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion del adaptador (credito a StevenFace): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/7
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Articulo del adaptador: https://lost.plus/qwen4-lora?lang=en
