# moranyanuka/phonological-interference-subspaces

## Resumen

`moranyanuka/phonological-interference-subspaces` es un repositorio de artefactos de interpretabilidad para modelos de reconocimiento fonetico multilingue, publicado junto al paper "Phonological Interference in Multilingual Speech Models" (arXiv:2610.11275) por Moran Yanuka, Raja Giryes y Morris Alper. No es un modelo generativo en si: contiene sondas logisticas por capa y subespacios de idioma por bloque, ajustados sobre frames de IPAPack++ en 16 idiomas, para cuatro arquitecturas de reconocimiento fonetico (POWSM, PhoneticXeus, el encoder de Whisper large-v3 y un adaptador CosyVoice3 con LoRA).

El problema que aborda es la interferencia fonologica en modelos de habla multilingues: cuando un modelo procesa una grabacion en un idioma distinto al dominante en su representacion interna, la decodificacion se degrada. La tecnica propuesta, Windowed Language Estimation (WLE), estima el idioma a nivel de ventana leyendo los estados ocultos de ciertos bloques a rango 15 y aplica una proyeccion de blanqueado para suprimir las direcciones de interferencia.

Es relevante ahora porque ofrece, por primera vez de forma publica, un conjunto reproducible de subespacios y sondas lineales reutilizables para auditar y corregir modelos de reconocimiento fonetico, con codigo de entrenamiento y evaluacion asociado. El repositorio ocupa 1,5 GB y su licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad (sondas logisticas y subespacios lineales) sobre modelos de habla: POWSM, PhoneticXeus, encoder de Whisper large-v3 y adaptador CosyVoice3 LoRA |
| Parametros totales | No disponible (el repositorio no contiene pesos de modelo base, solo bases y sondas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefactos en safetensors, sin cuantizacion documentada) |
| Idiomas soportados | 16 idiomas en las bases: ingles, frances, aleman, griego, hindi, hungaro, italiano, georgiano, kinyarwanda, coreano, polaco, espanol, tailandes, turco, vietnamita y zulues |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (bases por bloque y sondas por capa) y JSON con metadatos |

## Arquitectura y entrenamiento

Cada modelo cubierto dispone de dos tipos de artefactos. Por un lado, las bases de subespacio (`whitened_L<block>.safetensors`), que almacenan la matriz de covarianza intra-idioma del bloque `Sigma_w` (con ridge de `1e-3 · tr(Sigma_w)/D`), las direcciones principales `V` de los 16 centroides de idioma en el espacio blanqueado, y las proyecciones `A = Sigma^{1/2} V` y `B = Sigma^{-1/2} V`, de modo que las coordenadas de un estado oculto `h` son `B^T h`. Se guardan tambien las versiones `raw_L<block>.safetensors` con los centroides brutos y su SVD, y variantes `whitened-<subset>` para ablaciones de WLE. Por otro lado, las sondas logisticas (`probes/<model>/<arm>/L<layer>.safetensors`) guardan `W`, `b`, `mean` y `scale` por capa; el brazo `main` se ajusta sobre todos los corpus y los brazos `loco_<corpus>` dejan un corpus fuera.

El ajuste se realizo sobre frames de IPAPack++, un corpus fonetico de reconocimiento de telefonos en 16 idiomas. WLE lee bloques concretos segun el modelo: bloques 6-8 en POWSM, 14-18 en PhoneticXeus y 21-31 en Whisper large-v3, siempre a rango 15. Las revisiones exactas de los modelos base son `espnet/powsm` en `21ffa41`, `changelinglab/PhoneticXeus` en `8d83dee`, `openai-whisper` en el commit `8609812` y el adaptador `moranyanuka/cv3-panphon-lora`. El paquete Python `phonint` expone las funciones `audio`, `subspace` y `wle`, y el script `scripts/fetch_release.py` descarga y descomprime los archivos tar.

## Capacidades

- Estimacion de idioma a nivel de ventana (WLE) sobre estados ocultos de modelos de reconocimiento fonetico, a partir de los subespacios por bloque del repositorio.
- Supresion de interferencia fonologica entre idiomas mediante proyeccion sobre las direcciones de idioma blanqueadas.
- Sondeo lineal por capa de la informacion de idioma presente en las representaciones internas.
- Evaluacion de robustez multilingue en cuatro familias de modelos: POWSM, PhoneticXeus, encoder de Whisper large-v3 y CosyVoice3 con adaptador LoRA.
- Ablaciones controladas por subconjuntos de idiomas y por corpus (esquema leave-one-corpus-out).
- No incluye generacion de texto, tool calling, capacidades de agentes ni vision: es material de analisis e interpretabilidad.

## Casos de uso

- Auditoria de modelos de reconocimiento fonetico multilingue: cargar las sondas por capa y medir en que capas se linealiza la informacion de idioma antes de desplegar un modelo ASR o de reconocimiento fonetico en produccion.
- Correccion de interferencia en grabaciones con cambio de codigo: aplicar WLE durante la transcripcion con `phonint` para suprimir las direcciones de idioma dominante y reducir errores sobre el idioma secundario.
- Investigacion en interpretabilidad: usar las bases blanqueadas y los centroides crudos para comparar la geometria de los subespacios de idioma entre POWSM, PhoneticXeus y Whisper large-v3.
- Desarrollo de adaptadores LoRA para sintesis con control fonetico: el adaptador `moranyanuka/cv3-panphon-lora` y sus sondas permiten verificar si el adaptador conserva la separacion por idioma en el espacio latente.
- Construccion de clasificadores ligeros de idioma: las sondas logisticas `W`, `b` con normalizacion `mean`/`scale` sirven como cabezales de bajo coste sobre representaciones congeladas.
- Analisis de sesgos y degradacion en corpus de bajos recursos: las ablaciones `loco_<corpus>` y `whitened-<subset>` permiten medir cuanto aporta cada corpus o idioma al rendimiento de WLE.
- Reproduccion de experimentos del paper: el paquete `phonint` y el script `fetch_release.py` reproducen la evaluacion de los bloques y rangos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio en si ocupa 1,5 GB en disco y no requiere GPU para su almacenamiento o inspeccion de safetensors.
- Para ejecutar WLE se necesita cargar el modelo base correspondiente: Whisper large-v3 (aproximadamente 1,5-3 GB de VRAM segun precision) es el mas pesado de los cuatro; POWSM y PhoneticXeus tienen tamanos no disponibles en la informacion.
- El ejemplo de la model card usa `xeus.load("cuda")`, lo que presupone una GPU con CUDA; una RTX 4090 o superior es suficiente para Whisper large-v3 y, con alta probabilidad, para los modelos foneticos mas pequenos, aunque los requisitos exactos no se documentan.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI: el repositorio se usa via el paquete `phonint` y los modelos de origen.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo generativo comparable con LLM; los modelos base que analiza (POWSM, PhoneticXeus, Whisper large-v3) pertenecen a otra categoria y no se ofrecen datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada de idiomas: WLE solo funciona para los idiomas con los que se ajusto la base. Si ninguno de los idiomas de una grabacion esta en la base, la interferencia se elimina poco o nada. Para otros idiomas hay que ajustar una base nueva con el codigo del repositorio.
- Las bases estan ligadas a revisiones concretas de los modelos base; cambiar de revision o de checkpoint puede invalidar las sondas y subespacios.
- El repositorio no contiene pesos de modelo: sin descargar POWSM, PhoneticXeus, Whisper large-v3 o el adaptador cv3-panphon-lora, los artefactos no son ejecutables.
- No hay datos de benchmarks publicados en la informacion disponible, por lo que no se puede cuantificar la mejora de WLE frente a alternativas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las licencias de los modelos base (Whisper y POWSM/PhoneticXeus tienen terminos propios) antes de integrar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni ejemplos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/moranyanuka/phonological-interference-subspaces
- Paper (arXiv): https://arxiv.org/abs/2610.11275
- Pagina del proyecto: https://moranyanuka.github.io/phonological-interference/
- Codigo: https://github.com/moranyanuka/phonological-interference-code
- Adaptador CosyVoice3: https://huggingface.co/moranyanuka/cv3-panphon-lora
- POWSM: https://huggingface.co/espnet/powsm
- PhoneticXeus: https://huggingface.co/changelinglab/PhoneticXeus
