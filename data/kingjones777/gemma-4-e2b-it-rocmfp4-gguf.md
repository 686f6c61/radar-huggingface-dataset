# kingjones777/Gemma-4-E2B-it-ROCmFP4-GGUF

## Resumen

Gemma-4-E2B-it-ROCmFP4-GGUF es una cuantizacion de tercera parte del modelo multimodal google/gemma-4-E2B-it publicada por el usuario de Hugging Face kingjones777. El repositorio ofrece cuatro variantes GGUF construidas con tipos de tensor FP4 y FP8 nativos de AMD (ROCmFP4 y ROCmFPX), un formato que el llama.cpp principal no soporta y que requiere el fork ROCmFPX. El objetivo concreto es ejecutar inferencia de texto e imagen en AMD Strix Halo (gfx1151), es decir, el Ryzen AI MAX+ 395 con 128 GB de memoria unificada.

El modelo base pertenece a la familia Gemma 4 en su variante E2B instruct, con arquitectura MatFormer y embeddings por capa (per_layer_token_embd), lo que explica que el cuantizado de 4 bits tenga un promedio de 5,76 bits por peso en lugar de acercarse a 4,5. El repositorio incluye el proyector de vision mmproj-BF16.gguf y alcanza una decodificacion medida de hasta 94,46 tokens por segundo en el hardware objetivo.

Su relevancia es acotada pero practica: es la primera cuantizacion ROCmFP4/ROCmFPX publicada para este modelo y demuestra que la ruta de vision funciona en Strix Halo con el fork correspondiente. No obstante, las etiquetas y tipos de tensor no son compatibles con llama.cpp, Ollama ni LM Studio de serie, y la licencia Gemma impone sus propios terminos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura MatFormer y embeddings por capa (PLE), multimodal texto-imagen |
| Parametros totales | 4.647.450.147 segun metadatos del Hub; el nombre comercial indica E2B (2B efectivos) |
| Parametros activos | No aplica (no es MoE); MatFormer con subredes extraibles, sin dato de parametros activos |
| Longitud de contexto | No disponible en la informacion proporcionada (la medicion de rendimiento se hizo con ventana de 4096 tokens) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso), ROCmFPX de 6 y 8 bits, Q6_K y Q8_0; normas y escalas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de la licencia Gemma de Google) |
| Formato de pesos | GGUF, con cuatro variantes y un proyector de vision mmproj-BF16.gguf |

Detalle de las variantes publicadas:

| Fichero | ftype | Tamano | BPW medio | token_embd | Decodificacion |
|---|---|---|---|---|---|
| gemma-4-E2B-it-Q4_0_ROCMFP4_COHERENT.gguf | 102 | 3,34 GB (3,13 GiB) | 5,76 | Q6_K | 94,46 t/s |
| gemma-4-E2B-it-Q6_0_ROCMFPX_AGENT.gguf | 114 | 4,69 GB (4,38 GiB) | 8,08 | Q8_0 | 71,23 t/s |
| gemma-4-E2B-it-Q8_0_ROCMFPX.gguf | 111 | 4,89 GB (4,57 GiB) | 8,42 | Q8_0 | 68,24 t/s |
| gemma-4-E2B-it-Q8_0_ROCMFPX_AGENT.gguf | 115 | 4,93 GB (4,60 GiB) | 8,48 | Q8_0 | 68,07 t/s |

El repositorio completo ocupa 18,9 GB e incluye mmproj-BF16.gguf (0,99 GB).

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it, de la familia Gemma 4 de Google en su variante E2B instruct y con modalidad texto-imagen. La arquitectura es de tipo MatFormer con embeddings por capa (per_layer_token_embd), un diseno que hace que una fraccion importante de los parametros no resida en las matrices de atencion o feed-forward y que, por tanto, no se cuantice a 4 bits. En esta cuantizacion de terceria parte solo las capas de atencion y feed-forward se almacenan en ROCmFP4, mientras que el embedding de entrada va en Q6_K y un tensor concreto (per_layer_model_proj.weight, de forma 1536x8960 y unos 26 MiB) permanece en BF16 en las cuatro variantes. Las normas y escalas se conservan en FP32.

La cuantizacion se genero a partir del GGUF BF16 publicado en el Hub, sin reconversion desde safetensors, y el autor indica que las cuatro variantes fueron verificadas individualmente en texto y vision sobre hardware real. No hay informacion sobre el corpus de entrenamiento del modelo base, su numero de tokens, la composicion del dataset ni la existencia de fases de RLHF o DPO. El autor tampoco documenta innovaciones propias mas alla del uso de los tipos de tensor FP4/FP8 de ROCmFPX, que anaden formatos nativos de AMD ausentes del llama.cpp principal. En la medicion se activo la atencion flash (-fa on) para texto y se recomienda desactivarla (-fa off) para entrada de imagen. La decodificacion especulativa con MTP esta soportada pero el autor indica explicitamente que resulta mas lenta y desaconseja usarla.

## Capacidades

- Generacion de texto conversacional, con la variante instruct ya alineada del modelo base.
- Razonamiento y matematicas basicas, comprobadas en la verificacion del autor (multiplicacion 17x23=391, preguntas de conocimiento general).
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj-BF16.gguf; el autor validó la identificacion de colores en cuatro cuadrantes.
- Soporte multimodal propio de Gemma 4 E2B-it en el modelo base.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- Segun los tags del repositorio, el modelo base es multimodal y de proposito general; el autor no detalla cuales de las capacidades del base (por ejemplo tool calling o modo de razonamiento extendido) sobreviven intactas tras la cuantizacion ROCmFP4.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en AMD Strix Halo: el caso de uso principal y el que motivo la cuantizacion. Un Ryzen AI MAX+ 395 con 128 GB de memoria unificada puede cargar la variante de 4 bits (3,34 GB) y decodificar a 94,46 t/s, lo que permite ejecutar un asistente conversacional con imagen en un equipo de sobremesa o portatil sin GPU dedicada NVIDIA.
- Asistente de escritorio con entrada de imagen: el repositorio incluye mmproj-BF16.gguf, de modo que se puede pasar una captura de pantalla o una foto y obtener una descripcion textual o una respuesta sobre ella usando el fork ROCmFPX compilado para gfx1151.
- Clasificacion rapida de imagenes de bajo coste: con 3,34 GB de modelo mas 0,99 GB de proyector, la huella total es inferior a 5 GB, adecuada para procesar lotes de imagenes pequenas en un unico nodo con memoria unificada.
- Prototipado de pipelines multimodales sobre ROCm: sirve como banco de pruebas para validar el fork ROCmFPX y los tipos de tensor FP4 en aplicaciones propias antes de portarlas a modelos mayores.
- Agente conversacional de proposito general en local: la variante Q6_0_ROCMFPX_AGENT y la Q8_0_ROCMFPX_AGENT estan orientadas a cargas tipo agente, con 8,08 y 8,48 bits por peso y un coste de 4,69 y 4,93 GB respectivamente, lo que deja margen para ventanas de contexto amplias en 128 GB de memoria.
- Evaluacion comparativa de cuantizaciones: las cuatro variantes permiten medir el impacto de FP4 frente a FP8 en la misma arquitectura; el propio autor reporta que 4 bits y 8 bits dieron resultados identicos en las pruebas de correccion y vision, lo que facilita elegir la variante de menor peso.
- Despliegue de bajo consumo en entornos con licencia Gemma aceptada: util si la organizacion necesita inferencia local sin salida a red, siempre que la GPU sea AMD gfx1151 o similar con ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base ni para las cuantizaciones. La unica medicion disponible es de rendimiento (throughput de decodificacion) y de correccion basica, realizada por el autor en AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con 128 GB unificados, configuracion `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens de decodificacion, descartando calentamiento y tomando la mediana de 5 muestras:

| Quant | Correccion texto | Vision | Mediana decodificacion | Muestras |
|---|---|---|---|---|
| 102 (4 bits) | 17x23=391; Tokyo; 366 | Correcta (4 colores) | 94,46 t/s | 94,61 / 94,56 / 94,46 / 94,40 / 94,41 |
| 114 (6 bits) | 17x23=391; Tokyo; 366 | Correcta | 71,23 t/s | 71,34 / 71,21 / 71,23 / 71,23 / 71,23 |
| 111 (8 bits) | 17x23=391; Tokyo; 366 | Correcta | 68,24 t/s | 68,27 / 68,28 / 68,15 / 68,24 / 68,23 |
| 115 (8 bits) | 17x23=391; Tokyo; 366 | Correcta | 68,07 t/s | 68,09 / 67,94 / 68,09 / 68,07 / 55,05 |

Notas del autor: una muestra de 55,05 t/s en la variante 115 se identifica como transitoria, porque el resto de muestras permanecen en una banda de 1,01x; las dos variantes de 8 bits se midieron mientras la maquina cuantizaba otro modelo y la dispersion fue del 11% y el 20%, por lo que el autor las considera cotas inferiores. No se ha publicado comparacion de calidad (perplejidad, MMLU, HumanEval u equivalentes), solo las pruebas puntuales de correctitud recogidas en la tabla.

## Requisitos de hardware

- VRAM/memoria estimada: entre 3,34 GB y 4,93 GB segun la variante, mas 0,99 GB del proyector de vision mmproj-BF16.gguf. Con los tres primeros ficheros cargados la huella ronda los 5 a 6 GB.
- GPU objetivo: AMD Strix Halo exclusivamente, es decir, Ryzen AI MAX+ 395 con gfx1151 y ROCm. El autor recomienda 128 GB unificados como configuracion de referencia, aunque con las variantes de 4 y 6 bits deberia ser suficiente con bastante menos memoria.
- GPU compatibles: no se documenta soporte en A100, H100 ni RTX 4090, porque los tipos de tensor ROCmFP4 y ROCmFPX son especificos del fork ROCmFPX para AMD y no existem en llama.cpp principal.
- Consumer GPU: compatible con productos AMD gfx1151 (APUs Strix Halo), no con GPU NVIDIA de consumo por la ausencia de los tipos de tensor en las builds convencionales.
- Opciones de despliegue: requiere una compilacion de llama.cpp desde el fork ROCmFPX (github.com/charlie12345/ROCmFPX). El autor advierte explicitamente de que los ficheros no cargaran en llama.cpp de serie, Ollama ni LM Studio. No hay informacion sobre soporte en vLLM o TGI.
- Latencia y throughput: decodificacion media de 94,46 t/s en la variante de 4 bits, 71,23 t/s en la de 6 bits y 68,24 y 68,07 t/s en las de 8 bits, medidas sobre gfx1151 con la configuracion indicada. No se reporta latencia de prefilling ni tiempo por imagen.
- Advertencia del autor: la comprobacion habitual de ancho de banda (t/s x tamano del fichero frente al pico de ~256 GB/s) no es aplicable a esta arquitectura por el diseno de embeddings por capa, ya que no se leen todos los bytes por token.

## Comparativa con modelos similares

No se dispone de datos de benchmarks en la informacion proporcionada para comparar el rendimiento del modelo base ni de las cuantizaciones con alternativas. La comparativa se limita a caracteristicas verificables:

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-ROCmFP4-GGUF (esta ficha) | 4.647.450.147 segun metadatos del Hub | No disponible | 94,46 t/s en gfx1151 con la variante de 4 bits | Gemma | GGUF, requiere fork ROCmFPX |
| google/gemma-4-E2B-it (modelo base) | Mismo modelo base | No disponible | No disponible | Gemma | Hugging Face, pesos en BF16 y GGUF BF16 |
| Cuantizaciones GGUF convencionales de gemma-4-E2B-it (Q4_0, Q6_K, Q8_0) | Mismo modelo base | No disponible | No disponible | Gemma | Hugging Face; compatibles con llama.cpp, Ollama y LM Studio |

Otras alternativas de la misma categoria no tienen datos en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos ROCmFP4 y ROCmFPX no existen en llama.cpp principal. Cualquier intento de cargar estos GGUF con llama.cpp de serie, Ollama o LM Studio fallara. Es imprescindible compilar el fork ROCmFPX.
- Hardware restringido: la cuantizacion esta pensada para AMD gfx1151 (Strix Halo). Usarla en otra GPU exige comprobar el soporte del fork, que no se documenta.
- El cuantizado de 4 bits no llega a ~4,5 bihttps por peso: promedia 5,76 BPW porque los embeddings por capa permanecen en Q6_K y un tensor (per_layer_model_proj.weight) sigue en BF16 en todas las variantes. Solo es 1,46x mas pequeno que el de 8 bits, no 1,8x como en modelos densos convencionales.
- Atencion flash: se recomienda `-fa off` para la entrada de imagen. No se documenta el impacto de mantenerla activada con vision.
- Decodificacion especulativa: el autor indica que MTP funciona pero resulta mas lenta y desaconseja su uso; agrega que una revision previa de la model card que decia que MTP "no funcionaba" era erronea.
- Mediciones de las variantes de 8 bits sesgadas a la baja: se tomaron con la maquina en carga; el autor las reporta como cotas inferiores. Las variantes de 4 y 6 bits se midieron en condicion limpia con una dispersion inferior al 0,4%.
- Riesgo de alucinacion y sesgos: no hay informacion especifica proporcionada. Al ser cuantizaciones de un modelo Gemma, caben los sesgos y las alucinaciones del modelo base, no caracterizados en este repositorio.
- Idiomas soportados no documentados. No se confirma cobertura multilingue tras la cuantizacion.
- Longitud de contexto no documentada; las pruebas se hicieron con ventana de 4096 tokens.
- Licencia Gemma: impone terminos de uso propios de Google, con posibles restricciones y obligaciones especificas para uso comercial que deben revisarse antes de distribuir el modelo en produccion. El repo del autor no anade condiciones adicionales.
- Calidad tras cuantizacion: solo se reportan tres pruebas de correctitud textual y una de color en imagen. No hay perplejidad ni evaluaciones estandar que permitan afirmar que la calidad se mantiene a 4 bits.
- El archivo completo ocupa 18,9 GB por incluir las cuatro variantes; descargar solo la deseada es imprescindible si el espacio es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Gemma-4-E2B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
