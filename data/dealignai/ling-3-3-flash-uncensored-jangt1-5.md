# dealignai/Ling-3.3-flash-UNCENSORED-JANGT1.5

## Resumen

Ling-3.3-flash-UNCENSORED-JANGT1.5 es una cuantizacion de nivel de pesos del modelo multimodal inclusionAI/Ling-3.3-flash (561,1B parametros totales, 25B activos), publicada por dealignai con la libreria MLX y orientada a Macs Apple Silicon de 128 GB y a GPU CUDA de un solo dispositivo. El modelo base pertenece a la familia Ling desarrollada por inclusionAI y emplea la arquitectura BailingMoeV3VLForConditionalGeneration, con 72 capas (63 de atencion linear KDA y 9 de atencion completa MLA CSA), 4 capas densas y 68 capas MoE con 512 expertos enrutados (top-8 mas 1 experto compartido). Soporta vision-lenguaje nativo, contexto declarado de 1M tokens y razonamiento y tool calling.

El problema que resuelve es el de hacer ejecutable un modelo MoE de 561B en hardware de consumo y en GPU unica de gama alta: la cuantizacion JANGT1.5 aplica una tasa efectiva de 1,497 bits por peso, con una huella residente de 98,27 GiB (99,80 GiB incluyendo el sidecar DSpark de 1,46 GiB), lo que supone una compresion de 5,7x frente a los 561 GB en FP8. La distribucion de precision es selectiva: 8 bits para atencion, indexers, capas densas, expertos compartidos, embeddings y lm_head; 6 bits para el codificador de vision; BF16 sin perdida para las 9 proyecciones kv_b_proj CSA de la atencion MLA; y una trellis Viterbi de pesos {1.0, 1.5, 2.0, 2.5} bpw en los expertos enrutados.

Es relevante ahora porque combina una ventana de contexto extendida, capacidades multimodales y agenticas, y un formato especifico para Apple Silicon (MLX, con alineacion de pagina APFS de 16 KiB) en un rango de memoria que cabe en un Mac de 128 GB. La variante "UNCENSORED" indica una modificacion directa de pesos que elimina los filtros de rechazo del modelo base, algo que condiciona de forma importante su evaluacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration (MoE con atencion hibrida KDA linear + CSA MLA) |
| Parametros totales | 561,1B (modelo base inclusionAI/Ling-3.3-flash) |
| Parametros activos | 25B |
| Longitud de contexto | 1M tokens (declarado) |
| Tipos de cuantizacion | JANGT1.5: 1,497 bpw efectivos; 8-bit MLX affine (gs=64) para atencion/indexers/densas/compartidos/embeddings/lm_head; 6-bit affine para vision; BF16 para 9 proyecciones kv_b_proj CSA, routers de frontera y normas; trellis Viterbi {1.0, 1.5, 2.0, 2.5} bpw en expertos enrutados |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | DealignAI Community Model License v0.3 (LICENSE, ungated) mas licencia MIT del upstream (LICENSE.upstream) |
| Formato de pesos | safetensors en 21 shards alineados a pagina APFS de 16 KiB; libreria MLX; sidecar DSpark JANGT-1.0 |

Datos adicionales: tamano del repositorio 107,2 GB; huella residente 98,27 GiB; pipeline image-text-to-text; el recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 72 capas: 4 capas densas (L0-L3) y 68 capas MoE con 512 expertos enrutados, enrutamiento top-8 y un experto compartido por capa. La atencion no es homogenea: 63 capas usan atencion linear KDA y 9 capas usan atencion completa MLA con proyeccion CSA, lo que permite mantener el coste de atencion acotado en contextos muy largos. Ademas del modelo de lenguaje, el paquete incluye un codificador de vision y un aligner, con soporte declarado de texto, imagen y video. El repositorio incorpora tambien el sidecar inclusionAI/Ling-3.3-flash-dspark en formato JANGT-1.0 (1,46 GiB), descrito como un "DSpark Tap Layer".

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible. Si se documenta el proceso de calibracion de la cuantizacion: se usaron estadisticas exactas por experto (Hessian completo H_gu y H_dn) sobre un corpus multidisciplinar de 2,71M tokens y 80 imagenes, que cubre ingenieria de software poliglota, ingenieria inversa, ciberseguridad, flujos de terminal y agenticos, documentos de contexto largo, matematicas y razonamiento (con las etiquetas think activadas y desactivadas) y entradas de vision-lenguaje. La evaluacion se hizo sobre 69.342 tokens disjuntos frente a la referencia FP8 de plena precision.

## Capacidades

- Generacion de texto multimodal: entrada de imagen (y video segun la model card) y texto, con salida conversacional en formato image-text-to-text.
- Razonamiento explicito: modo de pensamiento con etiquetas think activable y desactivable.
- Tool calling: soporte nativo de llamada a funciones y herramientas con llamada `ling3` de inclusionAI.
- Flujos agenticos: orientado a casos multi-paso, incluidos entornos de terminal y pipelines de automatizacion.
- Contexto largo: ventana declarada de 1M tokens.
- Codigo: datos de calibracion y evaluacion especificos de ingenieria de software poliglota, ciberseguridad e ingenieria inversa.
- Multilingue: ingles y chino, con dominio declarado en esta nota de evaluacion.
- Ejecucion en Apple Silicon (MLX) y, segun el autor, en CUDA mediante los runtimes TREX, janght-cuda y vMLX.
- Variante "UNCENSORED": modificacion de pesos orientada a suprimir las negativas del modelo base a ciertas peticiones.

## Casos de uso

- Asistencia de programacion y revision de codigo en local: con 25B parametros activos y soporte de tool calling, puede integrarse en un editor o en un agente de terminal que ejecute comandos y lea resultados; los datos de calibracion muestran una divergencia KL de 0,2105 en tareas de software, la mejor de todas las categorias evaluadas.
- Agentes de automatizacion sobre terminal y sistemas: las conversaciones de tipo terminal y agentico son el segundo bloque de calibracion (10.608 tokens, KL 0,3713), por lo que es adecuado para automatizar tareas de shell con verificacion en varios pasos.
- Analisis de documentos largos en local: la ventana de 1M tokens permite procesar repositorios, contratos o expedientes completos sin troceado agresivo, siempre que se disponga de memoria para la cache KV.
- Analisis de imagenes con contexto textual masivo: el codificador de vision combinado con 1M de contexto sirve para extraer informacion de capturas de pantalla, diagramas o documentacion escaneada y cruzarla con texto largo en una misma conversacion.
- Asistencia de ingenieria inversa y ciberseguridad: el autor calibra y evalua expresamente estos dominios (2.271 tokens en ciberseguridad con KL 0,2999 y 2.515 en ingenieria inversa con KL 0,3731); util para explicar trazas, desensamblados o salidas de herramientas de analisis.
- Investigacion en razonamiento y modelos sin filtros: laboratorios que necesitan un modelo MoE grande en un unico equipo para experimentos de razonamiento con las etiquetas think activadas, y para estudiar el efecto del "uncensoring" sobre el comportamiento del modelo.
- Asistencia bilingue ingles-chino: soporte nativo de ambos idiomas para traduccion y atencion al cliente en esas dos lenguas.
- Evaluacion de cuantizacion: el paquete es un objeto de estudio util para comparar un MoE de 561B cuantizado a 1,497 bpw frente a la referencia FP8 con metricas de KL y acuerdo top-1/top-5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor unicamente publica metricas de fidelidad de la cuantizacion frente a la referencia FP8 sobre 69.342 tokens disjuntos:

| Dominio | Tokens | KL Divergence | Top-1 | Top-5 | PPL Ratio |
|---|---:|---:|---:|---:|---:|
| Codigo (SWE poliglota) | 7.145 | 0,2105 | 87,57% | 97,47% | 1,0337 |
| Terminal / agentico | 10.608 | 0,3713 | 83,65% | 96,15% | 1,0793 |
| Ciberseguridad | 2.271 | 0,2999 | 83,31% | 97,09% | 1,0538 |
| Ingenieria inversa | 2.515 | 0,3731 | 80,40% | 95,79% | 1,0707 |
| Razonamiento (think) | 9.507 | 0,4339 | 76,98% | 95,45% | 1,1694 |
| Conocimiento general | 4.665 | 0,5547 | 78,37% | 93,68% | 1,5434 |
| Bilingue EN / ZH | 3.278 | 0,4688 / 0,6759 | 75,39% / 64,50% | 95,30% / 88,40% | 1,1414 / 1,2410 |
| Think ON / OFF | 35.575 / 33.767 | 0,6319 / 0,7315 | 75,46% / 72,39% | 92,22% / 90,42% | 1,1696 / 1,0643 |
| Global (69.342 tok) | 69.342 | 0,6804 | 73,97% | 91,34% | 1,1171 |

Estas cifras miden degradacion respecto a FP8, no calidad absoluta del modelo; no permiten comparar con otros modelos.

## Requisitos de hardware

- VRAM / memoria unificada: la version JANGT1.5 ocupa 98,27 GiB residentes (99,80 GiB con el sidecar DSpark de 1,46 GiB). En un Mac de 128 GB quedan alrededor de 30 GB para sistema operativo y cache KV.
- Mac Apple Silicon: objetivo principal, equipos de 128 GB de memoria unificada mediante MLX. Existe una version alternativa para Mac de 256 GB (JANGHT3.0, 198,11 GiB residentes, 3,016 bpw).
- CUDA: el autor indica GPU unica de 128-141+ GB, como H200, B200, B300 o pareja de RTX PRO 6000. Existe tambien una variante NVFP4 mas MXFP8 selectivo para Blackwell (lyber-ai), con acceso manual.
- GPU de consumo: el modelo no cabe en una RTX 4090 (24 GB) ni en GPU de gama de consumo individual; en Mac se requiere la configuracion de 128 GB.
- Opciones de despliegue: MLX (libreria indicada en el repo), TREX (verificado en CUDA y Apple Silicon Metal), runtimes janght-cuda y vMLX (soporte anunciado en 24 h), y el formato de otro paquete del mismo tipo (NVFP4) para Blackwell.
- Latencia y throughput: no disponible. Con 25B parametros activos y 98 GiB residentes, el rendimiento estara dominado por el ancho de banda de memoria, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Ling-3.3-flash-UNCENSORED-JANGT1.5 (este) | 561,1B totales / 25B activos | 1M | MLX, 1,497 bpw, 98,27 GiB | DealignAI Community v0.3 + MIT upstream | Ungated |
| Ling-3.3-flash-UNCENSORED-JANGHT3.0 | 561,1B / 25B activos | 1M | MLX, 3,016 bpw, 198,11 GiB | DealignAI Community | Ungated |
| Ling-3.3-flash-UNCENSORED-NVFP4 | 561,1B / 25B activos | 1M | NVFP4 + MXFP8 selectivo | No disponible | Manual gated |
| inclusionAI/Ling-3.3-flash (base) | 561,1B / 25B activos | 1M | Pesos originales | MIT (upstream) | No disponible |

No se dispone de datos de rendimiento comparado entre ellos, solo de la ocupacion de memoria. No hay informacion en la fuente sobre modelos externos de la misma categoria.

## Limitaciones y advertencias

- Alucinacion: se trata de una cuantizacion a 1,497 bpw; el acuerdo top-1 global frente a FP8 es del 73,97% y el peor dominio es conocimiento general (PPL ratio 1,5434, top-1 78,37%), lo que anticipa una degradacion notable en tareas de memoria factual y conocimiento abierto.
- Razonamiento y chino: los dominios con mayor deriva son razonamiento (KL 0,4339) y chino (KL 0,6759, top-1 64,50%). Para uso en chino o en cadenas de razonamiento largas conviene validar la calidad frente a la version de mayor precision (JANGHT3.0) o al base.
- Variante UNCENSORED: la eliminacion de filtros de rechazo conlleva que el modelo pueda producir contenido danino, ilegal o inseguro. Requiere filtrado y politicas de uso propias si se despliega en produccion o de cara al publico.
- Licencia: DealignAI Community v0.3, distinta de la MIT del modelo base; hay que revisar el archivo LICENSE antes de uso comercial. El autor pide ademas citar a DealignAI y enlazar el repositorio en cualquier uso, cuantizacion, fine-tuning, benchmark o derivado.
- Idiomas: solo ingles y chino declarados; no se documenta castellano.
- Soporte de runtimes: el autor indica que janght-cuda y vMLX para la arquitectura bailing_moe_v3_vl llegarian en 24 h; solo TREX esta verificado en el momento de publicacion. Otros motores (vLLM, llama.cpp, Ollama, TGI) no aparecen como compatibles.
- Codigo personalizado: el repositorio incluye codigo propio (custom_code) con la implementacion de la arquitectura y la cuantizacion JANGT; hay que ejecutarlo con confianza cero y revisarlo antes de desplegarlo.
- Contexto de 1M: es una cifra declarada por el autor; la cache KV de un contexto tan largo puede superar el margen de memoria de 30 GB en Mac de 128 GB, por lo que el contexto maximo real dependera del hardware.
- Parametros no verificados: el recuento de parametros no esta validado y no debe usarse para deducir tamano de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Ling-3.3-flash-UNCENSORED-JANGT1.5
- Repositorio HF (JANGHT3.0, Mac 256 GB): https://huggingface.co/dealignai/Ling-3.3-flash-UNCENSORED-JANGHT3.0
- Repositorio HF (NVFP4, Blackwell): https://huggingface.co/lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Sidecar DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Perfil de autor: https://huggingface.co/dealignai
- Web: https://dealign.ai
- X: https://x.com/dealignai
- Revision semanal del blog: https://www.simplyrecipes.com/recipes/pecan_pie/ (no guarda relacion con el modelo; aparece en la busqueda web y se incluye por completitud)
