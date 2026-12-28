# 0x5446/Velora-Polish-4B-v7.4-OSS-mlx-6bit

## Resumen

Velora-Polish-4B-v7.4-OSS-mlx-6bit es una cuantización de 6 bits en formato MLX del modelo 0x5446/Velora-Polish-4B-v7.4-OSS, publicada por el desarrollador independiente 0x5446. Se trata de un modelo especializado en la limpieza y formateo de transcripciones de voz generadas por sistemas ASR (dictado): elimina muletillas, repeticiones y falsos comienzos, aplica autocorrecciones del hablante, reorganiza el contenido en párrafos y listas numeradas, y corrige errores evidentes de reconocimiento sin añadir contenido nuevo.

El modelo está pensado para ejecutarse en Apple Silicon con el runtime MLX y se integra con la aplicación Velora 2.2+ en su nivel de calidad "Quality tier", que requiere 24 GB o más de memoria unificada. Ofrece unos 3,27 GB en disco en un único shard `model.safetensors`, lo que lo hace manejable en Macs con 24 GB o más de RAM unificada.

Su relevancia radica en que combina un modelo base Qwen3 de 4B con un entrenamiento específico para post-procesado de ASR y un contrato de prompt bien definido (`velora_format.txt = v7.2`), lo que permite resultados deterministas con decodificación greedy y `enable_thinking=False`. La licencia Apache 2.0 facilita su uso comercial y la inspección del formato de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa (herencia de Qwen3); arquitectura exacta no detallada en la model card |
| Parametros totales | No disponible; 4B indicado en el nombre del modelo y en el modelo base |
| Parametros activos | No aplica; no se indica que sea MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit affine, `group_size=64`, `bits=6`, `mode=affine` (convertido con `mlx==0.33.0` / `mlx-lm==0.32.2`) |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors en un único shard (`model.safetensors`, ~3,27 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 6 bits en formato MLX del modelo base `0x5446/Velora-Polish-4B-v7.4-OSS`, que a su vez parte de Qwen3 (según los tags de la model card). El proceso de cuantización utilizó `mlx==0.33.0` y `mlx-lm==0.32.2` con cuantización affine de 6 bits y `group_size=64`. Los tags también indican soporte de decodificación especulativa, aunque la model card no entra en detalles sobre el mecanismo ni sobre los drafts utilizados.

No se han publicado en la información disponible detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona "BF16 + LoRA Source Weights" como origen, lo que sugiere que el modelo original se obtuvo mediante ajuste fino con LoRA sobre una base BF16, pero no se especifican los datos utilizados ni las hiperparametros. La verificación declarada incluye 10/10 invariantes deterministas de 6 bits MLX (cero fugas de etiquetas think, cero alucinaciones de distractores en `<terms>`, autocorrección EN/ZH, dictado entre comillas, listas numeradas, prosa pura, comandos `<delivery>` y traducción ZH→EN).

## Capacidades

- Limpieza de transcripciones ASR: eliminación de muletillas, repeticiones y falsos comienzos.
- Aplicación de autocorrecciones del hablante ("quiero decir", "mejor dicho") y respeto de dictado entre comillas.
- Reorganización de contenido: separación en párrafos ante cambios de tema y conversión de listas habladas en listas numeradas.
- Corrección de errores evidentes de reconocimiento, usando la lista `<terms>` solo cuando el habla coincide claramente.
- Soporte de comandos de entrega mediante etiquetas `<delivery>` y delimitación de aplicación mediante `<app>` (por ejemplo, correo electrónico, uso general).
- Traducción ZH→EN.
- Generación de texto conversacional y de prosa limpia.
- Ejecución determinista con `temperature=0.0` y `enable_thinking=False`, orientada a evitar fugas de etiquetas think y alucinaciones.
- No se documenta tool calling, function calling, agentes, visión, audio nativo ni modo de razonamiento explícito.

## Casos de uso

- Post-procesado de dictado en macOS: la aplicación Velora 2.2+ usa el modelo directamente en el nivel "Quality tier" para convertir transcripciones crudas en texto escrito limpio, con la ventana de contexto y el contrato de prompt ya integrados.
- Limpieza de actas de reuniones: se pasa la transcripción de un sistema ASR con marcas `<transcript>` y el modelo elimina muletillas, une falsos comienzos y separa en párrafos los distintos temas; el benchmark EnviousWispr EN `topic_shift` mide precisamente la tasa de acierto en la inserción de `\n\n` (94,4 % de recall en v7.4 frente a 17,8 % en v7.3).
- Redacción de correos dictados: con `<app>email</app>`, el modelo produce texto limpio y entrega el resultado mediante `<delivery>`; el holdout independiente de email-envelope reporta 90,0 % de acierto (36/40) en v7.4.
- Conversión de listas habladas en listas numeradas: cuando el usuario dicta "primero... segundo... tercero...", el modelo reorganiza el contenido en una lista numerada, con 100 % de recall y 99,1 % de precisión en el benchmark EnviousWispr EN `spoken_list`.
- Traducción de dictado ZH→EN: se usa el contrato con `<lang>zh</lang>` y el modelo traduce y limpia simultáneamente; verificado en las invariantes deterministas de 6 bits.
- Corrección de autocorrecciones en dictado multilingüe: el modelo aplica "quiero decir..." o "mejor dicho..." y cita literalmente lo que va entre comillas, con CER de 8,43 % en ZH `self_correction` y 7,59 % en EN.
- Integración en pipelines de dictado propios: por su licencia Apache 2.0 y formato MLX, se puede cargar con `mlx-lm` en aplicaciones macOS que necesiten post-procesado local sin dependencia de la nube.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo BF16 de referencia (`0x5446/Velora-Polish-4B-v7.4-OSS`), evaluados con `temp=0.0` y sin contaminación, no al artefacto MLX 6-bit (que sí reporta 10/10 en las invariantes de humo deterministas).

| Benchmark / metrica | 4B-v7.3-OSS | 4B-v7.4-OSS | Mejora |
|---|---:|---:|---|
| Kanso Formatting WER medio (1.200 EN) | 0,30 % | 0,23 % | -23,3 % rel. (0,31 % WER de corpus) |
| Kanso Formatting EM / Punct F1 / Added | 67,8 % / 81,6 % / 0,06 % | 68,8 % / 82,0 % / 0,06 % | Mejora en las tres metricas |
| Kanso Facts EM / Clean EM (250 / 300) | 97,2 % / 96,7 % | 98,8 % / 97,0 % | 247/250 EM (2 diferencias ordinales + 1 `11:10→11:00`) |
| EnviousWispr EN `topic_shift` recall `\n\n` (90) | 17,8 % (16/90) | 94,4 % (85/90) | +76,6 pp (0/383 = 0,00 % FP en prosa/limpio) |
| EnviousWispr EN CER agrupado / EM (1.462) | 1,86 % / 47,2 % | 1,72 % (1,70 % pipe) / 51,2 % | +4,0 pp EM, 0 truncamientos |
| EnviousWispr EN `self_correction` / `quoted` | 9,42 % / 3,22 % | 7,59 % (7,37 % pipe) / 2,73 % | -1,83 pp / -0,49 pp |
| EnviousWispr EN `spoken_list` recall / prec. | 100,0 % / 99,1 % | 100,0 % / 99,1 % | 114/114 recall, 0,07 % FP |
| EnviousWispr ZH CER agrupado / `self_corr` (270) | 2,98 % / 11,11 % | 2,26 % / 8,43 % | -24,2 % rel., 0,00 % quoted-instr, 0 guards |
| Holdout independiente de email-envelope (40) | 45,0 % (18/40) | 90,0 % (36/40) | 18/18 `<app>email</app>`, 15/15 0 % FP |

## Requisitos de hardware

- Huella en disco: ~3,27 GB en un único `model.safetensors` (6 bits MLX).
- Memoria recomendada por el autor: Apple Silicon Mac (M1/M2/M3/M4) con 24 GB o más de memoria unificada para el nivel "Quality tier" de Velora 2.2+.
- GPU compatibles: solo Apple Silicon mediante MLX; no hay soporte documentado para CUDA ni ROCm.
- Alternativa para equipos con menos memoria: el hermano `Velora-Polish-1.7B-v7.3-OSS-mlx-6bit`, recomendado para 8-16 GB de RAM.
- Opciones de despliegue: Velora 2.2+ (instalable con `brew install --cask 0x5446/tap/velora`) o `mlx-lm` directamente sobre el formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velora-Polish-4B-v7.4-OSS-mlx-6bit | 4B (no verificados) | No disponible | MLX 6-bit, 3,27 GB | Apache 2.0 | Hugging Face, integrado en Velora 2.2+ |
| Velora-Polish-4B-v7.4-OSS | 4B (no verificados) | No disponible | BF16 + LoRA (referencia) | Apache 2.0 | Hugging Face |
| Velora-Polish-1.7B-v7.3-OSS-mlx-6bit | 1,7B (no verificados) | No disponible | MLX 6-bit | Apache 2.0 | Hugging Face |
| Qwen3 4B (base no afinada) | 4B (no verificados) | No disponible en esta ficha | Densa | Apache 2.0 (segun Qwen3) | Hugging Face |

No se aportan datos de comparativas frente a otros modelos de limpieza de dictado en la información disponible.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo BF16 de referencia, no al artefacto MLX 6-bit; la cuantización affine de 6 bits puede introducir degradación no medida (solo se reportan las invariantes de humo deterministas).
- El recuento de parámetros de Hugging Face no está verificado; no se debe inferir el tamaño del modelo ni los requisitos de VRAM a partir de él.
- El modelo está entrenado específicamente para limpieza de dictado; fuera de ese dominio su comportamiento no está documentado y puede ser inferior al de una base Qwen3 general.
- La model card no documenta sesgos conocidos ni tasas de alucinación fuera de los benchmarks reportados.
- No se especifican la longitud de contexto soportada ni el comportamiento ante transcripciones muy largas.
- El formato y los prompts (`velora_format.txt = v7.2`, etiquetas `<terms>`, `<delivery>`, `<app>`, `<mode>`, `<lang>`) están pensados para Velora 2.2+; otros clientes deben replicar ese contrato.
- Iddiomas soportados: inglés, chino, japonés y coreano; no hay soporte documentado para castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el stack MLX imponen sus propios requisitos de atribución y condiciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0x5446/Velora-Polish-4B-v7.4-OSS-mlx-6bit
- Modelo base (BF16 + LoRA): https://huggingface.co/0x5446/Velora-Polish-4B-v7.4-OSS
- Hermano 1.7B: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS-mlx-6bit
- Código fuente: https://github.com/0x5446/velora
- Sitio web: https://velora.novabox.ai
