# aiqlick-ab/vega-sonata-2.0-awq

## Resumen

Vega Sonata 2.0 AWQ es la cuantizacion de 4 bits (INT4, W4A16) del modelo base aiqlick-ab/vega-sonata-2.0, publicado por el autor aiqlick-ab. Se trata de un modelo de generacion de texto y vision-lenguaje (pipeline text-generation, con tag image-text-to-text en el repositorio) especializado en documentos de recursos humanos y reclutamiento, con soporte para sueco (sv) e ingles (en). La model card lo marca explicitamente como una release de archivo: recomienda usar vega-symphony-3.0 o vega-sonata-2.6-awq para trabajo nuevo.

La cuantizacion usa el formato compressed-tensors W4A16, INT4 con grupo de 128 y esquema simetrico, y ocupa aproximadamente 7,9 GiB en carga. Deriva de Qwen3.5 (licencia Apache-2.0), aunque los datos de entrenamiento del modelo base no se han publicado. La model card advierte que el modelo paso una prueba de carga y smoke test en vLLM, pero su calidad no fue medida.

El modelo es relevante para casos de procesamiento de CV, ofertas de empleo y documentacion de RRHH en sueco e ingles, pero con caveats importantes: no se ha evaluado la extraccion de datos personales del modelo, el reclutamiento es un area de alto riesgo bajo el EU AI Act, y no hay evaluacion de equidad demografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5, segun la model card) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (configuracion de servicio recomendada en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | AWQ INT4, W4A16, group size 128, simetrico, compressed-tensors |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), transformers |
| Tamano del repo | 8,3 GB |
| Peso en carga | aproximadamente 7,9 GiB |
| Modelo base | aiqlick-ab/vega-sonata-2.0 |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

La model card indica que los pesos derivan de Qwen3.5 (Apache-2.0), lo que implica una arquitectura transformer. No se proporcionan detalles sobre el numero de capas, dimensiones, mecanismos de atencion ni si existe mezcla de expertos. El repositorio incluye el tag image-text-to-text, lo que sugiere capacidades de vision-lenguaje, aunque no se detallan en la model card.

Los datos de entrenamiento del modelo base no se han publicado. Segun la model card, los modelos Vega se entrenaron con documentos suecos e ingleses del tipo que manejan los reclutadores: CV sinteticos, ofertas de empleo y documentos de RRHH generados para este trabajo, datasets con licencia abierta, y CV y ofertas de empleo del mundo real (documentos de la plataforma AIQLick y una coleccion de CV suecos). Fuentes abiertas citadas: JobTech Sweden (CC0), Djinni (MIT), resume-atlas (MIT), Resume-Dataset (Apache-2.0), EMSCAD (CC0), frases de habilidades ESCO y TechWolf (CC BY 4.0). Algunas etiquetas de entrenamiento fueron escritas por modelos de lenguaje grandes (modelos open-weight ejecutados por el autor y, para datos de parsing anteriores, modelos Claude). No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO; la familia incluye versiones 2.3 y 2.4 con reinforcement learning, pero no se indica si 2.0 lo incorpora.

## Capacidades

- Generacion de texto en sueco e ingles.
- Procesamiento de documentos de RRHH: CV, ofertas de empleo y documentacion de reclutamiento.
- Capacidad de vision-lenguaje (tag image-text-to-text en el repositorio, no detallada en la model card).
- Modo de razonamiento con etiquetas think: la model card indica "allow room to think and cap it in the server", es decir, el modelo genera razonamiento interno que debe limitarse en el servidor.
- Conversacional (tag conversational).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitadas a sueco e ingles.
- Capacidades de audio: no disponible.

## Casos de uso

- Extraccion de datos de CV: el modelo puede procesar CV en sueco e ingles para extraer nombres, experiencia, formacion y habilidades, aprovechando su entrenamiento en documentos de RRHH. Requiere validacion humana por el riesgo de alucinacion.
- Parsing de ofertas de empleo: extraer requisitos, ubicacion, tipo de contrato y habilidades de anuncios de empleo, con la ventaja de estar entrenado con fuentes como JobTech Sweden y EMSCAD.
- Clasificacion y etiquetado de documentos de RRHH: categorizar documentos por tipo o por habilidades ESCO, usando el contexto de 32768 tokens para documentos largos.
- Asistencia en redaccion de ofertas de empleo: generar borradores de anuncios en sueco o ingles a partir de requisitos estructurados.
- Analisis de correspondencia CV-puesto: comparar un CV con una oferta de empleo para senalar coincidencias y carencias, siempre con supervision humana y sin decisiones automaticas de contratacion.
- Procesamiento por lotes en pipelines de RRHH: servir con vLLM 0.28 o superior en un cluster para procesar grandes volumenes de documentos, con la cuantizacion INT4 reduciendo el coste de memoria.
- Busqueda semantica sobre documentos de RRHH: generar representaciones o resumenes de CV y ofertas para indexacion, aunque no se confirma que el modelo este optimizado para embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo paso una prueba de carga y smoke test en vLLM, pero que su calidad no fue medida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,9 GiB en carga segun la model card (formato W4A16, INT4, group size 128).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el peso en carga, cabe en GPUs consumer con 12 GB o mas de VRAM, aunque no se especifican modelos concretos.
- Cabe en consumer GPU: si, segun el peso de 7,9 GiB; se necesitan al menos 8-12 GB de VRAM efectiva para margen de contexto y KV cache.
- Opciones de despliegue: vLLM 0.28 o superior (recomendado en la model card con `vllm serve aiqlick-ab/vega-sonata-2.0-awq --max-model-len 32768`); tambien es compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota de servicio: la model card indica que hay que dejar espacio para el razonamiento (etiquetas think) y limitarlo en el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| vega-sonata-2.0-awq | no disponible | 32768 | Apache-2.0 | Release de archivo | Cuantizacion AWQ INT4 del modelo base 2.0; calidad no medida |
| vega-sonata-2.6-awq | no disponible | no disponible | Apache-2.0 (segun familia) | Ultima release 2.x, 4-bit | Recomendado por el autor para trabajo nuevo |
| vega-symphony-3.0 | no disponible | no disponible | Apache-2.0 (segun familia) | Modelo actual | Recomendado por el autor como modelo vigente |
| Qwen3.5 base | no disponible | no disponible | Apache-2.0 | Modelo origen | Los pesos derivan de Qwen3.5; no se detallan diferencias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha realizado evaluacion de equidad demografica. El modelo refleja el lenguaje, el formato y los estereotipos de los CV, ofertas de empleo y salidas de profesor (modelos de lenguaje) presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: el modelo puede afirmar hechos que no estan en la entrada; hay que validar la salida contra la fuente.
- Prompt injection: el texto de CV, correos y ofertas de empleo lo escriben terceros y puede contener instrucciones. Nunca dejar que la salida del modelo dispare acciones sin validacion y aprobacion.
- Privacidad: los datos de entrenamiento no se publican y pueden contener datos personales reales (nombres, correos, telefonos). Este modelo no se ha probado para extraccion de datos de entrenamiento; su hermano menor Vega Base 2.1 (0.8B) si se probo, con resultados de memorizacion de correos y telefonos. No usar el modelo para intentar recuperar datos personales.
- Restricciones de licencia: Apache-2.0, con atribucion a Qwen3.5 y a las fuentes de datos abiertas (ESCO, European Commission; TechWolf; JobTech Sweden; Djinni; resume-atlas; Resume-Dataset; EMSCAD).
- EU AI Act: el reclutamiento es un area de alto riesgo (empleo). El modelo es un componente, no un decisor: no clasificar, rechazar ni puntuar a una persona solo a partir de su salida; mantener un humano en el bucle y conservar registros. Las obligaciones de proveedor y desplegador siguen siendo del usuario.
- Idiomas: solo sueco e ingles.
- Estado del modelo: release de archivo; el autor recomienda usar vega-symphony-3.0 o vega-sonata-2.6-awq para trabajo nuevo.
- Calidad no medida: solo se paso una prueba de carga y smoke test en vLLM.
- Razonamiento: el modelo genera etiquetas think que deben limitarse en el servidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.0-awq
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.0
- Modelo actual recomendado: https://huggingface.co/aiqlick-ab/vega-symphony-3.0
- Ultima release 2.x: https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- vega-sonata-2.5-nvfp4: https://huggingface.co/aiqlick-ab/vega-sonata-2.5-nvfp4
- vega-sonata-2.4: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- vega-sonata-2.4-awq: https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- vega-sonata-2.3-awq: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-awq
- vega-sonata-2.3-adapter: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-adapter
- vega-sonata-2.2: https://huggingface.co/aiqlick-ab/vega-sonata-2.2
- vega-sonata-2.2-awq: https://huggingface.co/aiqlick-ab/vega-sonata-2.2-awq
- vega-sonata-2.1: https://huggingface.co/aiqlick-ab/vega-sonata-2.1
- vega-sonata-2.1-awq: https://huggingface.co/aiqlick-ab/vega-sonata-2.1-awq
- vega-sonata-2.0-w4a16: https://huggingface.co/aiqlick-ab/vega-sonata-2.0-w4a16
- vega-sonata-base-2.0: https://huggingface.co/aiqlick-ab/vega-sonata-base-2.0
