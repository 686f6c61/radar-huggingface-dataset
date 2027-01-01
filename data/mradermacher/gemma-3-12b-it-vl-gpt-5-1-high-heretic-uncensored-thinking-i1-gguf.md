# mradermacher/gemma-3-12b-it-vl-GPT-5.1-High-Heretic-Uncensored-Thinking-i1-GGUF

## Resumen
`mradermacher/gemma-3-12b-it-vl-GPT-5.1-High-Heretic-Uncensored-Thinking-i1-GGUF` es una distribucion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `DavidAU/gemma-3-12b-it-vl-GPT-5.1-High-Heretic-Uncensored-Thinking`. Hereda la arquitectura de la familia Gemma 3 de Google (transformer denso multimodal de 12B) y sobre ella aplica un proceso de abliteracion ("heretic") y un ajuste fino con datos de razonamiento de GPT-5.1 (dataset `TeichAI/gpt-5.1-high-reasoning-1000x`). El objetivo declarado por el autor es obtener un modelo sin filtros de rechazo, orientado a escritura creativa y generacion de ficcion de todos los generos, con modo de pensamiento.

La relevancia practica de esta ficha radica en que desacopla el trabajo de cuantizacion del modelo original: ofrece mas de veinte variantes de cuantizacion (desde IQ1_S hasta Q6_K, incluyendo i-quants con imatrix) para ejecutar un modelo de ~11,8B parametros en hardware de consumo, con calidad escalonada segun el tamano del archivo. El metadato Hub registra ~11.766M parametros, licencia Apache 2.0 y un tamaño total de repositorio de 138,6 GB correspondiente al conjunto completo de archivos. El idioma declarado es unicamente ingles (etiqueta `language: en`), pese a derivar de un modelo base que en Gemma 3 suele ser multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Gemma 3 12B); no se detallan capas ni configuracion exacta en la model card disponible |
| Parametros totales | 11.766.034.176 (~11,8B), segun metadatos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ3_XXS, IQ2_S, Q3_K_L, Q5_K_M, Q6_K y otros listados en el inventario del README; se distribuye tambien un archivo `imatrix` |
| Idiomas soportados | en (ingles declarado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado, para llama.cpp y derivados); existe tambien una variante en `bfloat16` del modelo base |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer denso de aproximadamente 11,8B parametros derivado de Gemma 3 12B Instruct/VL, con soporte multimodal declarado en el nombre del modelo base (`it-vl`). Sobre esa base, el autor original DavidAU aplico un procedimiento de abliteracion ("heretic/abliterated", tecnica consistente en proyectar fuera de los pesos las direcciones responsables del rechazo) y un ajuste fino supervisado con el dataset `TeichAI/gpt-5.1-high-reasoning-1000x`, una coleccion de ~1000 muestras de razonamiento generadas por GPT-5.1 en modo `high`. El README de la cuantizacion etiqueta el modelo con `unsloth`, `finetune`, `creative writing`, `fiction writing`, `plot generation`, `storytelling`, entre otros, lo que indica que el ajuste se orientaba a generacion creativa y no a instrucciones generales.

mradermacher produce estas cuantizaciones con `convert_type: hf` y `output_tensor_quantised: 1`, version de cuantizacion 2, generando i-quants basadas en un archivo `imatrix` (la variante i1) armadas a partir del modelo en bfloat16. Estan disponibles tambien cuantizaciones "static" en un repositorio separado (`gemma-3-12b-it-vl-GPT-5.1-High-Heretic-Uncensored-Thinking-GGUF`). El modelo base se etiqueta con `thinking`, lo que sugiere que la model card referida puede mencionar etiquetas think; no se aportan detalles adicionales sobre el procedimiento de entrenamiento.

## Capacidades
- Generacion de texto y prosa creativa en ingles: ficcion, cuentos, dialogos, continuacion de escenas y desarrollos de trama.
- Generacion de subtramas (`plot generation`, `sub-plot generation`) y escritura descriptiva (`vivid writing`).
- Generacion de ficcion por generos: ciencia ficcion, romance y otros generos narrativos.
- Modo de razonamiento (etiqueta `thinking` en el nombre del modelo base): la model card original lo distribuye como parte del ajuste, aunque no se describen los detalles de activacion.
- Generacion de codigo, matematicas, tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado en la model card.
- Vision: el nombre del modelo contiene `vl`, pero la model card de la cuantizacion no describe tareas visuales ni proporciona ejemplos de uso multimodal.
- Filtros de rechazo: el ajuste `unsloth`/`heretic`/`abliterated` suprime el comportamiento de rechazo tipico del modelo base.

## Casos de uso
- Escritura de ficcion narrativa: el modelo puede generar capitulos y continuar escenas dado un prompt y las instrucciones del autor; el ajuste `creative writing` y las etiquetas de generos lo orientan a este uso.
- Generacion de subtramas y personajes en proyectos largos: dadas las descripciones y el estado actual de la trama, el modelo produce arcos secundarios y decision de personajes con prosa vivida.
- Construccion de mundos (worldbuilding): generacion de descripciones de escenarios, culturas, tecnologia ficticia y sistemas magicos, con continuidad cuando se le pasa el contexto necesario.
- Aplicaciones de escritura asistida en local sin censura: escenarios en los que el desarrollador quiere un asistente de escritura creativa sin rechazos ni filtros de contenido, ejecutado en GPU de consumo via llama.cpp u Ollama.
- Generacion de contenido para investigacion en alineacion y seguridad: estudio del comportamiento de modelos abliterados y comparacion con el modelo base para medir el impacto de la abliteracion en utilidad y seguridad.
- Herramienta de experimentacion para ajuste fino posterior: el GGUF cuantizado permite pruebas locales del efecto del ajuste GPT-5.1 antes de destilarlo en modelos mas pequeños o de integrarlo en un pipeline propio.
- Despliegue en entornos con GPU limitada: las variantes IQ2_XXS (3,6 GB) a Q4_K_M (≈7,5 GB) permiten levantar un modelo de 12B en GPUs consumer (8-16 GB de VRAM) usando llama.cpp o Ollama.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: desde ~3 GB (IQ1_S, 3,0 GB de pesos, con calidad muy degradada) hasta ~9 GB (Q6_K, ~9,5 GB); las variantes de uso general son IQ4_XS (~6,7 GB), Q4_K_M (~7,5 GB) e IQ5_M (~8,2 GB).
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4-Q6 con contexto holgado; RTX 3060 12 GB, 4060 Ti 16 GB o A10G para cuantizaciones IQ4/Q4 con contexto moderado; A100/H100 solo si se requiere throughput alto o contexto muy largo.
- Cabe en GPU consumer en practicamente todas las cuantizaciones intermedias: desde GTX 1060 6 GB (IQ2/IQ3) hasta RTX 4070 12 GB (Q4_K_M con contexto reducido).
- Opciones de despliegue: llama.cpp (referencia principal para GGUF), Ollama (impone un manifest de modelo), LM Studio y servidores locales basados en llama.cpp; vLLM y TGI no consumen GGUF nativamente, habria que servir el modelo base en `bfloat16` o convertirlo.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones especificas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma 3 12B Instruct (Google) | ~12B | 128K en el modelo base (no confirmado en esta cuantizacion) | Gemma License (no Apache en todos los casos) | Modelo oficial con filtros estandar y soporte multilingue; disponible en GGUF |
| Este modelo (DavidAU/mradermacher) | ~11,8B | no disponible | apache-2.0 | Abliterado + ajuste GPT-5.1 high reasoning; solo ingles; orientado a ficcion |
| Llama-3.1-8B-Instruct (Meta) | ~8B | 128K en el modelo oficial | Llama 3.1 Community License | Modelo alternativo para despliegues de 8B con tool calling y soporte multilingue |
| Qwen2.5-7B-Instruct | ~7,6B | 128K en el modelo oficial | Apache 2.0 | Alternativa abierta en tamano similar con buen soporte multilingue y de codigo |

La comparativa se basa en modelos conocidos de tamaño y licencia similares; no se aportan resultados de benchmarks para este modelo, por lo que no es posible comparar rendimiento medido.

## Limitaciones y advertencias
- Sesgos: al ser un ajuste fine sobre un modelo Gemma 3 con abliteracion, puede replicar y amplificar sesgos del modelo base; no se documentan analisis de sesgo.
- Alucinacion: los modelos ajustados con datos de razonamiento sinteticos (GPT-5.1 High) pueden presentar confabulaciones plausibles, especialmente en datos factuales o fuera del dominio creativo; no hay benchmarks que lo midan.
- Idioma: la model card declara unicamente ingles; se desconoce el comportamiento en castellano en esta cuantizacion concreta.
- Contexto: no se documenta la longitud de contexto maxima efectiva en el paquete GGUF; si deriva del base Gemma 3 12B, es esperable 128K, pero debe validarse con el llama.cpp del usuario.
- Licencia: la cuantizacion declara Apache 2.0, pero el modelo base procede de Gemma 3, sujeto a los terminos de Google; conviene revisar las restricciones heredadas antes de cualquier uso comercial o publicacion.
- Filtros de seguridad: el modelo esta declaradamente abliterado y orientado a "uncensored"; puede producir contenido sensible, ofensivo o no conforme a politicas de proveedores si se expone en entornos de produccion.
- Vision: aunque el nombre indica `vl`, la model card de la cuantizacion no describe el procesamiento de imagenes; no se debe asumir soporte multimodal plenamente funcional.
- Cuantizaciones IQ1/IQ2: el autor las etiqueta como "for the desperate", "mostly desperate" o "very low quality"; usar estas variantes en aplicaciones reales conlleva degradacion notable.
- Repositorio: 138,6 GB de archivos, lo que obliga a descargar unicamente la cuantizacion concreta; el repositorio incluye `imatrix` y multiples variantes, y algun servidor puede requerir descargar varios archivos (multi-part) para la misma cuantizacion.

## Enlaces
- Modelo (Hugging Face): https://huggingface.co/mradermacher/gemma-3-12b-it-vl-GPT-5.1-High-Heretic-Uncensored-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/gemma-3-12b-it-vl-GPT-5.1-High-Heretic-Uncensored-Thinking
- Cuantizaciones "static": https://huggingface.co/mradermacher/gemma-3-12b-it-vl-GPT-5.1-High-Heretic-Uncensored-Thinking-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/TeichAI/gpt-5.1-high-reasoning-1000x
- Guia de uso de GGUF (TheBloke README): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Indice de cuantizaciones del autor: https://hf.tst.eu/model#gemma-3-12b-it-vl-GPT-5.1-High-Heretic-Uncensored-Thinking-i1-GGUF
- Gemma 3 12B Instruct (modelo base original): https://huggingface.co/google/gemma-3-12b-it
