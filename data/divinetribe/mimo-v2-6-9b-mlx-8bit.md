# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo MiMo-V2.6-Distill-Qwen-9B, desarrollado por el equipo MiMo de Xiaomi. Se trata de un modelo multimodal de 9,4 mil millones de parametros que combina una torre de vision (`qwen3_5_vision`) con un decodificador de texto (`qwen3_5_text`), construido mediante ajuste supervisado (SFT) sobre Qwen3.5-9B con datos generados por MiMo orientados a codificacion, tareas de agente, codificacion visual y ciberseguridad. Esta version concreta la publica el usuario divinetribe y es una mera conversion de pesos: el unico trabajo realizado es la cuantizacion a 8 bits en MLX con tamano de grupo 64, manteniendo intacta la torre de vision.

El modelo resuelve el problema de ejecutar un agente de codigo con capacidad visual de forma nativa en Apple Silicon, sin depender de CUDA ni de servicios en la nube. Con 8,864 bits por peso y 9,7 GB repartidos en dos shards, esta pensado para maquinas con 16 GB de memoria unificada, aproximadamente la mitad del espacio que ocupa la version bf16 de calidad completa. Es relevante ahora porque encaja en el ecosistema de herramientas locales para agentes (mlx-vlm, servidores compatibles con la API de Anthropic) y porque su rendimiento en SWE-bench Verified, 61,1 frente a los 60,0 de su base Qwen3.5-9B, lo situa como una opcion competitiva para tareas reales de ingenieria de software.

La licencia MIT del checkpoint original facilita su adopcion tanto en investigacion como en productos comerciales. La ausencia de datos de idiomas declarados y el enfoque claramente orientado a codigo y agentes condicionan, no obstante, su uso fuera de ese nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision `qwen3_5_vision` + decodificador de texto `qwen3_5_text`) |
| Parametros totales | 9,4 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX, 8,864 bits por peso, tamano de grupo 64; existe version bf16 de calidad completa |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (dos shards, 9,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 para generacion condicional, con una torre de vision que procesa imagenes y un decodificador de texto que genera la respuesta; la clase es `Qwen3_5ForConditionalGeneration`. El checkpoint original se obtuvo por ajuste supervisado de Qwen3.5-9B sobre datos generados por el propio equipo MiMo, que cubren codificacion, tareas generales de agente, codificacion visual y ciberseguridad. El informe tecnico citado, *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement* (equipo MiMo de Xiaomi, 2026), da nombre al linaje, aunque la model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion de esta publicacion es puramente de despliegue: la cuantizacion a 8 bits en MLX con grupo de 64 conserva la torre de vision sin tocar, lo que permite que el modelo lea imagenes y escriba codigo en Apple Silicon. Segun la model card, en la prueba de vision realizada la version de 8 bits dio una respuesta identica a la de bf16, lo que sugiere que la reduccion no degrada la lectura visual en ese caso concreto. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general sobre la base de Qwen3.5-9B.
- Generacion de codigo y resolucion de tareas de ingenieria de software reales, con soporte declarado para agentes.
- Comprension de imagenes: descripcion de contenido visual, generacion de texto alternativo (alt-text) para productos e interfaces, y lectura de capturas de pantalla para reconstruir codigo.
- Analisis de pose humana en imagenes, con verificacion de numero de extremidades y correccion anatomica, tal como se documenta en el ejemplo de control de calidad.
- Capacidades de agente y razonamiento multi-paso, orientadas a entornos de codigo.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local sobre Apple Silicon: el modelo puede ejecutarse mediante mlx-vlm en un Mac con 16 GB y utilizarse como motor de un agente que resuelve issues de repositorios, dado su rendimiento en SWE-bench Verified y su encaje en herramientas como Claude Code Local.
- Revision de codigo asistida por capturas: a partir de una imagen de pantalla de un editor o de una interfaz, el modelo reconstruye el codigo visible y permite revisarlo o corregirlo, aprovechando su torre de vision intacta.
- Generacion de alt-text y descripciones para catalogos de producto: el modelo describe imagenes de producto e interfaz de forma concreta, lo que resulta util para accesibilidad y SEO en pipelines de publicacion automatizados.
- Control de calidad visual en aplicaciones de movimiento o videojuegos: el ejemplo documentado de verificacion de pose (numero de extremidades, postura, contexto) muestra su uso para validar fotogramas en tiempo real sin enviar imagenes a la nube.
- Asistencia en tareas de ciberseguridad: el entrenamiento incluye datos de ciberseguridad, por lo que puede apoyar en revision de codigo orientada a vulnerabilidades y en la explicacion de hallazgos dentro de un flujo de desarrollo.
- Prototipado de agentes multimodales en investigacion: al ser un modelo pequeno (9,4B) y con licencia MIT, sirve para experimentar con pipelines de agente que combinan vision y codigo en hardware de consumo, sin coste de API.
- Automatizacion de documentacion tecnica: el modelo puede leer diagramas o capturas de una interfaz y redactar pasos de uso o documentacion de API a partir de ellas.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe tecnico de MiMo-V2.6 y de la model card. Otras metricas mencionadas en el informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluacion internos de los autores y no deben tratarse como leaderboards externos. No se han publicado resultados de benchmarks adicionales en la informacion disponible, y la model card advierte que la cuantizacion puede introducir una pequena variacion en las puntuaciones exactas.

## Requisitos de hardware

- VRAM/memoria estimada: 9,7 GB de pesos en 8 bits, repartidos en dos shards; la model card indica que esta pensado para maquinas con 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (16 GB o mas); no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB; la version bf16 requiere mas memoria y esta orientada a equipos con mas capacidad.
- Opciones de despliegue: `mlx-vlm` (libreria oficial del repo), con soporte para texto solo mediante `num_images=0`; tambien puede integrarse en servidores locales compatibles con la API de Anthropic como Claude Code Local.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (esta ficha) | 9,4B | no disponible | 61,1 (heredado del checkpoint original) | MIT | Hugging Face, formato MLX 8 bits |
| MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | 61,1 | MIT | Hugging Face, formato MLX bf16 |
| Qwen3.5-9B (base) | 9B | no disponible | 60,0 | no disponible en la informacion | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (original) | 9,4B | no disponible | 61,1 | MIT | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de otras alternativas de la misma categoria para ampliarla.

## Limitaciones y advertencias

- La cuantizacion a 8 bits puede alterar ligeramente las puntuaciones exactas de los benchmarks respecto al checkpoint original, aunque en la prueba de vision documentada la respuesta fue identica a la de bf16.
- El modelo esta especializado en codigo, agentes y codificacion visual; su rendimiento en tareas generales de texto o en dominios ajenos no esta documentado.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es incierto y conviene validarlo antes de usarlo en produccion fuera del ingles.
- No se especifica la longitud de contexto, un dato critico para agentes que manejan repositorios grandes o conversaciones largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en la lectura de imagenes ambiguas o en la reconstruccion de codigo a partir de capturas de baja calidad.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia MIT del checkpoint original permite uso comercial, pero el autor de esta conversion no anade garantias; conviene revisar los terminos del modelo base y de Qwen3.5-9B.
- Requiere hardware Apple Silicon y la libreria mlx-vlm; no es portable a stacks CUDA sin conversion adicional.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Version bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Checkpoint original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
