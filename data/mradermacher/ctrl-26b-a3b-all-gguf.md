# mradermacher/CTRL-26B-A3B-All-GGUF

## Resumen

CTRL-26B-A3B-All es un modelo de lenguaje de tipo mezcla de expertos (MoE) con arquitectura "looped" (recurrente por capas), desarrollado por expedient-ai y distribuido en cuantizaciones GGUF por mradermacher. El modelo base, `expedient-ai/CTRL-26B-A3B-All`, esta pensado para contextos largos y capacidades multimodales (vision), y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion.

El nombre indica una configuracion nominal de 26B parametros totales con 3B activos por token (patron A3B, habitual en arquitecturas MoE eficientes tipo Qwen3-MoE o similares). Sin embargo, el repositorio de cuantizaciones declara un tamano en safetensors de 318.256.128 parametros, una cifra muy inferior a la que sugiere el nombre; esta discrepancia debe tenerse en cuenta antes de asumir el tamano real del modelo. El repo GGUF ocupa 1,0 GB, coherente con un modelo de ese orden y no con uno de 26B.

La relevancia de esta ficha radica en que agrupa las cuantizaciones estaticas (Q2_K a Q8_0, IQ4_XS, f16) mas los complementos multimodales mmproj, permitiendo desplegar el modelo en entornos con recursos limitados mediante llama.cpp u Ollama. La informacion publica disponible es escasa: no hay benchmarks, ni detalles de entrenamiento, ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE "looped" (mezcla de expertos con capas recurrentes), transformer; soporte multimodal (vision) |
| Parametros totales | 318.256.128 (segun safetensors del repo); el nombre sugiere 26B, dato no confirmado |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna mas alla de las etiquetas: MoE ("moe"), "looped" y "long-context". La etiqueta "looped" sugiere un diseno en el que determinadas capas se reutilizan o iteran, una tecnica empleada para aumentar la profundidad efectiva sin incrementar el numero de parametros. La presencia de ficheros mmproj confirma un componente de proyeccion multimodal para entrada de imagenes. La etiqueta "nvfp4" apunta a que el modelo base o parte de su entrenamiento/inferencia emplea el formato de cuantizacion NVFP4 (4 bits en punto flotante de NVIDIA).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa. Tampoco se documentan innovaciones de atencion mas alla de la mencion a contexto largo. Todo ello debe considerarse "no disponible".

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y capacidad de mezcla de expertos con activacion dispersa (3B activos segun nomenclatura).
- Procesamiento de imagenes mediante el proyector multimodal (mmproj), es decir, vision.
- Soporte declarado de contexto largo (sin cifra concreta).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.
- Capacidad multilingue limitada al ingles segun la metadata.

## Casos de uso

- Procesamiento de documentos largos en ingles: el modelo declara contexto largo, lo que permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Analisis de imagenes con descripcion textual: gracias al proyector mmproj, puede emplearse para captioning, extraccion de texto de capturas o clasificacion visual acompanada de explicacion.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de gama media o incluso en CPU via llama.cpp.
- Prototipado rapido de asistentes: al ser Apache 2.0 y estar en GGUF, se integra en Ollama o llama.cpp para pruebas de concepto sin coste de licencia.
- Pipelines de investigacion sobre MoE: util para estudiar el comportamiento de arquitecturas looped y de activacion dispersa en entornos controlados.
- Filtrado y clasificacion de contenido multimodal: combinacion de texto e imagen para moderacion o etiquetado en lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repo GGUF ocupa 1,0 GB en total, pero incluye multiples cuantizaciones; una cuantizacion Q4_K_M individual seria del orden de cientos de MB si el modelo real tiene ~318M parametros, o de varios GB si finalmente son 26B. Verificar el tamano del fichero concreto antes de planificar.
- GPU recomendadas: no disponible. Para un modelo de ~318M parametros bastaria una GPU de consumo (RTX 3060 o superior) o incluso CPU; para 26B con 3B activos seria recomendable una GPU con 16-24 GB (RTX 4090, A10, L4) o A100/H100 para mayor throughput.
- Cabe en GPU de consumo: probablemente si, en funcion del tamano real y de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors es compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Discrepancia critica de tamano: el nombre indica 26B-A3B pero safetensors declara 318M parametros; confirmar el tamano real antes de dimensionar infraestructura.
- Solo ingles: no hay soporte multilingue declarado.
- Ausencia de benchmarks: no es posible evaluar calidad, razonamiento ni codigo con datos publicos.
- Riesgo de alucinacion inherente a los modelos generativos; sin evaluaciones publicadas no puede acotarse.
- Contexto largo declarado pero sin cifra verificable; probar antes de confiar en ventanas extensas.
- Capacidades de tool calling y agentes no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe citarse y verificarse su propia licencia.
- Cuantizaciones estaticas sin versiones ponderadas/imatrix; la calidad en Q2_K y Q3_K puede degradarse notablemente.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CTRL-26B-A3B-All-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CTRL-26B-A3B-All-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
