# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Uncensored del perfil GCSA-AiLab, una variante sin censura alineada sobre el modelo base Qwen4-35B-A3B (identificado en la model card con el checkpoint oficial Qwen/Qwen4-35B-A3B-FP8). Se trata de un modelo de lenguaje y vision de tipo mixture-of-experts, con una columna vertebral de 35.000 millones de parametros que activa aproximadamente 3.000 millones por token.

El modelo esta pensado para documentos largos, programacion y tareas de varios pasos. Alterna atencion lineal y atencion dispersa (sparse) para reducir el consumo de cache en secuencias largas, y acepta texto, imagenes y video como entrada, con salida de texto o codigo. Su ventana de contexto nativa es de 1.048.576 tokens.

La relevancia inmediata es practica: el repositorio ofrece cuantizaciones GGUF listas para ejecutarse con llama.cpp y runtimes compatibles, lo que permite desplegar un MoE con vision y contexto de un millon de tokens en infraestructura local o de servidor sin depender del checkpoint en FP8. Los pesos completos del repositorio suman 55.518.065.792 parametros por metadatos del Hub, repartidos entre el tronco de lenguaje, embeddings de n-gramas y multi-token prediction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts de 40 capas; atencion alternada lineal y dispersa (sparse) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); desglose de la model card: tronco de lenguaje de 35B + 20B de embeddings de n-gramas + 2B de multi-token prediction (MTP) |
| Parametros activos | Aproximadamente 3.000 millones por token (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K y Q8_0; archivo opcional MTP en Q8_0; proyector de vision en Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 shards por variante, 22 archivos en total con el proyector); existe tambien una distribucion MLX en otro repositorio |

## Arquitectura y entrenamiento
El modelo es un transformer de tipo mixture of experts con 40 capas. La columna vertebral de lenguaje tiene 35.000 millones de parametros totales y activa unos 3.000 millones por token, de ahi la denominacion A3B. A ese tronco se le anaden 20.000 millones de parametros en embeddings de n-gramas y 2.000 millones en un modulo de multi-token prediction (MTP). La atencion se organiza alternando capas de atencion lineal con capas de atencion dispersa, con el objetivo de reducir la memoria de cache necesaria para secuencias muy largas, lo que hace viable la ventana de 1.048.576 tokens.

Incluye componentes especificos de vision: la entrada admite imagenes y video, y para ello se requiere cargar el proyector de vision (archivo `mmproj`) correspondiente a la misma variante GGUF. El modulo MTP es opcional y sirve para decodificacion especulativa en runtimes que lo soporten. La model card original describe dos modos de operacion: ajustar el esfuerzo de razonamiento o solicitar una respuesta directa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los procedimientos exactos de alineacion (RLHF, DPO) empleados en el modelo base. La variante "Uncensored" de GCSA-AiLab deriva de un archivo base propio y no detalla en la informacion disponible que metodo de desalineacion se aplico.

## Capacidades
- Generacion de texto en ingles y chino.
- Comprension de imagenes y video como entrada, con salida de texto o codigo; requiere el proyector de vision `mmproj` correspondiente.
- Razonamiento en varios pasos y trabajo sobre documentos largos gracias a la ventana de 1.048.576 tokens.
- Generacion de codigo, incluida la comparacion de capturas de interfaz con codigo fuente (la model card cita un caso de depuracion de CSS frente a una captura de pantalla).
- Ajuste del esfuerzo de razonamiento, con posibilidad de solicitar directamente una respuesta sin cadena de razonamiento.
- Decodificacion especulativa opcional mediante el archivo MTP en Q8_0.
- Modo conversacional (campo `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se indica en la informacion disponible soporte explicito de tool calling o de orquestacion de agentes.

## Casos de uso
- Revision de interfaz y CSS a partir de capturas: cargar una captura de pantalla junto con el codigo y pedir al modelo que identifique por que un elemento queda oculto, con una correccion minima y una prueba para pantallas estrechas. Es el ejemplo de uso recogido en la model card y encaja con su habilidad de comparar imagenes con codigo.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto se pueden procesar contratos, expedientes o manuales completos en una sola pasada, sin particionado ni recuperacion, y hacer preguntas con evidencia repartida a lo largo del documento.
- Asistencia de codigo sobre repositorios grandes: la combinacion de contexto largo y capa de atencion lineal/sparse reduce la cache necesaria, lo que permite incluir varios ficheros en la ventana de una sesion de depuracion.
- Procesamiento de video para extraccion de informacion: el modelo admite video como entrada y devuelve texto, util para resumen o control de calidad sobre grabaciones de producto.
- Analisis de imagenes de bajo coste por token: al activar solo unos 3.000 millones de parametros por token, el coste de inferencia por peticion se mantiene contenido frente a un modelo denso de 35B, lo que facilita tareas masivas de descripcion de imagenes o extraccion de campos.
- Despliegue local o en servidores de un modelo de vision-lenguaje con pesos abiertos: las variantes Q4_K_M, Q6_K y Q8_0 permiten elegir el equilibrio entre calidad y memoria, con la opcion de MTP para acelerar la generacion en runtimes compatibles.
- Investigacion sobre modelos sin censura: la variante "Uncensored" esta orientada a estudios sobre comportamiento de modelos sin filtros de rechazo, en un entorno con la licencia Apache-2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria para los pesos: Q4_K_M ocupa unas 32,644 GiB de descarga, Q6_K unas 39,089 GiB y Q8_0 unas 46,355 GiB. La suma en disco del repositorio completo es de 101,9 GB.
- El modulo MTP opcional en Q8_0 anade 1,880 GiB (dato parcial; la model card corta la cifra del resto de variantes).
- Hay que presupuestar ademas la memoria de cache de contexto y la del runtime; el contexto de 1.048.576 tokens no es un dato de memoria utilizable por si mismo en hardware de consumo.
- La model card insiste en que A3B no significa que el modelo ocupe 3B en memoria: deben caber los pesos de expertos no activos, los embeddings de n-gramas y la cache.
- En GPU de consumo, la variante Q4_K_M de 32,6 GiB no cabe en una RTX 4090 de 24 GB; requiere varias GPU, memoria unificada o intercambio CPU/GPU. Q8_0 de 46,4 GiB queda fuera de cualquier GPU de consumo individual.
- Para servidor, las variantes mas altas exigen GPU con al menos 48 GB (nivel A100 80 GB o H100 80 GB) para cargar pesos y cache sin descarga a CPU.
- El archivo `mmproj` en Q8_0 se suma a la huella para poder procesar imagenes o video.
- Despliegue: llama.cpp y runtimes compatibles con GGUF; existe distribucion MLX para Apple Silicon. La compatibilidad con vLLM, TGI u Ollama no consta en la informacion disponible.
- Latencia y throughput: no disponibles.
- Hay que descargar los 21 shards de una sola variante en el mismo directorio y cargar el primero; la model card indica que no es necesario descargar el FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (GCSA-AiLab) | 55,5B totales segun Hub; 35B de tronco y ~3B activos | 1.048.576 | Texto, imagen y video a texto o codigo | Apache-2.0 | Hugging Face en GGUF y MLX |
| Qwen/Qwen4-35B-A3B-FP8 | 35B de tronco, ~3B activos (ademas de embeddings y MTP) | 1.048.576 | Texto, imagen y video a texto o codigo | no disponible | Hugging Face en FP8 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | no disponible | 1.048.576 | Mismo modelo base en FP8 | Apache-2.0 (segun el repositorio GGUF derivado) | Hugging Face |

No se dispone de informacion en la fuente sobre modelos comparables de otros fabricantes en el rango de 35B MoE con vision y contexto de un millon de tokens.

## Limitaciones y advertencias
- La variante "Uncensored" reduce los filtros de rechazo; no se documenta que sesgos o contenidos desinhibidos permanecen, por lo que requiere un filtrado propio en cualquier despliegue con usuarios finales.
- No hay resultados de benchmarks publicados en la informacion disponible, de modo que no se puede verificar la tasa de alucinacion ni la calidad relativa frente al modelo original.
- Los idiomas declarados son ingles y chino; el rendimiento en castellano no esta desglosado.
- La licencia Apache-2.0 permite uso comercial, pero la procedencia del ajuste sin censura y las obligaciones de atribucion del modelo base deben revisarse en los repositorios enlazados.
- La model card advierte explicitamente de no confundir parametros activos con memoria: es necesario presupuestar expertos inactivos, embeddings de n-gramas y cache de contexto.
- El contexto nativo de 1.048.576 tokens exige memoria de cache adicional no cuantificada en la informacion disponible, que puede superar el peso de los pesos GGUF en despliegues reales.
- El archivo MTP es opcional y solo se aprovecha en runtimes con soporte de multi-token prediction; la cuantizacion Q8_0 de MTP se distribuye por separado.
- El repositorio original ha sido reorganizado en repositorios por variante; conviene fijar la revision `c28a8af8a2563af17b2e2b1f9d7b2d9eaf5164f2` para descargas reproducibles.
- La presencia de entrada de video y de vision depende de cargar el proyector `mmproj` adecuado y de un runtime que lo soporte.

## Enlaces
- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- MTP opcional Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- README original (ingles): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/main/README.md
- Modelo base declarado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Evaluacion FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- Distribucion MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Checkpoint oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Revision de archivos citada: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/tree/c28a8af8a2563af17b2e2b1f9d7b2d9eaf5164f2
