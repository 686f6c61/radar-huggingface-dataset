# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit es una conversion a formato MLX en cuantizacion de 4 bits del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. Se trata de un modelo de generacion de texto a partir de imagen y texto (pipeline image-text-to-text) basado en la arquitectura Qwen3_5ForConditionalGeneration, con aproximadamente 9.7 mil millones de parametros, pensado para ejecutarse en Macs con Apple Silicon.

La relevancia de esta publicacion radica en que permite desplegar un modelo multimodal de casi 10B en equipos de consumo con memoria unificada de 16 GB o superior, manteniendo intacta la torre de vision del modelo original y reduciendo el peso total del repositorio a 6.0 GB repartidos en dos shards. El autor reporta velocidades de alrededor de 102 tokens por segundo en un MacBook Pro con chip M5 y 128 GB de memoria, con un pico de memoria de 6.9 GB durante la inferencia.

El modelo base pertenece a la familia LitAgent de allenai, orientada a tareas de agente, y esta version concreta es una cuantizacion derivada, no un entrenamiento nuevo. La licencia es "other", heredada del modelo original, por lo que las condiciones de uso comercial deben consultarse en el repositorio de allenai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal con torre de vision |
| Parametros totales | 9.7B (segun model card del autor; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 6.0 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un modelo de lenguaje con una torre de vision para tareas de image-text-to-text. La conversion a MLX conserva la torre de vision intacta y aplica cuantizacion de 4 bits con tamano de grupo 64 al resto de los pesos, lo que reduce el espacio en disco y la memoria necesaria para inferencia en Apple Silicon.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. El sufijo "SFT" en el nombre sugiere un ajuste supervisado (supervised fine-tuning) sobre el modelo LitAgent, pero no hay datos publicados en la informacion disponible que confirmen el procedimiento. La conversion fue realizada con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26 y transformers 5.24.1.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text).
- Razonamiento aritmetico basico: el autor reporta acierto en "17 x 23 = 391" con decodificacion greedy.
- Descripcion de imagenes: identificacion de formas, colores y texto presente en la imagen (probado con un circulo rojo, un cuadrado azul y el texto "MLX 42").
- Modo solo texto: funciona con `num_images=0` y sin argumento `image=`.
- Soporte de conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades de agente: el nombre del modelo base (LitAgent) sugiere orientacion a tareas de agente, aunque no se detallan capacidades concretas de tool calling o multi-step reasoning en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en Mac para consultas sobre imagenes: el modelo puede describir el contenido de una fotografia o captura de pantalla directamente en el equipo, sin enviar datos a la nube, gracias a su ejecucion con mlx-vlm en Apple Silicon.
- Analisis de documentos escaneados o capturas: extraccion de texto y descripcion de elementos visuales en imagenes, util para revisar recibos, formularios o pantallazos en un flujo local.
- Prototipado de aplicaciones multimodales en macOS: desarrolladores que quieran integrar un pipeline image-text-to-text en una app de escritorio pueden usar LM Studio con el motor MLX o la libreria mlx-vlm en Python.
- Automatizacion de tareas de agente en local: dado el origen LitAgent del modelo base, puede emplearse como componente de razonamiento en flujos de agente que requieran entrada visual, siempre que se valide su comportamiento en la tarea concreta.
- Educacion y demostraciones: con 6.0 GB de peso y un pico de 6.9 GB de memoria, es adecuado para talleres y pruebas en portatiles Mac de 16 GB o mas.
- Generacion de texto general en local: el modo solo texto permite usarlo como modelo conversacional en Macs con memoria limitada, con velocidades reportadas de unos 102 tokens por segundo en un M5.
- Evaluacion comparativa de cuantizaciones: al existir una version GGUF del mismo modelo para Windows, Linux y GPUs Nvidia/AMD, esta build MLX sirve para comparar rendimiento y calidad entre cuantizaciones de 4 bits en distintas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas cualitativas (una de aritmetica y otra de descripcion de imagen) y mediciones de velocidad:

| Metrica | Valor reportado |
|---|---|
| Velocidad en texto | 102.5 tokens/s |
| Velocidad con imagen | 101.6 tokens/s |
| Pico de memoria | 6.9 GB |
| Hardware de prueba | MacBook Pro M5, 128 GB de memoria unificada |
| Decodificacion | greedy |

## Requisitos de hardware

- Memoria unificada: 16 GB o mas en un Mac con Apple Silicon (M1 o posterior), segun el autor.
- Pico de memoria medido: 6.9 GB durante la inferencia en el equipo de prueba.
- Tamano en disco: 6.0 GB en dos shards safetensors.
- GPU recomendadas: no aplica GPU dedicada; requiere Apple Silicon. Para Windows, Linux o GPUs Nvidia/AMD el autor remite a la build GGUF.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon y 16 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (Python) o LM Studio con motor MLX en macOS.
- Latencia y throughput: aproximadamente 102.5 tokens/s en texto y 101.6 tokens/s con imagen, medidos en un M5 con 128 GB; no se reportan datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-MLX-4bit (este) | 9.7B | no disponible | MLX safetensors 4-bit | other | Apple Silicon |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | 9.7B | no disponible | safetensors | other | multiplataforma |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF | 9.7B | no disponible | GGUF | other | Windows, Linux, Nvidia, AMD |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (9.7B) aparece sin verificar en la informacion de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia "other" heredada del modelo base puede imponer restricciones para uso comercial; es necesario consultar los terminos del repositorio de allenai antes de desplegarlo en produccion.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La cuantizacion de 4 bits con group size 64 puede degradar la calidad respecto al modelo base en tareas sensibles; no se han publicado evaluaciones cuantitativas que lo confirmen o descarten.
- El modelo esta empaquetado exclusivamente para Apple Silicon con MLX; en otras plataformas debe usarse la build GGUF.
- Las pruebas reportadas por el autor son dos casos aislados con decodificacion greedy, insuficientes para caracterizar el rendimiento en produccion.
- El modelo base es un SFT de la familia LitAgent; no se detallan sus capacidades de agente ni de tool calling, por lo que deben validarse antes de usarlo en flujos automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
