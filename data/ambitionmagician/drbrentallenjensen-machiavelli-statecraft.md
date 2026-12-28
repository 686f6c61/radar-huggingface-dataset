# ambitionmagician/drbrentallenjensen-machiavelli-statecraft

## Resumen

`ambitionmagician/drbrentallenjensen-machiavelli-statecraft` es un ajuste fino (LoRA fusionado) del modelo base `HuggingFaceTB/SmolLM2-360M-Instruct` de Hugging Face, especializado en análisis de Maquiavelo y teoría política clásica (statecraft). Lo publica el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research, y se distribuye como un único archivo GGUF cuantizado en Q4_K_M de 271 MB (270.590.400 bytes), pensado para ejecutarse en local sin conexión mediante Ollama o cualquier runner compatible con llama.cpp.

El modelo resuelve un problema muy acotado: ofrecer respuestas en inglés, de orientación didáctica, sobre los conceptos y argumentos de *El príncipe* y los *Discursos sobre la primera década de Tito Livio* (virtù, fortuna, ocasione, necesidad, milicias ciudadanas frente a mercenarios, principados nuevos frente a hereditarios, repúblicas frente a principados). No es un modelo de propósito general: es un especialista de un solo tema, con 361.821.120 parámetros de pesos completos según los metadatos del Hub, y su utilidad real depende de tratarlo como material de estudio y no como autoridad.

Es relevante como ejemplo de ajuste fino de bajo coste sobre un modelo pequeño (LoRA r16, 300 pasos, entrenamiento en CPU con fp32), documentado con un recibo de evaluación sellado antes del entrenamiento. Su valor para desarrolladores e investigadores está menos en el rendimiento bruto que en la transparencia del proceso: el autor publica el conjunto de entrenamiento (228 filas, 10 de validación), el formato de prompt y la métrica obtenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct; no se detalla en la ficha del autor) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la longitud de secuencia usada en entrenamiento fue de 256 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`drbrentallenjensen-machiavelli-statecraft-Q4_K_M.gguf`, 271 MB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `HuggingFaceTB/SmolLM2-360M-Instruct` (snapshot `a10cc151`) y le aplica un adaptador LoRA fusionado posteriormente, cuantizado a GGUF Q4_K_M. Los detalles del adaptador son: rango r16, alpha 32, módulos objetivo all-linear, 300 pasos, tamaño de lote efectivo 8, longitud de secuencia 256, tasa de aprendizaje 2e-4 y entrenamiento completo en CPU con precisión fp32, finalizado el 27 de diciembre de 2026. El conjunto de entrenamiento consta de 228 filas (80 filas de un banco de profesores en la nube, más variantes de currículum y tarjetas temáticas), con 10 filas de validación; se describe como un paquete sintético pequeño y variado.

El formato de prompt usado tanto en entrenamiento como en la plantilla de Ollama es `### Instruction:` / `### Response:`. La evaluación se realizó sobre un examen sellado de 40 elementos, congelado antes del entrenamiento (sha256 `2cf4303ab5d9adb5b8bc1f9b9d519d2ebe9cf0b34333b895f4cb37a06eb5ec4d`), con decodificación greedy, máximo de 192 tokens nuevos y métrica de token-set F1, comparando el modelo base con el ajustado. No se reportan innovaciones de arquitectura propias: la contribución es exclusivamente el ajuste de dominio.

## Capacidades

- Explicación de conceptos de Maquiavelo en contexto: virtù, fortuna, occasione y necesidad.
- Comparación de *El príncipe* con los *Discursos*: principado frente a república.
- Recorrido capítulo a capítulo de un argumento, señalando sus asunciones.
- Contraste del argumento de la milicia ciudadana con fuerzas mercenarias y auxiliares.
- Generación de material de estudio a partir de un pasaje: preguntas de repaso, listas de comprobación y ejercicios de comparación.
- Distinción entre lo que Maquiavelo escribió y la caricatura posterior de "maquiavélico".
- Generación de texto conversacional en inglés con formato instructivo `### Instruction:` / `### Response:`.
- Ejecución completamente en local y sin conexión (etiqueta `offline`), compatible con runners de llama.cpp y con Ollama.
- No se documentan capacidades de tool calling, agentes, visión, audio, razonamiento en modo explícito ni multilingüismo más allá del inglés.

## Casos de uso

- Apoyo a estudiantes de historia de las ideas: el modelo responde preguntas dirigidas sobre virtù y fortuna y devuelve explicaciones en inglés que se pueden contrastar con una traducción de *El príncipe*; su tamaño de 271 MB permite tenerlo abierto mientras se lee.
- Preparación de seminarios: a partir de un pasaje concreto, el modelo propone preguntas de estudio y listas de comprobación para llevar preparadas a clase, lo que ahorra trabajo de redacción al docente.
- ejercicios de contraste entre obras: pedir una comparación entre el principado de *El príncipe* y la república de los *Discursos* como base de un ejercicio escrito, verificando después las citas en las fuentes.
- Análisis de textos clásicos en entornos sin conexión: al ser un GGUF Q4_K_M que corre en CPU, encaja en aulas, bibliotecas o equipos portátiles con GPU integrada sin depender de API externas ni de cuentas.
- Integración en aplicaciones de estudio personales basadas en llama.cpp: un asistente de lectura que envía prompts con el formato `### Instruction:` y muestra la respuesta junto al texto original.
- Detección de la caricatura maquiavélica en textos divulgativos: usar el modelo para distinguir afirmaciones atribuidas a Maquiavelo de lo que realmente escribió, con la advertencia de verificar las fuentes primarias.
- Evaluación metodológica de ajustes finos: el repositorio sirve como referencia reproducible de un LoRA pequeño (r16, 300 pasos, entrenamiento en CPU) con examen sellado y métrica token-set F1, útil para investigar el impacto de ajustes sintéticos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es un examen sellado de 40 elementos con token-set F1:

| Evaluacion | Token-set F1 | Delta |
|---|---|---|
| Modelo base (SmolLM2-360M-Instruct) | 0,2087 | — |
| Modelo ajustado (Machiavelli & Statecraft) | 0,2917 | +0,0830 |

No se aportan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de dominio independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: el único artefacto publicado pesa 271 MB en Q4_K_M, por lo que requiere aproximadamente entre 0,4 y 0,6 GB de memoria total en ejecución según el runner y la ventana de contexto.
- GPU recomendadas: no se documentan requisitos específicos; por tamaño, cualquier GPU con al menos 1 GB de VRAM lo ejecuta. En la práctica se puede correr en CPU.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo (e incluso en sistemas sin GPU dedicada). No hay datos publicados de latencia sobre A100, H100, RTX 4090 u otras.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-machiavelli-statecraft`), cualquier runner compatible con llama.cpp, y cargando el archivo `drbrentallenjensen-machiavelli-statecraft-Q4_K_M.gguf` desde el Hub. El autor lo describe como ejecutable "completamente offline en hardware ordinario".
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-machiavelli-statecraft | 361,8 M (Q4_K_M, 271 MB) | No disponible | Apache-2.0 | GGUF en HF y Ollama | Especialista en Maquiavelo y statecraft en inglés |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360 M (etiqueta del tamaño) | No disponible en esta información | Apache-2.0 | Safetensors y GGUF en HF | Modelo base del que deriva; uso general y conversacional |
| Modelos instruct de 360-500 M de uso general (crítica comparativa) | En el rango 0,3-0,5 B | No disponible | Variables | HF / Ollama | No disponible como comparativa numérica verificada |

Fuera del modelo base no se dispone de cifras verificadas de alternativas comparables en la información proporcionada; la comparación cuantitativa queda limitada al delta del examen sellado frente al base (+0,0830 de token-set F1).

## Limitaciones y advertencias

- Sesgos: el modelo se ajustó sobre un paquete sintético pequeño (228 filas) generado con profesores en la nube; cualquier sesgo o error del generador sintético puede estar presente en las respuestas.
- Alucinación: el propio autor advierte de que el modelo "puede ser fluido y estar equivocado". Como especialista de 360 M, su probabilidad de inventar citas o atribuciones es alta; hay que verificar todo lo sustantivo en las fuentes primarias (*El príncipe* y los *Discursos* en buena traducción).
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto operativa no se documenta, y el entrenamiento usó secuencias de 256 tokens, por lo que la coherencia en conversaciones largas es limitada.
- Licencia: Apache-2.0, sin restricciones documentadas para uso comercial. Aun así, el autor restringe explícitamente el uso a fines educativos y de análisis histórico-político, y rechaza instrucciones para manipulación o daño.
- Caveat de evaluación: el delta de +0,0830 de token-set F1 demuestra aprendizaje sobre la distribución sintética del examen, no maestría real en la materia; el tamaño de la muestra (40 elementos) y la métrica limitan la extrapolación.
- Producción: no hay resultados de benchmarks estándar, ni datos de latencia, ni verificación por terceros. No usarlo como asesoramiento profesional, legal o político.
- Cualquier referencia a etiquetas internas de razonamiento debe tratarse con cautela: la model card no documenta el uso de etiquetas think.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-machiavelli-statecraft
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-machiavelli-statecraft
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Página del autor (kits de pago): https://drbrentallenjensen.gumroad.com
