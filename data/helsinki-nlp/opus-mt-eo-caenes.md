# Helsinki-NLP/opus-mt-eo-caenes

## Resumen

`Helsinki-NLP/opus-mt-eo-caenes` es un modelo de traducción automática neuronal multilingüe basado en la arquitectura MarianMT, desarrollado por el grupo de investigación Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Su tarea es traducir desde esperanto hacia tres idiomas de destino: inglés, español y catalán, seleccionando el destino mediante etiquetas de prefijo (`>>eng<<`, `>>spa<<`, `>>cat<<`).

El modelo resuelve un caso de uso muy específico: la traducción desde una lengua con relativamente pocos recursos paralelos como el esperanto hacia lenguas de destino con volúmenes de datos muy desiguales (5 millones de pares en eo-en, 4,68 millones en es-eo y solo 672.931 en ca-eo). Al compartir un único conjunto de pesos entre los tres pares, aprovecha el entrenamiento conjunto para mejorar el par con menos datos.

Con 76,9 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero, desplegable en CPU y en GPU de consumo, pensado para pipelines de traducción de bajo coste y para la comunidad esperantista. La versión del repositorio fue creada en diciembre de 2025 y actualizada a finales de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | 76.939.521 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | Esperanto (origen); inglés, español y catalán (destino) |
| Licencia | Apache 2.0 (principal) OR CC-BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un MarianMT estándar, un transformer encoder-decoder con mecanismo de atención completo, entrenado como un sistema multilingüe de muchos-a-uno/uno-a-varios controlado por etiquetas de idioma de destino en el prefijo de la secuencia de entrada. El tokenizador es el `MarianTokenizer` de la librería `transformers`, con vocabulario SentencePiece compartido entre origen y destinos.

Los datos de entrenamiento provienen de pares paralelos de **Tatoeba**, con **FLORES-200** como conjunto de desarrollo. Los recuentos de pares de frases reportados por el autor son: 672.931 pares ca-eo, 4.677.945 pares es-eo y 5.000.000 pares eo-en. No se documenta en la model card el uso de RLHF, DPO ni ajuste por preferencias humanas, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El modelo se distribuye exclusivamente con fines de traducción y no incluye cabeceras de clasificación ni de generación condicionada.

## Capacidades

- Traducción de texto desde esperanto hacia inglés, español o catalán.
- Selección explícita del idioma de destino mediante etiquetas de prefijo (`>>eng<<`, `>>spa<<`, `>>cat<<`).
- Traducción por lotes (batch) mediante `MarianTokenizer` con padding y truncation.
- Ejecución en CPU o GPU con la librería `transformers`.
- No dispone de tool calling, function calling, modo de razonamiento, visión ni audio.
- No está diseñado para generación libre ni para tareas de instrucción general.

## Casos de uso

- **Traducción de contenido en esperanto a inglés para publicación**: blogs, wikis y documentación de la comunidad esperantista pueden volcarse a inglés con un pipeline `transformers` en CPU, dado el tamaño reducido del modelo (0,2 GB).
- **Localización de materiales educativos a español**: el par eo-es es el segundo con más datos de entrenamiento (4,68 millones de pares), lo que lo hace adecuado para traducir cursos, manuales y textos didácticos en esperanto a español peninsular.
- **Traducción al catalán de textos cortos de la comunidad esperantista**: aunque el par eo-ca cuenta con menos datos (672.931 pares), el entrenamiento conjunto con eo-en y eo-es permite mantener calidad razonable en frases cortas y de dominio general.
- **Normalización de corpus multilingües**: investigadores que trabajan con corpus paralelos pueden usar el modelo para alinear o ampliar datos en esperanto hacia los tres destinos, con un coste computacional muy bajo.
- **Servicio de traducción integrado en foros o chats**: el modelo cabe en cualquier GPU de consumo o incluso en CPU, lo que permite desplegar un endpoint de traducción bajo demanda sin infraestructura dedicada.
- **Generación de subtítulos o traducción de contenido audiovisual en esperanto**: al soportar lotes y frases cortas, encaja en pipelines de postproducción que traducen transcripciones segmentadas.

## Benchmarks y rendimiento

Resultados de evaluación en FLORES-200 reportados por el autor:

| Par de idiomas | BLEU | ChrF++ |
|---|---:|---:|
| epo-spa | 19,98 | 49,11 |
| epo-cat | 28,35 | 55,42 |
| epo-eng | 37,47 | 63,09 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas oficiales con otros sistemas.

## Requisitos de hardware

- **VRAM estimada**: inferior a 1 GB en fp32 para los 76,9 millones de parámetros y el vocabulario SentencePiece; en la práctica, cualquier GPU con 2 GB o más es suficiente.
- **GPU recomendadas**: no requiere GPU dedicada; funciona en CPU. En caso de usar GPU, cualquier tarjeta consumer (GTX 1050 Ti, RTX 3060, RTX 4090) es más que suficiente.
- **Cabe en consumer GPU**: sí, en cualquier GPU consumer moderna y en la mayoría de equipos portátiles.
- **Opciones de despliegue**: `transformers` (MarianMTModel/MarianTokenizer), servidores de inferencia compatibles con modelos seq2seq de Hugging Face (TGI, vLLM según soporte de Marian), y exportaciones a ONNX o CTranslate2 no documentadas en la model card.
- **Latencia y throughput**: no disponibles en la información proporcionada. Dado el tamaño del modelo, se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-eo-caenes | 76,9 M | No disponible | eo→en, es, ca | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos OPUS-MT bilingües de Helsinki-NLP | No disponible | No disponible | Pares individuales | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| NLLB-200 (Meta) | Hasta 54.500 M en la variante distilled 600M | 512 tokens (en variantes estándar) | 200 idiomas | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | 418 M / 1.200 M / 10.000 M | No disponible | 100 idiomas | MIT | Hugging Face |

La información disponible no permite una comparativa cuantitativa de BLEU entre estos modelos; los datos de FLORES-200 solo se reportan para `opus-mt-eo-caenes`.

## Limitaciones y advertencias

- **Riesgo de alucinación en frases largas o fuera de dominio**: el modelo está entrenado con pares de Tatoeba, predominantemente frases cortas y de dominio general; la traducción de textos técnicos o párrafos largos no está documentada.
- **Cobertura desigual por par**: el par eo-ca tiene 672.931 pares frente a 5.000.000 en eo-en, lo que se refleja en un BLEU notablemente inferior (28,35 frente a 37,47).
- **Sin longitud de contexto documentada**: no se especifica la ventana máxima del modelo, por lo que en frases largas conviene aplicar segmentación manual para evitar truncamientos silenciosos con `truncation=True`.
- **Licencia dual**: el repositorio se ofrece bajo Apache 2.0 (principal) y CC-BY 4.0; el uso comercial es permitido bajo cualquiera de las dos, pero conviene verificar la atribución exigida por CC-BY 4.0 si se opta por esa ruta.
- **No apto para instruction-following ni agentes**: no incluye cabeceras de instrucción, pensamiento ni tool calling; su uso debe limitarse a traducción.
- **Sesgos**: no se documentan análisis de sesgos en la model card. Al proceder de Tatoeba, el modelo puede reflejar el sesgo de dominio y estilo de esa fuente.
- **Esperanto como única lengua de origen**: no traduce en sentido inverso (en/es/ca → eo) en este checkpoint.

## Enlaces

- [Hugging Face: Helsinki-NLP/opus-mt-eo-caenes](https://huggingface.co/Helsinki-NLP/opus-mt-eo-caenes)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Licencia Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Tatoeba](https://tatoeba.org)
- [FLORES-200](https://github.com/facebookresearch/flores)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
