# internlm/Sage-NCP-Preview-9B-Base

## Resumen

Sage-NCP-Preview-9B-Base es un modelo de lenguaje denso de 8.900 millones de parámetros desarrollado por InternLM (organización asociada a Shanghai AI Laboratory) y publicado bajo licencia Apache 2.0. Su rasgo diferencial es el objetivo de entrenamiento Next Concept Prediction (NCP): además de predecir el siguiente token, el modelo aprende a predecir una representación conceptual del siguiente bloque de cuatro tokens, lo que introduce un nivel de abstracción intermedio entre el token y la secuencia.

La arquitectura combina capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y capas Multi-head Latent Attention (MLA), organizadas en bloques de tres capas DeltaNet seguidas de una capa MLA. El modelo fue preentrenado con 20 billones de tokens en inglés y chino, con una fase posterior de mid-training que incrementó la proporción de código, matemáticas y preguntas de carácter científico. La ventana de contexto de este checkpoint Base es de 8.192 tokens.

Su relevancia práctica radica en la eficiencia en inferencia de contexto largo: según las mediciones publicadas por el autor en una NVIDIA H200, el modelo decodifica entre 1,23 y 2,60 veces más rápido que Qwen3.5-9B-Base en cargas que caben en ambos, y consume hasta 92,8 GiB menos de memoria pico en el escenario de 16 peticiones de 192K tokens. Existe una variante Base-Long entrenada con ventana de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM: encoder de tokens (8 capas), predictor de conceptos (16 capas) y decoder de tokens (8 capas); bloques de 3 Gated DeltaNet + 1 MLA |
| Parametros totales | 8.896.598.298 (8,90B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (checkpoint Base); 262.144 tokens en la variante Base-Long |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 sin cuantizar; el autor no documenta formatos cuantizados) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 17,8 GB) |
| Dimension oculta / feed-forward | 4.096 / 12.288 |
| Gated DeltaNet | 16 cabezas de query/key, 32 cabezas de value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rango de query 1.536, rango de key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codificacion posicional | RoPE, base 10.000.000 |
| Predictor de conceptos | 32 codebooks de 128 vectores de 128 dimensiones; vector de concepto resultante de 4.096 dimensiones |

## Arquitectura y entrenamiento

El modelo se estructura en tres modulos. El encoder de tokens (8 capas) procesa un embedding por token. El predictor de conceptos (16 capas) opera sobre estados agrupados de cuatro en cuatro: el encoder promedia los estados ocultos de los tokens 1 a 4 para formar el primer concepto, y el predictor estima la representacion conceptual de los tokens 5 a 8. El decoder de tokens (8 capas) utiliza esa prediccion, junto con los estados de token y predicciones conceptuales alineadas causalmente, para generar los cuatro tokens uno a uno. Cada bloque de cuatro capas contiene tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y del predictor al decoder. Para un prompt de 4.096 tokens, las 16 capas de concepto procesan 1.024 posiciones cada una, un 75 % menos que una capa a nivel de token.

El predictor de conceptos emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada con las puntuaciones brutas, cuya concatenacion produce un vector de concepto de 4.096 dimensiones. El preentrenamiento se realizo sobre 20 billones de tokens de texto en ingles y chino, codigo fuente, documentos cientificos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. La funcion de perdida combina entropia cruzada para la prediccion del siguiente token, error cuadratico medio para la prediccion del siguiente concepto y una perdida de cuantizacion vectorial. Se uso Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. El mid-training se inicializo con el promedio de cuatro checkpoints tardios de preentrenamiento y el estado del optimizador del paso 596.047, manteniendo la longitud de secuencia en 8.192 tokens. El checkpoint Base resultante es el promedio de los pasos 68.000, 76.000 y 92.000 con pesos iguales.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino, con soporte de conversacion multi-turno (etiqueta `conversational` en el Hub).
- Prediccion de conceptos a nivel de bloque de cuatro tokens como mecanismo interno de modelado, orientado a mejorar la eficiencia en contexto largo.
- Razonamiento, codigo y matematicas reforzados mediante el incremento de datos de codigo, matematicas y QA cientifico durante el mid-training.
- Decodificacion de contexto largo con coste reducido: las capas de concepto procesan una cuarta parte de las posiciones que procesaria una capa a nivel de token.
- Capacidad de servir lotes grandes de peticiones largas en una sola GPU, segun las mediciones del autor (64 peticiones concurrentes de 256K tokens de entrada en una H200).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint Base (existe una variante Agent en la coleccion del autor, pero sus capacidades no estan documentadas en la informacion disponible).
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Procesamiento de documentos largos en produccion: con 8.192 tokens de ventana en el checkpoint Base, el modelo es adecuado para resumir, extraer entidades y responder preguntas sobre contratos, informes o articulos cientificos de longitud media; para documentos mas extensos seria necesario usar la variante Base-Long de 262.144 tokens.
- Atencion al cliente automatizada multi-turno: el modelo mantiene conversaciones con historial extenso en ingles y chino, y su eficiencia de decodificacion en contexto largo reduce el coste por sesion en despliegues con muchos usuarios concurrentes.
- Generacion de codigo asistida: el mid-training con mayor proporcion de codigo lo hace util como base para tareas de autocompletado y generacion de funciones, aunque para uso en produccion se recomendaria partir de la variante Instruct o Agent.
- Analisis de literatura cientifica y patentes: el corpus de entrenamiento incluye documentos cientificos y patentes, lo que lo hace adecuado para extraccion de informacion tecnica y resumenes de articulos.
- Investigacion sobre objetivos de entrenamiento alternativos: al ser un checkpoint Base con arquitectura NCP y codigo personalizado (`custom_code`), es un punto de partida para experimentos de fine-tuning que comparen NCP frente a next-token prediction puro.
- Serving de alto rendimiento en una sola GPU: el modelo permite atender decenas de peticiones concurrentes con entradas muy largas en una H200 con un pico de memoria de 125,55 GiB en BF16 sin cuantizar, lo que reduce el numero de GPUs necesarias frente a alternativas de tamano similar.
- Base para fine-tuning de dominio: al estar bajo Apache 2.0 y en formato safetensors compatible con transformers, puede adaptarse con LoRA o fine-tuning completo a dominios especificos en ingles o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son mediciones de inferencia en una NVIDIA H200 con LMDeploy y prefix caching desactivado:

| Carga de trabajo en una H200 | Sage-NCP-Preview-9B-Base | Qwen3.5-9B-Base |
|---|---:|---:|
| Velocidad de decodificacion, 1 peticion de 256K | 231 tokens/s | 144 tokens/s |
| Memoria pico, 16 peticiones de 192K cada una | 42,8 GiB | 135,6 GiB |
| Velocidad de decodificacion agregada, 64 peticiones de 256K, 256 tokens generados | mas de 1.600 tokens/s | no disponible |
| Memoria pico, 64 peticiones de 256K en BF16 sin cuantizar | 125,55 GiB | no disponible |
| Limite de tokens de entrada por peticion con lote de 64 (prueba de estres de memoria) | 291K | 52K |
| Limite de tokens de entrada por peticion con lote de 1 (prueba de estres de memoria) | cerca de 20 millones | no disponible |

En 61 cargas de trabajo que caben en ambos modelos, el modelo decodifica entre 1,23 y 2,60 veces mas rapido que Qwen3.5-9B-Base; la mayor ganancia se da con 16 peticiones de 192K tokens, donde ademas usa 92,8 GiB menos de memoria pico. En la prueba de estres de memoria, el modelo alberga entre 5,60 y 5,74 veces mas tokens de entrada por peticion que Qwen. El autor advierte que estos limites miden capacidad de GPU, no ventana de contexto entrenada.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 sin cuantizar, los pesos ocupan aproximadamente 17,8 GB; el pico de memoria medido por el autor es de 125,55 GiB para 64 peticiones concurrentes de 256K tokens de entrada en una H200. Para lotes pequenos con contexto corto, el consumo se situa cerca del tamano de los pesos mas la cache de estado de las capas DeltaNet y MLA.
- GPU recomendadas: NVIDIA H200 (mediciones oficiales publicadas). Por tamano de pesos, una GPU de 24 GB en BF16 es insuficiente para el modelo completo sin cuantizar; una A100 de 40 GB o 80 GB, una H100 de 80 GB o una RTX 4090 de 24 GB podrian alojar los pesos en cuantizaciones de 8 o 4 bits, pero el autor no publica datos de cuantizacion ni de rendimiento en estas GPU.
- Cabe en GPU de consumo: no disponible como dato verificado; el modelo completo en BF16 (17,8 GB) no cabe en una GPU de 16 GB y queda muy justo en una de 24 GB una vez anadida la cache de inferencia. No hay checkpoints GGUF ni cuantizados publicados por el autor.
- Opciones de despliegue: transformers (libreria declarada en el Hub, requiere `trust_remote_code` por el tag `custom_code`) y LMDeploy (documentado por el autor con instrucciones de inferencia en una sola GPU). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 231 tokens/s de decodificacion con una peticion de 256K tokens en una H200, frente a 144 tokens/s de Qwen3.5-9B-Base; mas de 1.600 tokens/s agregados con 64 peticiones concurrentes de 256K tokens y 256 tokens generados por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en inferencia (H200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Base | 8,90B denso | 8.192 (262.144 en Base-Long) | 231 tokens/s a 256K; 42,8 GiB pico con 16 peticiones de 192K | Apache 2.0 | Hugging Face (internlm) |
| Qwen3.5-9B-Base | 9B (aproximado, segun el nombre) | no disponible | 144 tokens/s a 256K; 135,6 GiB pico con 16 peticiones de 192K | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Sage-NCP-Preview-9B-Base-Long | 8,90B denso | 262.144 | no disponible | Apache 2.0 | Hugging Face (internlm) |

La comparativa de calidad (benchmarks de razonamiento, codigo o matematicas) frente a modelos de la misma categoria no esta disponible en la informacion proporcionada. El unico eje con datos es la eficiencia de inferencia en contexto largo, donde Sage-NCP-Preview-9B-Base supera a Qwen3.5-9B-Base en velocidad de decodificacion (1,23x a 2,60x) y en memoria pico (hasta 92,8 GiB menos).

## Limitaciones y advertencias

- Es un checkpoint Base: no esta alineado con instrucciones ni con preferencias humanas (no se documenta RLHF ni DPO), por lo que no debe usarse directamente como asistente conversacional sin fine-tuning posterior o sin emplear las variantes Instruct, Agent o Blender.
- Ventana de contexto efectiva de 8.192 tokens en este checkpoint; aunque la arquitectura soporte entradas mucho mayores en memoria (hasta 291K tokens por peticion con lote de 64 en la prueba de estres), el autor advierte explicitamente que esos limites miden capacidad de GPU y que para planificar un despliegue debe usarse la ventana entrenada.
- Idiomas limitados a ingles y chino; el rendimiento en castellano u otras lenguas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasas de alucinacion en la informacion disponible; al ser un modelo Base sin alineacion, este riesgo es relevante en uso directo.
- Sesgos conocidos: no disponible; el autor no documenta analisis de sesgos del corpus de 20 billones de tokens (texto web en ingles y chino, codigo, documentos cientificos y patentes).
- Requiere `trust_remote_code` en transformers por el tag `custom_code` y la arquitectura `SageNCPForCausalLM`; esto implica ejecutar codigo del repositorio del modelo, con el riesgo de seguridad asociado en entornos de produccion.
- Soporte de tool calling, agentes y modo de razonamiento no documentado para este checkpoint Base.
- No hay checkpoints cuantizados (GGUF, AWQ, GPTQ) publicados por el autor, lo que limita el despliegue en GPU de consumo.
- El modelo es un preview con muy baja adopcion en el Hub en el momento de la consulta (2 descargas, 0 likes) y actualizacion reciente; su ecosistema de herramientas y su validacion en produccion son limitados.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de copyleft, pero conviene revisar los terminos del codigo personalizado incluido en el repositorio.

## Enlaces

- Modelo Base en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Variante Base-Long (262.144 tokens de contexto): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long
- Coleccion de checkpoints Sage-NCP-Preview-9B: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Articulo referenciado en los tags del Hub (arXiv:2609.10715): https://arxiv.org/abs/2609.10715
- Repositorio de LMDeploy (opcion de despliegue documentada por el autor): https://github.com/InternLM/lmdeploy
