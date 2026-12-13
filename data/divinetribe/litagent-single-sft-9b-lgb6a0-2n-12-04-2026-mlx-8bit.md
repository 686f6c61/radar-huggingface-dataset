# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit

## Resumen

LitAgent-Single-SFT-9B es un modelo multimodal (image-text-to-text) desarrollado por el Allen Institute for AI (allenai), afinado mediante SFT sobre una arquitectura Qwen3.5. Esta ficha concreta es una conversion a formato MLX con cuantizacion de 8 bits realizada por el usuario divinetribe, pensada para ejecutarse en Macs con Apple Silicon. El modelo combina un backbone de lenguaje de aproximadamente 9.400 millones de parametros con una torre de vision que se mantiene intacta tras la conversion.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de ~9B en hardware de consumo Apple (24 GB de memoria unificada o mas) con una perdida de calidad minima gracias a la cuantizacion de 8 bits con group size 64, que reduce el peso a 10,4 GB frente a los ~19 GB de la version bf16. El autor reporta 58,5 tokens/s en texto y 58,3 tokens/s con imagen en un M5 MacBook Pro de 128 GB, con un pico de memoria de 11,4 GB.

No obstante, la informacion publicada es escasa: no se detallan datos de entrenamiento, composicion del dataset, benchmarks ni idiomas soportados. La licencia figura como "other", lo que obliga a consultar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), transformer multimodal con torre de vision |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (esta publicacion); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 10,4 GB |

## Arquitectura y entrenamiento

El modelo base es `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, construido sobre la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). La nomenclatura "Single-SFT" sugiere un ajuste supervisado (SFT) sobre una unica etapa o tarea, pero la model card no aporta detalles sobre el dataset, el numero de tokens de entrenamiento, la composicion de datos ni si hubo etapas de RLHF o DPO.

La version aqui descrita es una conversion a MLX realizada con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0. La innovacion tecnica principal es la preservacion integra de la torre de vision durante la cuantizacion a 8 bits, lo que permite mantener capacidades multimodales en el formato MLX. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de plantilla de chat via `apply_chat_template`.
- Comprension de imagenes (image-text-to-text): descripcion de escenas, formas, colores y texto presente en la imagen.
- Razonamiento aritmetico basico (el autor verifica "17 x 23 = 391" en decodificacion greedy).
- Operacion en modo solo texto (sin imagen) mediante `num_images=0`.
- Capacidad multimodal verificada: en la prueba del autor identifica correctamente formas y colores, aunque cometio un error de transcripcion de texto ("MLX 42" leido como "MX42").
- Tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el nombre "LitAgent" sugiere orientacion a agentes.
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia multimodal local en Mac: un desarrollador puede integrar el modelo en una app de escritorio para describir imagenes, extraer texto de capturas o responder preguntas sobre fotografias sin enviar datos a la nube, gracias a su ejecucion nativa en Apple Silicon con MLX.
- Prototipado rapido de agentes: el nombre "LitAgent" y el ajuste SFT apuntan a un uso como base para agentes conversacionales; el desarrollador puede montar un bucle de agente con mlx-vlm y evaluar el comportamiento antes de escalar a modelos mayores.
- Analisis de documentos con imagenes: procesar capturas de formularios, diagramas o figuras y generar descripciones textuales, aprovechando la torre de vision intacta tras la cuantizacion.
- Educacion y accesibilidad: generar descripciones de imagenes para lectores de pantalla o materiales didacticos en un portatil Apple sin infraestructura GPU.
- Desarrollo de plugins para editores: integrar el modelo en extensiones de IDE o herramientas de escritorio que necesiten interpretar imagenes junto a texto, con latencia aceptable (~58 tokens/s).
- Evaluacion comparativa de cuantizaciones: usar esta build de 8 bits frente a la bf16 o la GGUF para medir el impacto de la cuantizacion en tareas multimodales concretas, dado que el autor proporciona mediciones de velocidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta pruebas cualitativas y metricas de inferencia:

| Metrica | Valor reportado |
|---|---|
| Velocidad (texto) | 58,5 tokens/s |
| Velocidad (con imagen) | 58,3 tokens/s |
| Pico de memoria | 11,4 GB |
| Hardware de prueba | MacBook Pro M5, 128 GB |
| Prueba aritmetica | 17 x 23 = 391 (correcto) |
| Prueba de vision | Descripcion correcta de formas y colores; error en transcripcion de texto |

## Requisitos de hardware

- Memoria unificada: 24 GB o mas en Mac con Apple Silicon (M1 o posterior) segun el autor.
- VRAM/memoria estimada: el repo pesa 10,4 GB; el pico medido en inferencia es de 11,4 GB.
- GPU recomendadas: Apple Silicon (M1 o superior); el autor probo en un M5 con 128 GB.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 24 GB o mas. En GPUs Nvidia/AMD se debe usar la build GGUF del mismo autor.
- Opciones de despliegue: mlx-vlm (Python), LM Studio con motor MLX en Mac. Para Windows/Linux/Nvidia/AMD, la build GGUF.
- Latencia y throughput: ~58 tokens/s en texto y con imagen en el hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-MLX-8bit (esta ficha) | ~9,4B | no disponible | safetensors MLX 8-bit | other | Hugging Face |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | ~9,7B | no disponible | safetensors bf16 | other | Hugging Face |
| divinetribe/LitAgent-Single-SFT-9B-GGUF (mismo autor) | ~9,4B | no disponible | GGUF | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos multimodales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo afinado con SFT sobre datos no especificados, el riesgo de sesgos inheridos es real pero no cuantificado.
- Riesgo de alucinacion: la prueba de vision del propio autor muestra un error de transcripcion ("MLX 42" leido como "MX42"), lo que indica que la lectura literal de texto en imagenes no es fiable.
- Contexto maximo e idiomas no documentados; no se puede garantizar un comportamiento multilingue ni conversaciones de contexto largo.
- Licencia "other": es imprescindible revisar los terminos del modelo base allenai antes de uso comercial; la cuantizacion no altera la licencia original.
- La cuantizacion a 8 bits puede degradar tareas sensibles a precision (OCR fino, aritmetica compleja) respecto a bf16; no hay evaluacion cuantitativa publicada.
- Solo soportado oficialmente en Apple Silicon via MLX; en otras plataformas debe usarse la build GGUF, con posibles diferencias de calidad.
- Modelo con muy pocas descargas (71) y sin likes, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
