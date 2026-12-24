# karlsencoin/Muse-Glimmer-1.5-30B-GGUF

## Resumen
Muse Glimmer 1.5-30B es un modelo multimodal de pesos abiertos desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de aproximadamente 29,6B de parametros (incluido un codificador de percepcion visual ViT-G/14 de unos 1,8B) que acepta texto, imagen y video como entrada y produce texto como salida. Mantiene el tamano de Muse Glimmer 1.0 y anade entrada de video y una ventana de contexto de mas de un millon de tokens.

El modelo esta orientado al trabajo con codigo y a la ejecucion local de agentes de IA: planifica tareas, invoca herramientas en secuencia y aprovecha sus resultados para decidir el siguiente paso. Meta reporta mejoras sustanciales frente a 1.0 en tareas de terminal (34,9 frente a 0,5 en Terminal-Bench 4.1) y trazas de razonamiento mas cortas en tareas complejas. Incluye razonamiento controlable con niveles low, medium, high y xhigh (el valor por defecto es xhigh).

Esta ficha corresponde a la cuantizacion GGUF publicada por el usuario karlsencoin a partir de meta-models/Muse-Glimmer-1.5-30B, con variantes de cuantizacion dinamica de Unsloth (incluidas UD-Q4_K_XL y NVFP4) pensadas para inferencia local. Es relevante ahora porque permite ejecutar un modelo multimodal de casi 30B con contexto de 1M+ tokens en hardware de consumo, con requisitos estimados de 12 a 14 GB en 2 bits y 17 GB en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | Aproximadamente 29,6B (incluye el codificador visual); 27.854.794.240 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF dinamicos Unsloth (2, 3, 4, 6 y 8 bits, incluido UD-Q4_K_XL) y NVFP4; conversiones de los modelos QAT INT4 y NVFP4 de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio derivado); el modelo base se distribuye para transformers |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido, con ventana deslizante de 2048 y atencion con compuerta |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1), dimension de cabeza 128 |
| FFN | SwiGLU, dimension intermedia de 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada de texto, imagen y video; salida de texto |
| Fecha de corte de conocimiento | 28 de febrero de 2026 |

## Arquitectura y entrenamiento
Muse Glimmer 1.5-30B es un transformer causal denso de 52 capas y dimension oculta 6656, con un patron de atencion que alterna tres capas locales por cada capa global. Las capas locales usan ventana deslizante de 2048 tokens y RoPE con theta de 500.000; la atencion emplea GQA con relacion 16:1 (32 cabezas de consulta y 2 de clave/valor), atencion con compuerta (gated attention) y FFN SwiGLU de dimension intermedia 19.968. El vocabulario es de 202.048 tokens, con 200.000 tokens BPE y 2.048 especiales. La parte de percepcion es un ViT-G/14 de aproximadamente 1,8B de parametros, 50 capas, anchura 1536 y patch de 14, que acepta hasta 4.096 tokens visuales por imagen y habilita la entrada de video.

Los datos de entrenamiento proceden de fuentes multimodales publicas y de terceros, junto con informacion de productos y servicios de Meta, curados y enriquecidos por Meta y sus proveedores; la model card no detalla el numero de tokens ni la composicion del dataset. Tampoco se especifica en la informacion disponible si hubo fases de RLHF o DPO. Si se documenta que el modelo base de Meta se publica en variantes con cuantizacion entrenada (QAT) INT4 y NVFP4, y que las cuantizaciones GGUF UD-Q4_K_XL y NVFP4 de Unsloth son conversiones casi sin perdida de esos modelos. El modelo incorpora razonamiento controlable con cuatro niveles (low, medium, high, xhigh) y, segun Meta, produce trazas de razonamiento mas cortas y menos pasos en tareas complejas en comparacion con 1.0.

## Capacidades
- Generacion de texto y razonamiento en varios pasos, con modo de razonamiento controlable en cuatro niveles (low, medium, high, xhigh; por defecto xhigh).
- Programacion agentica: trabaja sobre un repositorio de codigo, escribe correcciones y ejecuta pruebas; Terminal-Bench 4.1 pasa de 0,5 en 1.0 a 34,9 en 1.5 segun Meta.
- Llamada a herramientas (tool calling): planifica una tarea, invoca herramientas en secuencia y usa los resultados para decidir el paso siguiente.
- Entrada multimodal de imagen y video: puede recibir una grabacion de pantalla de un fallo junto con el codigo y pedir una prueba que reproduzca el problema.
- Contexto largo de mas de 1M de tokens para mantener en la misma conversacion multiples ficheros fuente, registros de pruebas y resultados de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Interfaz conversacional (etiqueta conversational en el Hub) y compatibilidad con endpoints.

## Casos de uso
- Agente de programacion sobre repositorio: el modelo recorre ficheros fuente, propone un parche y ejecuta la bateria de pruebas usando tool calling; su contexto de 1M+ tokens permite cargar arboles de proyecto y registros de fallos completos sin trocear.
- Depuracion a partir de video: se entrega una grabacion de pantalla del fallo junto al codigo afectado y el modelo genera una prueba de regresion que reproduce el problema, gracias a la entrada de video y a los hasta 4.096 tokens visuales por imagen.
- Automatizacion de terminal y CI/CD: con un rendimiento reportado de 34,9 en Terminal-Bench 4.1, puede encadenar comandos, interpretar salidas y corregir errores en pipelines de integracion.
- Analisis de imagenes tecnicas: diagramas de arquitectura, capturas de paneles o graficas de metricas se introducen como imagen para obtener explicaciones o codigo asociado, con salida solo de texto.
- Asistente de documentacion y refactorizacion a gran escala: al soportar ventanas de mas de un millon de tokens, puede comparar documentacion, pruebas y codigo de multiples modulos en una sola conversacion.
- Ejecucion local con privacidad: las cuantizaciones GGUF de 2 a 4 bits caben en 12 a 17 GB de memoria combinada, lo que permite desplegar el asistente en estaciones de trabajo o Mac con memoria unificada sin enviar datos a la nube.
- Orquestacion de agentes con herramientas externas: planificacion de tareas con llamadas encadenadas a APIs y uso de los resultados para decidir el siguiente paso, con trazas de razonamiento mas cortas que reducen pasos y coste.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los de Terminal-Bench 4.1 reportados por Meta:

| Benchmark | Muse Glimmer 1.5 | Muse Glimmer 1.0 |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. En cuanto a rendimiento de inferencia, la model card indica que la cuantizacion UD-Q4_K_XL alcanza 200 a 300 tokens por segundo en una RTX 5090 mediante Unsloth Desktop.

## Requisitos de hardware
- Memoria estimada (RAM + VRAM, o memoria unificada en Mac) para GGUF dinamico de Unsloth en conversaciones cortas: 12-14 GB en 2 bits, 14-15 GB en 3 bits, 17 GB en 4 bits, 20-22 GB en 6 bits y 34 GB en 8 bits.
- Las estimaciones se basan en Muse Glimmer 1.0; conviene comprobar el tamano real de cada fichero GGUF antes de descargar y reservar espacio adicional para la cache KV y el proyector visual al usar imagen o video.
- Cabe en GPU de consumo: con 2 bits entra en tarjetas de 12-16 GB de VRAM; con 4 bits requiere entorno a 17 GB, por lo que encaja en GPU de 24 GB como la RTX 4090 o en equipos con memoria unificada.
- Rendimiento reportado: 200-300 tokens/s con UD-Q4_K_XL en una RTX 5090 mediante Unsloth Desktop.
- El repositorio GGUF ocupa 327,5 GB en total (suma de todas las variantes de cuantizacion).
- Opciones de despliegue mencionadas: llama.cpp, Unsloth Desktop (con selector de nivel de razonamiento), y el ecosistema transformers para el modelo base. No se detallan opciones como vLLM u Ollama en la informacion disponible.
- Si los pesos superan la memoria disponible, el offloading a disco ralentiza la generacion.

## Comparativa con modelos similares
La informacion disponible solo permite comparar con la version anterior de la misma familia:

| Modelo | Parametros | Contexto | Terminal-Bench 4.1 | Licencia | Entradas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5-30B | ~29,6B (denso) | 1M+ tokens | 34,9 | Apache 2.0 | Texto, imagen, video |
| Muse Glimmer 1.0 | mismo tamano que 1.5 (no se detalla) | no disponible | 0,5 | Apache 2.0 | Texto e imagen (no se menciona video) |

No hay datos en la informacion proporcionada para comparar con modelos de otras familias de tamano o tarea equivalente.

## Limitaciones y advertencias
- Sesgos: el entrenamiento usa datos publicos, de terceros y de productos de Meta; no se detalla el proceso de mitigacion de sesgos en la informacion disponible.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; como modelo generativo aplica el riesgo habitual, especialmente en contexto largo y generacion de codigo.
- Idiomas soportados no disponibles: no se especifica la cobertura multilingue.
- La ventana de 1M+ tokens no implica que el modelo use toda la informacion de forma uniforme; el coste de cache KV crece con el contexto y la memoria estimada corresponde a conversaciones cortas.
- Uso de imagen o video: requiere reservar memoria adicional para el proyector visual y la cache de tokens visuales (hasta 4.096 por imagen).
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion del modelo base de Meta; conviene revisar la licencia y condiciones del repositorio original.
- Este repositorio (karlsencoin/Muse-Glimmer-1.5-30B-GGUF) es una cuantizacion de un tercero con 0 descargas y 0 likes en el momento de la ficha; para produccion conviene preferir las conversiones de Unsloth referenciadas o el modelo base oficial.
- Las cuantizaciones de 2 y 3 bits degradan la precision; la model card recomienda UD-Q4_K_XL y NVFP4 como conversiones casi sin perdida.
- El razonamiento por defecto es xhigh, lo que aumenta tokens generados y latencia; para tareas simples conviene bajar el nivel.
- Si los pesos no caben en memoria, el offloading a disco reduce drasticamente el rendimiento.

## Enlaces
- Repositorio GGUF: https://huggingface.co/karlsencoin/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuracion del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
- Guia de Muse Glimmer 1.5 de Unsloth: https://unsloth.ai/docs/models/muse-glimmer
- Documentacion de GGUFs dinamicos v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Analisis de INT4 QAT: https://unsloth.ai/docs/models/muse-glimmer#int4-qat-analysis
- Requisitos de hardware de Muse Glimmer: https://unsloth.ai/docs/models/muse-glimmer#hardware-requirements
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- GGUFs de Unsloth para Muse Glimmer 1.5-30B: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/main
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
