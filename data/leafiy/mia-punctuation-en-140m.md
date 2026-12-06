# leafiy/mia-punctuation-en-140m

## Resumen

Mia English Punctuation Corrector (mia-punctuation-en-140m) es un modelo de clasificación de tokens especializado en corregir la puntuación, las mayúsculas, los apóstrofos y los guiones de textos en inglés que ya contienen puntuación. Lo desarrolla el autor independiente leafiy y se distribuye con licencia Apache-2.0. Parte del modelo base Horizon-Labs/punctuation-restoration-small (140M parámetros) y se ha afinado sobre corpus abiertos en inglés (Wikipedia, FineWeb y FineWeb-Edu).

Su propuesta diferencial es la precisión y la inviolabilidad del texto: el modelo solo etiqueta el hueco posterior a cada palabra y la primera letra de cada palabra, por lo que nunca reescribe ni sustituye términos. Según la model card, en redacciones de hablantes nativos el 71 % de sus ediciones coinciden exactamente con la corrección del anotador, frente al 47 % de un LLM de 27B con prompting, y comete 1,2 ediciones falsas por cada 1.000 palabras en texto limpio de Wikipedia (frente a 5,5 del LLM).

Con 140M parámetros y 563 MB de pesos, está pensado para desplegarse en CPU: procesa unas 3.000 palabras por segundo con 4 hilos y 4.300 con 8, lo que lo hace viable para pipelines de corrección a gran escala sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (token-classification; la model card menciona las etiquetas modernbert y mmbert) |
| Parametros totales | 140M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una variante int8 de un modelo comparable, no de este) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder de tipo transformer para clasificacion de tokens. En lugar de generar texto, predice etiquetas sobre dos posiciones por palabra: el hueco que la sigue (puntuacion, espaciado) y su primera letra (mayuscula o minuscula). Esta restriccion de diseno garantiza que las palabras de entrada se devuelvan intactas y que el modelo no pueda parafrasear ni introducir terminos nuevos.

Se ha afinado a partir de Horizon-Labs/punctuation-restoration-small (140M) sobre datos abiertos en ingles: wikimedia/wikipedia, HuggingFaceFW/fineweb y HuggingFaceFW/fineweb-edu. La model card indica explicitamente que no se usaron corpus de aprendices ni datos no comerciales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Correccion de puntuacion en ingles: comas tras frases introductorias o subordinadas, comas antes de clausulas con but, so o which, y en listas.
- Division de comma splices y run-on sentences en oraciones independientes, con mayuscula en la palabra siguiente.
- Insercion de signos finales ausentes: puntos al final de parrafo y signos de interrogacion.
- Correccion de mayusculas: inicios de oracion, el pronombre I y nombres propios en minuscula (july a July, sundays a Sundays); revierte mayusculas sueltas en mitad de oracion.
- Insercion de apostrofos en contracciones que sin ellos no son palabras (dont, doesnt, isnt, im, youre, theres).
- Insercion de guiones en modificadores compuestos (well known market a well-known market).
- Correccion de espaciado y erratas de tecleo: espacios antes de signos, espacios ausentes despues, signos duplicados y signos de ancho completo (，。) en texto ingles.
- Modo conservador por diseno: deja intactos los casos opcionales y los signos junto a comillas o parentesis.
- No soporta tool calling, function calling, agentes, vision ni audio; es exclusivamente token-classification.

## Casos de uso

- Correccion de textos de estudiantes: el modelo aplica comas, mayusculas y apostrofos sobre redacciones ya escritas sin alterar las palabras del alumno, lo que permite generar feedback de puntuacion sin reescribir su trabajo.
- Preprocesado de corpus para NLP: normalizar puntuacion y mayusculas de textos extraidos de web (FineWeb, foros) antes de entrenar o evaluar modelos de lenguaje, manteniendo el lexico original.
- Editorial y proofreading automatizado: pasar manuscritos o articulos por el modelo en CPU para una primera pasada de puntuacion y espaciado antes de la revision humana, con un coste de aproximadamente medio minuto por cada 100.000 palabras.
- Transcripcion y subtitulado: restaurar puntuacion en transcripciones automaticas de ASR en ingles que carecen de comas, puntos y mayusculas, a velocidad de miles de palabras por segundo en CPU.
- Pipelines de SEO y contenidos: corregir lotes grandes de articulos generados o importados en CMS, con una tasa baja de ediciones falsas (1,2 por 1.000 palabras en texto limpio) para minimizar el ruido en contenido ya correcto.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con 4-8 hilos, encaja en entornos de bajo coste donde no hay aceleradores disponibles.
- Revision de documentacion tecnica: detectar comas ausentes en clausulas y guiones en modificadores compuestos en manuales y guias en ingles.

## Benchmarks y rendimiento

Datos de la model card (BEA-2019 W&I+LOCNESS para redacciones; Wikipedia limpia y con errores para edicion falsa y restauracion):

| Sistema | Parametros | Redacciones nativas (precision / recall) | Redacciones de aprendices (precision / recall) | Wikipedia limpia (ediciones falsas por 1.000 palabras) | Wikipedia con errores (precision / recall) | Velocidad (palabras/s) |
|---|---:|---:|---:|---:|---:|---:|
| mia-punctuation-en-140m | 140M | 0,71 / 0,28 | 0,75 / 0,41 | 1,2 | 0,89 / 0,79 | aprox. 3.000 (4 hilos CPU) |
| Qwen3.8-27B, con prompting | 27B | 0,47 / 0,45 | no disponible | 5,5 | 0,81 / 0,78 | aprox. 200 (cluster GPU) |
| GECToR-2024, RoBERTa-large, int8 | 355M | 0,69 / 0,46 | 0,81 / 0,58 | 2,7 | 0,88 / 0,69 | aprox. 1.600 (4 hilos CPU) |
| oliverguhr/fullstop-punctuation-multilang-large | 560M | 0,40 / 0,26 | 0,68 / 0,41 | 8,7 | 0,69 / 0,68 | no disponible |
| Horizon-Labs/punctuation-restoration-small (base) | 140M | 0,43 / 0,05 | 0,77 / 0,22 | 1,0 | 0,92 / 0,56 | no disponible |
| LanguageTool 6.6 | basado en reglas | 0,47 / 0,11 | 0,58 / 0,27 | 1,7 | 0,78 / 0,20 | aprox. 2.500 |

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU; procesa unas 3.000 palabras por segundo con 4 hilos y 4.300 con 8.
- VRAM estimada: no disponible en la informacion proporcionada; con 563 MB de pesos en precision nativa cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060 o superior), aunque el caso de uso previsto es CPU.
- GPU recomendadas: no se especifican; no las necesita.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 100.000 palabras en medio minuto en CPU, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Precision en redacciones nativas | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mia-punctuation-en-140m | 140M | Puntuacion, mayusculas, apostrofos, espaciado | 0,71 | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| GECToR-2024 (RoBERTa-large, int8) | 355M | Correccion gramatical y de puntuacion | 0,69 | no disponible | mencionado en la model card |
| oliverguhr/fullstop-punctuation-multilang-large | 560M | Restauracion de puntuacion multilingue | 0,40 | no disponible | Hugging Face |
| LanguageTool 6.6 | basado en reglas | Correccion gramatical y de puntuacion | 0,47 | no disponible | software LanguageTool |

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas.
- Orientado a precision, no a exhaustividad: el recall en redacciones nativas es bajo (0,28), por lo que deja sin corregir muchas ediciones que un anotador humano haria.
- Por diseno no reescribe palabras: no corrige errores ortograficos, gramaticales ni de eleccion lexica; solo puntuacion, mayusculas, apostrofos, guiones y espaciado.
- Riesgo de ediciones falsas: 1,2 por cada 1.000 palabras en texto limpio de Wikipedia, segun la model card; conviene revisar el resultado en contenido ya correcto.
- No disponible: longitud de contexto maxima, sesgos conocidos y comportamiento en dominios distintos de los evaluados (Wikipedia, FineWeb y redacciones BEA-2019).
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias explicitas en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que su adopcion y validacion externa son aun limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia-punctuation-en-140m
- GitHub: https://github.com/leafiy/mia
- ModelScope: https://modelscope.cn/models/leafiy2/mia-punctuation-en-140m
- Modelo base: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo comparable fullstop-punctuation-multilang-large: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
