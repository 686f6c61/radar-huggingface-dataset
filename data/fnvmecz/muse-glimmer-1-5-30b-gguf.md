# FnvmEcZ/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5-30B es un modelo multimodal de pesos abiertos desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de aproximadamente 29,6B de parametros que combina un codificador de percepcion visual (ViT-G/14 de unos 1,8B de parametros) con un modelo de lenguaje de 52 capas, y que acepta texto, imagen y video como entrada, produciendo texto como salida. La version 1.5 mantiene el tamano de la 1.0 pero anade entrada de video y amplia la ventana de contexto hasta 1.048.576 tokens.

El modelo esta orientado a programacion agentica y ejecucion local de agentes de IA: planifica tareas, invoca herramientas en secuencia y utiliza los resultados para decidir el siguiente paso. Su relevancia actual radica en que ofrece una ventana de contexto de mas de un millon de tokens con un modelo denso de 30B, algo poco habitual en modelos ejecutables en hardware de consumo, y en que incorpora razonamiento controlable mediante niveles (`low`, `medium`, `high`, `xhigh`).

La ficha corresponde a la conversion a GGUF realizada por el usuario FnvmEcZ a partir de los pesos base de `meta-models/Muse-Glimmer-1.5-30B`, con cuantizaciones dinamicas de Unsloth (v3.1). El repositorio ocupa 327,5 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador visual); metadatos del Hub: 27.854.794.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF dinamico Unsloth v3.1 en 2, 3, 4, 6 y 8 bits; NVFP4; INT4 QAT del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); pesos base en safetensors |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido, ventana deslizante de 2048 |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1), dimension de cabeza 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4096 |
| Modalidades | Entrada de texto, imagen y video; salida de texto |
| Fecha de corte de conocimiento | 28 de febrero de 2026 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con atencion agrupada por consultas (GQA con ratio 16:1), atencion con compuertas y un patron de atencion que alterna tres capas locales con ventana deslizante de 2048 tokens por cada capa global. La codificacion posicional RoPE, con theta de 500.000, se aplica unicamente en las capas locales. El codificador de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y parche de 14 pixeles, con unos 1,8B de parametros, que permite procesar hasta 4096 tokens visuales por imagen y aceptar tambien video. El modelo base fue publicado con variantes INT4 y NVFP4 de entrenamiento con cuantizacion consciente (QAT), y las conversiones `UD-Q4_K_XL` y `NVFP4` del repositorio se describen como practicamente sin perdida respecto a esas variantes.

Los datos de entrenamiento proceden de fuentes publicas y de terceros multimodales, junto con informacion de productos y servicios de Meta, curados y enriquecidos por Meta y sus proveedores. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas concretas de RLHF o DPO. Como innovaciones destacables, el modelo incorpora razonamiento controlable por niveles (`low`, `medium`, `high`, `xhigh`, con `xhigh` como valor por defecto), trazas de razonamiento mas cortas y menos pasos en tareas complejas segun Meta, y una ventana de contexto de mas de un millon de tokens.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Programacion agentica: trabaja sobre un repositorio de codigo, escribe correcciones y ejecuta pruebas.
- Invocacion de herramientas (tool calling) y function calling en secuencia, usando los resultados para decidir el siguiente paso.
- Razonamiento multi-paso y planificacion de tareas para agentes.
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto.
- Procesamiento de hasta 4096 tokens visuales por imagen.
- Contexto largo de 1.048.576 tokens para mantener archivos fuente, registros de pruebas y resultados de herramientas en la misma conversacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Programacion agentica sobre repositorios: el modelo puede recorrer un arbol de codigo, localizar el origen de un fallo, escribir un parche y ejecutar la bateria de pruebas dentro de la misma sesion, gracias a la ventana de 1M tokens que permite mantener varios archivos y registros de pruebas simultaneamente.
- Reproduccion de errores a partir de video: con la entrada de video, se puede grabar una sesion donde se reproduce un fallo de interfaz y pedir al modelo que genere una prueba que lo reproduzca, combinando la grabacion con el codigo fuente.
- Asistentes de desarrollo integrados en el IDE: el soporte de tool calling permite al modelo consultar el sistema de archivos, ejecutar comandos y leer resultados de compilacion en un bucle controlado por el cliente.
- Automatizacion de tareas de terminal: con un resultado de 34,9 en Terminal-Bench 4.1 segun Meta, el modelo es adecuado para agentes que resuelven tareas de linea de comandos de varios pasos.
- Analisis de documentacion tecnica con imagenes: diagramas de arquitectura, capturas de paneles de monitorizacion o esquemas de circuitos pueden enviarse como imagen junto a una pregunta en texto, con hasta 4096 tokens visuales por imagen.
- Atencion al cliente con contexto largo: la ventana de 1M tokens permite arrastrar historiales extensos de conversacion y documentacion de producto sin truncar, aunque el coste de memoria del KV cache crece con la longitud.
- Ejecucion local con razonamiento ajustable: en despliegues con recursos limitados se puede seleccionar el nivel `low` o `medium` para reducir la longitud de las trazas de razonamiento y la latencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de Terminal-Bench 4.1 reportados por Meta:

| Benchmark | Muse Glimmer 1.5 | Muse Glimmer 1.0 |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar. Tampoco se ofrecen cifras de comparacion con modelos de terceros.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con GGUF dinamico de Unsloth (sumando RAM y VRAM, o memoria unificada en Mac): 12-14 GB en 2 bits, 14-15 GB en 3 bits, 17 GB en 4 bits, 20-22 GB en 6 bits y 34 GB en 8 bits. Son estimaciones para conversaciones cortas basadas en Muse Glimmer 1.0.
- Debe dejarse margen adicional para el KV cache y el proyector visual cuando se usan imagenes o video, y el contexto completo de 1M tokens exige bastante mas memoria.
- GPU recomendadas: no se especifican modelos concretos aparte de la RTX 5090, donde la cuantizacion `UD-Q4_K_XL` alcanza entre 200 y 300 tokens por segundo segun Unsloth.
- Cabe en GPU de consumo: si, con cuantizaciones de 2 a 6 bits en tarjetas con 12-24 GB de VRAM, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: llama.cpp (se recomienda una compilacion compatible para imagenes y video), Unsloth Desktop, y el ecosistema transformers/GGUF; el repositorio esta marcado como compatible con endpoints.
- Latencia y throughput: 200-300 tokens/s en RTX 5090 con `UD-Q4_K_XL`; si los pesos exceden la memoria disponible, el volcado a disco ralentiza la generacion.
- Recomendacion de contexto: empezar con 8192 tokens para conversaciones cortas e incrementarlo segun necesidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5-30B | ~29,6B denso | 1.048.576 | Texto, imagen, video -> texto | Apache 2.0 | Pesos abiertos (Meta) y GGUF comunitario |
| Muse Glimmer 1.0-30B | ~30B denso | No disponible | Texto e imagen (sin video segun la model card) | Apache 2.0 | Pesos abiertos (Meta) |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar con la version anterior del mismo modelo: la 1.5 mantiene el tamano, anade video y amplia el contexto a 1M+, con una mejora reportada de 0,5 a 34,9 en Terminal-Bench 4.1. No hay datos de benchmarks ni de especificaciones de modelos comparables de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el entrenamiento incluye datos de productos y servicios de Meta, lo que puede introducir sesgos no declarados.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de texto, puede producir codigo o afirmaciones incorrectas, por lo que conviene validar sus salidas con pruebas automaticas.
- Limitaciones de contexto: aunque la ventana es de 1M+ tokens, el uso del contexto completo incrementa mucho el consumo de memoria del KV cache; las estimaciones de 12-34 GB corresponden a conversaciones cortas.
- Idiomas soportados: no disponibles; no hay confirmacion de cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; deben conservarse los avisos de licencia.
- El repositorio es una cuantizacion comunitaria (FnvmEcZ) de los pesos de Meta; la calidad depende de la conversion y no esta respaldada oficialmente por Meta.
- Para imagenes y video se requiere una compilacion de llama.cpp compatible; no todas las herramientas de inferencia soportan la entrada multimodal.
- La salida es solo de texto: el modelo no genera imagenes ni audio.
- Fecha de corte de conocimiento: 28 de febrero de 2026; la informacion posterior no esta cubierta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FnvmEcZ/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuracion del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
- Guia de Unsloth para Muse Glimmer 1.5: https://unsloth.ai/docs/models/muse-glimmer
- GGUFs dinamicos Unsloth v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Analisis INT4 QAT: https://unsloth.ai/docs/models/muse-glimmer#int4-qat-analysis
- Requisitos de hardware: https://unsloth.ai/docs/models/muse-glimmer#hardware-requirements
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- GGUFs de Unsloth para Muse Glimmer 1.5: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/main
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
