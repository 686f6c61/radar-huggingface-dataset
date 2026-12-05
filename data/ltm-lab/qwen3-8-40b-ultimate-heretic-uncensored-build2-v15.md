# LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v15

## Resumen

Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v15 es un modelo multimodal de tipo image-text-to-text publicado por LTM-Lab como conversión del modelo DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2. Se trata de un fine-tune de la familia Qwen3.8 (arquitectura Qwen3.5 densa, con capas Gated DeltaNet y atención clásica) que incorpora una capa de memoria episódica persistente entre peticiones, servida mediante una imagen Docker modificada de SGLang. Los pesos son idénticos byte a byte a los del modelo base; la aportación del autor es la arquitectura `Qwen3_5V15ForConditionalGeneration`, el `auto_map` y dos ficheros de código que implementan el almacén de memoria.

El modelo tiene 39.958.026.224 parámetros (unos 40B) en precisión bfloat16, con 96 capas en lugar de las 64 de la conversión de 27B de la misma familia, y una cabeza MTP (multi-token prediction) incluida en el checkpoint de origen para decodificación especulativa. La ventana de contexto configurada en los argumentos de servicio recomendados es de 65.536 tokens, con dos peticiones concurrentes sobre una GPU de 96 GB.

La relevancia del modelo reside en dos aspectos: por un lado, es un fine-tune "abliterated" y sin censura orientado a escritura creativa, rol y razonamiento multi-modo; por otro, implementa un mecanismo de memoria episódica en disco que sobrevive a reinicios y que se consolida en periodos de inactividad mediante un proceso denominado "sleep" que recombina, fusiona y corrige recuerdos usando el propio modelo servido. La licencia es Apache 2.0 y soporta 16 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 densa con capas Gated DeltaNet y atención, extendida como `Qwen3_5V15ForConditionalGeneration` (memoria episódica) |
| Parametros totales | 39.958.026.224 (≈40B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (configuración de servicio recomendada; no se especifica el máximo nativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura de base es la de la conversión Qwen3.8-27B (Qwen3.5 densa), que combina capas Gated DeltaNet con capas de atención clásica, pero escalada a 96 capas en lugar de 64. El checkpoint de origen incluye una cabeza MTP que se usa para decodificación especulativa. Sobre esta base, LTM-Lab añade una arquitectura propia, `Qwen3_5V15ForConditionalGeneration`, con un `auto_map` y un fichero de configuración `qwen_dense_v15_memory_config` que activa las opciones de memoria. Los pesos no fueron entrenados, fusionados ni cuantizados por el autor de esta conversión: son los del modelo base sin modificación.

El mecanismo de memoria funciona durante la lectura del prompt: las claves y valores calculados por las capas de atención se segmentan en eventos de hasta 128 tokens y se escriben en un almacén en disco, cada uno con un "engrama" de bajo rango del estado que deja en las capas recurrentes. En una petición posterior, el prompt se lee una vez para determinar qué solicita; los eventos almacenados cuyas claves atraerían su atención se recuperan mediante un voto agregado sobre todas las capas y cabezas, sus engramas se componen en el estado recurrente de la petición y el prompt se relee con las claves y valores recuperados fusionados en la atención. No se recupera texto ni se añade nada al prompt. Adicionalmente, cuando el servidor lleva un tiempo inactivo (10 minutos por defecto), la memoria "duerme" y ejecuta un ciclo de reproducción, fusión, corrección, sueños y puentes usando el propio modelo a través de la API del servidor. El entrenamiento del modelo base (composición del dataset, uso de RLHF/DPO) no está documentado en la información disponible.

## Capacidades

- Generación de texto conversacional y razonamiento multi-modo: la model card declara 27 modos de razonamiento y 27 modos instruct, incluidos 9 modos de razonamiento "Xhigh".
- Escritura creativa, ficción, rol y todos los géneros literarios, con ajuste específico del fine-tune.
- Generación de código y asistencia de programación (etiqueta "Coder AI Construct").
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, aunque no se detallan las capacidades de visión.
- Memoria episódica persistente entre peticiones y entre conversaciones distintas, con almacén en disco que sobrevive a reinicios.
- Consolidación de memoria en reposo mediante el ciclo de "sleep" (reproducción, fusión de duplicados, corrección de hechos obsoletos, generación de puentes entre notas).
- Soporte multilingüe en 16 idiomas: árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita.
- "Constructos" de comportamiento predefinidos en la model card: Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct y Coder AI Construct, además de 5 "Super AI Constructs".
- Compatibilidad con decodificación especulativa mediante la cabeza MTP, CUDA graphs y prefix caching en SGLang.
- Soporte de tool calling y razonamiento agéntico multi-paso: no documentado explícitamente en la información disponible.

## Casos de uso

- Asistentes conversacionales con memoria de usuario: gracias al almacén episódico en disco, el modelo puede recordar hechos mencionados en una conversación anterior y responder sobre ellos en una sesión nueva, lo que resulta adecuado para asistentes personales o de soporte con historial persistente.
- Escritura creativa y generación de ficción: el fine-tune está orientado a narrativa, rol y todos los géneros, con modos de razonamiento configurables que permiten alternar entre respuestas rápidas y elaboradas.
- Atención al cliente multi-turno: la ventana de 65.536 tokens y la memoria entre peticiones permiten mantener contexto de casos abiertos sin repetir información en cada mensaje.
- Asistencia a programación en pipelines de CI/CD: con la etiqueta de modelo "Coder" y la cabeza MTP para decodificación especulativa, puede integrarse en herramientas de revisión de código o generación de parches, aunque el soporte de tool calling no está documentado.
- Docencia y tutoría: el "Universal Teacher AI Construct" y los modos instruct permiten configurar el modelo como tutor con explicaciones adaptadas, apoyado en la memoria para recordar el progreso del alumno entre sesiones.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto, aunque las capacidades de visión no están detalladas.
- Prototipado de agentes con estado: el ciclo de "sleep" y los puentes entre notas permiten construir agentes que consolidan conocimiento entre conversaciones sin reentrenamiento.
- Generación de contenido multilingüe: con 16 idiomas soportados, es adecuado para localización de textos o atención al cliente en mercados internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 80 GB (tamaño del repo: 79,9 GB), por lo que se requiere una GPU con al menos 80 GB de memoria para inferencia en precisión completa.
- GPU recomendadas: los argumentos de servicio del autor están ajustados a una GPU de 96 GB (por ejemplo, H100 96GB o A100 80GB con margen limitado), con contexto de 65.536 tokens y dos peticiones concurrentes.
- ¿Cabe en GPU de consumo? No en bfloat16. No se documentan cuantizaciones (GGUF, AWQ, GPTQ) que permitan reducir la huella a 24 GB o menos, por lo que no se puede confirmar su funcionamiento en RTX 4090 o similares.
- Opciones de despliegue: SGLang mediante la imagen Docker `lovewin10/sglang-v15:nightly-dev-cu13-20260924-ffac53d7-v15` (versión modificada necesaria para la memoria episódica); la librería declarada es transformers, aunque el autor indica que el servicio se realizó con SGLang.
- Latencia y throughput: no disponibles. El autor indica que los argumentos de servicio "no fueron ejecutados" en la configuración descrita, por lo que no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v15 | ≈40B (denso) | 65.536 | Apache 2.0 | Memoria episódica en disco, multimodal, 16 idiomas |
| DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2 | ≈40B (denso) | no disponible | Apache 2.0 | Modelo base del que deriva, sin capa de memoria |
| LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v14 | ≈40B (denso) | no disponible | Apache 2.0 | Versión anterior con modelo del mundo en la memoria, sin ciclo de sleep |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: el fine-tune elimina los mecanismos de rechazo del modelo base, por lo que puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es apto para aplicaciones dirigidas al público general sin moderación adicional.
- Riesgo de alucinación: la memoria episódica recupera eventos por similitud de claves, no por relevancia semántica verificada; el autor advierte que un evento almacenado que simplemente se parezca a la consulta puede pasar el voto y recuperarse de forma incorrecta.
- La memoria puede consolidar hechos erróneos: el ciclo de "sleep" usa el propio modelo para decidir fusiones y correcciones, de modo que un juicio equivocado del modelo puede retirar o fusionar recuerdos válidos.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del modelo base y del proceso de abliteration.
- Limitaciones de contexto e idioma: la ventana de 65.536 tokens es la configuración recomendada de servicio, no necesariamente el máximo nativo; el soporte de los 16 idiomas no está cuantificado y puede ser desigual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de un fine-tune de Qwen y el autor no detalla posibles restricciones adicionales del modelo base.
- Dependencia de infraestructura específica: la memoria episódica requiere la imagen Docker modificada de SGLang; no funciona con transformers estándar ni con otros servidores.
- Los argumentos de servicio recomendados no fueron ejecutados por el autor, por lo que el rendimiento real en producción no está verificado.
- El almacén de memoria en disco puede crecer sin límite documentado y contiene información de conversaciones, con implicaciones de privacidad y cumplimiento (RGPD) que deben evaluarse antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v15
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2
- Versión anterior v14: https://huggingface.co/LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v14
- Imagen Docker de SGLang modificada: https://hub.docker.com/r/lovewin10/sglang-v15
