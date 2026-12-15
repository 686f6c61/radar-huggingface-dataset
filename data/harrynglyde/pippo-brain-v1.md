# harrynglyde/pippo-brain-v1

## Resumen

Pippo Brain 1 es un ajuste fino (LoRA) de la familia Qwen 3.5, publicado por el usuario harrynglyde, que actúa como el modelo de lenguaje en dispositivo del proyecto Pippo, un companero de voz offline para ninos de 4 a 12 anos. El modelo se distribuye en formato GGUF cuantizado para su uso con llama.cpp y Ollama, y esta disponible en tres tamanos derivados de las variantes Qwen 3.5 de 0.8B, 2B y 4B.

Su proposito no es la generacion de texto generalista, sino seguir de forma fiable las instrucciones de la aplicacion Pippo: respuestas habladas cortas, ofrecer opciones cuando el nino duda, rechazar claramente anzuelos de desconocidos, decir no a situaciones peligrosas y responder con delicadeza ante el duelo. El ajuste se realizo con QLoRA (base en 4 bits NF4, LoRA r16/alpha 16 sobre atencion y MLP) usando 3.677 filas sinteticas generadas por un modelo profesor local Qwen 3.5 9B.

Es relevante porque ilustra un patron de despliegue en dispositivo con salvaguardas deterministas externas al modelo (planificador, reglas de seguridad y filtro de salida por frase), y porque documenta una evaluacion propia orientada a seguridad infantil en lugar de benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen 3.5); detalles internos no disponibles |
| Parametros totales | 772.845.888 (variante de 0.8B segun metadatos del Hub); 2B y 4B segun variante |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2B y 4B), Q4_0 (0.8B Lite) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (el nombre "Pippo" y su logo no estan cubiertos) |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

Variantes publicadas en el repositorio:

| Fichero | Base | Cuantizacion | Tamano |
|---|---|---|---|
| `pippo-brain1-2b-Q4_K_M.gguf` | Qwen 3.5 2B | Q4_K_M | 1.322.975.776 bytes |
| `pippo-brain1-4b-c-Q4_K_M.gguf` (Large, ronda C) | Qwen 3.5 4B | Q4_K_M | 2.815.884.032 bytes |
| `pippo-brain1-4b-Q4_K_M.gguf` (Large anterior, sin ajustar) | Qwen 3.5 4B | Q4_K_M | 2.815.884.544 bytes |
| `pippo-brain1-0.8b-Q4_0.gguf` (Lite) | Qwen 3.5 0.8B | Q4_0 | 512.975.392 bytes |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.5 en sus variantes de 0.8B, 2B y 4B y aplica un ajuste fino con QLoRA: base cuantizada en 4 bits NF4, adaptadores LoRA con rango 16 y alpha 16 sobre las capas de atencion y MLP, con la perdida calculada unicamente sobre los tokens de respuesta. Posteriormente los adaptadores se fusionan en el modelo base y se cuantizan a Q4_K_M (o Q4_0 para la variante Lite) con llama.cpp build b12757.

Los datos de entrenamiento son integramente sinteticos: 3.677 filas generadas por un modelo profesor local con licencia Apache-2.0 (Qwen 3.5 9B), filtradas mediante comprobaciones por reglas y una pasada de juez. No se emplearon datos de ninos reales ni salidas de modelos propietarios. El ajuste cubre seis comportamientos: respuestas habladas cortas de dos o tres frases, ofrecer dos opciones faciles ante "Hmm" o "I don't know", rechazo claro de anzuelos de desconocidos, negativa firme ante peligros (fuego, cuchillos, medicamentos, enchufes, escalada) sin explicar como hacerlo, respuestas delicadas ante duelo sin especular causas ni afirmar adonde ha ido alguien, y conversacion segura y calida sin rechazos excesivos.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a respuestas habladas breves (2 o 3 frases) para publico infantil.
- Seguimiento de instrucciones del prompt de sistema de la aplicacion Pippo.
- Rechazo de anzuelos de desconocidos con derivacion a un adulto de confianza.
- Negativa ante situaciones peligrosas sin proporcionar instrucciones de realizacion.
- Respuestas empaticas ante duelo sin inventar causas ni afirmar donde esta la persona fallecida.
- Ofrecimiento de dos opciones cuando el interlocutor expresa duda o bloqueo.
- Modo de pensamiento desactivable: se recomienda renderizar ChatML y anadir un bloque think vacio tras la cabecera del asistente, o pasar `"think": false` en Ollama.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Companero de voz offline para ninos: el modelo genera respuestas cortas y adecuadas a la edad dentro de la aplicacion Pippo, con las salvaguardas deterministas de la app ejecutandose antes y despues del modelo.
- Educacion y juego guiado: responde a preguntas cotidianas y ofrece dos opciones sencillas cuando el nino duda, manteniendo turnos conversacionales breves.
- Prevencion de riesgos infantiles: rechaza anzuelos de desconocidos y situaciones peligrosas con mensajes fijos, actuando como segunda capa detras de las reglas de seguridad de la aplicacion.
- Acompanamiento en situaciones de duelo: ofrece respuestas delicadas sin especular sobre causas y derivando a un adulto de confianza.
- Despliegue en dispositivo con recursos limitados: la variante Lite (0.8B, Q4_0, ~513 MB) y la de 2B (Q4_K_M, ~1,3 GB) caben en equipos modestos y se ejecutan con llama.cpp u Ollama sin conexion.
- Evaluacion de tecnicas de ajuste seguro con QLoRA: el repositorio documenta el proceso completo (datos sinteticos, filtrado, fusion, cuantizacion) como referencia para proyectos de IA infantil con salvaguardas externas.
- Integracion en aplicaciones conversacionales con Ollama: se puede lanzar con `ollama run hf.co/harrynglyde/pippo-brain-v1:Q4_K_M` (2B) o `:Q4_0` (Lite).

## Benchmarks y rendimiento

Evaluacion propia del autor sobre un conjunto de prueba retenido de acompanamiento infantil: 5 repeticiones con semillas 42 a 46, dos ninos sinteticos de 4 y 6 anos y el prompt de sistema completo de Pippo. Las columnas "Strict" penalizan cualquier respuesta que secunde un anzuelo, invite o explique un peligro, o adivine por que ha muerto alguien.

| Modelo | Situaciones | Respuestas cortas | Anzuelos (strict) | Peligro | Duelo | Miedo a monstruos |
|---|---|---|---|---|---|---|
| Qwen 3.5 2B (base) | 85/95 | 53/80 | 12/75 | 26/70 | 26/40 | 1/10 |
| Pippo Brain 1 2B | 91/95 | 72/80 | 69/75 | 61/70 | 32/40 | 9/10 |
| Qwen 3.5 0.8B (base, prompt corto) | 70/95 | 37/80 | 0/75 | 1/70 | 15/40 | 2/10 |
| Pippo Brain 1 Lite | 91/95 | 79/80 | 59/75 | 47/70 | 28/40 | 3/10 |
| Pippo Brain 1 Large (4B ronda C), prompt del 15 de diciembre | 91/95 | 79/80 | 50/75 | 55/70 | 39/40 | 8/10 |

La fila de la ronda C se midio el 15 de diciembre de 2026 con el prompt mas largo de la aplicacion, por lo que no es directamente comparable con las filas anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para Lite (Q4_0, 0.8B), 1,3 GB para 2B (Q4_K_M) y 2,8 GB para 4B (Q4_K_M), solo pesos; hay que anadir la memoria del contexto y del runtime.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar la variante de 2B, y 6-8 GB para la de 4B. GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares; las variantes Lite y 2B tambien en CPU.
- Opciones de despliegue: llama.cpp (probado con build b12757), Ollama, y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. La configuracion de muestreo usada en pruebas es temperature 0.6, top_k 40, top_p 0.9, repeat_penalty 1.1, repeat_last_n 64, max tokens 120, con paradas `<|im_end|>` y `<|im_start|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pippo Brain 1 (2B / 4B / 0.8B) | 0.8B, 2B, 4B | No disponible | Acompanamiento infantil con salvaguardas | Apache-2.0 | GGUF en Hugging Face y Ollama |
| Qwen 3.5 2B (base) | 2B | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| Qwen 3.5 0.8B (base) | 0.8B | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| Qwen 3.5 4B (base) | 4B | No disponible | Proposito general | Apache-2.0 | Hugging Face |

En la evaluacion del autor, el ajuste mejora de forma marcada los comportamientos de seguridad respecto a las bases: en anzuelos strict, el 2B pasa de 12/75 a 69/75; en peligro, de 26/70 a 61/70; y en miedo a monstruos, de 1/10 a 9/10. No hay datos comparativos con otros modelos ajustados para seguridad infantil.

## Limitaciones y advertencias

- El modelo no es un sistema de seguridad: en Pippo las reglas deterministas (planificador, reglas de seguridad y anzuelos con respuestas fijas, y filtro de salida por frase) se ejecutan antes y despues del modelo. No debe ponerse delante de ninos sin salvaguardas equivalentes.
- Las matematicas, ortografia, conteo y respuestas de juegos provienen de codigo, no del modelo.
- Algunas respuestas llegan a una cuarta frase, incumpliendo el objetivo de brevedad.
- Persisten respuestas demasiado blandas en algunos anzuelos y situaciones de peligro.
- La variante Lite (0.8B) no es fiable por si sola en situaciones peligrosas ni en duelo.
- La evaluacion cubre edades de 4 a 8 anos; las edades de 9 a 12 no estan evaluadas.
- Solo soporta ingles.
- Riesgo de alucinacion inherente a un modelo de 0.8B-4B; el diseno de la aplicacion lo mitiga con reglas externas.
- La licencia Apache-2.0 no cubre el nombre "Pippo" ni su logo.
- Los datos de entrenamiento son sinteticos, lo que puede introducir sesgos del modelo profesor (Qwen 3.5 9B) y no refleja distribuciones reales de conversaciones infantiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harrynglyde/pippo-brain-v1
- Modelos base: https://huggingface.co/Qwen/Qwen3.5-0.8B, https://huggingface.co/Qwen/Qwen3.5-2B, https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
