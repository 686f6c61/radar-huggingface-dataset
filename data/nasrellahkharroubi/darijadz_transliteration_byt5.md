# nasrellahkharroubi/DarijaDZ_Transliteration_ByT5

## Resumen

DarijaDZ_Transliteration_ByT5 es un modelo de transliteración entrenado por el usuario nasrellahkharroubi a partir de google/byt5-small (aproximadamente 300 millones de parámetros). Convierte oraciones en árabe argelino (dariya argelina, código `arq`) escritas en alfabeto árabe a su representación en arabizi (letras latinas y dígitos), manteniendo la ortografía original de las palabras en francés e inglés.

El modelo resuelve un problema práctico: la dariya argelina se escribe de forma habitual en arabizi en redes sociales y mensajería, pero no existe una norma ortográfica estricta, por lo que una regla determinista produce resultados pobres (CER de 0,219 en el conjunto de test). El ajuste fino sobre datos anotados manualmente reduce el CER a 0,117 y eleva la coincidencia exacta de palabras al 56,6 %, frente al 34,5 % de un transliterador basado en reglas.

Esta es la versión v2 del modelo, publicada en diciembre de 2026, que continúa el entrenamiento sobre un conjunto de datos mayor (22.750 pares en entrenamiento frente a los 11.560 de v1). Su relevancia actual radica en ser un modelo pequeño (1.143 MB en FP32, 441 MB en NF4), desplegable en GPUs de consumo, para normalizar texto argelino antes de entrenar modelos de lenguaje o construir sistemas de procesamiento de lenguaje natural para ese dialecto. La licencia es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (ByT5-small, byte-level) |
| Parametros totales | 299.637.760 (aproximadamente 300 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ByT5-small soporta hasta 1.024 tokens de entrada) |
| Tipos de cuantizacion | FP32 (raiz del repositorio), FP16 (subcarpeta `fp16/`), 4-bit NF4 (subcarpeta `nf4/`) |
| Idiomas soportados | arq (dariya argelina), ar (árabe), fr (francés); también conserva palabras en inglés |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (repo de 4,5 GB en total por incluir FP32, FP16 y NF4) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de google/byt5-small, un transformer encoder-decoder basado en T5 que procesa bytes UTF-8 en lugar de tokens de subpalabras. ByT5 resulta adecuado para transliteración porque el árabe y el arabizi no comparten un vocabulario de tokens, mientras que la representación a nivel de byte cubre ambos alfabetos sin pérdida. No se ha aplicado ningún tipo de alineamiento o RLHF posterior; el entrenamiento es supervisado a nivel de oración.

El entrenamiento se realizó en dos fases. La versión v1 usó 11.560 pares de oraciones del dataset DarijaDZ_Transliteration con tasa de aprendizaje 2e-4, warm-up con decaimiento coseno, 10 épocas y parada temprana por CER de validación. La versión v2, que es la publicada, se inicializó desde v1 y se continuó con 22.750 pares (incluyendo dos veces por época las oraciones con palabras en francés e inglés restauradas), tasa de aprendizaje 5e-5 y hasta 3 épocas con parada temprana. El mejor checkpoint se obtuvo tras la época 1. En ambos casos se usó FP32, AdamW de 8 bits, tamaño de lote de 16 y gradient checkpointing. El conjunto de validación tiene 2.414 pares y el de test 2.434 pares. Los 3.666 pares más recientes del dataset (que ya tiene 26.416) no se usaron en el entrenamiento de esta versión.

## Capacidades

- Transliteración de oraciones completas en dariya argelina desde alfabeto árabe a arabizi, con una palabra de salida por cada palabra de entrada (99,7 % de los casos mantiene el número de palabras).
- Restauración de palabras francesas e inglés a su ortografía original (54,8 % de coincidencia exacta en esas palabras).
- Generación de varias grafías alternativas para una misma oración mediante muestreo (`do_sample=True`, `temperature`, `top_k`, `top_p`, `num_return_sequences`) o búsqueda por haz con `num_return_sequences`.
- Procesamiento a nivel de byte (ByT5), lo que permite manejar caracteres fuera del vocabulario árabe estándar, aunque no se ha verificado explícitamente con todos ellos.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Salida en texto plano; no dispone de interfaz conversacional.

## Casos de uso

- Normalización de corpus argelinos antes de entrenar modelos de lenguaje: el modelo convierte textos en árabe script a arabizi de forma coherente, lo que permite estandarizar el dialecto para un tokenizador posterior sin necesidad de salida de tokens nuevos para el árabe.
- Etiquetado de datos de redes sociales: dada la alta variabilidad ortográfica del arabizi publicado, el modelo ofrece una forma canónica aproximada que reduce el vocabulario efectivo de publicaciones y comentarios.
- Preprocesamiento de chatbots en dariya: un sistema que reciba mensajes en árabe script puede transliterarlos a arabizi antes de buscar coincidencias en una base de respuestas existente, dado que los pares de palabras exactos llegan al 56,6 %.
- LM de uso educativo o de bajo recurso: con 300 M parámetros y 441 MB en NF4, el modelo se puede ejecutar en GPUs de consumo en un portátil y sirve para crear herramientas de escritura asistida en dariya.
- Nice: pipelina de subtitulado o transcripción: si un ASR produce árabe estándar y la aplicación del usuario requiere arabizi, el modelo traduce la salida con un uso de memoria muy reducido comparado con un LLM general.
- Procesos de datos para traducción automática arabe-francés: cuando el corpus argelino tiene palabras mixtas (dariya + francés), el modelo restaura la ortografía francesa de más de la mitad de los casos, mejorando la preparación para traductores existentes.
- Generación de múltiples grafías de una palabra para sistemas de búsqueda y fuzzy matching en arabizi, activando el muestreo para obtener variantes que cubran la variabilidad real del dialecto.

## Benchmarks y rendimiento

Resultados sobre 2.434 oraciones de test no vistas, decodificación greedy en FP32:

| Metrica | v2 (este modelo) | v1 (version anterior) | Transliterador basado en reglas |
|---|---:|---:|---:|
| Character error rate (menor es mejor) | **0,117** | 0,119 | 0,219 |
| Exact word match | **56,6 %** | 56,6 % | 34,5 % |
| Word match aceptando cualquier grafía del corpus | **84,7 %** | 84,1 % | 57,3 % |
| Salida con igual número de palabras que la entrada | 99,7 % | 99,7 % | **100 %** |
| Palabras restauradas a francés/inglés, coincidencia exacta | **54,8 %** | 51,7 % | 2,7 % |

Tamaños y resultados en el primer tercio de test (300 oraciones, greedy):

| Version | Tamano | CER | Exact word match |
|---|---:|---:|---:|
| FP32 (raiz del repositorio) | 1.143 MB | 0,1179 | 55,9 % |
| `fp16/` | 572 MB | 0,1177 | 55,9 % |
| `nf4/` (4 bits, requiere bitsandbytes) | 441 MB | 0,1224 | 55,5 % |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para FP16 en inferencia (572 MB de pesos); alrededor de 0,5-1 GB adicionales por lote y activaciones en longitudes de secuencia habituales (no cuantificado en la informacion proporcionada).
- GPU recomendadas: cualquier tarjeta con soporte de FP16, incluida una GTX 1650 o RTX 3050 de 4 GB. Para FP32 conviene al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas de 4 GB o más; la versión NF4 cabe en GPUs de 2 GB con bitsandbytes.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (la etiqueta `endpoints_compatible` está presente), vLLM y llama.cpp no están documentados como compatibles con este modelo.
- Latencia y throughput: no disponibles. La model card no publica mediciones; con 300 M de parámetros y batch 1 en una GPU media se puede esperar un orden de milisegundos por oración, pero no hay datos confirmados.
- Aviso crítico: ByT5 produce NaN en FP16 durante el entrenamiento; para inferencia la model card sí ofrece pesos FP16 funcionales, pero recomienda FP32 para reproducir las métricas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en transliteracion dariya | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarijaDZ_Transliteration_ByT5 v2 | 300 M | no disponible (ByT5-small, 1.024 tokens) | CER 0,117; exact match 56,6 % | CC BY 4.0 | Hugging Face y demo Space |
| DarijaDZ_Transliteration_ByT5 v1 | 300 M | no disponible | CER 0,119; exact match 56,6 % | CC BY 4.0 | No disponible como repositorio separado |
| Transliterador basado en reglas | no disponible | no disponible | CER 0,219; exact match 34,5 % | no disponible | Implementación propia |
| google/byt5-small (base) | 300 M | 1.024 tokens | No entrenado para transliteración | Apache 2.0 | Hugging Face |

No se ha localizado ningún otro modelo público especializado en transliteración dariya-argelina a arabizi en la información proporcionada, por lo que no se puede establecer una comparativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- La salida es una transliteración guiada por datos, no una transcripción fonética; la coincidencia exacta de palabras es del 56,6 %, lo que implica que casi la mitad de las palabras difieren de la referencia anotada.
- El modelo puede producir grafías válidas alternativas que no coinciden con la respuesta esperada; para aplicaciones que requieran una ortografía única es necesario normalizar o usar la métrica de aceptación de grafías (84,7 %).
- La restauración de palabras francesas e inglés tiene una coincidencia exacta del 54,8 %: es la tarea más débil y conviene revisar manualmente en corpora con mucho préstamo lingüístico.
- Entrenado con solo 22.750 pares, por lo que su cobertura de vocabulario de dariya es limitada; el dataset tiene ya 26.416 pares y los 3.666 más recientes no se usaron, lo que sugiere que existirán mejoras al reentrenar.
- No hay datos sobre sesgos, y no se ha documentado evaluación fuera de argelino, francés e inglés.
- FP16 en entrenamiento produce NaN; para reproducir resultados usar FP32. La cuantización NF4 degrada ligeramente el CER (0,1224 frente a 0,1179), lo que afecta a aplicaciones sensibles.
- La licencia CC BY 4.0 permite uso comercial siempre que se atribuya autoría; no hay restricciones adicionales documentadas.
- El modelo no está pensado como traductor: solo cambia el sistema de escritura, no el idioma ni el dialecto.
- No se dispone de información sobre alineamiento, inversión de la transliteración (arabizi a árabe) ni detección automática de la dirección de escritura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nasrellahkharroubi/DarijaDZ_Transliteration_ByT5
- Dataset: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDZ_Transliteration
- Demo Space: https://huggingface.co/spaces/nasrellahkharroubi/darija-arabizi-transliterator
- Modelo base: https://huggingface.co/google/byt5-small
- Otros enlaces (papers, blog, soporte de despliegue): no disponibles.
