# Houzeric/mini-gpt-french-55m-mixcmd

## Resumen

mini-gpt-french-55m-mixcmd es un modelo de lenguaje causal de 54,67 millones de parámetros desarrollado por Houzeric, obtenido mediante ajuste fino supervisado (SFT) sobre el modelo base mini-gpt-french-55m, preentrenado desde cero con aproximadamente 1.000 millones de tokens en francés. Su propósito es muy concreto: traducir peticiones en francés sobre una mezcla musical a un lenguaje de comandos para una consola de mezclas de 15 canales (lead, backing, vox_rest, kick, snare, toms, hh, ride, crash, drums_rest, bass, guitar, piano, other y residual, más los grupos vox, drums, inst y all).

El modelo emplea una arquitectura transformer causal tipo mini-GPT con el tokenizador de CamemBERT (sin llaves, por lo que el formato de salida no es JSON sino operaciones separadas por punto y coma, como `gain bass +2 ; pan guitar -60`). Está pensado para un estudio de remezclado por stems: se ejecuta en CPU en torno a 25 ms por petición, lo que lo hace adecuado para una interacción de baja latencia en local sin GPU.

Su relevancia radica en que demuestra un caso de uso de IA totalmente local y de tamaño reducido (repositorio de 0,2 GB) para parsing semántico en un dominio cerrado, con una evaluación manual reportada de 50/54 y un 99,3 % sobre 300 peticiones sintéticas del generador. No obstante, es un modelo estrecho: fuera de ese lenguaje de comandos no resulta útil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (mini-GPT), con tokenizador CamemBERT; token especiales de chat añadidos al vocabulario |
| Parametros totales | 54.670.848 (54,67 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la generación de ejemplo usa `max_new_tokens=48`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatibles con cuantización estándar de llama.cpp/GGUF, no documentada por el autor) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mini-gpt-french-55m, un transformer causal entrenado desde cero sobre aproximadamente 1.000 millones de tokens de francés. Sobre esa base se realizó un ajuste fino supervisado (SFT) durante 2 épocas con tamaño de lote 64, tasa de aprendizaje 2e-4, pérdida calculada únicamente sobre los tokens de respuesta y 4 tokens de chat añadidos al vocabulario. El entrenamiento completo consumió unos 30 minutos en un Apple M4 Pro.

El conjunto de datos de ajuste está formado por 60.000 pares sintéticos petición → operaciones generados con plantillas que cubren: verbos en tres formas (*monte*, *montez*, *peux-tu monter*), quejas (*la basse est trop faible*), expresiones idiomáticas (*passer devant*, *en retrait*), entre una y tres operaciones por petición, distintos nombres por canal (*la contrebasse*, *le bassiste*), erratas, acentos ausentes, mayúsculas y aperturas vacías. Un 7 % de las muestras corresponden a peticiones ajenas a la mezcla, respondidas con `none`, procedentes de conversación escrita a mano, frases aleatorias de Wikipedia y FineWeb-2, y pulsaciones de teclado aleatorias. El lenguaje de comandos incluye `gain`, `set`, `pan`, `mute`, `unmute`, `solo`, `unsolo`, `reset` y `none`, con importes fijos asociados a adverbios: *un peu* 2 dB, sin adverbio 4 dB, *beaucoup* 8 dB, *à fond* / *au max* el máximo del fader, *au minimum* el mínimo, y paneo *un peu* 30, *à gauche* 60, *complètement* 100.

## Capacidades

- Generación de texto en francés en el dominio restringido de comandos de mezcla musical.
- Parsing semántico de peticiones en lenguaje natural a operaciones de consola (`gain`, `set`, `pan`, `mute`, `unmute`, `solo`, `unsolo`, `reset`, `none`).
- Comprensión de expresiones idiomáticas y coloquiales francesas relacionadas con audio (*passer devant*, *en retrait*, *à fond*, *au max*).
- Tolerancia a erratas, mayúsculas y acentos ausentes en las peticiones.
- Clasificación de peticiones ajenas a la mezcla devolviendo `none`.
- Capacidad multilingüe: no disponible fuera del francés.
- Tool calling, function calling, agentes y razonamiento multietapa: no disponibles; el modelo está restringido a un único formato de salida.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Estudio de remezclado por stems en local: el modelo traduce la instrucción en francés del ingeniero o músico a operaciones sobre los 15 canales del proyecto, con un coste aproximado de 25 ms por petición en CPU, lo que permite integrarlo en la interfaz de mezcla sin GPU.
- Asistente de voz para mezcladores de mesa: al ejecutarse en CPU y mantener latencias bajas, puede acoplarse a un pipeline de reconocimiento de voz para ejecutar comandos como *«monte un peu la basse et coupe les chœurs»* sin salir del equipo.
- Corrección rápida mediante lenguaje natural: convierte quejas como *«la basse est trop faible»* en `gain bass +4` para que el usuario afine la mezcla sin tocar faders manualmente.
- Pruebas automáticas de regresión en un pipeline de audio: el modelo puede procesar lotes de peticiones anotadas contra un conjunto de referencia para detectar cambios de comportamiento antes de desplegar una nueva versión del motor de mezcla.
- Filtrado de intención en aplicaciones de audio: las peticiones que no tratan de la mezcla se responden con `none`, lo que permite descartar tráfico irrelevante antes de invocar operaciones sobre los faders.
- Investigación sobre parsing semántico en dominios cerrados: sirve como referencia de SFT en un modelo de 55 M parámetros entrenado desde cero en francés, útil para estudiar la frontera entre generalización y sobreajuste con datos sintéticos.
- Aprendizaje y demostraciones docentes: su huella de 0,2 GB permite ejecutarlo en portátiles y mostrar de extremo a extremo un caso de ajuste supervisado con un lenguaje de comandos explícito.

## Benchmarks y rendimiento

Evaluación manual con decodificación greedy, coincidencia exacta de las operaciones en cualquier orden, sobre 54 peticiones escritas antes del conjunto de entrenamiento y nunca usadas para modificarlo:

| Categoría | Puntuación |
|---|---|
| Frases generadas por la plantilla | 10/10 |
| *à fond*, *au max*, *au minimum* | 8/8 |
| Nombres de instrumentos y músicos del vocabulario | 10/10 |
| Palabras nunca vistas en entrenamiento (tuba, harpe, cornemuse, trompettiste, saxophoniste, claviériste) | 3/6 |
| Frases nuevas (*inaudible*, *laisse juste…*, *ne garde que…*) | 7/8 |
| No relacionadas con la mezcla → `none` | 8/8 |
| Erratas y mayúsculas | 4/4 |
| **Total** | **50/54** |

Además, sobre 300 peticiones nuevas del generador de plantillas, el resultado reportado es del 99,3 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de 54,67 M de parámetros y un repositorio de 0,2 GB, la inferencia cabe en cualquier GPU consumer (incluso integrada) y funciona completamente en CPU.
- GPU recomendadas: no se especifican; el autor indica ejecución en CPU con aproximadamente 25 ms por petición. Cualquier GPU con unos pocos cientos de MB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en cualquier tarjeta consumer, integrada o en CPU, dado su tamaño.
- Opciones de despliegue: transformers con `trust_remote_code=True` (según el ejemplo del autor); despliegue en formato GGUF mediante llama.cpp u Ollama sería viable técnicamente, aunque el autor no lo documenta; vLLM o TGI no están documentados para este modelo.
- Latencia y throughput estimados: unos 25 ms por petición en CPU según el autor; el throughput no está cuantificado.

## Comparativa con modelos similares

No se han documentado modelos comparables de la misma categoría (mini-GPT en francés orientado a parsing semántico de comandos de mezcla) en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mini-gpt-french-55m-mixcmd | 54,67 M | No disponible | 50/54 manual, 99,3 % sobre generador | Apache 2.0 | Hugging Face |
| mini-gpt-french-55m (modelo base) | No disponible en la ficha | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo estrecho: fuera del lenguaje de comandos de mezcla descrito no ofrece resultados útiles.
- Los instrumentos nunca vistos en entrenamiento se asignan a un canal incorrecto; el ejemplo documentado es tuba → piano.
- Algunas peticiones reales formuladas de forma poco habitual se rechazan con `none`, como *«la voix est un peu cachée»*.
- Riesgo de alucinación sustituido por riesgo de mala asignación de canal o de operación: el autor recomienda mostrar las operaciones al usuario antes de aplicarlas.
- No se documenta la longitud de contexto soportada, lo que limita el diseño de conversaciones largas o histórico extenso.
- Solo soporta francés; la calidad en otros idiomas no está evaluada y no debe asumirse.
- No dispone de tool calling ni de razonamiento multietapa; su salida es un único bloque de operaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene señalar que el tokenizador de CamemBERT incorporado puede arrastrar condiciones propias de su licencia original, no detalladas en la información disponible.
- La evaluación procede del propio autor y de conjuntos escritos a mano; no hay resultados reproducibles con benchmarks estándar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Houzeric/mini-gpt-french-55m-mixcmd
- Modelo base: https://huggingface.co/Houzeric/mini-gpt-french-55m
- Repositorio del autor: no disponible
- Paper o artículo blog: no disponible
- Demo: no disponible
