# kingjones777/Phai-A1-35B-1M-SuperRoc-GGUF

## Resumen

Phai-A1-35B-1M-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo multimodal PhaiModelLab/Phai-A1-35B-1M, publicada por el usuario kingjones777. El paquete esta optimizado especificamente para Super Roc, un motor de inferencia local orientado a los APU Strix Halo de AMD (Ryzen AI Max+ 395, gfx1151), e incluye una proyeccion multimodal BF16 separada (mmproj) para entrada de imagen y texto.

El modelo base es un modelo de mezcla de expertos (MoE) con capas recurrentes y capacidad de razonamiento activable mediante etiquetas think, disenado para ventanas de contexto de hasta 131 072 tokens con un nombre que sugiere soporte de un millon de tokens. La cuantizacion reduce el peso a 18,79 GB con 4,34 bits por peso de media, lo que permite ejecutarlo integramente en memoria unificada de 128 GB de un Ryzen AI Max+ 395 con velocidades de generacion de 92,69 tok/s a 1K de contexto y 167,37 tok/s a 8K.

Su relevancia actual reside en que demuestra que un modelo MoE multimodal de 35B de parametros puede ejecutarse con velocidades superiores a 90 tok/s en hardware de consumo de AMD sin GPU discreta, algo relevante para desarrolladores que despliegan modelos localmente con privacidad de datos y sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes y componentes multimodales (image-text-to-text); arquitectura detallada no disponible |
| Parametros totales | 35B (segun el nombre del modelo base; recuento oficial no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131 072 tokens (configurado en la medicion); el nombre del modelo sugiere hasta 1M |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) para expertos, atencion y capas recurrentes; Q6_K (6,56 bits/peso) para embedding de entrada y cabeza de salida; Q8_0 (8,5 bits/peso) y FP32 para capas recurrentes y routers; BF16 para el mmproj |
| Idiomas soportados | no disponible (la informacion proporcionada no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCm-FP4, Q6_K, Q8_0, FP32, BF16) |

## Arquitectura y entrenamiento

El modelo base Phai-A1-35B-1M presenta una arquitectura de mezcla de expertos con expertos compartidos, routers que seleccionan expertos y capas recurrentes integradas, segun se desprende de la descomposicion de precisions publicada en la model card. Esta combinacion de MoE y capas recurrentes es coherente con los modelos hibridos recientes que buscan reducir el coste de atencion en contextos largos. La cuantizacion ROCm-FP4 aplica una escala cada 32 pesos (4,25 bits/peso), una tecnica disenada para GPUs AMD.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF o DPO. La model card menciona la existencia de un modo de razonamiento activable mediante etiquetas think, que se puede activar por peticion con el parametro chat_template_kwargs.enable_thinking, lo que sugiere la presencia de etapas de entrenamiento orientadas a razonamiento (probablemente reinforcement learning o datasets de trazas de pensamiento), aunque no se detalla el metodo.

Las innovaciones tecnicas mas destacables de esta ficha son la cuantizacion ROCm-FP4 nativa para AMD y la integracion con Super Roc, que incluye llamada a herramientas (tool calling) con un resultado de 7/8 en deteccion requerida y 7/8 en automatica, cache de prompt (6961 de 6986 tokens en el segundo turno) y soporte multimodal de vision funcionando de forma satisfactoria.

## Capacidades

- Generacion de texto multimodal (entrada de imagen y texto, salida de texto; pipeline image-text-to-text).
- Razonamiento con modo thinking opcional (etiquetas think activables por peticion).
- Generacion de codigo (medicion de 72,6 tok/s en prompts de codigo).
- Llamada a herramientas y function calling (7/8 en pruebas requeridas y automaticas).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de contexto largo: carga comprobada de 131 072 tokens con cache de prompt efectiva.
- Capacidad de vision: prueba superada segun la medicion de la model card.

## Casos de uso

- Asistente de codigo local en un APU Strix Halo: el modelo genera codigo a 72,6 tok/s y soporta tool calling, por lo que puede ejecutarse en un entorno de desarrollo sin conexion a la nube, invocando herramientas como ejecutores de tests o consultas a documentacion.
- Analisis de documentos tecnicos extensos: con 131 072 tokens de contexto cargados y perplejidad de 7,78 en un documento tecnico en ingles de 11K tokens, es adecuado para resumir o extraer informacion de manuales, papers o registros de incidentes largos.
- Atencion al cliente con multimodalidad: la entrada de imagen permite que el usuario envie capturas de pantalla o fotos de productos y el modelo responda en conversaciones multi-turno con cache de prompt (6961 de 6986 tokens reutilizados), reduciendo el coste por turno.
- Agentes autonomos con multiples pasos: la combinacion de tool calling y modo thinking permite construir agentes locales que planifiquen, invoquen herramientas y verifiquen resultados sin enviar datos a terceros.
- Trascripcion visual y accesibilidad: dado el soporte image-text-to-text, puede describir graficos, diagramas o interfaces para usuarios con discapacidad visual en un dispositivo de escritorio.
- Procesamiento de codigo en pipelines CI/CD: el modelo puede revisar diffs, generar pruebas unitarias o sugerir correcciones en entornos de integracion continua, con la ventaja de licencia Apache 2.0 y despliegue local en hardware AMD.
- Prototipado de investigacion en modelos hibridos MoE: investigadores que estudien el comportamiento de MoE con capas recurrentes pueden usar este GGUF para experimentos de perplejidad o ablaciones de cuantizacion sin necesidad de GPUs NVIDIA de gran memoria.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones del motor Super Roc 0.20.0 en Ryzen AI Max+ 395 (128 GB), una sola peticion a la vez, medidas el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 20 |
| Prompt tok/s (p1k) | 1784,2 |
| Prompt tok/s (p8k) | 1879,7 |
| Generacion tok/s (p1k) | 92,69 |
| Generacion tok/s (p8k) | 167,37 |
| Generacion tok/s en codigo | 72,6 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6961 / 6986 tokens |
| Contexto cargado | 131 072 tokens |
| Vision | superado |
| Perplejidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 7,78 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 19,7 GB en total para el modelo cuantizado (18,79 GB de pesos principales mas 0,9 GB de mmproj BF16).
- GPU/hardware recomendado: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, donde el modelo completo cabe en memoria.
- Otras GPUs AMD: build de vista previa compatible con RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), con rendimiento no publicado.
- Si la GPU tiene menos memoria que el modelo, Super Roc permite mantener algunas capas en memoria del sistema a menor velocidad.
- Cabe en una GPU de consumo con 24 GB de VRAM si se ejecuta en superposicion (offload parcial) o en un APU con 64-128 GB de memoria unificada.
- Opciones de despliegue: Super Roc (motor principal, `superroc serve`), Lemonade (via `lemonade pull` y `lemonade chat`). No se indica compatibilidad con vLLM, llama.cpp estandar ni Ollama; ROCm-FP4 requiere soporte especifico que el llama.cpp estandar puede no incluir.
- Latencia y throughput medidos: carga de 20 s, 1784,2 tok/s de processor de prompt a 1K, 92,69 tok/s de generacion a 1K y 167,37 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phai-A1-35B-1M-SuperRoc-GGUF | 35B (MoE, activos no disponibles) | 131 072 configurado (nombre indica 1M) | 92,69 tok/s gen. a 1K; perplejidad 7,78 | Apache 2.0 | Hugging Face (GGUF ROCm-FP4) |
| PhaiModelLab/Phai-A1-35B-1M | 35B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (segun base) | Hugging Face (pesos originales) |
| Alternativas de 35B MoE (p. ej. otros GGUF de 32-40B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con terceros no se puede completar con la informacion proporcionada; solo se dispone de datos del modelo base y de esta cuantizacion.

## Limitaciones y advertencias

- El recuento de parametros (35B) no ha sido verificado oficialmente y procede solo del nombre del modelo.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos; no se ha documentado el dataset de entrenamiento.
- La perplejidad de 7,78 corresponde a un unico documento tecnico en ingles y a contexto de 4096, por lo que no garantiza buena calidad en otros dominios o idiomas.
- La cuantizacion ROCm-FP4 a 4,25 bits por peso introduce degradacion frente a BF16; la model card no publica perplejidad del modelo original para comparar.
- Herramientas estandar de Hugging Face no reconocen los tipos de tensor ROCm-FP4, por lo que el etiquetado de precision de la plataforma puede ser incorrecto.
- Compatibilidad limitada: el modelo esta optimizado para Super Roc y Strix Halo; en otras GPUs AMD las velocidades son de vista previa y no estan publicadas, y en NVIDIA no hay soporte declarado.
- El rendimiento se ha medido con una sola peticion concurrente; el throughput bajo carga concurrente no se ha publicado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y terminos del modelo base PhaiModelLab/Phai-A1-35B-1M antes de redistribuir derivados.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; en tareas factuales y con tool calling (7/8 de acierto) existe un 12,5% de fallos en la deteccion de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Phai-A1-35B-1M-SuperRoc-GGUF
- Modelo base: https://huggingface.co/PhaiModelLab/Phai-A1-35B-1M
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Release de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de pruebas en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Repositorio ROCmFPX: https://github.com/charlie12345/ROCmFPX
