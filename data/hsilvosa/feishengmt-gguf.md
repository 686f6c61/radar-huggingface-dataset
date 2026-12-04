# hsilvosa/feishengmt-GGUF

## Resumen

feishengmt-GGUF es la versión cuantizada en formato GGUF del modelo hsilvosa/feishengmt, un ajuste fino de tencent/Hy-MT2-1.8B orientado a la traducción del chino al inglés de ficción wuxia y xianxia (novelas web), con capacidad secundaria para responder en francés, portugués, español, indonesio, japonés y coreano. Lo desarrolla el usuario independiente hsilvosa y se publica bajo licencia Apache-2.0, sin respaldo de Tencent.

El modelo resuelve un problema muy concreto: la traducción de novelas web chinas de género marcial y de cultivación, un dominio con terminología propia (términos de artes marciales, unidades de tiempo tradicionales, convenciones de tratamiento) que los traductores genéricos suelen degradar. Con 1.791.080.448 parámetros (aproximadamente 1,8 mil millones), el modelo es lo bastante pequeño para ejecutarse en GPU de consumo, y esta versión GGUF Q4_K_M ocupa solo 1,1 GB.

La relevancia actual del artefacto está en su empaquetado para producción: incluye un pipeline de traducción por ventanas de párrafos con verificación de la respuesta, un glosario curado de 175 términos del género (Glossary v2) con reglas de coincidencia de spans y presets de convención, y una CLI lista para usar con llama.cpp. La cuantización apenas altera las métricas de calidad respecto al checkpoint bf16, lo que lo hace atractivo para desplegar traducción de bajo coste en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de tencent/Hy-MT2-1.8B; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 8.192 tokens en la configuracion recomendada de llama-server (-c 8192), repartidos en 2.048 tokens por slot con -np 4; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,1 GB); el checkpoint bf16 fusionado ocupa 3,6 GB |
| Idiomas soportados | zh, en, fr, pt, es, id, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint bf16 fusionado disponible en el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo de traducción tencent/Hy-MT2-1.8B, que actúa como arquitectura base. La información proporcionada no detalla la arquitectura interna del modelo base (tipo de atención, número de capas, composición exacta del dataset de entrenamiento ni número de tokens), por lo que esos datos deben consultarse en la model card del modelo principal hsilvosa/feishengmt o en la del propio Hy-MT2 de Tencent.

El ajuste fino está especializado en traducción chino-inglés de ficción wuxia y xianxia, con adaptación para responder también en francés, portugués, español, indonesio, japonés y coreano. La innovación técnica destacable no está en la arquitectura sino en el pipeline que acompaña al modelo: división del texto en ventanas de párrafos, verificación de que la respuesta conserva los mismos párrafos que la fuente, y un glosario curado de 175 términos del género con reglas específicas para unidades temporales tradicionales (时辰, 一炷香, 一盏茶, 一刻钟) y presets de convención (core, ri, martial, pinyin), además de overrides de glosario por novela. No se especifica en la información disponible si hubo RLHF o DPO durante el entrenamiento.

## Capacidades

- Traducción chino-inglés especializada en ficción wuxia y xianxia, con preservación de la estructura de párrafos (98,9 % de párrafos idénticos a la fuente en el test externo).
- Traducción desde chino hacia francés, portugués, español, indonesio, japonés y coreano (capacidad adaptada, sin medición publicada en la versión GGUF).
- Aplicación de glosario de género con coincidencia de spans no solapados y reglas para unidades de tiempo tradicionales chinas.
- Presets de convención de traducción (core, ri, martial, pinyin) y glosarios personalizados por novela en formato JSON, TSV o CSV.
- Integración con llama.cpp mediante llama-server, con soporte de plantilla de chat (--jinja) y peticiones en paralelo (-np 4).
- Modo conversacional según los tags del repositorio (conversational, endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de novelas web chinas de wuxia y xianxia: el pipeline divide el capítulo en ventanas de párrafos de hasta 400 caracteres y verifica la respuesta, usando el glosario de 175 términos para mantener coherente la terminología marcial a lo largo de la obra.
- Localización editorial automatizada: con 2.048 tokens de contexto por slot y cuatro slots en paralelo, permite procesar capítulos completos por lotes en una sola GPU de consumo, reduciendo el coste frente a APIs comerciales.
- Traducción asistida con glosario por proyecto: un editor puede pasar un TSV con los términos propios de una serie concreta (nombres de técnicas, sectas, rangos) mediante --glossary y un preset de convención para fijar el estilo.
- Despliegue en local para equipos con requisitos de privacidad: al ejecutarse con llama.cpp sobre una RTX 3060 y ocupar 1,1 GB, permite traducir material con derechos de autor sin enviar texto a servicios externos.
- Generación de subtítulos o resúmenes de capítulos en varios idiomas: la adaptación a fr, pt, es, id, ja y ko permite producir versiones multilingües de material ya traducido al inglés, aunque sin métricas publicadas para esos idiomas.
- Prototipado de sistemas de traducción especializada: el par modelo + pipeline + glosario sirve como línea base reproducible para comparar estrategias de preprocesado, prompts y vocabularios en dominios de ficción.
- Investigación en traducción de bajo recurso: el modelo y su evaluación externa (chrF, BLEU, preservación de párrafos) ofrecen un punto de partida para estudiar el efecto de la cuantización en tareas de traducción.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test externo del modelo principal (ventana completa como un solo prompt, decodificación greedy, una ejecución):

| Metrica | bf16 (checkpoint fusionado, 3,6 GB) | GGUF Q4_K_M (este archivo) |
|---|---|---|
| chrF | 53,0 | 53,0 |
| BLEU | 22,6 | 22,7 |
| Parrafos identicos a la fuente | 98,9 % | 98,9 % |
| Chino residual en la salida | 0,4 % | 1,5 % |

Velocidad medida en una RTX 3060 con llama.cpp sobre las mismas ventanas:

| Modelo | 1 peticion | 4 peticiones en paralelo |
|---|---|---|
| feishengmt Q4_K_M | 1,73 s por ventana | 1,06 s por ventana |
| Index-Translate-2B Q4_K_M | 2,02 s por ventana | 1,17 s por ventana |

No se han publicado resultados de benchmarks para los idiomas distintos del inglés en la versión GGUF, ni métricas de MMLU, HumanEval o GSM8K, que no aplican a la tarea de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB de pesos en Q4_K_M más overhead de contexto; con -c 8192 y -np 4 el consumo real es superior pero sigue siendo holgado en GPU de consumo.
- GPU recomendadas: RTX 3060 (medición oficial del autor), así como cualquier GPU con 4 GB o más de VRAM; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores; también es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp con llama-server (probado con la build 10615 y --jinja); Ollama y LM Studio no fueron probados según el autor.
- Latencia y throughput: 1,73 s por ventana con una petición y 1,06 s por ventana con cuatro en paralelo en RTX 3060; cada ventana cubre hasta 400 caracteres de texto fuente más las líneas de glosario y la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt-GGUF Q4_K_M | 1,79 B | 8.192 en la config recomendada (2.048 por slot) | chrF 53,0; BLEU 22,7; 98,9 % párrafos idénticos | Apache-2.0 | GGUF en Hugging Face |
| Index-Translate-2B Q4_K_M | no disponible en la informacion | no disponible | no disponible (solo tiempos: 2,02 s y 1,17 s por ventana) | no disponible | citado como comparación por el autor |
| tencent/Hy-MT2-1.8B | 1,8 B (aproximado) | no disponible | no disponible | Apache-2.0 (según el modelo base) | Hugging Face |

La única comparación cuantitativa publicada es la de velocidad frente a Index-Translate-2B Q4_K_M en las mismas ventanas. No se dispone de datos de benchmarks de otros modelos de traducción comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en chino-inglés; las capacidades en fr, pt, es, id, ja y ko son adaptadas y no han sido medidas en la versión GGUF.
- La cuantización Q4_K_M eleva el chino residual en la salida del 0,4 % al 1,5 %, lo que puede requerir revisión posterior en producción.
- El pipeline de traducción solo se ha probado con llama-server (build 10615); Ollama y LM Studio no están validados.
- Con -c 8192 y -np 4 cada slot dispone de 2.048 tokens, suficientes para ventanas de hasta 400 caracteres; ventanas mayores pueden truncarse.
- Riesgo de alucinación y de desviación estilística en textos fuera del dominio wuxia/xianxia, para el que fue ajustado.
- No se documentan sesgos específicos ni evaluaciones de robustez en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso NOTICE y la atribución a Tencent (Hy-MT2), ya que se trata de una versión modificada y cuantizada.
- El autor declara explícitamente que el modelo no está respaldado por Tencent.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Modelo base (ajuste fino): https://huggingface.co/hsilvosa/feishengmt
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
- Blog de desarrollo: https://hsilvosa.com/projects/feishengmt/
