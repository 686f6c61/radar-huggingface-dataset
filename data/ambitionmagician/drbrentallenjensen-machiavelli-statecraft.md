# ambitionmagician/drbrentallenjensen-machiavelli-statecraft

## Resumen

drbrentallenjensen-machiavelli-statecraft es un modelo especializado de generacion de texto en ingles, derivado de HuggingFaceTB/SmolLM2-360M-Instruct, orientado exclusivamente al analisis de Maquiavelo y su pensamiento politico (virtu, fortuna, principados frente a republicas, milicias ciudadanas frente a mercenarios). Lo publica el investigador independiente Brent Allen Jensen bajo el sello Radical Blueprinting Research.

Se trata de un ajuste fino mediante LoRA (r16/alpha32, todas las capas lineales) integrado sobre el modelo base de 361.821.120 parametros, entrenado sobre un conjunto sintetico de 228 filas y exportado como GGUF Q4_K_M de 271 MB. Su propuesta principal es ejecutarse completamente en local en hardware modesto, sin dependencias de nube, como herramienta de estudio y orientacion.

Es relevante ahora como ejemplo de la tendencia hacia especialistas pequenos, cuantizados y offline, asi como por la publicacion de un "sealed exam" con resultado reproducible (F1 de 0,2087 en base a 0,2917 tras el ajuste). No obstante, el propio autor advierte de que el incremento demuestra aprendizaje sobre una distribucion sintetica, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct), no disponible detalle de capas y dimensiones |
| Parametros totales | 361.821.120 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (secuencia de entrenamiento: 256 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 270.590.400 bytes / 271 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); libreria gguf |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso heredado directamente de SmolLM2-360M-Instruct (snapshot a10cc151), sobre el que se ha fusionado un adaptador LoRA. El entrenamiento del adaptador utilizo LoRA con rango 16 y alpha 32, modulos objetivo all-linear, 300 pasos, batch efectivo de 8, longitud de secuencia de 256 y tasa de aprendizaje de 2e-4, ejecutado en CPU en fp32 y finalizado el 27 de diciembre de 2026. El conjunto de entrenamiento consta de 228 filas (80 filas "banked" de un modelo maestro en la nube mas variantes curriculares y tarjetas de tema) y 10 filas de validacion.

Como innovacion destacable, el autor documenta un "sealed exam" pre-registrado y congelado antes del entrenamiento (sha256 2cf4303ab5d9adb5b8bc1f9b9d519d2ebe9cf0b34333b895f4cb37a06eb5ec4d) de 40 items, con respuestas maestras separadas del evaluador, decodificacion greedy, maximo de 192 tokens nuevos y metrica token-set F1. El resultado pasa de 0,2087 en el modelo base a 0,2917 en el ajustado (delta +0,0830), superando el umbral fijado de +0,05. El autor aclara que este delta mide aprendizaje sobre la distribucion sintetica creada para la tarea, no competencia real sobre las fuentes primarias.

## Capacidades

- Generacion de texto en ingles con formato conversacional (pipeline text-generation, etiqueta conversational).
- Analisis conceptual de Maquiavelo: explicacion de virtu, fortuna, occasione y necessity en su contexto historico.
- Comparacion entre El principe y los Discursos sobre la primera decada de Tito Livio (principado frente a republica).
- Desglose capitulo a capitulo de un argumento y explicitacion de sus supuestos.
- Contraste entre el argumento de la milicia ciudadana y las fuerzas mercenarias o auxiliares.
- Generacion de material de estudio: preguntas, listas de comprobacion y ejercicios de comparacion.
- Separacion de lo escrito por Maquiavelo frente a la caricatura posterior de "maquiavelico".
- No consta soporte de tool calling, function calling, agentes, vision, audio, modo razonamiento ni capacidades multilingues; la model card indica "one topic per model".

## Casos de uso

- Apoyo al estudio universitario de historia del pensamiento politico: el modelo responde preguntas concretas sobre conceptos y compara pasajes de El principe y los Discursos, sirviendo como interlocutor de repaso antes de consultar las fuentes.
- Preparacion de seminarios y clases: generar preguntas de discusion, listas de comprobacion y ejercicios comparativos a partir de un argumento dado, con el formador validando despues cada item con una buena traduccion de los textos.
- Lectura guiada de fuentes primarias en ingles: el usuario pregunta por un capitulo o concepto concreto y recibe una explicacion en lenguaje llano que luego verifica contra el texto original.
- Correccion de malentendidos en divulgacion: desmontar la atribucion popular de la frase "el fin justifica los medios" y explicar que Maquiavelo no la escribio, util para redactores o comunicadores que quieran evitar el cliche.
- Despliegue offline en portatiles o entornos sin conexion: al caber en 271 MB y ejecutarse con llama.cpp u Ollama, es viable en aulas o talleres con hardware muy limitado.
- Generacion de material didactico en lote: producir baterias de preguntas de repaso o resumenes orientativos sobre temas del temario, siempre con revision humana, dado el tamano reducido del modelo.

## Benchmarks y rendimiento

La model card solo publica un resultado propio de evaluacion cerrada, sin comparar con otros modelos:

| Evaluacion | Metrica | Base (SmolLM2-360M-Instruct) | Ajustado | Delta |
|---|---|---|---|---|
| Sealed exam (40 items) | Token-set F1 | 0,2087 | 0,2917 | +0,0830 |

Metodo: prompts solo al evaluador, respuestas maestras separadas, formato exacto de entrenamiento, decodificacion greedy, maximo 192 tokens nuevos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 300-400 MB en Q4_K_M (fichero de 271 MB mas overhead de contexto y runtime).
- GPU recomendadas: el modelo esta disenado para CPU y hardware modesto; cualquier GPU consumer con 1-2 GB de VRAM libre es suficiente (por ejemplo, GTX 1650 o superiores con soporte llama.cpp).
- Cabe sin problemas en GPU consumer de gama baja, integradas y Raspberry Pi con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (existe version publicada), y cualquier runner compatible con GGUF. Endpoints compatibles segun tags del Hub.
- Latencia y throughput: no disponible. El autor indica "runs fully offline on ordinary hardware", sin cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-machiavelli-statecraft | 361.821.120 | No disponible (seq. entrenamiento 256) | Ajuste LoRA sobre SmolLM2-360M-Instruct, tema Maquiavelo | Apache-2.0 | Hugging Face (GGUF) y Ollama |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M (familia) | No disponible en la informacion | Modelo base generalista, multilenguaje segun la model card original | Apache-2.0 | Hugging Face |
| Otros especialistas GGUF pequenos de tematica historica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo de 360M que "puede ser fluido y equivocado": el riesgo de alucinacion es alto y cualquier dato relevante debe contrastarse con las fuentes primarias (El principe y los Discursos en una buena traduccion) y con bibliografia academica.
- Entrenado sobre un paquete sintetico pequeno (228 filas), por lo que el delta positivo solo prueba aprendizaje sobre esa distribucion, no dominio real de la materia.
- Solo idioma ingles; no hay soporte de castellano ni otros idiomas.
- Ventana de contexto efectiva no documentada; la secuencia de entrenamiento es de solo 256 tokens, lo que limita conversaciones largas.
- No apto para asesoramiento profesional, legal o politico segun la model card.
- Uso declarado como ayuda educativa: analisis historico y de ciencia politica de Maquiavelo, no instrucciones para conducta ilicita o manipulacion.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales documentadas.
- El prompt de entrenamiento usa formato `### Instruction:` / `### Response:`; otros formatos pueden degradar las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-machiavelli-statecraft
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-machiavelli-statecraft
- Pro kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
