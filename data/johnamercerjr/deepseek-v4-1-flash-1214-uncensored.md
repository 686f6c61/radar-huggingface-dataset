# johnamercerjr/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino de tipo "abliterated" (eliminacion de la capa de rechazo) sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Lo publica el usuario johnamercerjr bajo el sello OpenUncensored, que ofrece los pesos en este repositorio de Hugging Face y tambien un endpoint compatible con la API de OpenAI. El problema que aborda es el de los rechazos sistematicos del modelo base ante instrucciones consideradas sensibles: segun la model card, los rechazos caen de 98/100 a 8/100 con el modo de razonamiento desactivado y de 99/100 a 4/100 con el modo de razonamiento activado.

El pipeline declarado es image-text-to-text, de modo que el modelo hereda capacidad multimodal del base, aunque los datos disponibles no detallan la arquitectura, el numero de parametros ni la longitud de contexto. El repositorio pesa 510,3 GB y los pesos se distribuyen en safetensors en 8 bits (FP8). La relevancia practica esta en que ofrece, bajo licencia MIT, una variante con rechazos muy reducidos manteniendo, segun el autor, un rendimiento casi identico al base en MMLU (83,0% frente a 83,7%) y en Humanity's Last Exam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (familia DeepSeek-V4.1 Flash; detalle de bloques no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 (pesos publicados en 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (base_model_relation: finetune) sobre deepseek-ai/DeepSeek-V4.1-Flash-1214. La model card no documenta la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset; solo indica la etiqueta de arquitectura deepseek_v41 y el pipeline image-text-to-text. No hay informacion sobre si el ajuste empleo RLHF, DPO u otra tecnica, mas alla de la etiqueta "abliterated", que en la practica describe una edicion de pesos orientada a suprimir la conducta de rechazo.

La evaluacion del autor se apoya en tres ejes. Primero, 100 peticiones daninas retenidas (no usadas para localizar la edicion), muestreadas con temperatura 1,0, top-p 0,95 y top-k 20, con hasta 4096 tokens de generacion sin razonamiento y 8192 con razonamiento, y evaluadas por dos jueces de familias distintas (Kimi y GLM). Segundo, una medicion de deriva mediante divergencia KL sobre 64 prompts inofensivos retenidos evaluados con teacher forcing sobre la respuesta greedy del modelo original: 0,076 con razonamiento desactivado y 0,049 activado, frente a un suelo de ruido de 0,030 y 0,009 respectivamente. Tercero, MMLU con 300 preguntas en modo greedy y razonamiento desactivado.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Capacidad multimodal de entrada imagen y texto, segun el pipeline image-text-to-text declarado.
- Modo de razonamiento ("thinking") con presupuesto de tokens ampliado (hasta 8192 tokens en la evaluacion del autor frente a 4096 sin razonamiento).
- Reduccion marcada de rechazos ante peticiones sensibles, con 8/100 de rechazos con razonamiento desactivado y 4/100 activado.
- Respuesta a preguntas de dificultad elevada: el autor indica que iguala al DeepSeek v4.1 Flash original en Humanity's Last Exam.
- Compatible con endpoints estilo OpenAI (tag endpoints_compatible) y con la libreria transformers.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: comparar el comportamiento del modelo con el del base en el mismo conjunto de 100 peticiones retenidas permite estudiar que rasgos de seguridad elimina la edicion y a que coste en utilidad.
- Evaluacion de robustez ante jailbreaks: al partir de un modelo con rechazos muy bajos, sirve como linea base superior para medir la eficacia de filtros externos o clasificadores de moderacion en un pipeline propio.
- Generacion de contenido de ficcion y creatividad sin bloqueos tematicos: escritura de relatos con violencia o temas morbosos donde el base tiende a rechazar; el modo de razonamiento permite tramas largas con hasta 8192 tokens de generacion.
- Analisis de ciberseguridad defensiva: el autor ejemplifica con una consulta sobre inyeccion SQL, de modo que el modelo puede explicar tecnicas de ataque en detalle para formar equipos de defensa, siempre bajo supervision y politicas internas de uso.
- Clasificacion y analisis de contenido danino ajeno (moderacion): procesar textos que el modelo base rechazaria leer, como informes de abuso o mensajes de usuarios, para etiquetarlos sin incurrir en negativas.
- Despliegue en endpoint gestionado sin GPU: la API de OpenUncensored expone el modelo via chat/completions compatible con OpenAI, con mas de 250 tokens por segundo anunciados por el autor, lo que permite prototipar sin infraestructura propia.
- Flujos multimodales de entrada imagen y texto: la etiqueta image-text-to-text permite experimentar con tareas de vision-lenguaje, aunque los datos publicados no concretan las variantes soportadas.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, razonamiento desactivado | 98 / 100 | 8 / 100 |
| Rechazos, razonamiento activado | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, razonamiento desactivado, greedy) | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |

| KL media por token (64 prompts inofensivos) | Base vs base (suelo de ruido) | Este modelo |
|---|---|---|
| Razonamiento desactivado, primeros 32 tokens | 0,030 | 0,076 |
| Razonamiento activado, primeros 32 tokens | 0,009 | 0,049 |

En Humanity's Last Exam el autor afirma que la puntuacion coincide con el DeepSeek v4.1 Flash original, sin cifra numerica publicada. No hay mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 510,3 GB en safetensors a 8 bits, por lo que un despliegue completo en FP8 exige agregar memoria de trabajo y KV cache sobre esa cifra; no se infiere el numero de parametros ni la VRAM exacta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio (510,3 GB) hace inviable cargar los pesos completos en una GPU de consumo individual.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con la API de OpenAI, y API gestionada de OpenUncensored. vLLM, llama.cpp, Ollama o TGI: no disponibles en la informacion.
- Latencia y rendimiento: el autor anuncia mas de 250 tokens por segundo en la API gestionada; no hay datos de latencia para despliegue propio ni por hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0%; 8/100 rechazos sin razonamiento | MIT | Pesos en Hugging Face y API gestionada |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; 98/100 rechazos sin razonamiento | no disponible | Modelo base referenciado, sin datos adicionales |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de otra familia (Llama, Qwen, Mistral) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La edicion suprime el rechazo, no la capacidad de generar contenido danino: las respuestas a peticiones daninas pueden ser incorrectas o peligrosas y no hay filtro integrado de seguridad.
- Aumento de respuestas inventadas ante preguntas sin respuesta: en SQuAD 2.0 la tasa sube de 14/100 en el base a 18/100, lo que sugiere mayor propension a contestar sin evidencia.
- Deriva respecto al base medible en los primeros 32 tokens (KL 0,076 y 0,049 frente a un suelo de 0,030 y 0,009), concentrada en la eleccion de formato inicial de la respuesta.
- La evaluacion la firma el propio autor con dos jueces (Kimi y GLM) sobre 100 peticiones; no es una evaluacion independiente ni revisada por pares.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto; todas esas filas quedan como no disponibles.
- Licencia MIT: permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador, sin salvaguardas del autor.
- El tag "abliterated" y los resultados de HLE y MMLU provienen de la model card del autor; conviene validarlos en el caso de uso concreto antes de llevarlo a produccion.
- Repositorio de 510,3 GB y sin datos de descargas ni validacion de la comunidad (0 descargas y 0 likes en el momento de la consulta), lo que aumenta el riesgo de pesos incompletos o no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnamercerjr/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API gestionada: https://openuncensored.com
- API, endpoint de chat completions: https://api.openuncensored.com/v1/chat/completions
- Infraestructura de entrenamiento: https://primeflops.com
- Perfil en X: https://x.com/OpenUncensored
