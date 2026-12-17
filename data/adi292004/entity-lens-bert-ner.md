# adi292004/entity-lens-bert-ner

## Resumen

`entity-lens-bert-ner` es un modelo de reconocimiento de entidades nombradas (NER) en inglés, resultado del ajuste fino de `google-bert/bert-base-cased` sobre el conjunto de datos CoNLL-2003. Lo publica el usuario `adi292004` como componente principal del proyecto `entity-lens` (también llamado `infoextract`), una herramienta de extracción de información que combina este modelo con reglas basadas en expresiones regulares para detectar fechas, importes, porcentajes y datos de contacto. El modelo etiqueta entidades de tipo LOC, MISC, ORG y PER en formato BIO.

Arquitectura transformer encoder BERT-base con 107.726.601 parámetros y tokenización WordPiece con distinción de mayúsculas y minúsculas (`cased`). El contexto es de una sola frase, sin información de documento, lo que limita su rendimiento frente a sistemas con contexto documental. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia radica en que ofrece un punto de partida reproducible y bien calibrado (temperatura T = 1,4168 aplicada a las puntuaciones) para tareas de extracción de entidades en inglés, con métricas publicadas por semilla y evaluación parcial mediante `nervaluate`. El F1 micro en el conjunto de test de CoNLL-2003 es 0,9143, con una media de 0,9133 ± 0,0009 en tres semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (WordPiece cased) |
| Parametros totales | 107.726.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Una frase (sin contexto documental); longitud máxima de secuencia no especificada en la información disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-cased` y se ajusta durante 5 épocas con tasa de aprendizaje 2e-05, decaimiento lineal con 10 % de warmup, tamaño de lote 16 y weight decay 0,01. El etiquetado asigna la etiqueta al primer subtoken de cada palabra e ignora los subtokens restantes. Se selecciona la mejor época según el F1 de validación, nunca según el F1 de test. El conjunto de entrenamiento es CoNLL-2003 (noticias de Reuters de 1996) con las cuatro clases estándar LOC, MISC, ORG y PER en formato BIO.

Como innovación técnica destacable, el autor aplica escalado de temperatura (T = 1,4168) ajustado sobre el conjunto de validación e integrado en los pesos del clasificador, de modo que las predicciones no cambian pero las puntuaciones de confianza quedan mejor calibradas. El error de calibración esperado (ECE) en test baja de 0,0141 a 0,0096 en todos los tokens y de 0,0807 a 0,0638 en tokens de entidad. El autor publica además resultados por semilla (42, 43 y 44) para mostrar la variabilidad del ajuste fino.

## Capacidades

- Reconocimiento de entidades nombradas en inglés con cuatro tipos: LOC (ubicación), MISC (miscelánea), ORG (organización) y PER (persona), en formato BIO.
- Token classification con `pipeline("token-classification")` de transformers y estrategia de agregación `first`.
- Puntuaciones de confianza calibradas mediante escalado de temperatura, útiles para umbrales en producción.
- Integración con el pipeline `infoextract` del proyecto `entity-lens`, que añade extracción por reglas de fechas, importes, porcentajes, correos, teléfonos y URL, y devuelve JSON estructurado.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Extracción de entidades en noticias en inglés: el modelo identifica personas, organizaciones y ubicaciones en titulares y cuerpos de noticia con F1 micro de 0,9143 en CoNLL-2003, adecuado para indexar archivos de prensa.
- Enriquecimiento de bases de datos de contactos y clientes: al procesar textos en inglés, se extraen nombres de persona y organización con alta precisión (PER F1 0,9643), lo que permite normalizar registros.
- Pipeline de extracción documental con `infoextract`: combinando el modelo con las reglas del proyecto se obtienen entidades más fechas, importes y datos de contacto en JSON, útil para procesar informes o facturas en inglés.
- Anonimización o seudonimización de textos: las entidades PER y ORG detectadas pueden sustituirse por marcadores antes de compartir documentos, gracias a las puntuaciones calibradas para fijar umbrales de confianza.
- Análisis de menciones en redes y foros en inglés: aunque el rendimiento baja fuera del dominio periodístico, el modelo sirve para detectar entidades en textos cortos de una frase.
- Construcción de grafos de conocimiento: las entidades LOC, ORG y PER extraídas por frase pueden alimentar relaciones simples (por ejemplo, persona-organización) en pipelines de extracción de información.
- Evaluación comparativa de sistemas NER: el autor publica métricas por semilla y evaluación parcial con `nervaluate`, lo que lo convierte en una referencia reproducible para comparar con otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de CoNLL-2003 (no verificados):

| Entidad | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| LOC | 0,9296 | 0,9347 | 0,9321 | 1668 |
| MISC | 0,7881 | 0,8105 | 0,7992 | 702 |
| ORG | 0,8793 | 0,9169 | 0,8977 | 1661 |
| PER | 0,9694 | 0,9592 | 0,9643 | 1617 |
| Micro avg | 0,9077 | 0,9210 | 0,9143 | 5648 |

Variabilidad entre semillas:

| Seed | Validation F1 | Test F1 |
|---|---|---|
| 42 | 0,9495 | 0,9128 |
| 43 | 0,9493 | 0,9128 |
| 44 (seleccionada) | 0,9518 | 0,9143 |
| Media ± desviación | 0,9502 ± 0,0014 | 0,9133 ± 0,0009 |

Evaluación con coincidencia parcial (`nervaluate`):

| Esquema | F1 | Significado |
|---|---|---|
| strict | 0,9143 | límites exactos y tipo correcto (métrica CoNLL) |
| exact | 0,9530 | límites exactos, cualquier tipo |
| ent_type | 0,9275 | tipo correcto, límites solapados |
| partial | 0,9655 | límites solapados, cualquier tipo (medio crédito) |

Calibración de confianza (ECE en test, menor es mejor):

| Tokens | Antes | Después |
|---|---|---|
| Todos los tokens | 0,0141 | 0,0096 |
| Tokens de entidad | 0,0807 | 0,0638 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB de pesos más activaciones; en FP16 o BF16 baja a unos 0,2 GB. Con cuantización de 8 bits o 4 bits sería aún menor, aunque el autor no publica cuantizaciones específicas.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en GPU consumer de gama baja y en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline de token-classification), servidores de inferencia compatibles con el formato safetensors (por ejemplo TGI o vLLM, aunque no se documentan configuraciones específicas), y exportación a ONNX o cuantización a GGUF mediante herramientas externas no incluidas en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 CoNLL-2003 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| entity-lens-bert-ner | 107,7 M | Una frase | 0,9143 (micro, test) | Apache 2.0 | Hugging Face |
| bert-base-cased (sin ajustar) | 110 M | 512 tokens | No aplica (no entrenado para NER) | Apache 2.0 | Hugging Face |
| Modelos NER basados en BERT publicados en Hugging Face | Variable | Variable | No disponible en la información proporcionada | Variable | Hugging Face |

No se dispone de datos comparativos de otros modelos NER en la información proporcionada; la comparación con alternativas concretas queda como no disponible. El modelo base `bert-base-cased` se incluye como referencia de arquitectura y tamaño, no como sistema NER.

## Limitaciones y advertencias

- Entrenado exclusivamente con noticias en inglés de los años 90; la precisión baja en otros dominios (legal, médico, facturas, redes sociales).
- Solo reconoce cuatro tipos de entidad; fechas, importes, porcentajes, correos, teléfonos y URL dependen de las reglas regex del proyecto `infoextract`, no del modelo.
- Alrededor del 5-7 % de las etiquetas del test de CoNLL-2003 son erróneas según CleanCoNLL (Rücker y Akbik, 2023), por lo que parte del error medido es ruido de anotación.
- MISC es la clase más débil (F1 0,7992) porque mezcla nacionalidades, eventos y obras de arte.
- Modelo a nivel de frase: no usa las frases circundantes, lo que cuesta aproximadamente 1 punto de F1 frente a sistemas con contexto documental.
- Riesgo de alucinación bajo en esta tarea (es clasificación de tokens, no generación), pero puede producir falsos positivos en textos fuera de dominio.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia.
- El modelo no está verificado por un tercero; las métricas son declaradas por el autor.
- No se documentan sesgos específicos más allá del dominio de entrenamiento (noticias de Reuters de 1996).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adi292004/entity-lens-bert-ner
- Repositorio del proyecto entity-lens: https://github.com/ab2908/entity-lens
- Librería nervaluate: https://github.com/MantisAI/nervaluate
- Conjunto de datos CoNLL-2003: https://huggingface.co/datasets/eriktks/conll2003
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
