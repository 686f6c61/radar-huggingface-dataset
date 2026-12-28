# mradermacher/Evaryx-Vortex-Coder-7B-i1-GGUF

## Resumen

Evaryx-Vortex-Coder-7B-i1-GGUF es la version cuantizada con imatrix del modelo Evaryx-Vortex-Coder-7B, un modelo de 7.615.616.512 parametros orientado a programacion, ingenieria de software, function calling y agentes. La cuantizacion la publica mradermacher, que distribuye los pesos en formato GGUF en 25 variantes distintas, desde 2,0 GB (i1-IQ1_S) hasta 6,4 GB (i1-Q6_K), junto con el fichero imatrix de 0,1 GB utilizado para generarlas.

El modelo base lo desarrolla EvaryxTechnologies y esta etiquetado para casos de uso de codigo, full-stack, agentes y compatibilidad con entornos como Cline y Ollama. El repo tiene 89,0 GB, aunque cada fichero GGUF individual ocupa entre 2 y 6,4 GB; las etiquetas del Hub indican que es conversacional y compatible con endpoints.

Es relevante ahora porque permite ejecutar un modelo de codigo de 7,6 B parametros en hardware de consumo con cuantizaciones de 4 a 6 bits, y porque se publico y actualizo en diciembre de 2026, con 5.888 descargas y 2 likes. La licencia es la Evaryx Community License 1.0, una licencia "other" que conviene revisar antes de usos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun etiqueta transformers y formato GGUF) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no aplica / no disponible (no se indica MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (segun la model card); no se detallan otros |
| Licencia | evaryx-community-license-1.0 (licencia "other") |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Evaryx-Vortex-Coder-7B. Las etiquetas del Hub indican que usa la libreria transformers, que es un modelo conversacional y que el autor lo clasifica para codigo, ingenieria de software, function calling, tool use, agentes y desarrollo full-stack. No se especifica si emplea un transformer denso estandar, atencion lineal, decodificacion especulativa ni si es un modelo Mixture of Experts; el numero de parametros activos no se publica.

Tampoco se documentan los datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La informacion disponible se limita a la cuantizacion: mradermacher ha generado las variantes i1 con imatrix (quantize_version 2, output_tensor_quantised 1), y ofrece tambien cuantizaciones estaticas en el repositorio Evaryx-Vortex-Coder-7B-GGUF.

## Capacidades

- Generacion de texto y codigo, con enfoque declarado en programacion e ingenieria de software.
- Function calling y tool use, segun las etiquetas del repositorio.
- Soporte para agentes de IA y flujos de trabajo multi-paso, con etiquetas para Cline.
- Casos de desarrollo full-stack.
- Formato conversacional, con etiqueta conversational.
- Integracion con Ollama y otros runners que consumen GGUF.
- Capacidades multilingues detalladas: no disponibles; la model card solo lista ingles.
- Modos especiales (thinking, vision, audio): no disponibles en la informacion.

## Casos de uso

- Autocompletado de codigo en el IDE: cargar una variante GGUF de 4-5 GB en un portatil con GPU de 8 GB y servirla mediante llama.cpp u Ollama para completar funciones en tiempo real sin salida a la nube.
- Agentes de edicion tipo Cline: el modelo esta etiquetado para Cline y function calling, por lo que puede encadenar edicion de ficheros y ejecucion de comandos en tareas multi-paso.
- Generacion de tests unitarios: usarlo en un pipeline de CI/CD para proponer pruebas a partir de diffs; el tamano de 7,6 B permite ejecutarlo en una unica GPU de gama media.
- Revision de codigo en pull requests: desplegar la cuantizacion i1-Q5_K_M (5,5 GB) en un servidor con una RTX 4090 para analizar cambios y sugerir correcciones.
- Asistente de migracion de codigo legacy: aplicar transformaciones repetitivas de version de framework en lotes, aprovechando el soporte conversacional del modelo.
- Desarrollo full-stack en entornos restringidos: desplegar los pesos en un equipo sin acceso a internet y exponer una API compatible con endpoints.
- Educacion y prototipado: usar las variantes i1-Q2_K (3,1 GB) o i1-IQ3_S (3,6 GB) para pruebas en hardware muy limitado, aceptando una perdida de calidad documentada por el cuantizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el margen de contexto. Variantes de referencia: i1-IQ2_M 2,9 GB, i1-Q3_K_M 3,9 GB, i1-Q4_K_M 4,8 GB, i1-Q5_K_M 5,5 GB, i1-Q6_K 6,4 GB. Hay que anadir entre 0,5 y 2 GB segun longitud de contexto y batch.
- GPU recomendadas: para i1-Q4_K_M o i1-Q5_K_M cabe en RTX 4080, RTX 4090 y RTX 3090 (24 GB) con contexto amplio; en A100, H100 y L40S sobra capacidad y permite lotes mayores.
- Corte en GPU de consumo: cabe en GPUs de 8 GB con cuantizaciones Q2_K, IQ2_M o IQ3_M; en GPUs de 6 GB solo con IQ1/IQ2; las variantes Q5_K_M y Q6_K requieren 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta presente), servidores compatibles con GGUF, y cualquier runtime que soporte ficheros i1 con imatrix. Tambien se puede usar el modelo base sin cuantizar con transformers si el hardware lo permite.
- Latencia y throughput: no disponibles; no se publican mediciones del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evaryx-Vortex-Coder-7B-i1-GGUF | 7,6 B | no disponible | no disponible | Evaryx Community License 1.0 | Hugging Face (GGUF) + versión estatica |
| Evaryx-Vortex-Coder-7B (base) | 7,6 B | no disponible | no disponible | Evaryx Community License 1.0 | Hugging Face |
| Modelos de codigo de ~7 B de otros autores | no comparado aqui | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de contexto configurado para comparar este modelo con alternativas concretas de su categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No hay informacion sobre arquitectura, contexto ni datos de entrenamiento, lo que dificulta evaluar el modelo antes de adoptarlo.
- La licencia Evaryx Community License 1.0 es "other": hay que leer el LICENSE.md del repositorio antes de cualquier uso comercial.
- La model card solo declara ingles; el rendimiento en castellano no esta documentado y es probable que sea inferior al de modelos multilingues.
- Las cuantizaciones por debajo de Q3 pierden calidad de forma apreciable, segun las notas del propio cuantizador (por ejemplo, Q2_K_S "muy baja calidad", IQ1_S "para desesperados").
- Al tratarse de una cuantizacion de un modelo no verificado con benchmarks publicos, el riesgo de alucinacion en codigo y de generar APIs inexistentes no puede acotarse con datos.
- No se documenta el soporte de tool calling en concreto para la version GGUF; conviene validarlo con el prompt template antes de desplegar agentes en produccion.
- El repo ocupa 89,0 GB si se descargan todas las variantes; hay que seleccionar una sola cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-i1-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-GGUF
- Pagina de resumen de quants: https://hf.tst.eu/model#Evaryx-Vortex-Coder-7B-i1-GGUF
- Guia sobre ficheros GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
