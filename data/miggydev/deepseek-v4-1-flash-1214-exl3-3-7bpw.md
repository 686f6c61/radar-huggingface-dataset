# miggydev/DeepSeek-V4.1-Flash-1214-EXL3-3.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.7bpw es una cuantizacion EXL3 de 3,7 bits por peso del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario miggydev el 15 de diciembre de 2026. El modelo base es un transformer MoE de DeepSeek con capacidad de vision (pipeline image-text-to-text) y un total de 138.374.007.634 parametros segun los metadatos del Hub. La cuantizacion emplea ExLlamaV3 v1.7.4 con codebook `mul1` y `out_scales always`, manteniendo atencion, expertos compartidos y cabezas de salida a 8 bits mientras comprime los expertos enrutados a 3-4 bits.

El objetivo de este pack es reducir el peso de un modelo de gran tamano para que pueda ejecutarse en hardware de consumo o estaciones de trabajo con VRAM limitada, a costa de una perdida de calidad medida y documentada. El repositorio ocupa 276,9 GB e incluye torre de vision cuantizada a 6 bits, bloques de borrador MTP/DSpark a 8 bits y cabezas de salida a 8 bits. Requiere descargar aparte las dos tablas Engram del checkpoint original (~189 GiB en FP8), que ExLlamaV3 no cuantiza.

Es relevante ahora porque demuestra que un MoE de ~138.000 millones de parametros puede servirse con calidad cercana a la referencia (96,5 % de acuerdo top-1 en la evaluacion del autor) usando cuantizacion mixta por capas y descarga de expertos a CPU, con velocidades de ~44-45 tok/s en un equipo de 72 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con torre de vision y bloques de borrador MTP/DSpark |
| Parametros totales | 138.374.007.634 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun la medicion de velocidad del autor) |
| Tipos de cuantizacion | EXL3 3,7 bpw (expertos enrutados a 3-4 bits, atencion y expertos compartidos a 8 bits, torre de vision a 6 bits, cabezas y borradores a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek (familia deepseek_v41) con soporte multimodal image-text-to-text, torre de vision y bloques de borrador MTP/DSpark para decodificacion especulativa. DeepSeek lo publico originalmente en FP8 / MXFP4. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion de este pack es la cuantizacion mixta por capas con ExLlamaV3 v1.7.4: los expertos enrutados de las capas 0-13 y 26-39 se cuantizan a 4 bits, los de las capas 14-25 a 3 bits (media de 3,7 bpw), y el resto de componentes (atencion, expertos compartidos, proyecciones de compresor/indexer, cabeza de salida `-hb`, bloques MTP/DSpark `-mb`) permanecen a 8 bits; la torre de vision queda a 6 bits. El resultado global excluyendo la cabeza es de 3,75 bits. Las tablas Engram (~189 GiB en FP8) no se cuantizan y deben enlazarse desde los shards 47 y 48 del checkpoint original; se leen mediante memory-mapping unas pocas filas por token, por lo que basta un SSD.

## Capacidades

- Generacion de texto conversacional y razonamiento.
- Generacion y comprension de codigo.
- Matematicas.
- Capacidad multimodal image-text-to-text mediante torre de vision (cuantizada a 6 bits en este pack).
- Soporte de tool calling / function calling (evaluado en el conjunto de calidad del autor).
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa mediante bloques de borrador MTP/DSpark.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo admite hasta 1M tokens de contexto, lo que permite mantener conversaciones multi-turno con documentos extensos sin truncar; el pack de 3,7 bpw reduce el peso lo suficiente para servirlo en estaciones de trabajo con descarga de expertos a CPU.
- Generacion de codigo en produccion: el conjunto de evaluacion de codigo muestra el mejor acuerdo con la referencia (99,7 % top-1, KL 0,0012), lo que lo hace adecuado para completado y revision de codigo dentro de pipelines de CI/CD con tool calling.
- Razonamiento matematico asistido: con KL 0,0080 y 97,6 % de acuerdo en el conjunto de matematicas, es util para resolucion de problemas paso a paso y verificacion de calculos.
- Agentes con tool calling: el modelo soporta function calling y razonamiento multi-paso; el autor lo evaluo especificamente en un conjunto de tool calls (95,1 % de acuerdo top-1).
- Analisis de imagenes y documentos: la torre de vision permite tareas image-text-to-text como descripcion de imagenes, extraccion de informacion de capturas o lectura de documentos escaneados.
- Servicio local con contexto de 32K-1M: con ~44-45 tok/s de decodificacion en 2x RTX 3090 + RTX 4090 (72 GB VRAM) y prompts de 32K a ~1.200 tok/s, es viable para analisis de repositorios o corpus largos en local.
- Evaluacion e investigacion de cuantizacion: el pack incluye metricas de KL y acuerdo top-1 frente a UD-Q8_K_XL, lo que lo convierte en referencia para estudiar el impacto de la cuantizacion mixta en MoE.

## Benchmarks y rendimiento

El autor publica una comparacion teacher-forced de siguiente token frente a UD-Q8_K_XL de Unsloth del mismo modelo, ejecutada en el mismo motor (maya-ds4). Celdas: KL (nats) / acuerdo top-1; menor KL es mejor.

| Conjunto (posiciones) | 3.7 bpw | 3.55 bpw | Mia-AiLab 2.9 bpw (referencia) |
|---|---|---|---|
| Todos (9.688) | 0.0201 / 96.5% | 0.0256 / 96.3% | 0.0291 / 95.9% |
| Chat | 0.0107 / 97.1% | 0.0128 / 97.3% | 0.0217 / 96.5% |
| Codigo | 0.0012 / 99.7% | 0.0012 / 99.6% | 0.0017 / 99.5% |
| Matematicas | 0.0080 / 97.6% | 0.0095 / 97.3% | 0.0154 / 97.2% |
| Tool calls | 0.0653 / 95.1% | 0.0879 / 94.3% | 0.0775 / 94.3% |
| Contexto largo (32K) | 0.0200 / 93.2% | 0.0228 / 92.9% | 0.0340 / 91.8% |
| Texto bruto (8.184) | 0.0325 / 92.5% | 0.0372 / 91.7% | 0.0643 / 88.8% |

Nota del autor: el pack de Mia-AiLab a 2,9 bpw usa un conjunto de calibracion de conversacion de 4K mas fuerte; estos packs usan la calibracion por defecto de ExLlamaV3 (250 filas x 2048). Los numeros absolutos no son comparables entre tablas distintas.

Rendimiento medido con maya-ds4 (project-maya, upstream v1.2.16 con parches locales), contexto de 1M tokens, borrador DSpark activado, peticion unica, en 2x RTX 3090 + RTX 4090 (72 GB VRAM), Threadripper PRO 3975WX (32 nucleos, Zen 2) y 256 GB DDR4-3200 (8 canales):

| Decodificacion (respuestas de 400 tokens) | Prompt 1K | Prompt 8K | Prompt 32K |
|---|---|---|---|
| ~44-45 tok/s | 5.9 s | ~600 tok/s | ~1,200 tok/s |

Los expertos en CPU (~229 GB) solo se bloquean parcialmente en pagina con 256 GB de RAM y requieren swap desactivado; un pack mas pequeno (3,55 bpw o inferior) es mas rapido en la misma maquina.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 276,9 GB en disco; con descarga de expertos a CPU, el autor lo ejecuta en 72 GB de VRAM (2x RTX 3090 + RTX 4090) con ~229 GB de expertos en RAM del sistema.
- GPU recomendadas: configuraciones multi-GPU de 72 GB o mas (p. ej. 2x RTX 3090 + RTX 4090, A100 80 GB, H100). No cabe en una unica GPU de consumo.
- Cabe en consumer GPU: no en una sola; requiere reparto entre varias GPU y CPU.
- Opciones de despliegue: runtimes compatibles con EXL3 y DeepSeek-V4.1, como maya-ds4 (project-maya) o ExLlamaV3; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: ~44-45 tok/s de decodificacion y ~600-1.200 tok/s de prefill en prompts de 8K-32K sobre el equipo descrito.
- Requisitos adicionales: descargar los shards 47 y 48 del checkpoint original (tablas Engram, ~189 GiB FP8) y enlazarlos; SSD suficiente para memory-mapping; swap desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL / top-1, todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.7bpw (este) | 138.374.007.634 | 1M tokens | 0.0201 / 96.5% | MIT | Hugging Face (miggydev) |
| DeepSeek-V4.1-Flash-1214-EXL3-3.55bpw | no disponible | 1M tokens | 0.0256 / 96.3% | MIT | Hugging Face (mismo autor) |
| Mia-AiLab DeepSeek-V4.1-Flash-1214 2.9 bpw | no disponible | no disponible | 0.0291 / 95.9% | no disponible | Hugging Face (Mia-AiLab) |
| Unsloth UD-Q8_K_XL (referencia) | 138.374.007.634 | no disponible | referencia (0 KL) | MIT | Hugging Face (Unsloth) |

## Limitaciones y advertencias

- Las tablas Engram (~189 GiB FP8) no estan incluidas y son obligatorias para ejecutar el modelo; sin los shards 47 y 48 del checkpoint original el modelo no funciona.
- La cuantizacion introduce degradacion medible: el peor conjunto es texto bruto (KL 0,0325, 92,5 % de acuerdo) y tool calls (KL 0,0653, 95,1 %).
- Los numeros de calidad no son comparables con los de otros packs calibrados con conjuntos distintos (p. ej. Mia-AiLab a 2,9 bpw).
- El rendimiento de ~44-45 tok/s depende de descargar ~229 GB de expertos a CPU; con 256 GB de RAM solo se bloquean parcialmente en pagina y es necesario desactivar el swap.
- La torre de vision esta cuantizada a 6 bits; los runtimes que solo leen la torre en BF16 deben tomarla del checkpoint de DeepSeek (tensores repartidos en los shards 1-34).
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base (DeepSeek-V4.1-Flash-1214).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las limitaciones habituales de un modelo conversacional.

## Enlaces

- Hugging Face del pack: https://huggingface.co/miggydev/DeepSeek-V4.1-Flash-1214-EXL3-3.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Motor maya-ds4 (project-maya): https://github.com/mw00/project-maya
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
