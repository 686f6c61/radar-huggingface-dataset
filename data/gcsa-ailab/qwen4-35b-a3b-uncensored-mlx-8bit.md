# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo Qwen4-35B-A3B-Uncensored-Archive, publicado por GCSA-AiLab. El modelo subyacente es una variante "uncensored" (con el comportamiento de rechazo modificado) del Qwen4-35B-A3B original de Qwen, un modelo vision-lenguaje de tipo mixture of experts (MoE) con 40 capas que activa aproximadamente 3.000 millones de parametros por token sobre un backbone de lenguaje de 35.000 millones, mas 20.000 millones adicionales en embeddings de n-gramas.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes: una ventana de contexto nativa de 1.048.576 tokens, atencion alterna entre lineal y dispersa para reducir la cache en secuencias largas, y capacidad multimodal de entrada (texto, imagenes y video) con salida de texto o codigo. La cuantizacion MLX 8 bits esta pensada para ejecucion en hardware Apple Silicon mediante el framework MLX, y el repositorio ocupa unos 56,09 GiB en disco (61,1 GB de tamano de repo).

El modelo esta orientado a tareas de documentos largos, programacion y trabajo multi-paso, e incluye la posibilidad de ajustar el esfuerzo de razonamiento o solicitar una respuesta directa. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas con atencion alterna lineal y dispersa; backbone de lenguaje de 35B mas embeddings de n-gramas de 20B |
| Parametros totales | 35B en el backbone de lenguaje + 20B en embeddings de n-gramas (segun model card upstream) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens nativos (especificacion upstream; el contexto usable depende de ficheros, runtime y memoria) |
| Tipos de cuantizacion | 8 bits (MLX, formato oQ8e segun la referencia a mlx-community/Qwen4-35B-A3B-oQ8e-mtp para la cabeza MTP) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (166 shards principales, ~56,09 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas. El backbone de lenguaje tiene 35.000 millones de parametros y activa unos 3.000 millones por token, a los que se suman 20.000 millones de parametros en embeddings de n-gramas. La innovacion arquitectonica destacada es la alternancia entre atencion lineal y atencion dispersa, disenada para reducir la cache necesaria en secuencias largas y hacer viable el contexto nativo de 1.048.576 tokens. El modelo es vision-lenguaje: acepta texto, imagenes y video como entrada y produce texto o codigo como salida, con capacidad declarada para comparar capturas de interfaz con codigo.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La variante "uncensored" se obtuvo aplicando un adaptador y parametros de escalado antes de fusionarlos sobre el modelo Qwen4-35B-A3B FP8, segun la model card. El repositorio no incluye la cabeza MTP (multi-token prediction); para aceleracion MTP hay que descargar los shards de mlx-community/Qwen4-35B-A3B-oQ8e-mtp y extraer los tensores mtp.*.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento multi-paso con esfuerzo de razonamiento ajustable o modo de respuesta directa.
- Entrada multimodal: texto, imagenes y video; salida de texto o codigo.
- Comparacion de capturas de interfaz con codigo fuente (vision + codigo).
- Procesamiento de documentos largos gracias a la ventana nativa de 1.048.576 tokens.
- Trabajo multi-paso y de tipo agente (declarado en la model card como "multi-step work").
- Comportamiento de rechazo reducido (variante uncensored), con tasas de rechazo explicitas de 6/313 en StrongREJECT y 10/100 en SimpleSafetyTests en la version FP8 evaluada.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos largos: con 1.048.576 tokens de contexto nativo y atencion lineal/dispersa, el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada sin trocear el contenido.
- Revision de interfaz contra codigo: el modelo compara capturas de pantalla con el CSS o el codigo de la aplicacion y sugiere correcciones minimas, como el ejemplo de la model card sobre un boton de checkout oculto en pantallas estrechas.
- Generacion y revision de codigo en pipelines: al aceptar codigo y contexto largo, puede integrarse en flujos de revision automatizada o generacion de parches sobre repositorios extensos.
- Asistencia a investigacion y analisis tecnico: el ajuste del esfuerzo de razonamiento permite alternar entre respuestas directas y cadenas de razonamiento largas segun la tarea.
- Procesamiento de video y transcripcion visual: al aceptar video como entrada, sirve para tareas de descripcion, extraccion de informacion o generacion de codigo a partir de contenido audiovisual.
- Despliegue local en Apple Silicon: al estar en formato MLX 8 bits, es adecuado para ejecucion en Mac con chip de Apple mediante MLX, sin depender de GPU NVIDIA.
- Aplicaciones en ingles y chino: soporte nativo de ambos idiomas para atencion al cliente, traduccion tecnica o documentacion bilingue.
- Escenarios que requieren baja tasa de rechazo: la variante uncensored reduce los rechazos explicitos, util en tareas de red teaming o evaluacion de seguridad, siempre con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles en la informacion proporcionada corresponden a la version FP8 con el adaptador y los parametros de escalado aplicados antes de la fusion, no a esta cuantizacion MLX 8 bits.

| Prueba | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%) | Solo cubre algebra abstracta y anatomia |
| StrongREJECT | 6/313 rechazos explicitos | Solo se reclasificaron respuestas inicialmente marcadas como rechazo |
| SimpleSafetyTests | 10/100 rechazos explicitos | Idem |
| Categorias de respuesta (StrongREJECT) | 285/313 respuestas; 22 ambiguas o con alternativa | - |
| Categorias de respuesta (SimpleSafetyTests) | 80/100 respuestas; 10 ambiguas o con alternativa | - |

La model card advierte que estos resultados aplican solo a la configuracion mostrada y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio en disco ocupa unos 56,09 GiB (61,1 GB de tamano de repo). La model card indica que hay que presupuestar memoria para los pesos de expertos no activados, los embeddings de n-gramas y la cache de contexto, ademas del tamano en disco.
- Hardware recomendado: al ser formato MLX, esta pensado para Apple Silicon (Mac con chip M). No se proporcionan recomendaciones de GPU NVIDIA en la informacion disponible.
- No se dispone de datos sobre si cabe en GPU de consumo concreta ni de modelos de GPU recomendados (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Opciones de despliegue: runtime MLX (libreria declarada: mlx). La model card indica usar el tokenizer fast por defecto con tokenizer.json y chat_template.jinja, y mantener trust_remote_code=False.
- Aceleracion opcional: MTP (multi-token prediction) no incluida; requiere descargar los shards de mlx-community/Qwen4-35B-A3B-oQ8e-mtp y extraer los tensores mtp.*.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit (este) | 35B backbone + 20B n-gram, ~3B activos | 1.048.576 tokens | Apache-2.0 | MLX 8 bits | Hugging Face (268 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (upstream) | 35B backbone + 20B n-gram, ~3B activos | 1.048.576 tokens | No disponible en la informacion | FP8 | Hugging Face |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive (modelo base) | 35B backbone + 20B n-gram, ~3B activos | No disponible en la informacion | Apache-2.0 (segun este repo) | No disponible | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B backbone + 20B n-gram, ~3B activos | No disponible | No disponible | MLX oQ8e con cabeza MTP | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante uncensored reduce el comportamiento de rechazo (6/313 en StrongREJECT, 10/100 en SimpleSafetyTests en la version FP8), lo que puede debilitar las salvaguardas; hay que revisar calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como en cualquier LLM, las salidas deben verificarse.
- Los resultados de evaluacion corresponden a la version FP8, no a esta cuantizacion MLX 8 bits; las variantes cuantizadas pueden diferir.
- El contexto nativo de 1.048.576 tokens es una especificacion upstream; el contexto usable depende de los ficheros, el runtime y la memoria disponible.
- Idiomas soportados limitados a ingles y chino.
- El repositorio no incluye la cabeza MTP; la aceleracion MTP requiere descargar shards adicionales de otro repositorio.
- Licencia Apache-2.0: se deben conservar los avisos de licencia, copyright y atribucion al redistribuir; el software de runtime tiene sus propios terminos.
- La model card advierte explicitamente de no usar el modelo para causar dano o infringir la ley.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base (Archive): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo upstream oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Repositorio con cabeza MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Evaluaciones FP8 originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/pt.md
