# mradermacher/gemma-4-31b-it-sparrow-GGUF

## Resumen

gemma-4-31b-it-sparrow-GGUF es una cuantizacion en formato GGUF del modelo scronkfinkle/gemma-4-31b-it-sparrow, un derivado de la familia Gemma 4 de Google con tecnicas de "abliteration" o "decensoring" aplicadas (etiquetado como heretic, uncensored, decensored y abliterated). El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF, y se distribuye bajo licencia Apache 2.0 enlazada a la licencia oficial de Gemma 4.

El modelo cuenta con 30.697.345.596 parametros totales (aproximadamente 30,7 mil millones), lo que lo situa en la gama de modelos densos de gran tamano. Se publica unicamente en ingles y esta pensado para inferencia conversacional local mediante el formato GGUF, con soporte multimodal a traves de los ficheros mmproj (proyeccion multimodal) incluidos en el repositorio.

El repositorio ocupa 104,8 GB e incluye varias cuantizaciones estaticas (Q2_K, Q4_K_S, Q8_0, entre otras) junto con los suplementos multimodales. Es relevante para quienes buscan ejecutar un modelo de ~31B con capacidades multimodales y un comportamiento menos restrictivo que el modelo original, en hardware de consumo o en servidores con GPU unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4; detalles de atencion no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (segun metadatos); ficheros publicados: Q2_K, Q4_K_S, Q8_0 y mmproj Q8_0/f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (enlace a la licencia oficial de Gemma 4) |
| Formato de pesos | GGUF (con ficheros mmproj para multimodal) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un derivado de Gemma 4 de aproximadamente 30,7 mil millones de parametros, denso, con capacidad multimodal (los ficheros mmproj indican soporte de entrada de imagenes). El modelo base scronkfinkle/gemma-4-31b-it-sparrow aplica tecnicas de abliteration/decensoring sobre el modelo original Gemma 4 instruct, orientadas a reducir los rechazos y el comportamiento de censura.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original o en el derivado. La cuantizacion realizada por mradermacher es de tipo estatico (convert_type: hf, quantize_version 2), y segun la model card las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (modelo de tipo instruct, "it").
- Capacidad multimodal: los ficheros mmproj permiten entrada de imagenes (vision).
- Comportamiento "decensored"/abliterated: menor tendencia a rechazar peticiones.
- Soporte de conversaciones multi-turno (pipeline conversacional declarado en los tags).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno y desplegarse con llama.cpp u Ollama a partir de los GGUF publicados, sin depender de servicios en la nube.
- Analisis de imagenes con descripcion textual: usando los ficheros mmproj Q8_0 o f16 junto con el modelo principal, se pueden procesar entradas visuales y generar descripciones o respuestas sobre ellas.
- Experimentacion en investigacion sobre alineacion y censura: al ser un derivado abliterated, sirve para estudiar como cambia el comportamiento del modelo al eliminar capas de rechazo, comparandolo con el Gemma 4 original.
- Prototipado rapido en estaciones de trabajo con una sola GPU: la cuantizacion Q4_K_S (17,9 GB) permite ejecutar un modelo de ~31B en GPUs de 24 GB, agilizando iteraciones de desarrollo.
- Generacion de contenido creativo sin restricciones excesivas: util en entornos controlados donde se necesita que el modelo no rechace peticiones por motivos de politica de contenido.
- Evaluacion de cuantizaciones: el repositorio ofrece varios niveles (Q2_K, Q4_K_S, Q8_0) para medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero GGUF):
  - Q2_K: ~12 GB.
  - Q4_K_S: ~18 GB (recomendado por el autor como rapido).
  - Q8_0: ~33 GB.
  - f16: ~61 GB (estimado a partir de los 30,7 B de parametros).
  - mmproj adicional: ~0,9-1,3 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S; A100 40/80 GB o H100 para Q8_0 y f16.
- Cabe en GPU de consumo: si, con Q4_K_S en GPUs de 24 GB (RTX 3090/4090) y con Q2_K en GPUs de 16 GB, con posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores de endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31b-it-sparrow-GGUF | ~30,7 B | no disponible | apache-2.0 | GGUF | Derivado abliterated de Gemma 4, multimodal, solo ingles |
| scronkfinkle/gemma-4-31b-it-sparrow | ~30,7 B | no disponible | apache-2.0 | safetensors (presumible) | Modelo base del que deriva esta cuantizacion |
| Gemma 4 31B it (original de Google) | ~31 B | no disponible | licencia Gemma 4 | safetensors | Version oficial sin decensoring |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser un derivado abliterated/decensored, puede generar contenido inapropiado, ofensivo o inseguro con mayor facilidad; requiere filtros y supervision en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- La licencia se declara como Apache 2.0, pero enlaza a la licencia oficial de Gemma 4; conviene verificar los terminos de uso comercial de la licencia Gemma antes de desplegar en produccion.
- No hay informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.
- Las cuantizaciones de baja precision (Q2_K) degradan la calidad; el autor recomienda Q4_K_S como equilibrio velocidad/calidad.
- No se dispone de cuantizaciones ponderadas/imatrix en el momento de la publicacion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31b-it-sparrow-GGUF
- Modelo base: https://huggingface.co/scronkfinkle/gemma-4-31b-it-sparrow
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31b-it-sparrow-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
