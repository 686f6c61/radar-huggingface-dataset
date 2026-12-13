# mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF es una cuantizacion GGUF con imatrix del modelo AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0, un ajuste fino de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El trabajo de cuantizacion lo firma mradermacher, un autor habitual en la comunidad de pesos comprimidos para llama.cpp, mientras que el modelo base procede de AnyuLabs. El repositorio ofrece una bateria extensa de cuantizaciones (desde IQ1_S hasta Q6_K) pensadas para ejecutar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores.

El modelo base se presenta como un MoE post-entrenado, bilingue (ingles y chino), orientado a conversacion, generacion de codigo, uso de herramientas y vision. La nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el dato de parametros reales en safetensors del repositorio base es de 56.376.690.560 parametros totales, una discrepancia que conviene tener en cuenta. La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales.

La relevancia de este repositorio reside en que pone a disposicion de la comunidad versiones GGUF con imatrix (weighted/imatrix quants) que preservan mejor la calidad a tamanos reducidos, permitiendo desplegar un modelo MoE con capacidades de codigo, tool calling y vision en entornos locales. El repositorio ocupa 697,8 GB en total por la acumulacion de todas las cuantizaciones, aunque cada archivo individual es mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (segun tags qwen4_moe) |
| Parametros totales | 56.376.690.560 (dato real en safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (tambien hay quants estaticos en repo separado) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo imatrix opcional de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts de tipo transformer, segun los tags qwen4_moe y moe del repositorio. La designacion 35B-A3B indica un modelo con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. No obstante, el dato de parametros reales del safetensors del modelo base (56,4B) no coincide con la nomenclatura, por lo que el tamano efectivo debe verificarse en la model card original de AnyuLabs.

El modelo base se describe como post-entrenado, bilingue y orientado a conversacion, codigo, tool use y vision. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de mradermacher utiliza imatrix (importance matrix) para ponderar los pesos durante la compresion, lo que mejora la fidelidad de las cuantizaciones de baja precision (IQ1 a IQ3) respecto a cuantizaciones estaticas equivalentes. El repositorio incluye quants estaticos en un repo hermano y archivos mmproj para la parte de vision.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Generacion de codigo y asistencia en tareas de programacion.
- Razonamiento y respuesta a instrucciones (modelo post-entrenado).
- Soporte de tool calling / function calling, segun el tag tool-use.
- Capacidades de vision (el repositorio se declara como vision model, con archivos mmproj en el repo estatico).
- Capacidades bilingues limitadas a ingles y chino.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: con las cuantizaciones Q4_K_M (37 GB) o IQ4_XS (32 GB) se puede desplegar en una estacion de trabajo con GPU de 48 GB o en configuracion CPU+GPU, ofreciendo autocompletado y generacion de funciones en ingles.
- Agente con tool calling: el tag tool-use sugiere integracion en pipelines de agentes que invocan APIs externas; conviene validar el formato de llamada con el modelo base antes de produccion.
- Atencion al cliente bilingue: el modelo cubre ingles y chino, adecuado para soporte en mercados de habla inglesa y china, aunque no para castellano.
- Procesamiento de documentos con vision: los archivos mmproj permiten tareas de comprension de imagenes, utiles para extraccion de informacion de capturas o formularios.
- Despliegue en hardware modesto: las cuantizaciones IQ1_S (20,8 GB) e IQ2_M (25 GB) permiten ejecutar el modelo en GPUs de consumo de 24 GB con perdida de calidad controlada.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF facilita pruebas locales sin infraestructura de servidor.
- Fine-tuning posterior sobre los quants: el archivo imatrix de 0,5 GB permite generar cuantizaciones propias adaptadas a un dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S aproximadamente 21 GB; IQ2_M aproximadamente 25 GB; IQ3_M aproximadamente 28 GB; IQ4_XS aproximadamente 32 GB; Q4_K_M aproximadamente 37 GB; Q5_K_M aproximadamente 42 GB; Q6_K por encima de 45 GB.
- GPU recomendadas: para Q4_K_M y superiores, A100 80 GB, H100 80 GB o RTX 6000 Ada; para IQ2 e IQ3, RTX 4090 (24 GB) o RTX 3090 (24 GB) con posible offload parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones IQ2_M o IQ3_XS; las cuantizaciones de mayor tamano requieren offload o GPUs profesionales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponible. Al ser MoE con aproximadamente 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizado con imatrix, vision y tool use |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (base) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original de AnyuLabs |
| Quants estaticos de mradermacher (repo hermano) | mismos | no disponible | Apache 2.0 | GGUF | Sin imatrix, incluye mmproj |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre ingles y chino; no hay soporte documentado de castellano.
- La discrepancia entre la nomenclatura 35B y los 56,4B reales en safetensors debe verificarse antes de dimensionar infraestructura.
- Las cuantizaciones IQ1 e IQ2 conllevan perdida notable de calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no esta cuantificado.
- Riesgo de alucinacion inherente a modelos generativos, sin evaluaciones publicadas que lo acoten.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base por si AnyuLabs anade terminos adicionales.
- El tag vision requiere los archivos mmproj del repositorio estatico; sin ellos, la funcionalidad de imagen no esta disponible.
- El repositorio completo ocupa 697,8 GB; descargar solo la cuantizacion necesaria.
- No se documenta modo de razonamiento extendido ni comportamiento de etiquetas think.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Modelo base: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
