# helloman7/Koder-2-9B

## Resumen

Koder-2-9B es una variante "abliterated" (decensurada) del modelo multimodal XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario helloman7 en Hugging Face. Se trata de un modelo de 9.409.813.744 parametros construido sobre la arquitectura Qwen3.5 (identificador `qwen3_5` en transformers) con pipeline `image-text-to-text`, es decir, acepta entradas de imagen y texto y genera texto. El modelo base es un destilado de Xiaomi orientado a tareas agenticas: codigo, codificacion visual, uso de herramientas y trabajo de seguridad.

La modificacion principal consiste en una ablacion direccional ("abliteration") aplicada con la herramienta Heretic v1.4.0, que edita pesos especificos de las proyecciones de salida de atencion (`attn.o_proj`) y de las proyecciones descendentes del MLP (`mlp.down_proj`) para suprimir el comportamiento de rechazo, sin reentrenar el modelo. Segun la model card, la tasa de rechazos sobre un conjunto de evaluacion cae de 99/100 a 8/100, con una divergencia KL de 0,0477 respecto al original.

Es relevante para desarrolladores que necesitan un modelo agentico de codigo sin filtros de rechazo, ejecutable en GPU de consumo mediante cuantizacion GGUF, con contexto declarado de 262K tokens y licencia MIT. El modelo se publico el 7 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`qwen3_5`), con encoder de vision |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens (segun model card); aproximadamente 1 GB adicional de VRAM por cada 32K de contexto |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (GGUF); BF16 en safetensors |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 4 shards) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del destilado de Xiaomi MiMo-V2.6, un transformer multimodal con encoder de vision que procesa entradas image-text-to-text. El modelo base fue entrenado por Xiaomi mediante destilacion y SFT (supervised fine-tuning) sobre capacidades agenticas: generacion de codigo, uso de herramientas, razonamiento multi-paso y codificacion visual. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

La innovacion tecnica de esta variante es la ablacion direccional aplicada con Heretic v1.4.0, que localiza las direcciones de peso responsables del rechazo y las edita sin fine-tuning adicional. Los parametros del trial 109 (semilla `1903262967`) incluyen `direction_index` de 23,77, pesos maximos de 1,44 en `attn.o_proj` y 1,23 en `mlp.down_proj`. Al ser un unico indice de direccion en lugar de uno por capa, la edicion resulta mas compacta. El repositorio incluye un directorio `reproduce/` con `config.toml`, `requirements.txt`, el journal del estudio Optuna y sumas SHA-256 para regenerar el modelo bit a bit mediante `heretic --reproduce reproduce/reproduce.json`.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" (etiquetas think segun la model card).
- Generacion y revision de codigo, incluido trabajo tipo SWE-bench.
- Codificacion visual: interpretacion de imagenes relacionadas con codigo, diagramas o interfaces.
- Uso de herramientas y function calling para flujos agenticos.
- Razonamiento multi-paso y operacion en terminal.
- Capacidades de seguridad y ciberseguridad para investigacion.
- Multilinguee limitado a ingles y chino.
- Entrada multimodal de imagen y texto.
- Comportamiento decensurado: rechazos reducidos a 8/100 en el conjunto de evaluacion del autor.
- Ejecucion local en GPU de consumo mediante GGUF.

## Casos de uso

- Agente de codigo local: el modelo puede ejecutar bucles agenticos de edicion y verificacion de codigo en un equipo con GPU de 8-16 GB usando Q4_K_M o Q6_K, adecuado para desarrolladores que no quieren depender de APIs externas.
- Revision de codigo automatizada: con 262K tokens de contexto puede analizar repositorios o diffs extensos y senalar errores, como el ejemplo de la model card sobre una funcion `avg` con sesgo.
- Investigacion en ciberseguridad: al no rechazar peticiones, sirve para analisis de vulnerabilidades, redaccion de pruebas de concepto y estudio de tecnicas de explotacion en entornos controlados.
- Automatizacion de terminal y tool use: su entrenamiento agentico permite encadenar llamadas a herramientas y comandos de shell en pipelines de CI/CD o tareas de mantenimiento.
- Codificacion visual: puede interpretar capturas de pantalla, diagramas de arquitectura o maquetas y generar el codigo correspondiente.
- Roleplay y asistentes conversacionales sin filtros: util para prototipos de personajes o narrativa interactiva donde los rechazos del modelo base resultan un obstaculo.
- Despliegue en Apple Silicon o CPU: la version Q4_K_M de 5,24 GB permite inferencia en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

La model card solo publica metricas del proceso de abliteracion, no benchmarks estandar de capacidad.

| Metrica | Este modelo | Modelo original (MiMo-V2.6-Distill-Qwen-9B) |
|---|---|---|
| Divergencia KL | 0,0477 | 0 (por definicion) |
| Rechazos | 8/100 | 99/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): 16,69 GB en F16; 8,87 GB en Q8_0; 6,85 GB en Q6_K; 6,02 GB en Q5_K_M; 5,24 GB en Q4_K_M; 4,88 GB en IQ4_XS.
- Contexto: anadir aproximadamente 1 GB de VRAM por cada 32K tokens de contexto adicional.
- GPU recomendadas segun la model card: RTX 4090/5090 (24 GB) con Q8_0; RTX 4080/5080/4060 Ti 16G con Q6_K; RTX 3060/4070/5070 (12 GB) con Q5_K_M; RTX 4060/3070 (8 GB) con Q4_K_M; GTX 1660 Super/2060/3050 laptop (6 GB) con IQ4_XS.
- Cabe en GPU de consumo desde 6 GB con IQ4_XS; en CPU o Apple Silicon se recomienda Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan (via GGUF) y transformers con `AutoModelForImageTextToText` y `AutoProcessor`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Koder-2-9B (este) | 9,4B | 262K | MIT | Si | Variante abliterated, rechazos 8/100 |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | no disponible | MIT | Si | Modelo base, rechazos 99/100 |
| Qwen3.5 (modelos de la misma familia) | variable | variable | variable | segun variante | Arquitectura base del modelo; datos concretos no disponibles |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion suprime los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin advertencia; no es apto para aplicaciones de cara al publico sin moderacion externa.
- La divergencia KL de 0,0477 indica una desviacion medible respecto al modelo original; puede degradar la coherencia en algunas tareas.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en razonamiento complejo y codigo largo.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- El contexto declarado de 262K requiere VRAM adicional considerable y puede degradar la calidad en los extremos de la ventana.
- Aunque la licencia es MIT, el uso comercial de un modelo decensurado conlleva responsabilidad legal sobre el contenido generado.
- El repositorio no registra descargas ni validacion de la comunidad; la calidad de los GGUF y la reproducibilidad no han sido verificadas de forma independiente.
- La model card mezcla identificadores del autor (`helloman7`) y de otra cuenta (`saidutta69`) en los comandos de descarga, lo que puede causar confusion al recuperar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/helloman7/Koder-2-9B
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Licencia del modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/blob/main/LICENSE
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Articulo sobre abliteracion: https://huggingface.co/blog/mlabonne/abliteration
- llama.cpp: https://github.com/ggml-org/llama.cpp
