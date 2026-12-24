# K-City7/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5-30B es un modelo multimodal de pesos abiertos desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de unos 29,6B de parametros (27.854.794.240 pesos segun metadatos del Hub) que incorpora un codificador visual ViT-G/14 de aproximadamente 1,8B de parametros, lo que le permite aceptar texto, imagenes y video y producir texto.

El modelo esta disenado para programacion agentica y ejecucion local de agentes de IA: mantiene el mismo tamano que Muse Glimmer 1.0 pero amplia la ventana de contexto a 1.048.576 tokens y anade entrada de video. La ficha corresponde a la conversion cuantizada en GGUF publicada por K-City7 a partir del modelo base `meta-models/Muse-Glimmer-1.5-30B`, con cuantizaciones de tipo Unsloth Dynamic.

Su relevancia actual radica en la combinacion de contexto de mas de un millon de tokens, razonamiento controlable en cuatro niveles (`low`, `medium`, `high`, `xhigh`, por defecto `xhigh`), soporte de tool calling y consumo de memoria estimado desde 12-14 GB en cuantizacion de 2 bits, lo que lo situa en el rango de equipos de consumo con GPU de gama alta o Mac con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo codificador visual); 27.854.794.240 pesos completos segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF Unsloth Dynamic v3.1 (2-bit, 3-bit, 4-bit con `UD-Q4_K_XL`, 6-bit, 8-bit) y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); modelo base en safetensors |
| Parametros de la arquitectura | Dimension oculta 6656; 52 capas; patron de atencion [Local, Local, Local, Global] repetido; ventana deslizante 2048; atencion con compuerta (gated attention); 32 cabezas Q / 2 KV (GQA 16:1); dimension de cabeza 128; FFN SwiGLU con dimension intermedia 19.968; RoPE (theta = 500.000) solo en capas locales |
| Codificador visual | ViT-G/14 de ~1,8B de parametros, 50 capas, ancho 1536, patch size 14; maximo 4.096 tokens visuales por imagen |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 tokens especiales) |
| Modalidades | Entrada de texto, imagen y video; salida de texto |
| Fecha de corte de conocimiento | 28 de febrero de 2026 |
| Tamano del repositorio | 327,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso con atencion hibrida local/global: de cada cuatro capas, tres emplean atencion local con ventana deslizante de 2048 tokens y una emplea atencion global. Esta combinacion reduce el coste computacional de la atencion sobre contextos muy largos (hasta 1.048.576 tokens) manteniendo capacidad de mezcla global. La atencion usa GQA con relacion 16:1 (32 cabezas de consulta y 2 de clave/valor), dimension de cabeza de 128, atencion con compuerta y FFN de tipo SwiGLU con dimension intermedia de 19.968. La codificacion posicional es RoPE con theta = 500.000, aplicada solo en las capas locales.

La componente multimodal proviene de un codificador ViT-G/14 de 50 capas y ~1,8B de parametros, con patch size de 14 y hasta 4.096 tokens visuales por imagen; el articulo asociado en la model card es el arXiv:2504.13181. El entrenamiento combino datos multimodales publicos y de terceros junto con informacion de productos y servicios de Meta, curados y enriquecidos por Meta y sus proveedores; la model card no detalla el numero total de tokens ni la composicion exacta del dataset. Tampoco se documenta el uso de RLHF o DPO. Si se senala que el modelo base cuenta con variantes entrenadas con QAT en INT4 y NVFP4, de las cuales las conversiones `UD-Q4_K_XL` y NVFP4 de la model card se presentan como casi sin perdida. El modelo expone razonamiento controlable en cuatro niveles y, por defecto, opera en `xhigh`.

## Capacidades

- Programacion agentica sobre repositorios completos: lectura de codebase, escritura de parches y ejecucion de tests; Meta reporta 34,9 en Terminal-Bench 4.1 frente a 0,5 en la version 1.0.
- Tool calling y function calling en secuencias de varios pasos, con planificacion de tareas y reutilizacion de resultados de herramientas; la model card indica trazas de razonamiento mas cortas y menos pasos en tareas complejas.
- Razonamiento controlable mediante cuatro niveles (`low`, `medium`, `high`, `xhigh`, por defecto `xhigh`), ajustable desde Unsloth Desktop.
- Entrada multimodal de imagen y video, con hasta 4.096 tokens visuales por imagen: analisis de capturas, grabaciones de pantalla de bugs y contenido visual junto a codigo.
- Contexto muy largo (1.048.576 tokens) para mantener multiples ficheros fuente, registros de tests y salidas de herramientas en la misma conversacion.
- Generacion de texto conversacional, con soporte de formato conversacional en el pipeline `image-text-to-text`.
- Capacidad multilingue: no disponible (no se detallan los idiomas soportados).

## Casos de uso

- Correccion automatica de bugs en produccion: el modelo puede recibir un repositorio o un conjunto de ficheros fuente dentro de su ventana de 1M de tokens, localizar la causa, escribir un parche y ejecutar la bateria de tests mediante tool calling, lo que resulta adecuado por sus cifras en Terminal-Bench 4.1 y su entrenamiento orientado a tareas agenticas.
- Revision de codigo en pipelines de CI/CD: integrado como paso de evaluacion, el modelo puede inspeccionar el diff junto con registros de compilacion y de tests, y emitir comentarios o propuestas de cambio aprovechando la capacidad de proceso multi-herramienta.
- Depuracion asistida con video: a partir de una grabacion de pantalla que reproduce un fallo, el modelo puede describir la secuencia, relacionarla con el codigo y proponer un test de regresion, gracias al codificador ViT-G/14 con soporte de video y 4.096 tokens visuales por imagen.
- Asistentes de desarrollo en local para entornos con privacidad estricta: al ser de pesos abiertos con licencia Apache 2.0 y disponer de cuantizaciones desde 2 bits (12-14 GB de RAM+VRAM estimados), es viable en estaciones de trabajo sin envio de codigo a terceros.
- Agentes de automatizacion de tareas de sistema: planificacion de tareas, invocacion secuencial de herramientas y toma de decisiones basada en resultados, con trazas de razonamiento mas breves en el nivel `xhigh`.
- Analisis de documentacion tecnica extensa con tablas e imagenes: el modelo puede combinar texto e imagenes dentro de un contexto de mas de un millon de tokens para responder preguntas sobre manuales o especificaciones.
- Generacion de tests reproducibles a partir de registros: al mantener en contexto ficheros, logs y salidas de herramientas, resulta util para convertir informes de fallo en pruebas automatizadas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de Meta para Terminal-Bench 4.1, comparando con la version anterior del propio modelo:

| Benchmark | Muse Glimmer 1.5-30B | Muse Glimmer 1.0 | Notas |
|---|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 | Cifra reportada por Meta |
| Throughput local | 200-300 tokens/s con `UD-Q4_K_XL` | No disponible | Medido en una RTX 5090 con Unsloth Desktop |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- Memoria estimada (RAM + VRAM, chats cortos) segun cuantizacion Unsloth Dynamic GGUF: 2-bit, 12-14 GB; 3-bit, 14-15 GB; 4-bit, 17 GB; 6-bit, 20-22 GB; 8-bit, 34 GB. Son estimaciones basadas en Muse Glimmer 1.0; conviene comprobar el tamano real de cada fichero GGUF antes de descargar.
- Cabe en GPU de consumo: en 4 bits (17 GB) o 2-3 bits, es viable en tarjetas con 16-24 GB de VRAM y en Mac con memoria unificada; el throughput reportado de 200-300 tokens/s con `UD-Q4_K_XL` corresponde a una RTX 5090.
- Para cuantizaciones de 6 y 8 bits se recomienda disponer de 24 GB o mas de memoria total (GPU con 24-32 GB o Mac con memoria unificada amplia); no hay datos especificos para A100, H100 o RTX 4090 en la informacion disponible.
- Hay que reservar memoria adicional para la cache KV (relevante con contexto de 1M tokens) y para el proyector visual al usar imagen o video; si los pesos exceden la memoria disponible, el offloading a disco degrada la velocidad de generacion.
- Opciones de despliegue: llama.cpp, Unsloth Desktop, y por compatibilidad de formato tambien servidores tipo vLLM u Ollama para GGUF; la model card menciona ejecucion con Unsloth o llama.cpp.
- Latencia: no disponible; el unico dato de rendimiento es el rango de 200-300 tokens/s en RTX 5090 con 4 bits dinamicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Muse Glimmer 1.5-30B (esta ficha) | ~29,6B densos + 1,8B vision | 1.048.576 tokens | Texto, imagen, video | Apache 2.0 | Terminal-Bench 4.1: 34,9 |
| Muse Glimmer 1.0 | No disponible (mismo tamano, ~30B segun la model card) | No disponible (inferior a 1.5) | Texto e imagen (no consta video) | Apache 2.0 | Terminal-Bench 4.1: 0,5 |
| Otras alternativas de tipo similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar con la generacion anterior del mismo modelo; no hay datos de terceros comparables en la busqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no detalla sesgos evaluados, aunque el entrenamiento con datos de productos y servicios de Meta puede introducir sesgos de dominio.
- Riesgo de alucinacion: inherente a los modelos generativos; no se publican evaluaciones de fidelidad en la informacion disponible.
- Idiomas: no se detalla la lista de idiomas soportados, por lo que el rendimiento multilingue no puede garantizarse sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero la cuantizacion GGUF es una conversion de terceros (K-City7) y no debe confundirse con los pesos oficiales de Meta; conviene verificar el fichero contra la variante oficial `meta-models/Muse-Glimmer-1.5-30B`.
- Las estimaciones de memoria proceden de Muse Glimmer 1.0 y son para chats cortos; el contexto de 1M tokens incrementa considerablemente la cache KV y puede hacer inviable esa longitud en equipos de consumo.
- El repositorio ocupa 327,5 GB y el modelo tiene Licencia Apache 2.0 con corte de conocimiento el 28 de febrero de 2026; la calidad en codigo y agentes esta reportada por Meta (cifras propias) y no verificada de forma independiente en la informacion disponible.
- La conversion GGUF se publico el 24 de diciembre de 2026 con 0 descargas y 0 likes; su adopcion y validacion comunitaria son nulas en el momento de redactar la ficha.

## Enlaces

- Repositorio de cuantizacion GGUF en Hugging Face: https://huggingface.co/K-City7/Muse-Glimmer-1.5-30B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de Muse Glimmer 1.5 de Unsloth: https://unsloth.ai/docs/models/muse-glimmer
- Documentacion de GGUF dinamicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Comunidad de Unsloth en Discord: https://discord.gg/unsloth
- Articulo de arXiv citado en las etiquetas: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Config del modelo base (contexto en config.json): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
- Ficheros GGUF oficiales de Unsloth (referencia): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/main
