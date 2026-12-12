# mradermacher/Veloxy-Qwen4-35B-A9B-i1-GGUF

## Resumen

Veloxy-Qwen4-35B-A9B-i1-GGUF es la cuantizacion en formato GGUF realizada por mradermacher del modelo zveloxy/Veloxy-Qwen4-35B-A9B, un modelo de lenguaje multimodal de tipo Mixture-of-Experts construido sobre la familia Qwen4. El modelo base combina vision y lenguaje, incorpora tecnicas de "abliteration" (eliminacion de rechazos) y se distribuye sin censura, orientado a casos de uso donde se requiere baja tasa de negativas del modelo. Esta version concreta ofrece cuantizaciones de tipo i1 (imatrix) en el rango de 1 a 6 bits, pensadas para ejecucion local en llama.cpp y derivados.

El dato de parametros totales en safetensors es de 56.376.690.560 (unos 56,4 mil millones), aunque el nombre comercial indica 35B con 9B activos, lo que sugiere una arquitectura MoE donde solo una fraccion de los expertos se activa por token. Esta discrepancia entre el nombre y el recuento real de parametros conviene tenerla en cuenta al planificar el hardware. El repositorio ocupa 697,8 GB e incluye tanto pesos como el fichero imatrix para generar cuantizaciones propias.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva, manteniendo el soporte de vision y el caracter "uncensored" del modelo original. La licencia Apache 2.0 facilita su uso comercial, si bien el modelo hereda las limitaciones y sesgos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal vision-language |
| Parametros totales | 56.376.690.560 (segun safetensors); 35B en el nombre comercial |
| Parametros activos | 9B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | ingles (en) y turco (tr) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con capacidades multimodales (vision y lenguaje). El nombre indica 35B de parametros con 9B activos por token, una configuracion de expertos dispersos que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. El recuento real de parametros en safetensors (56,4B) es superior al nominal, probablemente porque incluye el codificador visual y las capas de proyeccion multimodal ademas de los expertos.

La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Las etiquetas indican "abliterated" y "uncensored", lo que implica que el modelo base fue modificado para reducir los rechazos de contenido, y "active-expert-upscaling", que sugiere un proceso de escalado de expertos activos. La etiqueta "lossless-bf16" apunta a que la conversion a bf16 fue sin perdida respecto al original. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en ingles y turco.
- Procesamiento de imagenes y texto (vision-language), con ficheros mmproj disponibles en el repositorio estatico.
- Modelo "uncensored"/"abliterated": menor tasa de rechazos ante peticiones que otros modelos rechazarian.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible (no confirmado en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado en la informacion).
- Capacidades multilingues adicionales: no disponibles; la model card solo declara en y tr.

## Casos de uso

- Asistencia conversacional local en ingles o turco: el modelo puede gestionar dialogos multi-turno en un equipo con GPU de consumo usando cuantizaciones Q4_K_M (37 GB) o IQ4_XS (32 GB), adecuado para prototipos y demos sin depender de la nube.
- Analisis de imagenes con descripcion textual: gracias a su naturaleza vision-language, permite extraer descripciones, resumir capturas o responder preguntas sobre imagenes cargando el mmproj del repositorio estatico junto al GGUF.
- Investigacion sobre alineacion y censura: al ser "abliterated", sirve para estudiar el comportamiento de modelos sin rechazos, comparar respuestas frente a versiones alineadas y analizar sesgos residuales.
- Generacion de contenido creativo sin filtros: util en entornos controlados donde se necesita texto sin negativas del modelo, como guiones o ficcion, asumiendo la responsabilidad de revisar la salida.
- Despliegue en edge o estaciones de trabajo: las cuantizaciones IQ2 (22-25 GB) permiten ejecutar el modelo en GPUs de 24 GB con calidad reducida, util para pruebas offline.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix incluido permite generar cuantizaciones propias y medir el impacto de la compresion en perplexidad, un caso tipico de investigacion en eficiencia de inferencia.
- Traduccion y asistencia bilingue ingles-turco: el modelo declara soporte para ambos idiomas, por lo que puede emplearse en tareas de traduccion o atencion al cliente en esos mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-IQ1_S ~20,8 GB; i1-IQ2_M ~25 GB; i1-IQ3_M ~28,2 GB; i1-IQ4_XS ~32 GB; i1-Q4_K_M ~37 GB; i1-Q5_K_M ~41,9 GB; i1-Q6_K ~52 GB. A estas cifras hay que sumar la memoria del contexto y, si se usa vision, el mmproj.
- GPU recomendadas: para Q6_K o Q5_K_M, una A100 80 GB o H100; para Q4_K_M, una RTX 4090 (24 GB) no basta sola y requeriria offloading a RAM o una GPU de 48 GB como la RTX 6000 Ada; para IQ2/IQ3, una RTX 3090 o 4090 de 24 GB puede alojar las variantes mas pequenas.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ1 e IQ2 (20-25 GB) con GPUs de 24 GB, y en Q4 con GPUs profesionales de 48 GB o mediante offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros frontends compatibles con GGUF; para vision es necesario cargar el mmproj del repositorio estatico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Veloxy-Qwen4-35B-A9B-i1-GGUF (este) | 56,4B totales / 9B activos | no disponible | Apache 2.0 | GGUF cuantizado, vision |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B totales / 3B activos | no disponible | no disponible | GGUF cuantizado, solo texto |
| zveloxy/Veloxy-Qwen4-35B-A9B (base) | 56,4B totales / 9B activos | no disponible | Apache 2.0 | safetensors, vision |

La comparativa con modelos de la misma categoria (MoE multimodal de ~35-60B) no esta disponible en la informacion proporcionada mas alla de las alternativas citadas.

## Limitaciones y advertencias

- El caracter "uncensored"/"abliterated" implica que el modelo puede generar contenido que otros modelos rechazarian; es necesario aplicar filtros propios en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo modificado, la fiabilidad factual puede verse afectada.
- Idiomas limitados: la model card solo declara ingles y turco; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: conviene verificar el limite real antes de disenar aplicaciones con contexto largo.
- Las cuantizaciones de 1 y 2 bits (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La discrepancia entre el nombre (35B) y los parametros reales (56,4B) puede llevar a infraestimar los requisitos de memoria.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden acarrear obligaciones adicionales no documentadas.
- El repositorio ocupa 697,8 GB; descargar todas las cuantizaciones requiere planificacion de almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A9B-i1-GGUF
- Modelo base: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A9B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Veloxy-Qwen4-35B-A9B-i1-GGUF
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
