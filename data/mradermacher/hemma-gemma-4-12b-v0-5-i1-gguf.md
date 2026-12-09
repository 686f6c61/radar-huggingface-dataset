# mradermacher/hemma-gemma-4-12b-v0.5-i1-GGUF

## Resumen

hemma-gemma-4-12b-v0.5-i1-GGUF es una cuantizacion en formato GGUF del modelo hemma-gemma-4-12b-v0.5, publicado por el usuario mradermacher en Hugging Face. No se trata de un modelo original, sino de una redistribucion optimizada para inferencia local del trabajo desarrollado por RenaissanceLabsEU, que a su vez parte de la familia Gemma de Google. El modelo base cuenta con 11.907.350.576 parametros (aproximadamente 12 mil millones), lo que lo situa en la gama media de modelos densos utilizables en hardware de consumo con cuantizacion agresiva.

El repositorio contiene un conjunto amplio de cuantizaciones generadas con el metodo imatrix (importance matrix), incluyendo variantes desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y consumo de memoria. El tamano total del repositorio es de 28,5 GB, coherente con la presencia de multiples ficheros de cuantizacion para un modelo de casi 12 mil millones de parametros.

La relevancia de esta ficha es limitada en terminos de informacion publicada: la model card del repositorio es practicamente inexistente y se limita a metadatos de la herramienta de cuantizacion. No hay datos sobre licencia, idiomas, contexto, datos de entrenamiento ni benchmarks. Cualquier evaluacion debe remitirse al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma, presumiblemente transformer denso) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones), safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base hemma-gemma-4-12b-v0.5 mas alla de su nombre, que sugiere una derivacion de la familia Gemma de Google con aproximadamente 12 mil millones de parametros. El prefijo "hemma" corresponde al proyecto de RenaissanceLabsEU y no aporta detalles tecnicos verificables en la informacion proporcionada. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones arquitectonicas.

Respecto a esta publicacion concreta, se trata de una cuantizacion post-entrenamiento realizada con la herramienta de mradermacher, que emplea matrices de importancia (imatrix) ponderadas para minimizar la perdida de calidad en las cuantizaciones de baja precision. El proceso incluye la conversion desde safetensors a GGUF y la generacion de 24 variantes de cuantizacion distintas, desde IQ1_S (la mas agresiva) hasta Q6_K (la de mayor fidelidad). No se ha incluido el fichero mmproj, lo que indica que no se ha preservado un proyector multimodal en esta publicacion.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento general: presumible, dado el tamano del modelo, aunque no hay documentacion que lo confirme.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; la ausencia de mmproj sugiere que esta publicacion no incluye soporte multimodal.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que el formato GGUF puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Inferencia local en estaciones de trabajo: con cuantizaciones Q4_K_M o IQ4_XS, el modelo puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM, lo que permite desplegar un asistente conversacional en local sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones conversacionales: la etiqueta "conversational" y el formato GGUF permiten integrar el modelo en llama.cpp u Ollama para validar flujos de chat antes de migrar a infraestructura de produccion.
- Experimentacion academica con cuantizacion: la disponibilidad de 24 variantes permite estudiar el impacto de la precision en la calidad de las respuestas sobre un mismo modelo base.
- Despliegue en entornos con restricciones de red: al ser un modelo local, puede operar en escenarios air-gapped donde no se permite el envio de datos a APIs externas.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden medir la degradacion entre IQ1_S, IQ2_M y Q6_K sobre tareas concretas para calibrar umbrales de calidad.
- Servicio de chat de bajo coste: mediante vLLM o llama.cpp server, el modelo puede servir peticiones concurrentes en hardware modesto, adecuado para demos o entornos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - IQ1_S / IQ1_M: aproximadamente 3-4 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 4-5 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 5-7 GB.
  - Q4_0 / Q4_1 / Q4_K_S / Q4_K_M / IQ4_XS / small-IQ4_NL: aproximadamente 7-8 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 8-9 GB.
  - Q6_K: aproximadamente 10-11 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Las cuantizaciones Q4 y superiores caben en GPUs de consumo con 8 GB o mas; las de mayor precision requieren 12 GB o mas.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 e inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF), servidores compatibles con la API de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.5-i1-GGUF | 11,9 B | no disponible | no disponible | GGUF | Hugging Face |
| Gemma 2 9B (Google) | 9 B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Hugging Face |
| Mistral Nemo 12B | 12,2 B | 128.000 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5 14B | 14,7 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa es orientativa: no hay datos publicados que permitan situar el rendimiento de hemma-gemma-4-12b-v0.5 frente a estos modelos. La principal diferencia practica es la opacidad de la licencia y la ausencia de documentacion tecnica, frente a las licencias y model cards detalladas de las alternativas.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial. Es imprescindible consultar el modelo base original (RenaissanceLabsEU/hemma-gemma-4-12b-v0.5) antes de cualquier despliegue en produccion.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad de las respuestas; no se recomiendan para tareas que requieran razonamiento complejo.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad, lo que impide valorar riesgos de alucinacion o comportamiento inapropiado.
- La ausencia de fichero mmproj indica que esta publicacion no soporta entrada multimodal, aunque el modelo base pudiera hacerlo.
- El repositorio registra 0 descargas en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- La fecha de creacion (diciembre de 2026) y la escasa documentacion hacen recomendable tratar esta publicacion como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.5-i1-GGUF
- Modelo base: https://huggingface.co/RenaissanceLabsEU/hemma-gemma-4-12b-v0.5
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
