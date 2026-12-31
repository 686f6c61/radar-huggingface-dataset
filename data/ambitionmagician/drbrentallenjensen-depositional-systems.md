# ambitionmagician/drbrentallenjensen-depositional-systems

## Resumen

Depositional Systems es un modelo especializado de generacion de texto en ingles, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-depositional-systems`. Se trata de un ajuste (fine-tuning) de SmolLM2-1.7B orientado a responder preguntas sobre entornos deposicionales y sus depositos: sistemas fluviales, deltaicos, costeros, de plataforma y mar profundo, lacustres, eolicos, glaciares, asi como formaciones de carbon y turba y modelos de facies.

El modelo se distribuye unicamente en formato GGUF cuantizado (Q4_K_M), con un tamano de fichero de 1,055,609,184 bytes y un peso total de parametros de 1.711.376.384, lo que lo hace ejecutable en CPU con aproximadamente 2 GB de RAM libre. Su proposito practico es servir como asistente offline de dominio muy restringido, sin dependencia de API externas ni de conectividad.

Su relevancia reside en el patron de despliegue: un modelo de 1,7B cuantizado a Q4_K_M para consulta geologica offline, con una evaluacion publicada sobre un examen retenido de 49 preguntas (token-set F1 de 0,2250 frente a 0,1443 del modelo base). El autor advierte explicitamente de que el rendimiento es bajo y de que las respuestas deben verificarse contra fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-1.7B, un transformer decoder-only de la familia SmolLM2 con 1.711.376.384 parametros. No se especifica en la informacion disponible el procedimiento de ajuste (metodo, hiperparametros, volumen de datos ni si hubo RLHF o DPO). La unica evidencia de entrenamiento publicada es una evaluacion sobre un examen retenido de 49 preguntas, puntuado con token-set F1 y decodificacion greedy identica para el modelo base y el ajustado.

Las fuentes declaradas del conocimiento son textos de dominio publico y obras del gobierno de Estados Unidos: *Principles of Stratigraphy* de Amadeus W. Grabau (1913), *An Introduction to Historical Geology* de William J. Miller (1916), el USGS Open-File Report 88-406 de Romeo M. Flores (1988), el USGS Bulletin 1575 de Henry W. Roehler (1987) y el USGS Professional Paper 1625-A de Flores, Cavaroc y Bader (1999). La composicion exacta del dataset, el numero de tokens de entrenamiento y la mezcla de datos no estan disponibles. El prompt recomendado usa formato ChatML con un mensaje de sistema especifico de dominio.

## Capacidades

- Generacion de texto en ingles para preguntas y respuestas sobre entornos deposicionales.
- Cobertura tematica de sistemas fluviales (rios trenzados y meandriformes, canales, barras de meandro, diques, abanicos de rotura, llanuras de inundacion, abanicos aluviales).
- Sistemas deltaicos (llanura deltaica, frente deltaico, prodelta, distributarios, capas de foreset, topset y bottomset).
- Lineas de costa (playas, islas barrera, lagunas, estuarios, marismas mareales).
- Plataforma y mar profundo (depositos de plataforma, fangos y arcillas abisales, arrecifes).
- Lagos, desiertos y hielo (depositos lacustres, eolicos y glaciares).
- Carbon y turba (pantanos y turberas, reconocimiento de entornos carboniferos).
- Modelos de facies (lectura, relacion y apilamiento de facies).
- Conversacion en un solo turno con respuestas breves de pocas frases.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Consulta rapida de terminologia geologica offline: el modelo responde preguntas del tipo "que es una barra de meandro" en un equipo sin conexion, con cerca de 2 GB de RAM libre, adecuado para trabajo de campo o aulas sin internet.
- Material de apoyo docente en asignaturas de sedimentologia: permite generar definiciones breves y ejemplos de facies para contrastar con la bibliografia, siempre con verificacion posterior por parte del docente.
- Prototipado de asistentes de dominio restringido: sirve como base para evaluar pipelines de RAG en un corpus geologico pequeno, dado su tamano minimo y su licencia Apache-2.0 permisiva.
- Pruebas de integracion de llama.cpp u Ollama en entornos de recursos limitados: el fichero GGUF Q4_K_M unico permite validar el flujo de despliegue con un prompt de sistema ChatML fijo y decodificacion greedy.
- Indexacion y triage de preguntas frecuentes sobre entornos carboniferos: el modelo esta especializado en sistemas portadores de carbon del oeste de Estados Unidos y del norte de Alaska, lo que permite generar respuestas preliminares para grandes volcados de preguntas antes de revision humana.
- Generacion de borradores de glosario interno: puede producir descripciones cortas de terminos de facies y entornos deposicionales como punto de partida editable por especialistas.

## Benchmarks y rendimiento

| Examen retenido (n = 49) | Token-set F1 |
|---|---|
| Modelo base (SmolLM2-1.7B) | 0,1443 |
| Depositional Systems | 0,2250 |
| Mejora | +0,0807 (IC 95 % bootstrap emparejado: [+0,0301, +0,1336]) |

El examen esta retenido, con fichero de sha256 `a2e17f9cf225022208bed539f6343f2962358e57b527b556990edef3ebda1617`. Ambos modelos se puntuaron con el mismo prompt, la misma decodificacion greedy y el mismo scorer. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que funciona en CPU con aproximadamente 2 GB de RAM libre para el fichero Q4_K_M (1,055,609,184 bytes).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de fichero y parametros, cabe en GPU de consumo con 4 GB de memoria o superior, aunque el autor no publica cifras.
- Cabe en GPU de consumo: el tamano de 1,1 GB del fichero cuantizado lo hace compatible con tarjetas consumer de 4 GB o mas, segun el propio tamano del artefacto; no hay datos de rendimiento publicados.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-depositional-systems`) y llama.cpp con formato ChatML, temperatura 0 y parada en `<|im_end|>`. No se documentan vLLM ni TGI.
- Latencia y throughput: no disponible. El autor solo menciona ejecucion en CPU con unos 2 GB de RAM libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depositional Systems (este modelo) | 1,71 B | No disponible | F1 0,2250 en examen propio de 49 preguntas | Apache-2.0 | GGUF Q4_K_M, Ollama |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,71 B | No disponible en la informacion proporcionada | F1 0,1443 en el mismo examen | Apache-2.0 | Hugging Face, multiples formatos |
| SmolLM2-360M | 0,36 B | No disponible en la informacion proporcionada | No disponible | Apache-2.0 | Hugging Face, multiples formatos |

No se disponen de datos de benchmarks ni de especificaciones comparativas de otros especialistas geologicos de tamano equiparable en la informacion proporcionada.

## Limitaciones y advertencias

- Frecuentemente solo acierta en parte: segun el autor, un F1 de 0,2250 indica que las respuestas comparten algunos terminos clave con las de referencia pero a menudo erran o distorsionan el punto principal, y puede afirmar cosas falsas con seguridad.
- El lenguaje es historico: buena parte del conocimiento procede de textos de 1913 y 1916, por lo que hay terminos e interpretaciones anticuados.
- Cobertura desigual: el material moderno se centra en sistemas portadores de carbon de rio, delta y llanura costera del oeste de Estados Unidos y del norte de Alaska.
- Respuestas cortas y de un solo turno: no mantiene conversaciones largas, no hace calculos ni cita paginas por si mismo.
- No apto para decisiones: el autor lo desaconseja expresamente para decisiones de ingenieria, recursos, regulatorias o de seguridad.
- Riesgo de alucinacion alto: debe verificarse cada respuesta contra una fuente; el kit de pago del autor coloca las fuentes junto a cada respuesta con ese proposito.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con las obligaciones de atribucion y avisos de la licencia; el modelo base SmolLM2-1.7B es tambien Apache-2.0.
- El modelo esta en ingles unicamente; para contenido en castellano no ofrece garantias.
- La model card incluye direcciones de donacion en criptomonedas y enlaces a productos de pago del autor; no forman parte de la licencia ni de las garantias tecnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-depositional-systems
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Starter kit del autor: https://drbrentallenjensen.gumroad.com/l/iddci
- Pro kit del autor: https://drbrentallenjensen.gumroad.com/l/ktuein
