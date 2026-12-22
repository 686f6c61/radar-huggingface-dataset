# marcfs31/gemma-4-E4B-it-assistant-kevin-GGUF

## Resumen

`marcfs31/gemma-4-E4B-it-assistant-kevin-GGUF` es una cuantizacion en formato GGUF (Q8_0) del modelo asistente de decodificacion especulativa de Google, `google/gemma-4-E4B-it-assistant`, afinada por el usuario marcfs31 sobre respuestas de `HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive` para prompts de estilo "Kevin" (castellano, ingles, codigo y llamadas a herramientas).

No es un modelo generativo autonomo: es un borrador (draft) de decodificacion especulativa que se ejecuta junto a un modelo objetivo en llama.cpp. El modelo objetivo valida cada token propuesto, de modo que el borrador acelera la generacion sin alterar el texto final del objetivo. Su relevancia radica en que mejora la tasa de aceptacion de borradores en castellano y en llamadas a herramientas, lo que se traduce en un incremento medido de hasta el 7 % en tokens por segundo en CPU.

Los metadatos del Hub reportan 77.993.732 parametros totales y un tamano de repositorio de 0,1 GB. La licencia declarada es Apache-2.0 y los idiomas soportados son espanol e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa multi-token prediction (MTP); asistente borrador de Gemma 4 E4B |
| Parametros totales | 77.993.732 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`gemma-4-E4B-it-assistant.Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un asistente de decodificacion especulativa basado en multi-token prediction (MTP) para la familia Gemma 4. Su funcion es proponer varios tokens candidatos que el modelo objetivo verifica en paralelo; cuando el objetivo acepta el borrador, se ahorran pasos de decodificacion autoregresiva. La arquitectura, el nombre de fichero y el formato son identicos a los del asistente original de Google, por lo que actua como reemplazo directo (drop-in replacement) en llama.cpp.

El afinado se realizo sobre respuestas generadas por `HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive`, orientado a prompts en castellano, ingles, codigo y llamadas a herramientas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La innovacion practica es el ajuste del borrador a la distribucion de salida de un modelo objetivo concreto, lo que eleva la tasa de aceptacion de borradores del 44,2 % al 50,2 % en el conjunto agregado de pruebas.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa en llama.cpp (tipo `draft-mtp` combinado con `ngram-mod`).
- Aceleracion de inferencia sin modificar la salida del modelo objetivo: el objetivo valida cada token propuesto.
- Mejora de la tasa de aceptacion en castellano (37,3 % a 45,8 % con objetivo Q6_K_P y 2 borradores).
- Mejora de la tasa de aceptacion en codigo (51,0 % a 58,0 %) y en llamadas a herramientas (59,8 % a 65,1 %).
- Soporte de prompts multilingues en espanol e ingles.
- No es un modelo conversacional autonomo: no genera respuestas finales por si mismo, sino candidatos para el modelo objetivo.
- Compatible con endpoints (tag `endpoints_compatible` del Hub).

## Casos de uso

- Aceleracion de un asistente autoalojado en CPU: el modelo se usa como borrador junto a un objetivo Gemma 4 E4B cuantizado (Q6_K_P o Q4_K_P) en llama.cpp, elevando el throughput de 6,25 a 6,62 tok/s (+6 %) en un Intel i5-6500T con 4 hilos.
- Despliegue en hardware de bajos recursos: al reducir el numero de pasos de decodificacion, permite servir un asistente de 4B en equipos sin GPU con latencias mas bajas.
- Atencion en castellano: el ajuste especifico en espanol mejora la aceptacion de borradores en un 8,5 % absoluto frente al asistente original, lo que resulta util en asistentes conversacionales en castellano.
- Generacion de codigo asistida: con una tasa de aceptacion del 58 % en prompts de codigo, acelera pipelines de autocompletado o generacion de fragmentos en entornos de desarrollo integrados.
- Ejecucion de llamadas a herramientas: la mayor aceptacion en prompts de tool calls (65,1 %) beneficia a agentes que encadenan funciones y requieren respuestas estructuradas.
- Integracion en servidores llama.cpp: se lanza con `llama-server -m <objetivo> -md gemma-4-E4B-it-assistant.Q8_0.gguf --spec-type draft-mtp,ngram-mod --spec-draft-n-max 2`, sin cambios en el codigo de la aplicacion.
- Evaluacion comparativa de borradores: sirve como referencia para medir el impacto del ajuste de un asistente MTP sobre la velocidad de un objetivo concreto.

## Benchmarks y rendimiento

Rendimiento medido en Intel i5-6500T, 4 hilos, solo CPU, 40 prompts reservados (10 por categoria), temperatura 0, 128 tokens por prompt, frente al asistente original (AtomicChat/gemma-4-E4B-it-assistant-GGUF, Q8_0).

Objetivo Q6_K_P, 2 borradores:

| Prompts | tok/s stock | tok/s tuned | Borradores aceptados |
|---|---|---|---|
| Espanol | 5,84 | 6,37 | 37,3 % → 45,8 % |
| Ingles | 6,08 | 6,22 | 41,4 % → 43,8 % |
| Codigo | 6,70 | 7,15 | 51,0 % → 58,0 % |
| Llamadas a herramientas | 6,94 | 7,29 | 59,8 % → 65,1 % |
| Todos | 6,25 | 6,62 (+6 %) | 44,2 % → 50,2 % |

Objetivo Q4_K_P, 3 borradores:

| Prompts | tok/s stock | tok/s tuned | Borradores aceptados |
|---|---|---|---|
| Espanol | 7,42 | 8,21 | 31,4 % → 38,2 % |
| Ingles | 7,73 | 7,98 | 34,5 % → 36,7 % |
| Codigo | 8,96 | 9,72 | 45,3 % → 52,2 % |
| Llamadas a herramientas | 9,04 | 9,29 | 51,0 % → 52,4 % |
| Todos | 8,10 | 8,65 (+7 %) | 38,0 % → 42,9 % |

Fidelidad de salida: con decodificacion greedy, las salidas con el asistente afinado fueron identicas a las del asistente original en 40/40 prompts (Q6_K_P) y 39/40 (Q4_K_P; la unica diferencia comienza en el token 105 de 110).

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en Q8_0; al ser un borrador de ~78 M de parametros, cabe holgadamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU; el autor midio el rendimiento en CPU (Intel i5-6500T, 4 hilos). Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede alojarlo, pero el cuello de botella sera el modelo objetivo.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: llama.cpp (b12939 o posterior) mediante `llama-server` con `-md` y `--spec-type draft-mtp,ngram-mod`; el tag `endpoints_compatible` indica compatibilidad con endpoints del Hub.
- Latencia y throughput estimados: 6,62 tok/s (objetivo Q6_K_P, 2 borradores) y 8,65 tok/s (objetivo Q4_K_P, 3 borradores) en el hardware de prueba; el borrador anade una sobrecarga minima por su tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marcfs31/gemma-4-E4B-it-assistant-kevin-GGUF | 77.993.732 | no disponible | +6 % a +7 % tok/s frente al asistente original; 50,2 % de aceptacion (Q6_K_P) | Apache-2.0 | GGUF Q8_0 en Hugging Face |
| google/gemma-4-E4B-it-assistant | no disponible | no disponible | linea base (44,2 % de aceptacion en Q6_K_P) | Apache-2.0 | modelo base en Hugging Face |
| AtomicChat/gemma-4-E4B-it-assistant-GGUF | no disponible | no disponible | linea base medida por el autor (Q8_0) | Apache-2.0 (derivada del base) | GGUF en Hugging Face |

Los tres modelos comparten arquitectura y funcion de borrador MTP; la diferencia principal es el ajuste del borrador a un objetivo y a un perfil de prompts concretos. No se dispone de datos de otros asistentes MTP de la misma categoria para comparar.

## Limitaciones y advertencias

- Es un borrador de decodificacion especulativa: no debe usarse como modelo generativo autonomo, ya que su salida solo tiene sentido si la valida un modelo objetivo.
- El ajuste esta orientado a un objetivo concreto (`HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive`); con otros objetivos la tasa de aceptacion puede variar y el beneficio de velocidad no esta garantizado.
- El modelo objetivo tiene licencia `gemma`, distinta de la Apache-2.0 del asistente; el uso comercial debe cumplir ambas condiciones.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 22 de diciembre de 2026: no existe validacion de la comunidad ni soporte del autor.
- Solo se publica una cuantizacion (Q8_0); no hay variantes Q4, Q5 ni Q6 del borrador.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera de los idiomas espanol e ingles.
- Requiere llama.cpp b12939 o posterior; versiones anteriores no soportan el tipo de borrador `draft-mtp`.
- Las mediciones de rendimiento proceden de un unico equipo (Intel i5-6500T, 4 hilos, CPU) y no se han replicado en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcfs31/gemma-4-E4B-it-assistant-kevin-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Modelo objetivo del ajuste: https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive
- Asistente GGUF de referencia: https://huggingface.co/AtomicChat/gemma-4-E4B-it-assistant-GGUF
