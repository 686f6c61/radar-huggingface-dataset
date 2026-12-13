# Grizzlykw/emojilm

## Resumen

EmojiLM es un modelo de traduccion entre ingles y emoji desarrollado por el usuario Grizzlykw y publicado en Hugging Face. Se trata de un Transformer decoder-only entrenado desde cero con 11.233.920 parametros y una ventana de contexto de 256 tokens. Su proposito es convertir palabras marcadas con corchetes en emoji (codificacion), traducir secuencias de emoji de vuelta a texto (decodificacion) y resolver acertijos tipo rebus, en los que una combinacion de emoji representa una palabra o frase por similitud fonetica.

El modelo es relevante por su enfoque hibrido: la CLI combina reglas curadas, lecturas almacenadas y el propio modelo neuronal. Para palabras ambiguas con varias sustituciones posibles, el modelo ordena las candidatas segun el contexto de la frase. Ademas, incorpora clasificadores de sentido de palabra ajustados sobre representaciones congeladas del Transformer, lo que le permite distinguir usos nominales y verbales de terminos como "book", "watch" o "train".

Por su tamano reducido (0,1 GB de repositorio) y su naturaleza experimental, EmojiLM esta orientado a tareas de edicion de texto con emoji, demostraciones educativas y prototipos de procesamiento de lenguaje natural, mas que a aplicaciones de produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 11.233.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible en la model card; el codigo fuente se distribuye bajo licencia MIT |
| Formato de pesos | checkpoint PyTorch personalizado (`model.pt`), con tokenizer embebido y exportacion separada `tokenizer.json` |

## Arquitectura y entrenamiento

EmojiLM es un Transformer decoder-only entrenado desde cero. El checkpoint se entreno durante 12.000 pasos con un tamano de lote de 32 y una tasa de aprendizaje maxima de 4e-4. La mezcla de entrenamiento incluye ejemplos curados de emoji y rebus, 84 ediciones con corchetes disenadas para ensenar distintos sentidos de "mouse", "bat" y "seal", y datos procedentes de tres fuentes: nombres y palabras clave en ingles de Unicode CLDR para emoji individuales, el dataset Text2Emoji (frases en ingles emparejadas con resumenes en emoji) y TinyStories (pasajes convertidos en ejemplos con sustituciones de emoji en contexto). Se usaron frases separadas para la seleccion del checkpoint y para las pruebas.

Tras el entrenamiento del Transformer, se ajustaron clasificadores de sentido de palabra sobre sus representaciones congeladas usando las 84 ediciones de ambiguedad y 84 frases de contraste adicionales. Solo los clasificadores de "mouse" y "bat" mejoraron la precision en desarrollo; el checkpoint incluye ambos, con 1.605 coeficientes en total. Posteriormente se entreno un clasificador compartido para "book", "watch" y "train" sobre 36 pares nombre/verbo y se evaluo en nueve pares de desarrollo: usa las palabras cercanas para decidir si la palabra marcada se codifica como nombre o se mantiene como verbo. Esta funcionalidad requiere una version del runtime de EmojiLM que lea el campo `noun_verb_gate` del checkpoint.

## Capacidades

- Codificacion de texto a emoji: sustituye palabras marcadas entre corchetes por emoji, con soporte para desambiguacion contextual en palabras con multiples sentidos.
- Decodificacion de emoji a texto: convierte secuencias de emoji en frases en ingles usando lecturas almacenadas para emoji individuales y combinaciones conocidas.
- Modo rebus: resuelve acertijos en los que una combinacion de emoji representa una palabra o frase por similitud fonetica (por ejemplo, abeja + hoja para "believe").
- Desambiguacion nombre/verbo: clasificador que decide si una palabra marcada debe codificarse como sustantivo o mantenerse como verbo segun el contexto.
- Clasificacion de sentido de palabra para terminos ambiguos ("mouse", "bat").
- Procesamiento de frases en ingles con contexto de hasta 256 tokens.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Edicion de texto con emoji en redes sociales: el modelo permite marcar palabras entre corchetes y obtener una version con emoji de forma automatizada, util para generar variantes de publicaciones o mensajes con carga visual.
- Prototipos de traduccion multimodal texto-emoji: sirve como componente en pipelines experimentales que necesiten convertir resumenes textuales en secuencias de emoji y viceversa.
- Generacion de acertijos y pasatiempos: el modo rebus permite crear y resolver adivinanzas basadas en emoji, aplicable a juegos educativos o contenido de entretenimiento.
- Ensenanza de ingles como segunda lengua: la decodificacion de emoji a frases y la desambiguacion nombre/verbo pueden usarse en ejercicios interactivos de vocabulario y gramatica.
- Investigacion en procesamiento de lenguaje natural de bajo recurso: con 11 millones de parametros y contexto de 256 tokens, es un banco de pruebas ligero para estudiar desambiguacion lexica y representaciones congeladas.
- Demostraciones y talleres de NLP: su reducido tamano y su runtime en Python lo hacen adecuado para entornos docentes donde se quiera mostrar el ciclo completo de entrenamiento, ajuste de clasificadores y despliegue de una CLI.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a benchmarks internos de edicion, medidos como coincidencias exactas con el motor `model-edit` (que incluye el uso de lecturas almacenadas). Un par nombre/verbo solo cuenta si ambas frases coinciden.

| Conjunto de prueba | Baseline V1 | Checkpoint de ambiguedad | Con clasificadores de sentido | Con clasificador nombre/verbo (actual) |
|---|---:|---:|---:|---:|
| Frases largas con palabras marcadas o emoji | 120/120 | 119/120 | 119/120 | 118/120 |
| Prompts de edicion originales | 91/110 | 91/110 | 91/110 | 91/110 |
| Palabras ambiguas, holdout original | 12/28 | 16/28 | 19/28 | 19/28 |
| Palabras ambiguas, 21 frases adicionales | — | 10/21 | 11/21 | 11/21 |
| Pares nombre/verbo reservados | — | — | 0/18 | 15/18 |
| Holdout compacto, generacion neuronal directa | 40/120 | 46/120 | 46/120 | 46/120 |

El checkpoint actual conservo los 18 verbos reservados y codifico 15 de los 18 nombres; dejo entre corchetes dos usos de "[book]" y uno de "[watch]". La puntuacion en frases largas bajo en una unidad porque la referencia usa el emoji de reloj para "watch the sun shine", donde el clasificador mantuvo el verbo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el modelo tiene 11,2 millones de parametros y el repositorio ocupa 0,1 GB; no se dispone de cifras oficiales de consumo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: runtime propio de EmojiLM en Python 3.10 o superior (CLI `emojilm.generate`); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que los pesos usan un formato PyTorch personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de traduccion texto-emoji con caracteristicas equivalentes en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EmojiLM | 11,2 M | 256 tokens | no disponible (codigo MIT) | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El significado de los emoji depende del contexto y de la convencion social, por lo que el modelo puede elegir el sentido equivocado de una palabra como "mouse".
- Puede dejar sin modificar fragmentos que no reconoce o devolver una lectura literal que suene forzada dentro de una frase.
- La evaluacion cubre un conjunto reducido de ejemplos en ingles, por lo que los resultados no son extrapolables a otros idiomas ni a dominios amplios.
- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- La licencia del checkpoint no esta indicada en la model card; solo el codigo fuente se distribuye bajo licencia MIT. Cada dataset de entrenamiento tiene sus propios terminos, lo que puede condicionar el uso comercial.
- El contexto maximo de 256 tokens limita el procesamiento a frases cortas.
- Riesgo de alucinacion en la generacion neuronal directa: el holdout compacto obtuvo 46/120 en el mejor caso, lo que indica una fiabilidad limitada sin el apoyo de reglas y lecturas almacenadas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion externa por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Grizzlykw/emojilm)
- [Repositorio del runtime en GitHub](https://github.com/skorotkiewicz/emojilm)
- [Dataset Text2Emoji](https://huggingface.co/datasets/KomeijiForce/Text2Emoji)
- [Dataset TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories)
- [Anotaciones CLDR en ingles](https://github.com/unicode-org/cldr-json/tree/main/cldr-json/cldr-annotations-full/annotations/en)
