# jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF

## Resumen

`jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF` es un conjunto de cuantizaciones GGUF de un adaptador LoRA (no fusionado) denominado `harness-hub/Qwen3.8-27B-super-adapter`, pensado para aplicarse sobre modelos derivados de Qwen3.8-27B. Lo publica el usuario jashepp, que actúa como cuantizador (`quantized_by`), no como autor del adaptador original. El propósito del adaptador es añadir una sintaxis alternativa de tool calling para clientes y harnesses agénticos como Pi, OpenCode y Hermes, de modo que no sea necesario depender de modelos que ya soporten ese formato de forma nativa.

El repositorio no contiene un modelo completo, sino únicamente los pesos del adaptador en formato GGUF en varias precisiones (BF16, F16, Q8_0, Q5_1 y Q4_1), con un total declarado de 478.150.656 parámetros en safetensors y un tamaño de repositorio de 3,1 GB. La relevancia actual radica en que permite cargar el adaptador en llama.cpp sobre un modelo base ya cuantizado, sin necesidad de fusionarlo ni de cargar capas en F32, reduciendo el coste de VRAM.

El adaptador se entrenó con TRL usando GRPO y async-GRPO sobre datasets orientados a entornos agénticos (harbor, termgrade, harness-adapters). La licencia es Apache-2.0. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos derivados de Qwen3.8-27B; pesos en GGUF para llama.cpp |
| Parametros totales | 478.150.656 (pesos del adaptador, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q5_1, Q4_1 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA independiente, no fusionado); safetensors en el adaptador original |

Tamaños de los ficheros publicados:

| Fichero | Tamano | Cuantizacion |
|---|---|---|
| Qwen3.8-27B-super-adapter-LoRA-BF16.gguf | 656 MB | BF16 (fuente) |
| Qwen3.8-27B-super-adapter-LoRA-F16.gguf | 656 MB | F16 |
| Qwen3.8-27B-super-adapter-LoRA-Q8_0.gguf | 508 MB | Q8_0 |
| Qwen3.8-27B-super-adapter-LoRA-Q5_1.gguf | 359 MB | Q5_1 |
| Qwen3.8-27B-super-adapter-LoRA-Q4_1.gguf | 299 MB | Q4_1 |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con TRL, con soporte de GRPO y async-GRPO, según las etiquetas y la model card. El entrenamiento se realizó sobre los datasets `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`, orientados a tareas agénticas y de terminal. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO más allá de GRPO.

La innovación técnica destacable es la posibilidad de cargar el adaptador de forma independiente (sin fusionarlo) sobre un modelo base ya cuantizado en llama.cpp, mediante la opción `lora-scaled` con un factor de escala. El autor modificó una bifurcación de llama.cpp para generar cuantizaciones Q5_1 y Q4_1 del adaptador, que según su model card funcionan directamente en llama.cpp. No se ofrecen cuantizaciones por debajo de Q4_1 porque, según el autor, alucinan con demasiada frecuencia. El adaptador está pensado para modelos derivados de Qwen3.8-27B, incluidas fusiones y fine-tunes de terceros.

## Capacidades

- Añade sintaxis alternativa de tool calling para harnesses agénticos como Pi, OpenCode y Hermes sobre modelos derivados de Qwen3.8-27B.
- Permite usar clientes agénticos que esperan un formato de llamada a herramientas concreto sin depender de modelos que ya lo soporten de forma nativa.
- Orientado a tareas de agente y de terminal (entornos harbor y termgrade).
- Soporte de carga combinada de múltiples adaptadores LoRA con escalas independientes en llama.cpp.
- Capacidades de generación de texto y razonamiento heredadas del modelo base Qwen3.8-27B (no detalladas en la información disponible).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Integración en clientes agénticos: cargar el adaptador Q4_1 o Q5_1 sobre un Qwen3.8-27B ya cuantizado en llama.cpp para que el modelo emita llamadas a herramientas en el formato que esperan Pi, OpenCode o Hermes, sin cambiar de modelo base.
- Despliegue con VRAM ajustada: usar la variante Q4_1 (299 MB) en lugar del adaptador en F16 (656 MB) cuando la GPU está al límite, reduciendo el coste de memoria del adaptador y, si es necesario, recortando la ventana de contexto entre 5k y 10k tokens según indica el autor.
- Pipelines de agentes de terminal: aplicar el adaptador sobre un fine-tune de Qwen3.8-27B orientado a tareas de shell para que el modelo interactúe con herramientas de línea de comandos en el formato esperado por el harness.
- Experimentación con múltiples adaptadores: combinar este adaptador con un segundo LoRA (por ejemplo, uno de dominio específico) usando `lora-scaled` con escalas distintas, para ajustar el peso relativo de cada uno sin reentrenar.
- Evaluación de formatos de tool calling: comparar el comportamiento de un mismo modelo base con y sin el adaptador para medir la tasa de llamadas a herramientas correctamente formateadas en un harness concreto.
- Prototipado en local con llama.cpp: probar flujos agénticos en una estación de trabajo consumer cargando el adaptador en Q4_1 o Q5_1 sobre un GGUF del modelo base, sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM del adaptador: entre 299 MB (Q4_1) y 656 MB (BF16/F16). El autor indica que el adaptador consume menos VRAM que su tamaño de fichero, aunque no cuantifica la diferencia.
- VRAM total: depende del modelo base Qwen3.8-27B cuantizado sobre el que se aplique; no disponible en la información proporcionada.
- GPU recomendadas: no disponible. El adaptador está pensado para llama.cpp, por lo que puede ejecutarse en GPU consumer si el modelo base cabe en memoria.
- Ajuste en GPU consumer: si la VRAM está al límite, el autor sugiere reducir la ventana de contexto entre 5k y 10k tokens para acomodar el adaptador.
- Opciones de despliegue: llama.cpp con la opción `lora-scaled` (soporte de múltiples LoRA con escalas). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

Ejemplo de configuración en `config.ini` de llama.cpp:

```ini
lora-scaled = \\localhost\C$\path\Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF\Qwen3.8-27B-super-adapter-LoRA-Q4_1.gguf:1
```

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF | Adaptador LoRA cuantizado | 478 M (adaptador) | no disponible | Apache-2.0 | GGUF (Q4_1 a BF16) |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador LoRA original | 478 M (adaptador) | no disponible | Apache-2.0 | safetensors |
| harness-hub/Qwen3.8-27B-super-adapter-GGUF | Adaptador LoRA en GGUF (F16) | 478 M (adaptador) | no disponible | Apache-2.0 | GGUF (F16) |

La diferencia principal frente al adaptador original y su versión GGUF en F16 es la disponibilidad de cuantizaciones Q8_0, Q5_1 y Q4_1, que reducen el tamaño del fichero de 656 MB a 299 MB en el caso más agresivo. No se dispone de datos de rendimiento para comparar la degradación introducida por cada cuantización.

## Limitaciones y advertencias

- No es un modelo completo: requiere un modelo base derivado de Qwen3.8-27B para funcionar. Cargarlo solo no produce inferencia útil.
- El autor advierte que las cuantizaciones por debajo de Q4_1 (por ejemplo, MXFP4) alucinan con demasiada frecuencia, por lo que no las incluye.
- Las cuantizaciones Q5_1 y Q4_1 se generaron con una bifurcación modificada de llama.cpp; su uso puede requerir una versión de llama.cpp que acepte esos tipos, según el commit enlazado por el autor.
- El adaptador modifica la sintaxis de tool calling; puede alterar el comportamiento del modelo base en tareas que no sean agénticas. No se documenta el alcance de ese efecto.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- No hay resultados de benchmarks que permitan estimar la pérdida de calidad por cuantización del adaptador.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base sobre el que se aplique, que puede tener su propia licencia.
- El repositorio tiene pocas descargas (625) y likes (2); es un artefacto de la comunidad sin validación externa amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF
- Adaptador original (safetensors): https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Adaptador original en GGUF F16: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Articulo de Hugging Face sobre Harness Adapters: https://huggingface.co/blog/harness-adapters-at-scale
- Commit de la bifurcacion de llama.cpp para Q5_1 y Q4_1: https://github.com/Jashepp/llama-cpp-misc/commit/f2dc7826ff617b7170160e6d2ee70f6b10e428c4
- Perfil del autor en Hugging Face: https://huggingface.co/jashepp
- Perfil del autor en GitHub: https://github.com/Jashepp
- Perfil del autor en Bluesky: https://bsky.app/profile/jashepp.dev
- Ko-fi del autor: https://ko-fi.com/jashepp
- Ejemplo de merge sobre Qwen3.8-27B: https://huggingface.co/jashepp/Qwen3.8-27B-5x-ties-merge-brilliance-omnisre-coder390-cybersecurity-veriloop-GGUF
- Ejemplo de fine-tune sobre Qwen3.8-27B: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
