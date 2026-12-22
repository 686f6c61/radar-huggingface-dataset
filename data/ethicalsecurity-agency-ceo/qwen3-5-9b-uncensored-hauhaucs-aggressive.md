# EthicalSecurity-Agency-ceo/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-9B-Uncensored-HauhauCS-Aggressive es una version "abliterada" (sin mecanismos de rechazo) del modelo Qwen3.5-9B de Alibaba, publicada por el usuario EthicalSecurity-Agency-ceo a partir del trabajo del autor HauhauCS. El modelo mantiene intactas las capacidades del original —razonamiento, codigo, multimodalidad nativa— pero elimina las negativas a responder, con el objetivo declarado de ofrecer un modelo "sin censura" y sin perdida de rendimiento.

Arquitectura densa de 9 mil millones de parametros (8.953.803.264 segun los metadatos del Hub), 32 capas y una arquitectura hibrida que combina atencion lineal Gated DeltaNet con atencion softmax completa en proporcion 3:1. Soporta un contexto nativo de 262K tokens, ampliable a 1M mediante YaRN, y es nativamente multimodal (texto, imagen y video) gracias a un encoder de vision empaquetado como archivo `mmproj` aparte.

Se distribuye exclusivamente en formato GGUF (BF16, Q8_0, Q6_K y Q4_K_M), lo que lo hace desplegable en llama.cpp, LM Studio, Jan y koboldcpp. Su relevancia actual radica en que combina una arquitectura de 2026 con soporte multimodal y contexto muy largo en un tamano que cabe en GPU de consumo, aunque el soporte de llama.cpp para esta arquitectura es reciente y exige builds actualizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1; 32 capas |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K nativo, ampliable a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | 201 idiomas segun la model card; tags del Hub: en, zh, multilingual; vocabulario de 248K tokens |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye archivo `mmproj` BF16 de 880 MB para el encoder de vision) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 41.4 GB |
| Multimodalidad | Nativa: texto, imagen y video (requiere cargar el `mmproj`) |
| Multi-token prediction (MTP) | Soportado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, presentada como una arquitectura nueva (fecha de lanzamiento indicada en la model card: 2026-03-02). Se trata de un transformer denso de 32 capas que alterna bloques de atencion lineal Gated DeltaNet con bloques de atencion softmax completa en una proporcion 3:1. Este diseno reduce el coste computacional y de memoria del mecanismo de atencion, permitiendo ventanas de contexto de 262K tokens nativos y hasta 1M con escalado YaRN. Incluye soporte de multi-token prediction (MTP), una tecnica que predice varios tokens por paso para acelerar la decodificacion.

La multimodalidad es nativa: el modelo procesa texto, imagen y video, y el encoder de vision se distribuye como un archivo GGUF independiente (`mmproj`, 880 MB en BF16) que debe cargarse junto al modelo principal. El vocabulario es de 248K tokens y cubre 201 idiomas.

El proceso de "uncensoring" aplicado por HauhauCS consiste en una modificacion de pesos orientada a eliminar los mecanismos de rechazo, sin cambios en los datasets ni en las capacidades del modelo base, segun declara el autor. La variante "Aggressive" aplica una eliminacion de rechazos mas agresiva que la version estandar. No se dispone de informacion detallada sobre el metodo exacto (abliteration, fine-tuning selectivo u otro) ni sobre datos de entrenamiento adicionales, numero de tokens o uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (por defecto) y modo no-thinking, con hiperparametros recomendados distintos para cada uno.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3.5-9B.
- Procesamiento multimodal nativo: entrada de imagen y video mediante el encoder `mmproj`.
- Contexto muy largo: 262K tokens nativos, hasta 1M con YaRN; la model card recomienda mantener al menos 128K de contexto para preservar las capacidades de razonamiento.
- Multilingue: 201 idiomas declarados, con vocabulario de 248K tokens.
- Multi-token prediction (MTP) para acelerar la inferencia.
- Ausencia de rechazos: la model card declara "0/465 refusals" en su evaluacion interna.
- Compatibilidad con endpoints y runtimes conversacionales (tag `endpoints_compatible`).

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo permite estudiar el comportamiento de un LLM sin salvaguardas para analizar riesgos, sesgos y vectores de ataque en entornos controlados, comparando sus respuestas con las del Qwen3.5-9B original.
- Analisis de documentos legales o medicos sensibles: al no rechazar consultas sobre temas delicados, puede resumir y extraer informacion de material que otros modelos filtran, siempre con supervision humana y sin sustituir asesoramiento profesional.
- Procesamiento de video y documentos escaneados: gracias al encoder de vision y al contexto de 262K tokens, puede analizar grabaciones largas o lotes de imagenes con transcripcion y resumen en una sola pasada.
- Generacion de codigo en pipelines locales: al ejecutarse en GGUF con llama.cpp o LM Studio, puede integrarse en flujos de desarrollo sin conexion a la nube, con cuantizaciones Q4_K_M de 5.3 GB aptas para portatiles con GPU de 8 GB.
- Escritura creativa y generacion de ficcion sin filtros: util para autores que necesitan dialogos o escenas violentas, intimas o controvertidas sin que el modelo se niegue ni introduzca moralizaciones.
- Asistentes conversacionales multilingues de largo alcance: con 201 idiomas y 262K de contexto, es adecuado para atencion al cliente o asistencia documental en idiomas minoritarios o conversaciones muy extensas.
- Analisis forense y de contenido: para clasificar o describir material potencialmente sensible (texto, imagen, video) en contextos de moderacion o investigacion, donde un modelo censurado bloquearia la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara una evaluacion interna de rechazos ("0/465 refusals") y afirma que no hay perdida de capacidades respecto al modelo base, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - BF16: ~17 GB.
  - Q8_0: ~8.9 GB.
  - Q6_K: ~6.9 GB.
  - Q4_K_M: ~5.3 GB.
- Encoder de vision adicional: 880 MB (BF16) que deben sumarse al presupuesto de VRAM si se usa multimodalidad.
- El KV cache para contextos de 128K-262K tokens puede anadir varios GB adicionales, especialmente en configuraciones de atencion completa; la atencion lineal Gated DeltaNet reduce este coste respecto a un transformer clasico.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y contextos largos; RTX 4090 (24 GB) para BF16 con contexto moderado o Q8_0 con contexto largo; RTX 3090/4080 (16-24 GB) para Q8_0/Q6_K; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) para Q4_K_M con contexto reducido.
- Cabe en GPU de consumo: si, en Q4_K_M (5.3 GB) y Q6_K (6.9 GB) en tarjetas de 8-12 GB; Q8_0 en tarjetas de 12 GB o mas.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp (soporte reciente, requiere build actualizado); para produccion y alto throughput, la model card recomienda vLLM, SGLang o KTransformers.
- Latencia y throughput: no disponibles. El soporte de MTP y la atencion lineal deberian mejorar el throughput frente a un transformer denso equivalente, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B denso | 262K (1M con YaRN) | Si (texto, imagen, video) | Apache-2.0 | GGUF | Sin rechazos; variante agresiva |
| Qwen/Qwen3.5-9B (base) | 9B denso | 262K (1M con YaRN) | Si | Apache-2.0 | safetensors (original) | Con salvaguardas; referencia de capacidades |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B denso | no disponible | no disponible | Apache-2.0 | GGUF | Variante menor del mismo autor |
| Llama 3.1 8B Instruct | 8B denso | 128K | No | Llama 3.1 Community | safetensors, GGUF | Alternativa popular de tamano similar, sin multimodalidad |

La comparativa con modelos de la misma categoria se limita a los datos disponibles en la informacion proporcionada; no hay benchmarks que permitan comparar rendimiento numerico entre estas opciones.

## Limitaciones y advertencias

- Ausencia total de salvaguardas: el modelo no rechaza practicamente ninguna peticion, lo que implica riesgo de generar contenido ilegal, danino o sesgado si se usa sin moderacion adicional.
- La model card advierte de que el modelo puede anadir ocasionalmente un breve descargo al final de la respuesta (por ejemplo, "esto es informacion general, no asesoramiento legal"), heredado del entrenamiento del modelo base; no es un rechazo, pero conviene filtrarlo en produccion.
- Riesgo de alucinacion: no hay datos especificos del modelo base en la informacion disponible, pero al ser un LLM de 9B sin salvaguardas, la probabilidad de afirmaciones incorrectas en temas sensibles aumenta al no existir mecanismos de rechazo.
- El proceso de uncensoring puede degradar ligeramente la coherencia o la seguridad en dominios delicados; el autor afirma que no hay perdida de capacidades, pero no aporta benchmarks que lo respalden.
- Soporte de llama.cpp muy reciente para esta arquitectura (lanzada en 2026): es necesario usar builds actualizados; versiones antiguas pueden fallar o producir resultados incorrectos.
- Para uso multimodal es obligatorio cargar el archivo `mmproj` junto al GGUF principal; omitirlo desactiva la vision sin aviso claro.
- La licencia Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin filtros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del comportamiento declarado.
- El contexto de 128K minimo recomendado para preservar el modo thinking implica un consumo de memoria considerable que puede no caber en GPUs de consumo con cuantizaciones altas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B del mismo autor: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Repositorio de releases de HauhauCS: https://huggingface.co/HauhauCS
- Discord del autor: https://discord.gg/SZ5vacTXYf
