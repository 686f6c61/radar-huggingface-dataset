# Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT

## Resumen

Prime6-2GB es una variante compacta del modelo Prime6-3.5GB del mismo autor (Luigi), especializada en una unica tarea: generar actas de reunion estructuradas (entre 3 y 6 temas titulados, con un maximo de 2000 caracteres por parte) a partir de transcripciones con marcas de tiempo. Esta construido sobre Nemotron-3.5-Bolt-E4B, un modelo derivado de google/gemma-4-E4B-it, y se distribuye en formato LiteRT (`.tflite`) para inferencia en dispositivo (on-device), no como bundle `.litertlm`.

La diferencia clave con su hermano mayor es el tamano: el grafo principal ocupa 1,65 GB frente a los 2,66 GB de Prime6-3.5GB, a costa de sacrificar cobertura (d3 de 0,6145 frente a 0,6980). El checkpoint publicado es `D2_sub25_p5`, resultado de una quinta fase de entrenamiento con cuantizacion consciente (QAT), pesos mixtos de 2 a 8 bits con rotacion de Hadamard, KV en int8 por token y un vocabulario reducido a 31 735 tokens.

El modelo esta pensado para ejecutarse en CPU de host con un consumo de RSS de 2,25 GB a contexto de 32k, lo que lo situa en el rango de dispositivos con memoria limitada. La licencia es OpenMDW-1.1, heredada del modelo base, con la sujecion adicional a los terminos de Gemma por su ascendencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma-4-E4B-it via Nemotron-3.5-Bolt-E4B), exportado a LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens (magic 32003, C = 32768) |
| Tipos de cuantizacion | Pesos mixtos de 2 a 8 bits (QAT fase 5), KV int8 por token y por cabeza, vocabulario reducido a 31 735 |
| Idiomas soportados | zh (incluye zh-TW), en |
| Licencia | OpenMDW-1.1 (sujeta ademas a los terminos de Gemma) |
| Formato de pesos | LiteRT `.tflite` (grafo principal, embedders, auxiliary), tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo parte de Nemotron-3.5-Bolt-E4B, derivado de google/gemma-4-E4B-it, y se ha optimizado para LiteRT con un esquema de cuantizacion agresivo: QAT en cinco fases, pesos mixtos de 2 a 8 bits con rotacion de Hadamard para reducir el error de cuantizacion, KV cache en int8 por token y por cabeza, y un vocabulario reducido a 31 735 identificadores (mapeados mediante el fichero `.ids`). El grafo principal expone firmas `prefill_128/512/1024` y `decode`, con ventana de atencion deslizante en anillo de 512 posiciones y softcap `30·tanh(x/30)`.

El entrenamiento se orienta exclusivamente a la tarea de resumen de reuniones: los prompts (`summary_prompt.txt`, `title_prompt.txt`), el sampler (`sampler_profile.json`) y la plantilla de chat son identicos a los de Prime6-3.5GB, lo que facilita el intercambio entre ambas variantes. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La verificacion de fidelidad frente a la referencia BF16 reporta un KL medio de 0,361 (mediana 0,015, top-1 0,832) en un prompt de 18,6k tokens, y de 0,544 (mediana 0,058, top-1 0,750) en uno de 29,4k tokens.

## Capacidades

- Generacion de actas de reunion estructuradas: entre 3 y 6 temas titulados, con limite de 2000 caracteres por parte de 32k tokens.
- Procesamiento de transcripciones con marcas de tiempo como entrada.
- Respuestas estilo RAG con abstención cuando la informacion no esta en la transcripcion (Check B-20: 14/14).
- Generacion de titulos para las secciones del acta (Check A: 7/7).
- Cobertura multilingue limitada a chino (incluido zh-TW) e ingles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion automatica de actas en dispositivos de reuniones: el modelo consume transcripciones con timestamps y produce un acta estructurada por temas, adecuado para ejecutarse localmente en el dispositivo sin enviar audio a la nube.
- Resumen de reuniones en entornos con requisitos de privacidad: al correr on-device con 2,25 GB de RSS, permite procesar transcripciones confidenciales sin salir del equipo.
- Asistentes de notas para aplicaciones de videoconferencia en zh-TW: la ventana de 32k tokens permite cubrir reuniones largas divididas en partes de 32k, con 54/54 partes completadas en el conjunto de desarrollo.
- Extraccion de temas y titulos para indexacion posterior: los titulos generados (7/7 en Check A) sirven para organizar actas en sistemas de gestion documental.
- Preguntas y respuestas sobre actas ya generadas: el comportamiento RAG con abstención (14/14 en Check B-20) lo hace util para consultar el contenido de una reunion sin inventar datos ausentes.
- Despliegue en hardware de bajas prestaciones: el grafo de 1,65 GB y el consumo de 2,25 GB de RSS lo situan en el rango de dispositivos con memoria contenida, aunque no se han medido aun latencia ni velocidad en A53.

## Benchmarks y rendimiento

| Criterio | Prime6-2GB | Prime6-3.5GB (referencia) |
|---|---|---|
| Coverage d3 (media de 3 conjuntos: msdev / q12 / ali20) | 0,6145 (0,5990 / 0,5417 / 0,7027) | 0,6980 |
| crit2 (longitud ≤ 2000 caracteres por parte) | 53/54 | no disponible |
| crit7 (partes completadas) | 54/54 | no disponible |
| Check A (titulos) | 7/7 | no disponible |
| Check B-20 (respuestas/abstenciones estilo RAG) | 14/14 | no disponible |
| Check B-11 | 5/7 | no disponible |
| RSS en CPU de host a 32k | 2,25 GB | no disponible |
| Contradicciones, tasa no soportada, RAM y velocidad en A53 | no medido | no medido |

## Requisitos de hardware

- VRAM/RAM estimada: 2,25 GB de RSS en CPU de host con contexto de 32k; el grafo principal ocupa 1,65 GB en disco.
- GPU recomendadas: no se especifican; el modelo esta disenado para inferencia en CPU mediante LiteRT.
- Compatibilidad con GPU de consumo: no documentada; el enfoque es on-device en CPU, no en GPU dedicada.
- Opciones de despliegue: motor propio Luigi/Prime6-mfa-engine (no es un bundle `.litertlm`); requiere enlazar entradas por nombre, KV int8 por token y por cabeza, y scatter al vocabulario del fichero `.ids`.
- Latencia y throughput: no medidos en A53; no hay datos de velocidad publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prime6-2GB | no disponible | 32 768 | d3 0,6145 | OpenMDW-1.1 + Gemma | LiteRT `.tflite` |
| Prime6-3.5GB | no disponible | 32 768 | d3 0,6980 | OpenMDW-1.1 + Gemma | LiteRT `.tflite` |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible | Gemma | Hugging Face |

La unica comparacion directa disponible es con Prime6-3.5GB, del mismo autor y misma tarea: Prime6-2GB reduce el grafo de 2,66 GB a 1,65 GB a cambio de bajar la cobertura d3 de 0,6980 a 0,6145. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura reducida frente a la variante de 3,5 GB (d3 0,6145 frente a 0,6980); el propio autor lo describe como un intercambio de cobertura por tamano.
- Check B-11 con solo 5/7 aciertos, lo que indica margen de mejora en ese criterio.
- No se han medido contradicciones, tasa de afirmaciones no soportadas, RAM ni velocidad en A53; el rendimiento en dispositivo real esta pendiente de validacion.
- Idiomas limitados a chino (incluido zh-TW) e ingles; no hay soporte documentado de castellano.
- La licencia OpenMDW-1.1 se hereda del modelo base y el uso queda ademas sujeto a los terminos de Gemma, lo que puede restringir el uso comercial.
- No es un bundle `.litertlm` estandar: requiere el motor propio y el contrato de integracion documentado, lo que anade complejidad de despliegue.
- Riesgo de alucinacion en la generacion de actas no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Variante mayor: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Motor de inferencia: https://huggingface.co/Luigi/Prime6-mfa-engine
- Documentacion de integracion: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
- Modelo base: google/gemma-4-E4B-it (referenciado en la model card)
