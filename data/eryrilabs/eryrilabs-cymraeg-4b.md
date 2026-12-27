# EryriLabs/EryriLabs-cymraeg-4B

## Resumen
EryriLabs-cymraeg-4B es un ajuste fino en galés de Gemma 4 E4B ("effective 4B", un modelo de 4.000 millones de parámetros efectivos diseñado para ejecutarse en un portátil o un teléfono)
desarrollado por EryriLabs. Se construye como una ronda adicional de instruction tuning sobre
EryriLabs/gemma-4-e4b-cymraeg-v4, orientada a las tareas en las que v4 tenía peor desempeño:
respuestas sí/no en galés, inferencia en lenguaje natural, reconocimiento de lenguaje soez y
juicio sobre si una palabra o frase es galés.

El modelo se ofrece como pesos bf16 fusionados y un adaptador LoRA (rango 64) en `adapters/sft-v6`,
con una cuantización GGUF Q8_0 publicada en un repositorio separado. Su relevancia radica en que
mejora de forma medible varias suites de CymraegBench v0.1 respecto a v4 (57,46 frente a 49,94 en
la puntuación global) manteniendo un tamaño lo bastante pequeño para inferencia local, aunque con
una licencia no comercial derivada del dataset de instrucciones utilizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (familia Gemma 4 E4B), transformer multimodal; ajuste mediante LoRA/QLoRA |
| Parámetros totales | No disponible (recuento sin verificar; el autor lo describe como "effective 4B") |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (pesos publicados en el repositorio principal) y Q8_0 GGUF (repositorio separado) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (pesos fusionados) y adaptador LoRA en `adapters/sft-v6`; GGUF Q8_0 en repositorio aparte |

## Arquitectura y entrenamiento
El modelo parte de `EryriLabs/gemma-4-e4b-cymraeg-v4` y aplica una ronda de QLoRA sobre los pesos
fusionados de v4: base en 4 bits, rango 64, alpha 64, sobre las proyecciones de attention y MLP
del modelo de lenguaje, con learning rate 8e-5, decaimiento coseno, 3% de warmup, batch efectivo
de 16 y pérdida calculada únicamente sobre los turnos del asistente. El entrenamiento consumió
32.094 filas en una sola RTX 3090 durante aproximadamente 1 hora y 40 minutos, a razón de una
época.

La composición de datos incluye 6.000 filas de instrucciones generales de BangorAI/alpaca-cy-1,
4.500 de formas de respuesta sí/no generadas, 2.721 de NLI traducidas de multi_nli, 2.651 de
problemas matemáticos de gsm8k traducidos, 2.500 de juicio gramatical, 2.500 de mutaciones,
2.000 de reconocimiento de palabras galesas, 2.000 de vocabulario y dialecto, 1.600 de lenguaje
soez y jerga y 372 de topónimos galeses, más unas 5.250 filas de respuestas habladas, multiturno,
registro, formato, identidad e idiomas. Las filas de NLI y matemáticas se tradujeron de forma
automática y se filtraron por reglas; una revisión automatizada de una muestra de 70 filas
encontró aproximadamente un 3% con respuesta rota y un 30% con defectos menores de redacción, sin
revisión por parte de hablantes nativos.

## Capacidades
- Generación de texto conversacional en galés e inglés, con soporte de plantillas de chat (`apply_chat_template`) y opción de desactivar el modo de razonamiento (`enable_thinking=False`).
- Respuestas de sí/no en galés en sus formas naturales (Ydw, Nac oes, Na fydd, Do, Naddo), tanto con polaridad explícita como sin ella.
- Inferencia en lenguaje natural (NLI), evaluada en la suite xnli-brit-cy.
- Juicio gramatical y detección de oraciones incorrectas en galés, con ciertas limitaciones (ver más abajo).
- Reconocimiento de palabras galesas frente a no-palabras, con soporte de vocabulario y variantes dialectales.
- Reconocimiento de lenguaje soez y jerga galesa.
- Resolución de problemas matemáticos de enunciado, heredados de gsm8k traducido.
- Capacidad multimodal declarada por la arquitectura (pipeline `image-text-to-text` en los tags del repositorio), aunque la model card no detalla funcionalidades de visión.
- Compatibilidad con `text-generation-inference`, `transformers` (5.15 o superior) y llama.cpp para el GGUF.

## Casos de uso
- Atención al cliente en galés: el modelo genera respuestas conversacionales multiturno en galés y puede sostener diálogos con un turno por mensaje mediante plantillas de chat; su buen resultado en respuestas sí/no (de 19 a 76 en la suite welsh-yes-no) lo hace adecuado para flujos de confirmación y preguntas cerradas.
- Evaluación automática de textos en galés: la suite CCC de auditoría lingüística sube a 71,43 de media (desde 67,96 en v4), por lo que puede usarse como filtro preliminar de corrección lingüística en borradores, siempre con revisión humana dado su bajo rendimiento en juicio gramatical (59).
- Moderación de contenido en galés: la mejora en welsh-obscenities (de 5 a 53) y welsh-toxigen (de 67 a 74) lo hace utilizable como primer nivel para detectar lenguaje soez en foros o comentarios en galés, aunque el autor advierte que la lista de palabras no ha sido revisada por un hablante nativo.
- Normalización y clasificación de contenidos en galés: la capacidad de decidir si una palabra o frase es galés (91 en welsh-lexicon) permite usarlo para etiquetado de idioma a nivel de palabra y detección de intrusión de inglés en documentos.
- Resolución de problemas matemáticos de enunciado en galés: el modelo recibió 2.651 filas de gsm8k traducido, útil para asistentes educativos que expliquen problemas aritméticos en galés.
- Prototipado local y offline: al ser un ajuste de un modelo "effective 4B" con GGUF Q8_0, puede ejecutarse en equipos personales vía llama.cpp para demos en instituciones educativas o administraciones galesas con requisitos de soberanía de datos.
- Investigación en NLP de lenguas minorizadas: sirve como línea base para experimentos de fine-tuning y comparativas sobre recursos de techiaith y Bangor University.

## Benchmarks y rendimiento
Resultados de CymraegBench v0.1 ejecutados localmente por el autor sobre el GGUF Q8_0 con
llama.cpp (hasta 100 casos por suite, seed 1, temperatura 0, modo de razonamiento desactivado).
Son mediciones propias, no una evaluación independiente; el mismo montaje dio a v4 49,94 frente
a los 49,70 publicados por AIsteddfod.

| Suite | v4 | EryriLabs-cymraeg-4B |
|---|---:|---:|
| Global (Overall) | 49,94 | 57,46 |
| Razonamiento en galés | 51,66 | 53,26 |
| Galés práctico | 48,22 | 61,67 |
| Traducción legislativa (BLEU) | 40,34 | 39,15 |
| Auditoría lingüística CCC (media de siete) | 67,96 | 71,43 |

Cambios más destacados por suite: welsh-yes-no de 19 a 76, xnli-brit-cy de 54 a 79,
welsh-obscenities de 5 a 53, welsh-lexicon de 82 a 91, welsh-toxigen de 67 a 74. En sentido
contrario, TruthfulQA bajó de 56 a 47, la evaluación gramatical de 64 a 59 y
ccc-crynhoi-dyfynnu de 96 a 77,5. No se han publicado resultados de benchmarks externos
independientes en la información disponible.

## Requisitos de hardware
- El autor indica que el modelo base (Gemma 4 E4B) está pensado para ejecutarse en un portátil o un teléfono; no se publican cifras concretas de VRAM.
- Los pesos bf16 del repositorio ocupan 17,8 GB, lo que requiere aproximadamente esa cantidad de memoria (GPU o RAM) para cargar los pesos fusionados completos.
- Existe una cuantización Q8_0 GGUF en `EryriLabs/EryriLabs-cymraeg-4B-GGUF`, adecuada para GPU de consumo con 8-12 GB de VRAM o para CPU con RAM suficiente.
- El propio entrenamiento se realizó en una única RTX 3090 usando QLoRA en 4 bits sobre el modelo base fusionado, señal de que el ajuste y la inferencia cuantizada caben en una GPU de gama alta de consumo.
- Opciones de despliegue soportadas o etiquetadas: `transformers` (5.15 o superior, clase `Gemma4ForConditionalGeneration`), llama.cpp con el GGUF y `text-generation-inference`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Licencia | Contexto | Rendimiento CymraegBench v0.1 | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs/gemma-4-e4b-cymraeg-v4 | Modelo base directo | Apache-2.0 (según la model card) | No disponible | 49,94 (global) | Hugging Face |
| EryriLabs/EryriLabs-cymraeg-4B | Este modelo | CC-BY-NC-4.0 | No disponible | 57,46 (global) | Hugging Face |
| Gemma 4 E4B (base) | Modelo original de la familia | Apache-2.0 | No disponible | No disponible | Hugging Face / Google |
| Otras rondas "12B" de EryriLabs | Mencionadas en la model card | No disponible | No disponible | No disponible | No disponible |

El modelo se compara sobre todo con su predecesor v4: mejora el global en 7,52 puntos, el galés
práctico en 13,45 y la auditoría CCC en 3,47, pero empeora en traducción legislativa (-1,19),
TruthfulQA (-9) y juicio gramatical (-5). No hay datos disponibles para comparar con modelos
base o alternativas de otros autores.

## Limitaciones y advertencias
- Licencia CC-BY-NC-4.0: uso estrictamente no comercial. Aunque v4 y Gemma 4 E4B son Apache-2.0, esta ronda entrenó con BangorAI/alpaca-cy-1, que es CC-BY-NC-4.0, y por tanto los pesos heredan la restricción.
- Alucinación de hechos: la model card indica que las advertencias de v4 sobre respuestas largas, repetición y datos poco fiables siguen aplicando; TruthfulQA cae de 56 a 47.
- Juicio gramatical débil: en un conjunto de validación propio del autor, el modelo apenas supera el azar al distinguir una oración incorrecta de una correcta.
- Traducción legislativa sin mejoras y topónimos con puntuación baja (13), pese a las 372 filas específicas de topónimos.
- Agentes y formato estructurado: cuando se le pide un resumen en JSON con una lista de identificadores de afirmaciones, devuelve las afirmaciones en sí aproximadamente la mitad de las veces (ccc-crynhoi-dyfynnu de 96 a 77,5).
- Datos traducidos automáticamente: las filas de NLI y matemáticas proceden de un pipeline automático con un 3% de respuestas rotas y un 30% con defectos menores en una muestra de 70 filas; ningún hablante nativo ha revisado esos datos ni la lista de palabras soeces.
- Sesgo de ajuste al benchmark: el autor seleccionó los datos mirando resultados de CymraegBench entre rondas, por lo que el modelo está orientado a los tipos de tarea de esa evaluación; no se usaron ítems del benchmark en entrenamiento.
- Idiomas limitados a galés e inglés; no hay soporte declarado de castellano ni de otras lenguas.
- Contexto: no se documenta la longitud máxima de ventana, por lo que no debe asumirse un contexto largo en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B
- Modelo base v4: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4
- Versión GGUF Q8_0: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B-GGUF
- Sitio web del autor: https://asiant.ai/
- Dataset BangorAI/alpaca-cy-1: https://huggingface.co/datasets/BangorAI/alpaca-cy-1
- Dataset techiaith/lecsicon-cymraeg-bangor: https://huggingface.co/datasets/techiaith/lecsicon-cymraeg-bangor
- Dataset techiaith/cofnodycynulliad_en-cy: https://huggingface.co/datasets/techiaith/cofnodycynulliad_en-cy
- Dataset techiaith/cardiff-university-tm-en-cy: https://huggingface.co/datasets/techiaith/cardiff-university-tm-en-cy
- Dataset techiaith/banc-trawsgrifiadau-bangor: https://huggingface.co/datasets/techiaith/banc-trawsgrifiadau-bangor
- Dataset nyu-mll/multi_nli: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
