# gougocoffee/Hy4.1-flash

## Resumen

Hy4.1-flash es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Tencent, publicado en el Hub bajo el identificador gougocoffee/Hy4.1-flash y con licencia Tencent Hy. El modelo acepta entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 1.048.576 tokens (1M). Su relevancia inmediata radica en la combinacion de un backbone de 42 capas con atencion hibrida y un coste de activacion muy bajo: 11.3B parametros activados para texto mas 0.43B para vision, sobre un total de 220.257.630.765 parametros en los metadatos del Hub (155.5B del backbone, 63.5B de tablas de embedding n-gram Engram, 0.43B de ViT y 0.85B del drafter DFly2.1).

La arquitectura combina atencion dispersa (IndexPool) y atencion de ventana deslizante (SWA) en proporcion 1:3, capas MoE con expertos en un espacio latente de dimension reducida (LatentMoE) y un mecanismo de embedding de n-gramas (Engram) recuperado mediante hashes multi-cabeza. Incluye ademas un drafter interno de 5 capas, DFly2.1, para decodificacion especulativa de contexto largo reutilizando la cache KV y los indices dispersos del modelo objetivo.

El repositorio ocupa 440.5 GB y el modelo se distribuye en formato safetensors con integracion en transformers y compatibilidad con endpoints. No consta informacion sobre idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida (dispersa + ventana deslizante), MLA, iHC y vision encoder SigLIP2 |
| Parametros totales | 220.257.630.765 (155.5B backbone + 63.5B Engram + 0.43B ViT + 0.85B DFly2.1) |
| Parametros activos | 11.3B texto + 0.43B vision (16 de 512 expertos enrutados por token, mas 1 experto compartido) |
| Longitud de contexto | 1M (1.048.576 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; existe derivacion GGUF publicada por terceros (AngelSlim/Hy4.1-flash-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 42 capas: 1 densa de feed-forward y 41 MoE, con un tamano oculto de 3.072 y un vocabulario de 120.832 tokens. Las conexiones residuales usan iHC (identity Hyper-Connections) con 4 flujos residuales. La atencion se formula como Multi-head Latent Attention (MLA) con q_lora_rank de 1.024, kv_lora_rank de 512, dimension de cabeza QK de 192 + 64 (no-RoPE + RoPE) y dimension de cabeza V de 256. El patron de capas es 2 x dispersa seguido de 10 x (3 x SWA -> dispersa), lo que da 12 capas dispersas y 30 SWA. Las capas dispersas usan 32 cabezas de atencion, RoPE base 10.000.000 y seleccion de contexto de hasta 2.048 tokens mediante seleccion a nivel de grupo. Las capas SWA usan 64 cabezas, RoPE base 10.000 y una ventana causal de 512 tokens (511 previos mas el actual). La codificacion posicional multimodal es MRoPE intercalado.

Las redes feed-forward combinan una capa densa con tamano intermedio de 13.824 y capas MoE con 512 expertos enrutados y 1 compartido por capa; cada token activa 16 expertos enrutados en un espacio latente de dimension 1.536 (tamano intermedio por experto de 1.536). El mecanismo Engram anade representaciones aprendidas de bigramas y trigramas recuperadas por hashes multi-cabeza en las capas 1, 11, 21 y 31 (indices desde 0): 8 cabezas por orden de n-grama, vocabulario de hash de 10.3M por cabeza, dimension de embedding de 768 por orden (8 cabezas x 96) y 63.4B parametros en tablas de embedding.

El codificador visual tiene 27 capas, tamano oculto 1.152, tamano intermedio 4.304, 16 cabezas de atencion, parches de 16 x 16, embedding posicional de 128 x 128 y fusion de caracteristicas visuales 2 x 2; se conecta al backbone mediante un proyector MLP. El drafter DFly2.1 tiene 5 capas y 0.85B parametros. La model card menciona una evaluacion de bits-per-byte en tareas internas de codigo y agentes, asi como mejoras en trabajo de conocimiento cotidiano, desarrollo frontend y computer use, pero no se detallan datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplico RLHF o DPO. En la informacion proporcionada no consta la descripcion del pipeline de entrenamiento.

## Capacidades

- Generacion de texto con soporte multimodal: acepta texto e imagen como entrada y produce texto (pipeline image-text-to-text).
- Razonamiento y tareas de conocimiento cotidiano, segun las mejoras declaradas en la model card.
- Desarrollo frontend: la documentacion del autor declara mejoras especificas en este ambito.
- Computer use: la documentacion del autor declara mejoras en uso de ordenador.
- Codigo y tareas de tipo agente: la validacion de preentrenamiento se evalua sobre conjuntos internos de codigo y agentes (metricas BPB).
- Ventana de contexto extensa de hasta 1.048.576 tokens, habilitada por atencion dispersa y SWA.
- Decodificacion especulativa interna mediante DFly2.1, con reutilizacion de cache KV e indices dispersos del modelo objetivo.
- Compatibilidad con API compatible con OpenAI y con endpoints del Hub.
- Tool calling, function calling, modo thinking y otros idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo admite texto e imagen con contexto de hasta 1M tokens, por lo que puede procesar contratos, informes o manuales extensos junto con capturas, diagramas o figuras en una sola pasada sin troceado agresivo.
- Desarrollo frontend asistido: la model card declara mejoras especificas en desarrollo frontend; puede usarse para generar y revisar componentes, interpretar capturas de interfaz y proponer cambios de marcado o estilos en flujos iterativos.
- Automatizacion de computer use: al aceptar imagenes de pantalla como entrada y texto como salida, encaja en agentes que interpretan el estado de una interfaz y proponen la siguiente accion, con el drafter DFly2.1 reduciendo el coste de generacion en contexto largo.
- Pipelines de codigo y agentes: la validacion interna de BPB sobre codigo y agentes indica que el modelo esta orientado a tareas de programacion; puede integrarse en revisiones automatizadas o generacion de parches dentro de un pipeline de CI, siempre que la licencia lo permita.
- Atencion al cliente multimodal: conversaciones multi-turno donde el usuario adjunta imagenes (facturas, capturas de error) y el modelo responde con contexto largo sostenido gracias a la ventana de 1M tokens.
- Extraccion estructurada de informacion: procesamiento de lotes de documentos escaneados o capturas con salida en texto estructurado, aprovechando la entrada image-text-to-text y la ventana extensa para mantener coherencia entre paginas.
- Despliegue como endpoint compatible con OpenAI: la etiqueta endpoints_compatible y la seccion de API compatible con OpenAI de la model card permiten sustituir llamadas a otros proveedores manteniendo el formato de peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia una grafica de bits-per-byte (BPB) en validacion interna de codigo y agentes, sin valores numericos en el texto proporcionado, y no incluye resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el repositorio ocupa 440.5 GB en safetensors, lo que corresponde a pesos en precision alta; con cuantizacion a 8 bits el peso rondaria unos 220 GB y a 4 bits unos 110 GB, sin contar cache KV ni el drafter (estimaciones derivadas del tamano, no publicadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos, el despliegue en precision completa exige nodos multi-GPU; no consta una recomendacion oficial de modelo de GPU (A100, H100, RTX 4090 u otras).
- Cabe en GPU consumer: no disponible. El tamano del repositorio (440.5 GB) hace inviable la carga en precision completa en una GPU consumer; la model card enlaza una derivacion GGUF de terceros (AngelSlim/Hy4.1-flash-GGUF) que podria permitir cuantizaciones menores, aunque no se detallan requisitos.
- Opciones de despliegue: transformers, API compatible con OpenAI, vLLM, SGLang, DFly2.1 para decodificacion especulativa y cuantizacion; la model card incluye secciones de despliegue para vLLM y SGLang, y enlaces a GGUF.
- Latencia y throughput: no disponible. La model card describe DFly2.1 como un mecanismo de decodificacion especulativa de coste bajo y constante para contexto largo, pero no se aportan cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash | 220.257.630.765 (incluye 63.5B Engram) | 11.3B texto + 0.43B vision | 1M tokens | tencent-hy-license | Hugging Face, ModelScope, AtomGit, GitHub |
| Hy4 (version anterior citada en la model card) | No disponible | No disponible | No disponible | tencent-hy-license (presumible, no confirmado) | No disponible en la informacion |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona Hy4 como generacion anterior y detalla tres cambios arquitectonicos de Hy4.1 Flash frente a el (atencion hibrida, LatentMoE y Engram), pero no incluye parametros, contexto ni rendimiento de Hy4. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos evaluados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion en la informacion disponible; al ser un modelo generativo de uso general, debe validarse la salida en dominios sensibles.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible en el Hub (campo de idiomas vacio), por lo que no se puede confirmar cobertura multilingue. La ventana de 1M tokens existe, pero la atencion dispersa selecciona hasta 2.048 tokens por capa y la SWA usa 512 tokens, de modo que la recuperacion de informacion lejana depende del mecanismo de seleccion y no de atencion densa completa.
- Restricciones de licencia: la licencia es tencent-hy-license (license: other), con enlace al fichero LICENSE del repositorio oficial de Tencent. No se detallan en la informacion proporcionada las condiciones de uso comercial, atribucion ni restricciones por territorio; es necesario revisar el texto de la licencia antes de un despliegue en produccion.
- Repositorio no oficial: el identificador gougocoffee/Hy4.1-flash figura como una copia del modelo de Tencent (la model card y los enlaces apuntan a huggingface.co/tencent/Hy4.1-flash). Registra 0 descargas y 0 likes en el momento de la consulta. Para produccion conviene verificar la procedencia y la integridad de los pesos frente al repositorio oficial.
- Datos de entrenamiento ausentes: no se documenta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, lo que limita la evaluacion de riesgos de contaminacion y de comportamiento.
- Requisitos de hardware muy elevados: 440.5 GB de repositorio implican infraestructura multi-GPU; no hay guia oficial de cuantizacion ni de memoria necesaria en la informacion disponible.
- Etiquetas think: no se mencionan en la informacion proporcionada, por lo que no consta un modo de razonamiento explicito.

## Enlaces

- Hugging Face (copia consultada): https://huggingface.co/gougocoffee/Hy4.1-flash
- Hugging Face (repositorio oficial enlazado en la model card): https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- GGUF (terceros): https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- README en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
