# mradermacher/New-Dawn-26B-A4B-i1-GGUF

## Resumen

New-Dawn-26B-A4B es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 25.971.339.550 parametros totales, segun los datos reales de safetensors del repositorio. El modelo original fue publicado por el usuario Sorihon en Hugging Face bajo el identificador `Sorihon/New-Dawn-26B-A4B`, y la version aqui descrita es una cuantizacion GGUF realizada por mradermacher mediante el metodo imatrix (quantizacion ponderada con matriz de importancia). El sufijo "A4B" del nombre sugiere, por convencion de la comunidad, un modelo MoE con aproximadamente 4.000 millones de parametros activos por token, aunque este dato no se confirma en la informacion disponible.

La relevancia de esta ficha radica en que se trata de una publicacion reciente (diciembre de 2026) sin descargas ni likes registrados, y con una model card practicamente vacia: solo contiene metadatos de la herramienta de cuantizacion. No hay informacion sobre arquitectura interna, datos de entrenamiento, licencia, idiomas ni benchmarks. Por tanto, esta ficha documenta lo que se puede verificar (parametros, formato, metodos de cuantizacion) y marca explicitamente como "no disponible" todo lo demas.

El repositorio ocupa 64,8 GB e incluye un conjunto amplio de cuantizaciones GGUF, desde IQ1_S hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo con aceleradores profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun el sufijo "A4B" del nombre; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (25,97 B) |
| Parametros activos | Aproximadamente 4 B segun la convencion del nombre "A4B"; no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small), Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix); pesos originales en safetensors en el repo base |
| Tamano del repositorio | 64,8 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. El nombre "New-Dawn-26B-A4B" sigue la convencion habitual de la comunidad para modelos mixture-of-experts, donde "26B" indica parametros totales y "A4B" indica parametros activos por token (aproximadamente 4.000 millones). Esto es coherente con los 25,97 mil millones de parametros totales registrados en safetensors. Sin embargo, no se confirma en la model card si se trata de un transformer MoE clasico, un modelo hibrido ni cuantos expertos tiene ni como se enrutan.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares. La unica informacion tecnica verificable es el proceso de cuantizacion: mradermacher ha generado las cuantizaciones con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, usando quantizaciones ponderadas con imatrix (matriz de importancia) a partir del modelo base `Sorihon/New-Dawn-26B-A4B`. La matriz de importancia permite asignar mas bits a las capas o tensores mas sensibles, mejorando la calidad frente a una cuantizacion uniforme del mismo tamano.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el GGUF puede servirse a traves de la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Despliegue local en GPU de consumo: las cuantizaciones IQ2/IQ3 y Q4 permiten ejecutar un modelo de 26 B totales en GPUs con 12-24 GB de VRAM, algo inviable con los pesos en precision completa. Es adecuado para prototipado y pruebas offline.
- Experimentacion con modelos MoE: investigadores que quieran estudiar el comportamiento de un MoE de ~26 B con ~4 B activos pueden usar las distintas cuantizaciones para comparar calidad frente a tamano en el mismo modelo.
- Chat conversacional autoalojado: la etiqueta `conversational` y el formato GGUF lo hacen apto para montar un asistente de chat privado con llama.cpp u Ollama, sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye casi todas las variantes (desde IQ1_S hasta Q6_K), lo que permite medir la degradacion de calidad por nivel de cuantizacion en un mismo modelo.
- Fine-tuning o destilacion posteriores: el repo base en safetensors sirve como punto de partida para ajustes, mientras que las versiones GGUF permiten validar rapidamente el comportamiento antes de invertir en entrenamiento.
- Investigacion sobre modelos recientes y poco documentados: util para quienes quieren caracterizar modelos nuevos de la comunidad antes de que se publiquen model cards completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para un modelo de ~26 B, las variantes Q4_K_M suelen ocupar en torno a 15-16 GB, IQ2/IQ3 alrededor de 8-12 GB y Q6_K cerca de 22-24 GB. Estas cifras son estimaciones por tamano de parametros y no estan confirmadas en la informacion disponible.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4/Q5; RTX 3090 o 4080 (16-24 GB) para Q4; GPUs con 12 GB para IQ2/IQ3; A100/H100 para precision alta o serving concurrente.
- Cabe en GPU de consumo: si, en las cuantizaciones bajas y medias (IQ1 a Q4) en tarjetas de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habria que usar los pesos safetensors del repo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| New-Dawn-26B-A4B (este) | 25,97 B | ~4 B (por nombre) | no disponible | no disponible | GGUF, safetensors |
| Mixtral 8x7B | 46,7 B | ~12,9 B | 32 K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14,3 B | ~2,7 B | 32 K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7 B | ~2,4 B | 32 K | DeepSeek License | safetensors, GGUF |

La comparativa es orientativa: los modelos alternativos tienen arquitecturas y tamanos distintos, y no hay benchmarks del modelo New-Dawn que permitan una comparacion de rendimiento real. La principal diferencia es la falta de licencia e idiomas declarados en este modelo, frente a licencias abiertas bien definidas en las alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor o consultar el repo base antes de usarlo en produccion.
- Riesgo de alucinacion: sin datos de evaluacion ni de alineacion, se desconoce el nivel de fiabilidad factual.
- Idiomas no declarados: no se puede garantizar un rendimiento correcto fuera del ingles o de los idiomas con los que se entreno el modelo base.
- Contexto desconocido: no se puede planificar un caso de uso con ventanas largas sin confirmar la longitud de contexto.
- Parametros activos no confirmados: el "A4B" es una inferencia del nombre, no un dato verificado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.
- Cuantizaciones muy agresivas (IQ1, IQ2): pueden degradar notablemente la calidad; conviene validar la variante elegida con pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/New-Dawn-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Dawn-26B-A4B
- Herramienta de cuantizacion de mradermacher (referencia general): https://huggingface.co/mradermacher
