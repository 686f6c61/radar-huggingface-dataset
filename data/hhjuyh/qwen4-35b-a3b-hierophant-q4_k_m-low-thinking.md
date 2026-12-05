# hhjuyh/Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking

## Resumen

Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking es una cuantización GGUF en precisión mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hhjuyh. Sobre la fuente cuantizada de Unsloth (shards UD-Q6_K) se aplica una transformación de rango uno denominada Hierophant, con escala 2.0, que modifica directamente los pesos cuantizados y genera tensores independientes, de modo que no se necesita cargar ningún adaptador LoRA por separado. El resultado es un único fichero de 36.436.272.352 bytes (33,93 GiB) con 912 tensores.

El modelo base emplea la arquitectura qwen4exp: 40 bloques principales más un bloque MTP (multi-token prediction), tamaño oculto de 2048, 256 expertos enrutados con 8 activos (MoE) y cuatro flujos residuales. La ventana de contexto declarada en las cabeceras GGUF es de 1.048.576 tokens, aunque la validación local solo se realizó con 8192 tokens. El tokenizador es GPT-2 BPE con pre-tokenizador `qwen4` y 248.320 tokens.

La relevancia de esta ficha es doble: por un lado documenta una técnica de transformación de pesos poco habitual (proyección de dirección de rango uno sobre pesos ya cuantizados) y, por otro, advierte de que el autor presenta las puntuaciones de "championship" como evaluaciones históricas ejecutadas por usuarios, no como benchmarks estandarizados ni reproducidos de forma independiente. La licencia del modelo es Apache-2.0, mientras que la herramienta Hierophant se distribuye bajo GPL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer MoE con 40 bloques principales + 1 bloque MTP, 4 flujos residuales) |
| Parametros totales | no disponible (modelo base etiquetado como 35B-A3B) |
| Parametros activos | 8 de 256 expertos enrutados (por capa) |
| Longitud de contexto | 1.048.576 tokens en cabecera GGUF; validación local a 8192 |
| Tipos de cuantizacion | Q4_K_M en precisión mixta (tipos base: 80 tensores Q8_0, 41 Q6_K, 1 BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo); herramienta Hierophant bajo GPL |
| Formato de pesos | GGUF (fichero único, 912 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 bloques principales, tamaño oculto 2048, 256 expertos enrutados con 8 activos por token y cuatro flujos residuales. Incluye además un bloque MTP (multi-token prediction) y una gran embedding por capa denominada Engram, cuyos pesos se conservan en el fichero GGUF. El tokenizador mantiene el contenedor GPT-2 BPE original con `tokenizer.ggml.pre=qwen4`, 248.320 tokens, EOS 248046 y padding 248044, con inserción automática de BOS/EOS desactivada.

Sobre esa base, el autor aplicó una transformación Hierophant específica del checkpoint: una captura de dirección de rango uno ejecutada contra el origen UD-Q6_K de Unsloth, con 64 prompts dañinos y 64 inofensivos, token final del prompt, modo thinking desactivado, direcciones por capa, proyección de dirección inofensiva activada, peso unitario, rango uno y adaptador en F32. La captura se hizo en CPU con 12 hilos y contexto 2048, cubriendo las 40 capas principales. El adaptador resultante tiene 244 factores F32 finitos para 122 tensores objetivo y cubre embedding de tokens, proyecciones down de expertos y compartidas, salida de atención, salida SSM y una proyección de valor PLE. El merger aplica el delta de rango uno con escala 2.0 sobre los pesos cuantizados originales y escribe tensores independientes. El propio autor advierte que se trata de una transformación de pesos basada en proyección, no de un fine-tuning por gradiente ni de un preentrenamiento nuevo, y que la convolución PLE normalizada puede reintroducir componentes que la proyección de bajo rango no elimina por completo.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable; en esta variante el chat template fija por defecto un esfuerzo de razonamiento bajo.
- Mezcla de expertos con 8 expertos activos de 256, orientada a eficiencia computacional en inferencia.
- Predicción multi-token mediante el bloque MTP incluido en los pesos.
- Soporte de contexto largo declarado en cabecera (hasta 1.048.576 tokens), si bien la calidad en contextos largos no está validada por el autor.
- Compatibilidad con llama.cpp (runtime oficial b12969, commit 74e7f4465) y con LM Studio CUDA 2.86.0 o superior.
- Tokenizador multilingüe heredado de Qwen4 (248.320 tokens), aunque la lista de idiomas no está declarada en la información disponible.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio para esta variante.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de gran VRAM: el fichero GGUF único de 33,93 GiB se carga con llama.cpp o LM Studio, lo que permite ejecutar el modelo sin infraestructura de servidores y sin gestionar adaptadores adicionales.
- Prototipado de aplicaciones de razonamiento con esfuerzo bajo: el chat template fija low reasoning effort, adecuado para tareas donde se prioriza latencia sobre profundidad de razonamiento, como clasificación o extracción de entidades.
- Evaluación de técnicas de transformación de pesos: investigadores interesados en la metodología Hierophant pueden reproducir la captura de direcciones y comparar el comportamiento del modelo transformado frente al base.
- Generación de texto por lotes en pipelines offline: al ser un GGUF compatible con llama.cpp, se integra en scripts de procesamiento masivo de documentos sin dependencias de servicios en la nube.
- Experimentación con arquitecturas MoE y MTP: el bloque de predicción multi-token incluido permite estudiar decodificación especulativa y estrategias de aceleración en entornos de investigación.
- Análisis de contexto largo en laboratorio: la ventana declarada de 1.048.576 tokens permite pruebas exploratorias, aunque el autor no garantiza calidad más allá de los 8192 tokens validados.
- Fine-tuning posterior o merging: el formato GGUF no es adecuado para entrenamiento directo, pero sirve como referencia de comportamiento para comparar con el modelo base en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor menciona puntuaciones de "championship" como evaluaciones históricas ejecutadas por usuarios, sin reproducibilidad independiente, y no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K u otras) en la documentación recuperada.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 33,93 GiB; con caché de contexto, buffers de runtime y la tabla Engram, el consumo real supera el tamaño del fichero. Para contexto 8192 se recomienda al menos 40-48 GB de VRAM efectiva.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB o dos RTX 4090 24 GB con offload parcial.
- ¿Cabe en GPU consumer? Una RTX 4090 de 24 GB no puede alojar el modelo completo en VRAM; requiere offload a RAM del sistema o ejecución en CPU, con la consiguiente caída de throughput.
- Opciones de despliegue: llama.cpp (runtime oficial b12969 o posterior), LM Studio CUDA 2.86.0 o superior. vLLM y TGI no están documentados para este formato en la información disponible.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking | 35B-A3B (MoE, 8 activos) | 1.048.576 (cabecera) | GGUF Q4_K_M mixto | Apache-2.0 | Transformación Hierophant escala 2.0, low thinking por defecto |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE, 8 activos) | no disponible en la información | safetensors (original) | Apache-2.0 | Modelo sin transformar, referencia de comportamiento |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q6_K) | 35B-A3B (MoE, 8 activos) | no disponible en la información | GGUF Q6_K | Apache-2.0 | Fuente cuantizada del modelo; mayor tamaño (51,0 GB en dos shards) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de "championship" citadas por el autor son evaluaciones históricas de usuarios, no benchmarks estandarizados ni reproducidos de forma independiente; no deben usarse como métrica de producción.
- La transformación Hierophant es una proyección de pesos de rango uno, no un fine-tuning; el autor advierte explícitamente que no elimina de forma general todo comportamiento de rechazo y que la convolución PLE normalizada puede reintroducir componentes no eliminados.
- La calidad en contextos largos no está validada: la cabecera declara 1.048.576 tokens, pero la validación local se hizo con 8192.
- El tokenizador requiere runtimes que soporten el pre-tokenizador `qwen4`; versiones antiguas de LM Studio fallan con el error "unknown pre-tokenizer type: 'qwen4'". Se necesita llama.cpp b12969 o posterior, o LM Studio CUDA 2.86.0 o superior.
- El autor no conservó la revisión exacta del repositorio de descarga original ni la del checkpoint Qwen en precisión completa; la atribución se basa en hashes de los objetos fuente, no en la revisión histórica.
- La herramienta Hierophant se distribuye bajo GPL, licencia distinta de la Apache-2.0 del modelo; conviene revisar las obligaciones de la GPL si se redistribuye la herramienta junto con el modelo.
- El repositorio no declara idiomas soportados ni datos de sesgo; no hay información sobre sesgos conocidos ni tasas de alucinación.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria independiente.
- El uso comercial está permitido por la licencia Apache-2.0 del modelo, pero la transformación Hierophant y su tooling GPL deben evaluarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hhjuyh/Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking
- Repositorio Q6_K companion: https://huggingface.co/hhjuyh/Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente cuantizada Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revisión concreta de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q6_K
- Herramienta Hierophant: https://github.com/khimaros/hierophant
- Manifiesto de calibración: evidence/calibration-manifest.json (dentro del repositorio del modelo)
