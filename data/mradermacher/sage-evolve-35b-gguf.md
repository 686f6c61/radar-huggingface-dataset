# mradermacher/Sage-Evolve-35B-GGUF

## Resumen

Sage-Evolve-35B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por InternLM, distribuido originalmente bajo el identificador `internlm/Sage-Evolve-35B`. La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por mradermacher, un colaborador habitual de la comunidad que publica versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo esta etiquetado como orientado a self-improvement y post-training, lo que sugiere un enfasis en procesos de refinamiento iterativo tras el entrenamiento base.

El modelo cuenta con 35.505.251.456 parametros totales segun los pesos en safetensors, y su arquitectura MoE implica que solo una fraccion de esos parametros se activa por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. Soporta contextos largos (long-context) e idiomas ingles y chino, y se distribuye bajo licencia MIT, lo que facilita su adopcion tanto en investigacion como en productos comerciales.

La relevancia de esta ficha concreta radica en que ofrece el modelo en formato GGUF con un abanico amplio de cuantizaciones (desde Q2_K hasta Q8_0, ademas de variantes IQ y un proyector multimodal mmproj), lo que permite desplegarlo en hardware de consumo y en entornos con recursos limitados sin necesidad de GPUs de datacenter. El repositorio acumula mas de 3000 descargas, lo que indica interes practico en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts, segun las etiquetas de la model card (`mixture-of-experts`). Con 35.500 millones de parametros totales, la naturaleza MoE implica que en cada paso de inferencia solo se activa un subconjunto de expertos, aunque el numero exacto de parametros activos no se especifica en la informacion disponible. El modelo esta marcado como `long-context`, lo que indica capacidad de manejar secuencias extensas, si bien la longitud exacta de ventana no se detalla.

Las etiquetas `self-improvement` y `post-training` sugieren que el entrenamiento incluyo fases de refinamiento posteriores al preentrenamiento base, posiblemente con tecnicas de auto-mejora o ajuste fino sobre datos generados o curados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso y capacidad de auto-mejora (etiqueta `self-improvement`).
- Procesamiento de contextos largos (etiqueta `long-context`).
- Soporte multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica capacidad de procesar entradas visuales junto con texto.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- Formato conversacional (`conversational`), adecuado para dialogos multi-turno.
- No se documenta explicitamente soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles y chino: el modelo puede gestionar conversaciones multi-turno gracias a su formato conversacional y su capacidad de contexto largo, adecuado para historiales de chat extensos.
- Procesamiento de documentos largos: la etiqueta `long-context` permite resumir o extraer informacion de contratos, informes o articulos extensos sin truncar el contenido.
- Analisis de imagenes con texto (OCR, descripcion de figuras): los ficheros `mmproj` habilitan el procesamiento multimodal, util para digitalizar documentos escaneados o describir capturas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (21,8 GB) y Q5_K_M (25,5 GB) permiten ejecutar el modelo en GPUs de gama alta para consumidores o en configuraciones multi-GPU modestas.
- Prototipado rapido en investigacion: la licencia MIT y el formato GGUF facilitan experimentar con el modelo en entornos locales sin restricciones comerciales.
- Generacion de contenido bilingue: util para equipos que trabajan con documentacion o comunicacion en ingles y chino, con un unico modelo.
- Servicios de inferencia con endpoints: la compatibilidad con endpoints permite integrarlo en plataformas de serving existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF):
  - Q2_K: ~13,4 GB
  - Q3_K_S: ~15,7 GB
  - Q4_K_S: ~20,5 GB
  - Q4_K_M: ~21,8 GB
  - Q5_K_M: ~25,5 GB
  - Q6_K: ~29,3 GB
  - Q8_0: ~37,9 GB
  - Proyector multimodal mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16), adicional
- GPU recomendadas: para Q4_K_M se necesita al menos 24 GB de VRAM (RTX 3090, RTX 4090, A10G); para Q8_0 se recomienda A100 40 GB o H100. Para cuantizaciones bajas (Q2_K, Q3_K) podria caber en GPUs de 16 GB con offloading parcial.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con cuantizaciones Q2_K/Q3_K y posible offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. La model card menciona `endpoints_compatible` para servicios de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sage-Evolve-35B (esta ficha) | 35,5B (MoE) | no disponible (long-context) | MIT | GGUF, safetensors | Bilingue en/zh, multimodal via mmproj |
| Modelos MoE de ~30-40B de la misma familia InternLM | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la informacion proporcionada |
| Alternativas densas de ~30-35B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos concretos. Se recomienda consultar la model card del modelo base (`internlm/Sage-Evolve-35B`) para obtener datos comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ingles y chino, puede presentar sesgos culturales y linguisticos propios de esos corpus.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado y deberia evaluarse antes de usarlo en produccion.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base original por si hubiera condiciones adicionales no reflejadas en esta ficha.
- Caveats para produccion: las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; la model card recomienda Q4_K_S, Q4_K_M y Q8_0 como opciones de buena relacion calidad/velocidad. El proyector multimodal debe descargarse por separado. No se especifican parametros activos ni longitud de contexto exacta, lo que dificulta el dimensionamiento preciso de infraestructura.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-Evolve-35B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Sage-Evolve-35B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Sage-Evolve-35B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
