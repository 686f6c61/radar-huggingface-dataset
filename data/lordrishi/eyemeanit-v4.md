# lordrishi/eyemeanit-v4

## Resumen

EyeMeanIt v4 es un adaptador LoRA desarrollado por lordrishi (Rishikesh Bharat Koli) sobre el modelo base Qwen/Qwen3.5-4B, orientado a tecnologia asistencial para personas con ELA o paralisis cerebral que se comunican mediante teclados de seguimiento ocular (eye-gaze). El problema que resuelve es concreto: estos usuarios escriben solo la inicial de cada palabra para ahorrar esfuerzo, y el temblor del seguimiento ocular provoca pulsaciones erroneas en teclas vecinas del teclado QWERTY, de modo que "n s p" (no sugar please) puede convertirse en "m s p" (more sugar please) y cambiar el significado de forma critica.

El adaptador recibe el contexto de la conversacion (por ejemplo, la ultima frase del cuidador) y las letras tecleadas, y devuelve hasta tres frases candidatas que encajan con esas letras tolerando deslizamientos oculares. Ademas emite una senal `safety_ambiguous` cuando dos candidatas tienen significados opuestos o criticos para la seguridad, para que la aplicacion muestre ambas opciones como botones grandes en lugar de adivinar.

El modelo es relevante por su enfoque de seguridad en un dominio de alto riesgo y por su eficiencia: se ejecuta en CPU de portatil con cuantizacion de 4 bits y el adaptador en f16 sin fusionar, con un tiempo de 5-6 segundos por mensaje en un i5 de 15 W. Fue construido para el reto Adaption x HackCulture Adaptive Intelligence Challenge (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | 42.467.328 (adaptador); modelo base Qwen3.5-4B |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (configuracion de llama-server en el ejemplo) |
| Tipos de cuantizacion | Base en Q4_K_M (4 bits); adaptador en f16; tambien disponible en PEFT safetensors |
| Idiomas soportados | en (ingles), hi (hindi/Hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador f16), safetensors (PEFT) |

## Arquitectura y entrenamiento

EyeMeanIt v4 no es un modelo completo sino un adaptador LoRA de rango 32 y alpha 64, entrenado durante 5 epocas sobre 6.000 filas, sobre Qwen3.5-4B. La generacion de datos combino dos fuentes: 201 plantillas semilla escritas a mano que se expandieron mediante Adaption Adaptive Data hasta 3.805 plantillas cortas de respuesta AAC en primera persona (ingles y Hinglish), junto con pares de contexto que invierten el significado. Las etiquetas de abreviaturas, deslizamientos oculares y el flag `safety_ambiguous` se calcularon por codigo a partir de la geometria del teclado, nunca se generaron de forma automatica, y las frases de test nunca se subieron al sistema.

El ajuste fino lo realizo Adaption AutoScientist en modo raw, usando las etiquetas tal cual. Una innovacion tecnica destacable es la recomendacion explicita de no fusionar el adaptador con el modelo base antes de recuantizar: los cambios del LoRA son del orden del redondeo de 4 bits, y fusionar y recuantizar degrada el rendimiento (top-3 en pares de contexto invertido cae del 35% al 13%). Por eso el despliegue correcto es el adaptador en f16 aplicado sobre el base Q4_K_M via llama.cpp.

## Capacidades

- Expansion de abreviaturas AAC: convierte iniciales tecleadas (por ejemplo "m s") en hasta tres frases completas plausibles.
- Tolerancia a errores de seguimiento ocular: modela sustituciones por teclas vecinas, letras omitidas y letras duplicadas.
- Deteccion de ambiguedad critica: emite `safety_ambiguous` cuando dos candidatas tienen significados opuestos o de seguridad (no/more, do/don't, start/stop, on/off, llamada de ayuda).
- Salida estructurada en JSON: `{"candidates": [...], "safety_ambiguous": bool}`.
- Condicionamiento por contexto conversacional: usa la ultima linea del cuidador para desambiguar.
- Soporte multilingue limitado: ingles y Hinglish (hindi romanizado).
- Modo thinking desactivado por diseno (`enable_thinking: False`).
- No soporta tool calling, agentes multi-paso ni vision segun la informacion disponible.

## Casos de uso

- Comunicacion asistencial en tiempo real: la aplicacion integra el adaptador en un servidor llama.cpp local y, ante cada mensaje tecleado con la mirada, muestra hasta tres frases candidatas para que el usuario elija con botones grandes, reduciendo el esfuerzo de escritura.
- Prevencion de errores criticos en salud: cuando el usuario teclea letras que encajan tanto con "no sugar" como con "more sugar", el flag `safety_ambiguous` obliga a la app a preguntar antes de actuar, evitando decisiones peligrosas sobre dieta o medicacion.
- Despliegue en hardware de bajo consumo: al correr en CPU de portatil (i5 de 15 W, 8 hilos) con base Q4_K_M y adaptador f16, permite instalaciones en entornos domesticos o residencias sin GPU dedicada.
- Investigacion en AAC y tecnologia asistencial: el benchmark lordrishi/eyemeanit-bench y el repositorio permiten reproducir resultados y comparar variantes del adaptador.
- Soporte bilingue para comunidades del sur de Asia: el rendimiento en Hinglish (top-3 del 11,7%) permite atender a usuarios que mezclan ingles e hindi romanizado en su comunicacion diaria.
- Prototipado rapido de interfaces de accesibilidad: la salida JSON estricta y el prompt fijo facilitan integrar el modelo en aplicaciones web o moviles mediante la API compatible de llama-server.
- Validacion de seguridad en pipelines de IA asistencial: el chequeo adicional `grade.letter_check` del repositorio reduce las preguntas innecesarias del 43% al 7,4% en filas seguras, un patron reutilizable en otros sistemas de alto riesgo.

## Benchmarks y rendimiento

Resultados en tests retenidos, con base en 4 bits sobre CPU de portatil y decodificacion greedy:

| Test | Base Qwen3.5-4B | EyeMeanIt v4 |
|---|---|---|
| Mensajes cotidianos con deslizamientos simulados (222): top-1 | 6,8% | 17,6% |
| Pares de contexto invertido (27): frase correcta en top-3 | 11,1% | 35,2% |
| Los 15 mensajes donde un deslizamiento invierte el significado: protegidos / invertidos | 0 / 4 | 5 / 0 |
| Significado erroneo en primera posicion, sobre 460 filas (vs mismos datos sin etiquetas ruidosas) | 27 | 2 |
| Frase correcta en top-3, sobre 460 filas (vs solo semillas, sin Adaptive Data) | 71 | 122 |
| Filas en Hinglish, top-3 | 1,7% | 11,7% |
| Tiempo por mensaje, 8 hilos, i5 de 15 W | no disponible | 5-6 s |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo base en Q4_K_M ocupa aproximadamente 2,5-3 GB en RAM y el adaptador f16 es de 0,3 GB.
- GPU recomendadas: no aplica para el despliegue de referencia; cualquier GPU con al menos 4-6 GB permitiria acelerar la inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el caso objetivo es CPU.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), PEFT con transformers para el adaptador safetensors, y potencialmente Ollama o TGI con conversion adicional.
- Latencia y throughput: 5-6 segundos por mensaje en un i5 de 15 W con 8 hilos; sin datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EyeMeanIt v4 | 42,5 M (adaptador LoRA) | 4096 | Expansion AAC con seguridad | apache-2.0 | Hugging Face, Kaggle, GitHub |
| Qwen3.5-4B (base) | 4 B | no disponible | Generacion de texto general | no disponible | Hugging Face |
| Adaptadores AAC genericos | no disponible | no disponible | Expansion de abreviaturas sin flag de seguridad | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada; la comparativa con el modelo base se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- Rendimiento modesto en terminos absolutos: top-1 del 17,6% en mensajes cotidianos y top-3 del 35,2% en pares de contexto invertido; no es un sistema de sustitucion total, sino de asistencia con eleccion humana.
- Cobertura linguistica limitada a ingles y Hinglish; no soporta castellano ni otros idiomas.
- Dependencia de la geometria QWERTY: los deslizamientos modelados asumen teclado QWERTY estadounidense, por lo que otros layouts pueden degradar el rendimiento.
- Requiere el prompt exacto documentado, en un unico turno de usuario y con thinking desactivado; variaciones pueden alterar la salida.
- Riesgo de alucinacion en candidatas que no encajan con las letras tecleadas; el chequeo `grade.letter_check` de la aplicacion es necesario para filtrar.
- Fusionar el adaptador y recuantizar a 4 bits destruye la mayor parte del aprendizaje (top-3 cae del 35% al 13%).
- Sesgos potenciales derivados de las plantillas semilla y de la expansion automatica con Adaption Adaptive Data, no evaluados en la informacion disponible.
- Uso comercial permitido por la licencia apache-2.0, pero el modelo es un adaptador de investigacion con 140 descargas y 0 likes; no hay evidencia de validacion clinica.
- No apto como unico canal de comunicacion en contextos medicos sin supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/lordrishi/eyemeanit-v4
- Repositorio GitHub: https://github.com/Rishikoli/Eyemeanit
- Resultados detallados: https://github.com/Rishikoli/Eyemeanit/blob/main/RESULTS.md
- Benchmark: https://huggingface.co/datasets/lordrishi/eyemeanit-bench
- Kaggle: https://www.kaggle.com/models/rishikeshbharatkoli/eyemeanit-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
