# Andikaasaputraa/viwan-9b-lmx-q2-0

## Resumen

ViWan 1 - 9B LMX es un modelo de lenguaje multimodal de 9.000 millones de parametros desarrollado por el usuario Andikaasaputraa y publicado en Hugging Face bajo licencia Apache 2.0. Su caracteristica diferencial es el uso de pesos ternarios con valores en {−1, 0, +1}, aproximadamente 2 bits por peso, lo que reduce el fichero GGUF a 2,6 GB frente a los aproximadamente 18 GB que ocuparia un modelo denso de 9B en FP16. El modelo acepta texto e imagenes, soporta tool calling y dispone de un modo de razonamiento paso a paso.

La arquitectura combina atencion completa y atencion lineal: de las 32 capas, 8 usan atencion completa con GQA (16 cabezas de consulta, 4 de clave/valor, head_dim 256) y 24 usan atencion lineal (16 cabezas de clave, 32 de valor, head_dim 128, kernel de convolucion 4). El contexto declarado alcanza los 262.144 tokens (256K), con un vocabulario de 248.320 tokens y un tamano oculto de 4.096. Incorpora una torre de vision de aproximadamente 0,46B de parametros con 27 bloques y un proyector de 456M en Q8_0.

El modelo se distribuye principalmente como fichero GGUF cuantizado Q2_0 y tambien esta disponible en Ollama bajo la etiqueta `NJIR/viwan:1.0-9b-lmx`. Su propuesta de valor es ofrecer un rendimiento cercano al de un modelo de 9B en precision completa con una huella de memoria mucho menor, lo que lo hace viable en GPU de consumo de 8 GB para contextos cortos. No obstante, el repositorio no incluye informacion sobre el proceso de entrenamiento, los datos utilizados ni evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 8 capas de atencion completa + 24 capas de atencion lineal |
| Parametros totales | 8.953.803.264 (aproximadamente 9B, denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q2_0 (ternario, aproximadamente 2 bits por peso) |
| Idiomas soportados | Indonesio e ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `ViWan-1.0-9B-LMX-Q2_0.gguf`, 2.556.640.576 bytes) |

Datos adicionales de configuracion: vocabulario de 248.320 tokens, 32 capas de texto, tamano oculto 4.096, tamano intermedio MLP 12.288. Torre de vision de aproximadamente 0,46B con 27 bloques y proyector de 456M en Q8_0 (no incluido en el fichero GGUF principal). El identificador de arquitectura es `viwan`.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 32 capas que combina dos tipos de atencion: 8 capas de atencion completa con GQA (16 cabezas de consulta, 4 de clave/valor, dimension de cabeza 256) y 24 capas de atencion lineal (16 cabezas de clave, 32 de valor, dimension de cabeza 128, kernel de convolucion 4). Esta hibridacion reduce el coste del cache KV: solo las 8 capas de atencion completa almacenan KV, lo que resulta en 32 KiB por token y un cache de 8 GiB para el contexto completo de 256K. El estado recurrente de las capas lineales no se contabiliza en esa cifra.

Los pesos son ternarios {−1, 0, +1}, lo que supone aproximadamente 2 bits por peso. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la metodologia de cuantizacion ternaria aplicada. Tampoco se detalla el proceso de entrenamiento de la torre de vision ni del proyector multimodal. La model card afirma que los benchmarks publicados se midieron sobre los pesos completos y no sobre la variante cuantizada de Ollama, pero no especifica quien realizo esas mediciones.

## Capacidades

- Generacion de texto y conversacion multi-turno en indonesio e ingles.
- Razonamiento paso a paso mediante un modo de pensamiento (etiquetas think).
- Generacion y explicacion de codigo (Python y otros lenguajes, segun los ejemplos de la model card).
- Resolucion de problemas matematicos, incluyendo problemas de competicion (MATH500, AIME26, GSM8K).
- Analisis de imagenes: la model card declara soporte de texto e imagenes, con torre de vision y proyector dedicados.
- Tool calling y function calling, con soporte para flujos agenticos de varios pasos.
- Capacidad declarada de senalar supuestos erroneos o informacion incompleta y de admitir cuando no sabe algo.
- Respuestas estructuradas y concisas, sin divagacion, segun la descripcion del autor.

## Casos de uso

- Asistencia de programacion en local: con 2,6 GB de fichero y aproximadamente 5,3 GB de VRAM en contexto corto, el modelo cabe en una GPU de 8 GB y permite autocompletado, explicacion de codigo y generacion de funciones sin depender de la nube.
- Analisis de documentos largos: el contexto de 256K tokens y un cache KV de solo 8 GiB a maxima longitud permiten procesar informes, expedientes o bases de codigo extensas en una GPU de 16 GB.
- Agentes con tool calling: los resultados declarados en BFCLv3 (71,81) y BFCLv4 Mobile (78,02) lo situan como candidato para pipelines agenticos que invocan APIs, aunque conviene validar el comportamiento real antes de produccion.
- Procesamiento de documentos con OCR y vision: las puntuaciones en OCR Bench v2 (55,04), Omni_doc (73,80) y Charxiv (76,20) sugieren uso en extraccion de informacion de facturas, formularios y graficos, siempre con verificacion humana.
- Atencion al cliente en indonesio e ingles: el soporte bilingue declarado y el modo de respuesta concisa encajan con bots de soporte de primer nivel, con la salvedad de que solo se documentan dos idiomas.
- Razonamiento matematico y tutoria: las puntuaciones en MATH500 (98,60) y GSM8K (95,07) permiten usarlo como asistente de resolucion de problemas, aunque el riesgo de alucinacion en pasos intermedios exige supervision.
- Despliegue en entornos con recursos limitados: la cuantizacion ternaria y el formato GGUF facilitan su ejecucion en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, con un consumo de RAM estimado de aproximadamente 7 GB en contexto corto.

## Benchmarks y rendimiento

Resultados publicados en la model card (medidos, segun el autor, sobre los pesos completos y no sobre la variante cuantizada):

| Benchmark | Categoria | Puntuacion |
|---|---|---|
| MATH500 | Matematicas | 98,60 |
| GSM8K | Matematicas | 95,07 |
| IFEval | Seguimiento de instrucciones | 90,02 |
| HumanEval+ | Codigo | 89,02 |
| MMLU-Redux | Conocimiento y razonamiento | 86,95 |
| A_OKVQA | Vision | 84,02 |
| AIME26 | Matematicas | 82,50 |
| BFCLv4 Mobile | Agentes y tool calling | 78,02 |
| Charxiv | Vision | 76,20 |
| Real World QA | Vision | 75,20 |
| Omni_doc | Vision | 73,80 |
| Tau2Bench | Agentes y tool calling | 73,02 |
| BFCLv3 | Agentes y tool calling | 71,81 |
| MBPP+ | Codigo | 71,96 |
| GPQA Diamond | Conocimiento y razonamiento | 69,90 |
| MMMU Pro | Vision | 68,73 |
| MuSR | Conocimiento y razonamiento | 66,53 |
| IFBench | Seguimiento de instrucciones | 57,00 |
| OCR Bench v2 | Vision | 55,04 |

Retencion de puntuacion respecto a los pesos en precision completa, segun la model card:

| Categoria | Retencion |
|---|---|
| Agentes y tool calling | 92,4% |
| Matematicas | 98,2% |
| Seguimiento de instrucciones | 100,0% |
| Codigo | 100,1% |
| Conocimiento y razonamiento | 93,0% |
| Vision | 92,5% |

No se han publicado mediciones propias del autor (identidad, multilingue, velocidad) en el momento de redactar esta ficha; la model card las marca como pendientes.

## Requisitos de hardware

- VRAM minima estimada para contexto corto (aproximadamente 4K tokens): 5,3 GB, lo que en la practica requiere una GPU de 8 GB.
- VRAM estimada para el contexto completo de 256K: 13 GB, lo que en la practica requiere una GPU de 16 GB.
- RAM en modo solo CPU para contexto corto: aproximadamente 7 GB.
- Cache KV: 32 KiB por token (solo las 8 capas de atencion completa); 128 MiB a 4.096 tokens y 8 GiB a 262.144 tokens.
- GPU de consumo compatibles: RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores con 8 GB o mas para contexto corto; RTX 4080, RTX 4090 o A100/H100 para contexto largo.
- Opciones de despliegue: Ollama (etiqueta `NJIR/viwan:1.0-9b-lmx`), llama.cpp por el formato GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor indica que las mediciones de velocidad estan pendientes.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones directas con otras familias (Qwen, Llama, Gemma, Mistral) ni con variantes ternarias de otros autores. Los benchmarks publicados no van acompanados de la puntuacion de los modelos de referencia, por lo que no es posible establecer una comparativa rigurosa.

| Aspecto | ViWan 1 - 9B LMX | Alternativas de 9B denso en FP16 | Alternativas ternarias de 9B |
|---|---|---|---|
| Parametros | 9B densos | 9B densos | no disponible |
| Contexto | 256K | variable | no disponible |
| Huella en disco | 2,6 GB (Q2_0) | aproximadamente 18 GB | no disponible |
| Licencia | Apache 2.0 | variable | no disponible |
| Rendimiento | benchmarks declarados por el autor | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta el proceso de entrenamiento, los datos utilizados ni la metodologia de cuantizacion ternaria, lo que impide evaluar la procedencia y la calidad de los pesos.
- Los benchmarks publicados no indican quien los realizo ni con que configuracion; el autor senala que se midieron sobre los pesos completos y no sobre la variante GGUF distribuida, por lo que el rendimiento real del fichero Q2_0 puede diferir.
- Solo se declaran dos idiomas (indonesio e ingles); el rendimiento en castellano no esta documentado y no deberia asumirse.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en conocimiento factual y en razonamiento de varios pasos; las puntuaciones en GPQA Diamond (69,90) y MuSR (66,53) reflejan margen de error.
- La cuantizacion ternaria agresiva puede degradar tareas que requieren precision numerica fina; la retencion declarada del 92,4% en tareas agenticas sugiere perdida no trivial.
- La torre de vision y el proyector no estan incluidos en el fichero GGUF principal, por lo que el despliegue multimodal requiere componentes adicionales no distribuidos en este repositorio.
- El repositorio registra cero descargas y cero likes, y el identificador de arquitectura figura como "planned" en la model card; no hay evidencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero al no documentarse el origen de los datos de entrenamiento no puede descartarse la presencia de contenido con restricciones adicionales.
- No se documenta soporte de vLLM ni TGI, lo que limita el despliegue en infraestructura de servido de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-9b-lmx-q2-0
- Modelo en Ollama: `NJIR/viwan:1.0-9b-lmx` (no se proporciona URL directa en la informacion disponible)
- Paper, blog o repositorio adicional: no disponible
