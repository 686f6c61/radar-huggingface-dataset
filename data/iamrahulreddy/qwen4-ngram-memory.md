# iamrahulreddy/qwen4-ngram-memory

## Resumen

`iamrahulreddy/qwen4-ngram-memory` no es un modelo de lenguaje entrenado, sino un repositorio de investigación sobre interpretabilidad mecanicista que estudia la memoria de n-gramas de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales con 3.000 millones activos. El repositorio contiene el código, los registros de ejecución, los datos de trabajo y las figuras del estudio; no incluye pesos del modelo. El tamaño del repositorio es de 0,2 GB.

La memoria de n-gramas de Qwen4 es una tabla de unos 160 millones de vectores aprendidos (20.500 millones de parámetros) situada junto a los embeddings habituales de tokens. En cada posición, el modelo aplica un hash a los dos y tres últimos tokens, recupera 16 vectores de la tabla y los suma al residual stream en la segunda capa (capa 1 con numeración base cero) mediante una puerta que también atiende al contexto.

El trabajo, firmado por Muskula Rahul en diciembre de 2026, mide qué hace esa tabla cuando el modelo recupera un hecho. Para ello elimina la salida de la memoria en posiciones concretas (principalmente el sujeto de una pregunta factual) o sustituye los vectores recuperados por los de otro sujeto, y mide el cambio en la respuesta. Los resultados se contrastan con LongCat-Flash-Lite, cuyo mecanismo equivalente está integrado en el embedding de entrada. Es relevante porque aporta evidencia cuantitativa de que la memoria actúa como un atajo hacia entidades y no como una tabla de hechos legible directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4-35B-A3B: mezcla de expertos (MoE) con memoria de n-gramas con hash; repositorio de estudio de interpretabilidad |
| Parametros totales | 35.000 millones en el modelo base; la memoria de n-gramas suma 20.500 millones (tabla de unos 160 millones de vectores) |
| Parametros activos | 3.000 millones (en el modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Otras: mit-and-cc-by-4.0 (archivo LICENSE.md en el repositorio) |
| Formato de pesos | No disponible: el repositorio no incluye pesos del modelo |

## Arquitectura y entrenamiento

El objeto de estudio es la memoria de n-gramas de Qwen4-35B-A3B: una tabla de unos 160 millones de vectores aprendidos, 20.500 millones de parámetros en total, que opera mediante hashing de los dos y tres últimos tokens en cada posición. El modelo recupera 16 vectores por posición y los suma al residual stream en la capa 1 (numeración base cero, es decir, la segunda capa) a través de una puerta condicionada por el contexto. El resto del modelo es una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos.

El estudio no entrena modelos nuevos: interviene sobre el modelo ya entrenado. Elimina la salida de la memoria en posiciones seleccionadas o intercambia los vectores recuperados por los de otro sujeto, y mide el efecto en logits y en nats. Emplea tres conjuntos de datos: pares de intercambio CounterFact (dos prompts que solo difieren en el sujeto), preguntas PopQA (entidades de cola larga con recuentos de visitas de Wikipedia) y texto web de FineWeb-Edu con entidades nombradas etiquetadas. Cada prueba confirmatoria tiene su regla de decisión escrita en el código antes de ejecutarse, con selección de reglas sobre un conjunto piloto o un 10 % de exploración y validación sobre datos reservados. Los resultados principales se replican en LongCat-Flash-Lite.

## Capacidades

- El repositorio no despliega un modelo utilizable: contiene código, resultados, registros de ejecución, datos y figuras de un estudio de interpretabilidad.
- Análisis de eliminación de la salida de la memoria de n-gramas en posiciones concretas (sujeto, palabras previas al sujeto, tramos emparejados).
- Intercambio de vectores de n-gramas recuperados para medir la contribución específica de la entidad.
- Congelación y eliminación de expertos enrutados por capa (capas 2 a 24, con foco en 12-16 y en la capa 14).
- Medición del impacto en logits y en nats sobre CounterFact, PopQA y FineWeb-Edu.
- Comparación con una arquitectura alternativa (LongCat-Flash-Lite, con memoria de n-gramas integrada en el embedding de entrada).
- No incluye generación de texto, tool calling, capacidades de agentes ni multimodalidad propias; el estudio está limitado al inglés.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar los scripts y las reglas de decisión predefinidas para medir la contribución causal de una componente concreta (memoria de n-gramas) en tareas de recuperación factual, replicando el protocolo con intervenciones sobre posiciones concretas.
- Diagnóstico de memorización de entidades en modelos propios: aplicar el método de eliminación e intercambio de vectores de n-gramas a un modelo con memoria similar para cuantificar cuánto depende la respuesta correcta del sujeto (como referencia, 6,5 nats en PopQA frente a 0,3 nats en palabras previas).
- Análisis de robustez de expertos MoE: reutilizar los scripts de congelación de expertos por capa para estudiar qué capas se vuelven más necesarias al retirar una componente de memoria (en Qwen4, la capa 14 es el máximo con +0,51 logits).
- Evaluación de entidades de cola larga: emplear el conjunto de PopQA con vistas de Wikipedia para estudiar la relación entre frecuencia de la entidad y dependencia de la memoria, útil para priorizar datos de entrenamiento en dominios con entidades raras.
- Auditoría de sesgos de frecuencia: los resultados indican que los sujetos más largos y raros pierden más al quitar la memoria, lo que sirve para evaluar si el modelo falla de forma sistemática con entidades poco frecuentes.
- Replicación cruzada de arquitecturas: repetir las pruebas principales sobre LongCat-Flash-Lite para distinguir efectos genéricos de la memoria de n-gramas de efectos específicos de Qwen4 (por ejemplo, la ausencia de una capa destacada en LongCat frente a la capa 14 de Qwen4).
- Control de daño en embeddings: usar el control específico de daño al embedding de tokens del estudio para verificar que el efecto observado se debe a la memoria y no a una perturbación genérica del residual stream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los datos cuantitativos del estudio son medidas de intervención, no puntuaciones de benchmarks; se resumen en la siguiente tabla.

| Medición | Resultado |
|---|---|
| Perdida al quitar la memoria en el sujeto (PopQA, 3.980 hechos conocidos) | 6,5 nats de media frente a 0,3 nats en las palabras previas al sujeto |
| Perdida con pares emparejados por frecuencia de claves n-grama | 6,9 nats |
| Texto web (1.804 documentos), tokens de entidad frente a tramos emparejados | 0,22 nats por token más; el 73 % del efecto total recae en palabras ordinarias |
| Pares CounterFact: restauración del hueco | 0,51 por la memoria frente a 0,48 por los embeddings de tokens |
| Congelación de expertos en capas 12-16 | Hueco de 0,32, positivo en 31 de 31 relaciones |
| Capa 14 sin memoria | +0,51 logits, máximo de las capas 2 a 24 (parcial: 0,137 del hueco frente a un umbral de 0,15) |
| Atención en el sujeto sin memoria | Máximo en capa 2 (+0,23 logits frente a una barra de 0,25); en capa 14 apenas cambia (+0,06) |
| Knockout de la vista del sujeto por capas softmax | Máximo 0,22 logits en una capa y 0,47 en las diez; parcial en la memoria (+0,13 en capa 39) |
| Localización de la subida de la capa 14 | No reconstruye lo que aportaba la memoria; 0,32 de la subida por eliminación de expertos y 0,30 por intercambio de contenido; los 8 mejores expertos portan justo por debajo de un tercio |
| Replicación en LongCat-Flash-Lite | 6,2 nats en el sujeto frente a 0,7 justo antes; ninguna capa destaca como la 14 de Qwen4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio (0,2 GB) no incluye pesos y las pruebas publicadas se refieren a Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) y LongCat-Flash-Lite.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; con 35.000 millones de parámetros totales, la inferencia completa en GPUs de consumo requeriría cuantización, dato que no se detalla en la información disponible.
- Opciones de despliegue: no disponible para el repositorio; no describe cargadores ni formatos de pesos (vLLM, llama.cpp, Ollama, TGI no aparecen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Memoria de n-gramas | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (objeto del estudio) | 35.000 millones | 3.000 millones | Tabla aparte de unos 160 millones de vectores (20.500 millones de parámetros) en la capa 1 | No disponible | No disponible | No se distribuye en este repositorio |
| LongCat-Flash-Lite (comparación del estudio) | No disponible | No disponible | Integrada en el embedding de entrada | No disponible | No disponible | Repositorio en Hugging Face (meituan-longcat/LongCat-Flash-Lite) |
| iamrahulreddy/qwen4-ngram-memory (este repositorio) | No aplica (repositorio de estudio) | No aplica | No aplica | Inglés | mit-and-cc-by-4.0 | Hugging Face, 0,2 GB, sin pesos |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no se puede cargar para inferencia ni reproducir las mediciones sin acceso aparte a Qwen4-35B-A3B y LongCat-Flash-Lite.
- Idioma limitado al inglés; no hay datos sobre otros idiomas.
- Las reglas de decisión se fijaron antes de cada prueba y varias salieron parciales o ambiguas (por ejemplo, la regla sobre las capas 2-24 en la prueba 2 y el umbral de 0,15 en la prueba 3), lo que conviene tener en cuenta al interpretar los resultados.
- Buena parte del efecto de la memoria recae sobre palabras ordinarias (73 % del efecto total en texto web), no solo sobre entidades; las conclusiones sobre "entidades" deben matizarse.
- La licencia es compuesta (mit-and-cc-by-4.0) y figura como "other": hay que revisar LICENSE.md antes de reutilizar código o figuras, y las condiciones de uso de los modelos estudiados no se detallan.
- Aviso de fecha: el documento es de diciembre de 2026 y la información disponible sobre el modelo base (contexto, cuantizaciones, entrenamiento) es escasa.
- No se han medido sesgos sociales ni tasas de alucinación del modelo base en este estudio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamrahulreddy/qwen4-ngram-memory
- Articulo: "An Entity Shortcut, Not a Readable Fact Table: What Qwen4's N-gram Memory Does in Factual Recall": https://drive.google.com/file/d/1kNYH3OdjN93AmKSL5lLu65vE4KQOm9Ou/view?usp=sharing
- Modelo de comparación LongCat-Flash-Lite: https://huggingface.co/meituan-longcat/LongCat-Flash-Lite
