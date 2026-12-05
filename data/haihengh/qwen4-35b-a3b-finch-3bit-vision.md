# haihengh/Qwen4-35B-A3B-finch-3bit-vision

## Resumen

Qwen4-35B-A3B-finch-3bit-vision es una distribucion cuantizada del checkpoint Qwen4-35B-A3B de Qwen, reempaquetada por el usuario haihengh para el motor de inferencia FinchMoE. No se trata de un checkpoint de Transformers, sino de un artefacto `.finch` que contiene pesos residentes en int4/int8, los 256 expertos enrutados de cada una de las 40 capas comprimidos a 3 bits y la torre de vision original en BF16 copiada byte a byte. El modelo base emplea una arquitectura MoE con 35B parametros y aproximadamente 3B activos por token, con atencion hibrida (GDN lineal y QSA dispersa) y una tabla PLE de n-gramas.

La relevancia de esta ficha radica en que demuestra un patron de despliegue fuera de nucleo: el directorio ocupa 29,95 GB, pero el motor mantiene en memoria solo unos 2,8 GiB antes de contexto, transmitiendo expertos y fragmentos PLE desde disco. Esto permite ejecutar un modelo de 35B (con vision) en una maquina Apple Silicon de 16 GB, algo imposible con el checkpoint BF16 original.

La contrapartida es que la cuantizacion a 3 bits de los expertos enrutados introduce mayor sensibilidad que la variante de 4 bits, y que el formato requiere clientes compatibles con Finch, no `transformers`. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 30 capas GDN (linear attention) + 10 capas QSA (sparse attention), con hyper-connections |
| Parametros totales | 35B (geometria Qwen3.6 35B sobre stack Qwen3.8-Flash-Next) |
| Parametros activos | ~3B (256 expertos, top-8 + experto compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Expertos enrutados a 3 bits affine (grupo 64, escalas/sesgos BF16); pesos residentes int4/int8 affine (grupo 64); GDN y router en int8; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.finch` (manifest + `model_weights.bin` + `packed_experts/` + `ple_shards/` + `tokenizer/` + `vision/vision.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atencion: 30 capas GDN (Gated Delta Network, atencion lineal con 16 cabezas de clave y 32 de valor, dimension 128, convolucion de 4) y 10 capas QSA (atencion dispersa con indexador de 4 Q / 1 KV, presupuesto 2048 y bloque 4). Sobre esa pila se anaden hyper-connections con 4 flujos y rango bajo 256, y una tabla PLE (n-gramas) de 128 partes x 1.250.028 filas x 128 columnas alojada en la capa 1. La dimension oculta es 2048, el vocabulario 248.320 tokens y la atencion usa 16 cabezas Q y 2 KV con dimension de cabeza 256.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en la model card proporcionada. El reempaquetado por FinchMoERepack conserva tokenizer, configuracion y pesos de vision identicos al upstream; solo se recomprimen los expertos enrutados y se ajustan los pesos residentes. El motor FinchMoE mantiene una cache de 16 slots de expertos por defecto (40 capas x 16 x 1,31 MiB, aproximadamente 0,82 GiB) y transmite el resto desde disco.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y video: la torre de vision (333 tensores BF16, 893.179.528 bytes) se incluye intacta, con preprocesadores de imagen y video.
- Generacion de codigo, aunque el benchmark local detecto un helper no utilizado en codigo generado con la variante de 3 bits.
- Aritmetica y problemas verbales, con una sensibilidad a cuantizacion notable: un fallo aritmetico registrado en una prueba de velocidad media.
- Capacidad multilingue: no disponible (el campo de idiomas no aparece en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: la ventana de 1.048.576 tokens permite ingerir contratos, expedientes o transcripciones completas sin troceado, con el modelo ejecutandose en una maquina de 16 GB gracias al streaming de expertos desde disco.
- Analisis de imagenes y video en estaciones de trabajo sin GPU dedicada: la torre de vision BF16 se carga desde `vision/vision.safetensors` y el resto del modelo se transmite, lo que hace viable la inferencia multimodal en Apple Silicon.
- Prototipado de asistentes conversacionales con contexto largo: el prompt cache y la ventana nativa reducen la necesidad de resumenes intermedios en dialogos extensos.
- Evaluacion de calidad bajo cuantizacion agresiva: util para investigadores que quieran medir el impacto de expertos a 3 bits frente al hermano de 4 bits, con artefactos byte-identicos en `model_weights.bin` que aíslan la variable.
- Generacion de codigo asistida en entornos con restricciones de memoria: adecuada para tareas de autocompletado o refactorizacion con revision humana, dado el riesgo de helpers no utilizados observado.
- Despliegue en portatiles de desarrollo para pruebas de integracion: el motor FinchMoE permite validar pipelines multimodales antes de mover el modelo a hardware con GPU.
- Investigacion sobre arquitecturas hibridas: la combinacion GDN + QSA + PLE es poco comun y este artefacto permite experimentar con ella sin descargar el checkpoint BF16 completo.

## Benchmarks y rendimiento

La model card solo incluye un smoke benchmark local en Apple Silicon de 36 GB, contexto de 4K, prompt cache desactivado, temperatura 0, maximo 256 tokens nuevos y tres prompts cortos de texto (sin vision):

| Metrica | Valor |
|---|---|
| TTFT medio | 1,15 s |
| Decodificacion | 25,8 tok/s |
| Tiempo total medio | 10,26 s |
| Contexto | 4.096 tokens |
| Hardware | Apple Silicon, 36 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que la metrica de prefill es ruidosa por estar limitada por E/S en prompts cortos y que la prueba no constituye una suite.

## Requisitos de hardware

- VRAM/RAM estimada antes de contexto: aproximadamente 2,8 GiB (1,97 GiB de pesos residentes + 0,82 GiB de cache de 16 slots de expertos + scratch).
- Espacio en disco: 29,95 GB para el directorio `.finch` completo mas el manifiesto y el recibo local.
- Cabe en Apple Silicon de 16 GB segun el autor, gracias al streaming de expertos y fragmentos PLE desde disco.
- GPU recomendadas: no disponible; el benchmark publicado es exclusivamente en Apple Silicon. No hay datos para A100, H100 ni RTX 4090.
- Opciones de despliegue: aplicacion y CLI de FinchMoE (unico cliente que entiende el formato). `transformers`, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio.
- Latencia y throughput: TTFT 1,15 s y 25,8 tok/s en el hardware de referencia; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-finch-3bit-vision (este) | 35B totales / ~3B activos | 1.048.576 | Expertos 3 bits, residentes int4/int8 | Apache-2.0 | `.finch` | FinchMoE |
| Qwen4-35B-A3B (hermano 4 bits de Finch) | 35B totales / ~3B activos | 1.048.576 | Expertos 4 bits | Apache-2.0 | `.finch` | FinchMoE |
| Qwen/Qwen4-35B-A3B (upstream BF16) | 35B totales / ~3B activos | 1.048.576 | BF16 | Apache-2.0 | safetensors | Transformers y ecosistema estandar |

El hermano de 4 bits es la opcion de calidad segun el autor, con un coste de aproximadamente 4 GB adicionales en disco. El checkpoint upstream BF16 es la referencia de calidad pero no cabe en equipos de 16 GB. No se dispone de datos de rendimiento comparativo entre las tres variantes.

## Limitaciones y advertencias

- La cuantizacion a 3 bits de los expertos enrutados mostro mayor sensibilidad que la variante de 4 bits en una muestra pequena: un fallo aritmetico en un problema verbal y un helper no utilizado en codigo generado.
- El benchmark publicado es un smoke test de tres prompts cortos, sin vision y con prompt cache desactivado; no debe extrapolarse a cargas de produccion.
- El formato `.finch` es propietario del motor FinchMoE: no es cargable por `transformers`, vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y crea dependencia de un unico runtime.
- El rendimiento depende fuertemente del almacenamiento: expertos y fragmentos PLE se transmiten desde disco, por lo que un SSD lento degradara la latencia de forma notable.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de modelos generativos sin evaluacion publicada.
- El uso comercial esta permitido por la licencia Apache-2.0 heredada, pero conviene verificar el fichero `LICENSE` del repositorio antes de desplegar.
- El repositorio no incluye `verified-install.json`: el instalador debe generar su propio recibo tras verificar cada fichero contra `manifest.json`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haihengh/Qwen4-35B-A3B-finch-3bit-vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del snapshot BF16: `849378c8db0d4537b7c6731738147378729d8920`
