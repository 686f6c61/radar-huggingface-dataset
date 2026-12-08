# CanadaApollo6/ERNIE-5.5-Flash-Preview-M3TiS-v2

## Resumen

ERNIE-5.5-Flash-Preview es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Baidu, con 280.000 millones de parametros totales y aproximadamente 14.000 millones activos por token. Esta ficha concreta, publicada por el usuario CanadaApollo6 bajo el identificador `ERNIE-5.5-Flash-Preview-M3TiS-v2`, no es un modelo nuevo ni un reentrenamiento: es un paquete de distribucion optimizado para el motor de inferencia M3TiS, pensado para ejecutar el modelo original en una unica GPU de consumo NVIDIA RTX 3090 con 24 GiB de VRAM.

El paquete conserva los pesos upstream de Baidu sin recuantizar y los reorganiza en tres artefactos: un fichero `experts.m3tis` de 143,44 GiB con los 69.120 expertos enrutados en formato MXFP4 nativo, tres ficheros safetensors con 11,05 GiB de pesos densos en FP8, BF16 y FP32, y un fichero FlashIndexer de 3 MiB con las compuertas de atencion dispersa. La innovacion del bundle es el streaming de expertos desde VRAM, RAM fijada y NVMe mediante `O_DIRECT` e `io_uring`, lo que evita cargar los 144 GiB de expertos en memoria de una vez.

La relevancia de esta publicacion es practica: demuestra que un MoE de 280.000 millones de parametros puede servirse en hardware de gama alta de consumo si se separa el estado denso (que permanece residente en VRAM) del estado disperso (que se pagina desde disco). El repositorio tiene 165,9 GB, cero descargas y cero likes en el momento de la consulta, y la fecha de creacion indicada es el 8 de diciembre de 2026. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: 37 capas C128 HCA (atencion comprimida jerarquica) y 6 capas MLA-DSA (atencion dispersa con indexador), 4-stream manifold-constrained hyper-connections, drafter DSpark integrado de 3 capas MoE |
| Parametros totales | 280.000 millones (modelo base); 9.648.948.806 parametros en los tensores safetensors del bundle (pesos densos y no enrutados) |
| Parametros activos | ~14.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (con escalas E8M0), FP8 128x128 blockwise en proyecciones densas, BF16 y FP32 en tensores auxiliares |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 11,05 GiB) + pack propietario `experts.m3tis` (`M3TISPK4`, 143,44 GiB) + `flashindexer/flashindexer.safetensors` (3,00 MiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 43 capas: 1 capa densa inicial y 42 capas MoE enrutadas, cada una con 512 expertos y enrutamiento top-16. La atencion combina dos mecanismos: 37 capas C128 HCA (atencion comprimida jerarquica con latentes de 128 dimensiones) y 6 capas MLA-DSA (atencion latente multi-cabeza con indexador disperso). El bloque de mezcla usa 4-stream manifold-constrained hyper-connections (mHC), una variante de conexiones residuales multi-flujo con restriccion de variedad. Incluye ademas un drafter DSpark de 3 capas MoE para decodificacion especulativa, con capas densas propias y una cabeza de confianza junto a un RNN de Markov.

El bundle M3TiS no modifica pesos ni reentrena nada: los 69.120 expertos enrutados (42 capas MoE principales mas 3 capas DSpark, 512 expertos por capa, proyecciones `w1`, `w3` y `w2`) se copian byte a byte desde el upstream de Baidu en formato MXFP4 con escalas E8M0. Los tensores densos (atencion C128 HCA y MLA-DSA, mezcla mHC, FFN densa de la capa 0, routers, proyecciones latentes `fc1`/`fc2`, expertos compartidos, capas densas DSpark, RNN de Markov, embeddings y LM head) conservan su dtype, forma y bytes originales. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto autoregresiva con modo de decodificacion especulativa nativo mediante el drafter DSpark de 3 capas.
- Razonamiento multi-paso y cadenas de pensamiento, segun la naturaleza del modelo base ERNIE-5.5-Flash.
- Generacion de codigo y matematicas: el modelo base esta orientado a tareas generales de texto, pero no se detallan evaluaciones especificas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la model card del bundle.
- Capacidades de agente: no confirmadas explicitamente.
- Multilingue: no disponible; la model card no enumera idiomas.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es `text-generation`.
- Atencion dispersa con FlashIndexer: permite seleccionar dinamicamente las claves y valores relevantes en las 6 capas MLA-DSA, lo que reduce el coste de atencion en contextos largos.

## Casos de uso

- Inferencia local de un MoE de 280.000 millones en una RTX 3090: el bundle esta disenado para servir el modelo con 24 GiB de VRAM, 64 GiB de RAM y un NVMe, paginando expertos desde disco. Es adecuado para desarrolladores que quieren probar un modelo de escala frontier sin acceso a un clon de GPUs.
- Prototipado de agentes conversacionales multi-turno: el modelo puede gestionar dialogos con contexto largo gracias a las capas de atencion comprimida y dispersa, aunque la longitud exacta de contexto no esta documentada.
- Generacion de codigo en local: el pipeline `text-generation` y la ventana de contexto permiten integrar el modelo en editores o pipelines de CI/CD mediante el servidor local que expone M3TiS en `http://127.0.0.1:8080`.
- Evaluacion de tecnicas de paginacion de expertos: investigadores que estudian el trade-off entre VRAM, RAM y NVMe pueden usar este bundle como banco de pruebas reproducible de streaming de expertos MoE con `O_DIRECT` e `io_uring`.
- Despliegue de bajo coste en una sola maquina: frente a servir el modelo en un nodo multi-GPU, este bundle permite un servidor de inferencia en una workstation con una RTX 3090 y 155 GiB de NVMe libres.
- Experimentacion con decodificacion especulativa: el drafter DSpark integrado permite medir la ganancia de velocidad frente a decodificacion autoregresiva estandar en el mismo hardware.
- Fine-tuning o adaptacion sobre los tensores densos: los 11,05 GiB de pesos no enrutados en safetensors pueden cargarse por separado para experimentos de adaptacion, aunque el modelo completo requiere el pack de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del bundle no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GiB de VRAM en una RTX 3090, de los cuales 8,02 GiB corresponden a proyecciones densas en FP8 nativo y 565 MiB al estado denso del DSpark. El resto de la VRAM se llena con ranuras de expertos MXFP4 (aproximadamente 1.436 a 1.660 ranuras).
- RAM del sistema: 64 GiB recomendados, con un presupuesto de 32 GiB de RAM fijada para aproximadamente 4.884 ranuras de expertos.
- Almacenamiento: 155 GiB de NVMe SSD libres para el bundle completo.
- GPU recomendadas: NVIDIA RTX 3090 (unica GPU objetivo declarada). No se documenta soporte para A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: si, en una RTX 3090 con 24 GiB, siempre que se cumplan los requisitos de RAM y NVMe.
- Opciones de despliegue: motor M3TiS (comandos `metis pull ernie-5.5-flash` y `metis run ernie-5.5-flash`), que expone una API local en `http://127.0.0.1:8080`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El rendimiento dependera del ancho de banda del NVMe y de la tasa de aciertos de la cache de expertos en VRAM y RAM.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Despliegue en consumer |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (M3TiS v2) | 280.000 M | ~14.000 M | no disponible | Apache 2.0 | Si, RTX 3090 con 64 GiB RAM y NVMe |
| DeepSeek-V3 (referencia de MoE similar) | 671.000 M | 37.000 M | no disponible en esta ficha | MIT | No en una sola GPU de consumo |
| Qwen2.5-72B (referencia densa) | 72.000 M | 72.000 M | no disponible en esta ficha | Apache 2.0 | Parcialmente, con cuantizacion agresiva |
| Mixtral 8x7B (referencia MoE pequena) | 46.700 M | 12.900 M | no disponible en esta ficha | Apache 2.0 | Si, con cuantizacion en 24 GiB |

La comparativa se limita a parametros, licencia y viabilidad de despliegue porque la informacion disponible no incluye resultados de benchmarks del modelo base ni de los alternativos. El bundle M3TiS es el unico de la tabla que separa explicitamente expertos en disco para reducir el requisito de VRAM.

## Limitaciones y advertencias

- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- El bundle depende del motor M3TiS, un proyecto de un unico autor (CanadaApollo6) alojado en GitHub; no se documenta soporte para otros motores de inferencia.
- El fichero `experts.m3tis` usa un formato propietario (`M3TISPK4`) que no es safetensors estandar; la portabilidad a otras herramientas esta limitada.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con contexto largo con garantias.
- No se detallan los idiomas soportados ni el comportamiento multilingue.
- No se confirma soporte de tool calling, function calling ni capacidades de agente.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- El rendimiento dependera criticamente de la velocidad del NVMe y del acierto de cache de expertos; una tasa de aciertos baja puede degradar la latencia de forma significativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una preview de Baidu y conviene verificar las condiciones upstream antes de desplegarlo en produccion.
- La fecha de creacion indicada (8 de diciembre de 2026) es posterior a la fecha actual de referencia de esta ficha; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio del bundle: https://huggingface.co/CanadaApollo6/ERNIE-5.5-Flash-Preview-M3TiS-v2
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Revision concreta del modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/tree/32b76b6af10728554292bfc0f53e5dbb827109b4
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
