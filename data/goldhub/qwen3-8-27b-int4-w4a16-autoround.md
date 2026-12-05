# goldhub/Qwen3.8-27B-INT4-W4A16-AutoRound

## Resumen

Qwen3.8-27B-INT4-W4A16-AutoRound es una cuantizacion de 4 bits del modelo vision-lenguaje Qwen3.8-27B, publicada por el usuario goldhub sobre el modelo base de Qwen. Aplica el algoritmo AutoRound con esquema W4A16 (pesos de 4 bits, activaciones de 16 bits), grupo de tamano 32, cuantizacion simetrica y 1000 iteraciones de calibracion, preservando en FP16/BF16 las capas consideradas criticas: embeddings, codificador visual y las proyecciones `linear_attn`. El objetivo declarado es reducir los requisitos de VRAM manteniendo practicamente intactas las capacidades multimodales (imagen y video) y la ventana de contexto de 256K tokens del modelo original.

El modelo conserva la arquitectura multimodal del base, con soporte de prediccion multi-token (MTP) para acelerar la decodificacion, y esta pensado para despliegue en hardware de consumo o semiprofesional, como dos RTX 3090 de 24 GB con tensor parallelism 2. El repositorio ocupa unos 28,3 GB, un tamano mas cercano a un INT8 que a un INT4 agresivo, precisamente por la decision de no cuantizar las capas sensibles.

Es relevante ahora porque demuestra una via practica para servir un modelo vision-lenguaje de gran contexto en GPUs asequibles, aunque conviene senalar una discrepancia importante: los safetensors declaran 11.575.659.760 parametros, muy por debajo de los 27B que sugiere el nombre, y la model card incluye afirmaciones de "alineamiento heretico" y benchmarks internos sin datos verificables. La ficha recoge estos datos tal como aparecen, marcando lo que no es contrastable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y video) con soporte MTP; tag `qwen3_5` |
| Parametros totales | 11.575.659.760 segun safetensors (el nombre del modelo indica 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`), es decir 256K |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), AutoRound v0.15.0, grupo 32, simetrica, 1000 iteraciones; formato `auto_round:auto_gptq` |
| Idiomas soportados | en, zh, ru, uk, el, he (tags de la model card); la ficha de HF lista en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 28,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Qwen etiquetado como `qwen3_5`, con procesamiento nativo de texto, imagen y video (temporal patch size 2) y prediccion multi-token (MTP), que permite generar varios tokens por paso de decodificacion y reducir la latencia. La ventana de contexto alcanza los 262.144 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineamiento (RLHF/DPO) del modelo original en la informacion proporcionada.

La contribucion de esta variante es exclusivamente la cuantizacion. AutoRound optimiza los parametros de redondeo por capa mediante calibracion iterativa (1000 iteraciones) en lugar de un redondeo uniforme, lo que reduce la perdida de calidad respecto a INT4 convencional. Se mantienen en FP16/BF16 `embed_tokens`, `model.visual.*` y todas las proyecciones `linear_attn.*` (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj`), con el argumento de evitar la degradacion multimodal y el colapso de atencion en contextos largos. No hay datos sobre el conjunto de calibracion empleado.

## Capacidades

- Generacion de texto y razonamiento paso a paso, con salida en LaTeX para problemas matematicos segun la model card.
- Generacion de codigo, incluyendo ejemplos de implementaciones optimizadas en Python descritos por el autor.
- Vision: entrada image-text-to-text, con descripcion detallada de imagenes.
- Video: entrada video-text-to-text con procesamiento temporal (temporal patch size 2).
- Contexto largo de hasta 256K tokens para sintesis y resumen de documentos extensos.
- Prediccion multi-token (MTP) para acelerar la inferencia.
- Capacidades multilingues en en, zh, ru, uk, el, he segun los tags.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: el contexto de 256K permite procesar informes completos con figuras y tablas en una sola pasada, sin trocear el contenido.
- Descripcion y etiquetado de imagenes a escala: el codificador visual se mantiene en FP16, lo que reduce el riesgo de degradacion en tareas de captioning detallado frente a cuantizaciones mas agresivas.
- Analisis de video para resumenes o deteccion de eventos: el soporte video-text-to-text con patch temporal permite describir secuencias, util en monitorizacion de contenidos o catalogacion de archivo audiovisual.
- Generacion de codigo en pipelines de desarrollo: el modelo produce codigo Python y puede integrarse en herramientas de asistencia, aunque el soporte de tool calling no esta documentado.
- Razonamiento matematico y resolucion de problemas con explicacion: util en entornos educativos o de validacion tecnica donde se requiere el desarrollo del razonamiento, no solo la respuesta.
- Despliegue local en estaciones de trabajo con 2x RTX 3090: el tamano de 28,3 GB y el tensor parallelism 2 permiten servir el modelo en hardware de gama alta de consumo, con contexto configurable hasta 131K en la configuracion recomendada.
- Experimentacion en escritura creativa y filosofia: el autor promociona un alineamiento laxo, adecuado para entornos de investigacion sobre generacion creativa sin restricciones, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye pruebas internas cualitativas y una cifra de velocidad:

| Metrica | Valor | Fuente |
|---|---|---|
| Velocidad de generacion | ~56,6 tok/s | Prueba interna del autor, hardware no especificado |
| MMLU, HumanEval, GSM8K | no disponible | - |
| Perplejidad o perdida frente al base | no disponible | - |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 28,3 GB en disco; en inferencia se necesita espacio adicional para cache KV, por lo que 2x 24 GB es el minimo practico recomendado por el autor.
- GPU recomendadas: 2x RTX 3090 (24 GB) con `tensor-parallel-size=2`; tambien cabe en A100 40/80 GB, H100 o L40S en configuracion de una sola GPU con margen amplio.
- GPU de consumo: si en 2x RTX 3090; en una unica RTX 4090 (24 GB) el margen es insuficiente para contexto largo, aunque podria intentarse con `max-model-len` reducido y cuantizacion de la cache KV.
- Despliegue: vLLM (`--trust-remote-code`), SGLang y Transformers con `AutoModelForCausalLM` y `AutoProcessor`; llama.cpp y Ollama no estan documentados para este formato AutoRound/GPTQ.
- Latencia y throughput: ~56,6 tok/s segun el autor; no se especifica hardware, batch ni longitud de contexto, por lo que la cifra no es directamente extrapolable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| goldhub/Qwen3.8-27B-INT4-W4A16-AutoRound | 11,58B declarados (nombre 27B) | 256K | Texto, imagen, video | Apache 2.0 | Cuantizacion AutoRound W4A16 con capas criticas en FP16 |
| Qwen/Qwen3.8-27B (base) | 27B segun nombre | 256K | Texto, imagen, video | Apache 2.0 | Pesos BF16, ~54 GB, sin perdida por cuantizacion |
| Cuantizaciones INT4 convencionales del mismo base | 27B segun nombre | 256K | Texto, imagen, video | Apache 2.0 | Tamano tipico 15-18 GB segun el autor, mayor riesgo de degradacion multimodal |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los safetensors declaran 11,58B de parametros frente a los 27B del nombre y del modelo base; conviene verificar la integridad del checkpoint antes de usarlo en produccion.
- La model card promociona un alineamiento "semi-uncensored" o "heretico" que elimina barandillas corporativas; esto implica mayor riesgo de contenido inapropiado y exige filtros propios en cualquier despliegue publico.
- Riesgo de alucinacion no evaluado: no hay datos de benchmarks estandar ni de tasas de error, y las pruebas descritas por el autor son cualitativas y no reproducibles.
- La preservacion de capas en FP16 eleva el peso a ~28 GB, lo que reduce la ventaja de VRAM frente a un INT8 y limita el despliegue en una sola GPU de 24 GB.
- Idiomas: aunque los tags incluyen ru, uk, el y he, la ficha de HF solo lista en, zh y ru; el soporte real del resto no esta verificado y el castellano no aparece entre los idiomas declarados.
- Requiere `trust-remote-code` en vLLM, SGLang y Transformers, lo que implica ejecutar codigo del repositorio; auditar antes de usar en entornos sensibles.
- Compatibilidad limitada: el formato `auto_round:auto_gptq` no esta documentado para llama.cpp u Ollama, lo que restringe las opciones de despliegue ligero.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los terminos de Qwen deben respetarse igualmente; verificar la licencia del base por si difiere.
- El repositorio tiene pocas descargas (312) y likes (40), y el autor no es el desarrollador original; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goldhub/Qwen3.8-27B-INT4-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AutoRound (herramienta de cuantizacion): no disponible en la informacion proporcionada
- Paper o blog de Qwen3.8-27B: no disponible en la informacion proporcionada
- Repositorio vLLM: no disponible en la informacion proporcionada
- Repositorio SGLang: no disponible en la informacion proporcionada
