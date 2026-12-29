# mirusausiliq/pazih-kaxabu-mandarin

## Resumen

Pazih–Kaxabu ↔ Mandarin es un prototipo de investigación de traducción automática neuronal que traduce frases cortas entre el mandarín en chino tradicional y dos dialectos de una lengua formosana (austronesia) hablada en el centro de Taiwán: el pazih y el kaxabu. Lo desarrolla Mirusa Usiliq Tan (Siliqx Labs) mediante fine-tuning de facebook/nllb-200-distilled-600M, un modelo de traducción de 600 millones de parámetros.

El interés técnico reside en la pregunta de investigación: si segmentar las palabras en morfemas (raíces y afijos) mejora el aprendizaje con datos limitados. El autor entrena dos variantes sobre los mismos pares de frases y entradas de diccionario, y reporta una ganancia de 3,0 puntos chrF++ en la dirección mandarín → pazih–kaxabu al aplicar segmentación morfológica.

Es relevante como caso de estudio de adaptación a lenguas de muy bajos recursos mediante un modelo multilingüe preentrenado. Los pesos, los datos y el código no están disponibles para descarga; la model card documenta la investigación y enlaza a una demo en Hugging Face Spaces.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (NLLB-200, ajustado a partir de facebook/nllb-200-distilled-600M) |
| Parámetros totales | 600 millones (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos no publicados) |
| Idiomas soportados | pzh (pazih–kaxabu, etiqueta `pzh_Latn`) y zh (mandarín en chino tradicional, etiqueta `zho_Hant`) |
| Licencia | no disponible en la ficha de HF; el autor indica que el modelo base es CC BY-NC 4.0 y que la demo es para investigación y docencia no comerciales |
| Formato de pesos | no disponible (los pesos no se distribuyen) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de tipo transformer derivado de NLLB-200 distilled 600M. Se le añadió la etiqueta de idioma `pzh_Latn` para pazih–kaxabu y se usó `zho_Hant` para el mandarín, entrenando un único modelo compartido en ambas direcciones. El ajuste fino se realizó hasta ocho épocas con Adafactor, una tasa de aprendizaje de 0,0001 y un tamaño de lote efectivo de 16; los embeddings compartidos se mantuvieron congelados y se seleccionó el checkpoint con mayor chrF++ medio en desarrollo sumando ambas direcciones.

Los datos provienen de tres fuentes: grabaciones de pazih con traducción al mandarín (1.952 pares), frases de ejemplo del diccionario de pazih (3.050 pares) y entradas, afijos y derivados del mismo diccionario (3.248), más palabras y frases del diccionario clasificado de kaxabu (3.032). Se agruparon casi-duplicados antes de dividir los datos, reservando 150 frases para desarrollo y 150 para test, y se excluyeron 21 entradas de kaxabu similares a los ejemplos de test. La innovación principal es la comparación entre entrenar con la ortografía original y entrenar con una segmentación morfológica marcada por reglas.

## Capacidades

- Traducción bidireccional de frases cortas entre mandarín (chino tradicional) y pazih–kaxabu.
- Normalización de entrada de kaxabu mediante coincidencias de diccionario cuando existe un equivalente único en pazih.
- Generación de salida en kaxabu mediante correspondencias de palabras y raíces más reglas ortográficas.
- Análisis de palabras en la demo: separación en unidades morfológicas menores.
- Soporte multilingüe limitado a los dos idiomas de la tarea (pzh y zh); el modelo base NLLB cubre más idiomas, pero el ajuste se hizo solo para este par.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Documentación y recuperación lingüística: traducir frases recogidas en trabajo de campo para digitalizar material de comunidades pazih y kaxabu, aprovechando que el modelo se entrenó sobre corpus de grabaciones y diccionarios.
- Herramientas educativas de lengua: apoyar la enseñanza del pazih y el kaxabu a partir de frases en mandarín tradicional, usando la demo como material didáctico en clase.
- Análisis morfológico asistido: emplear la función de análisis de palabras para mostrar la segmentación en raíces y afijos en contextos de investigación morfológica.
- Procesamiento de léxico de diccionario: normalizar y relacionar entradas y derivados con sus equivalentes en mandarín, dado el entrenamiento con pares de diccionario.
- Investigación en NLP de bajos recursos: servir como referencia reproducible para experimentos sobre segmentación morfológica en lenguas de pocos datos.
- Prototipado de traductores comunitarios: punto de partida para equipos que quieran adaptar NLLB a otras lenguas formosanas con estrategias similares.
- Evaluación de calidad con hablantes: validar traducciones de frases cortas con hablantes o profesores antes de publicar cualquier material, ya que el autor no ha realizado evaluación humana.

## Benchmarks y rendimiento

La model card reporta chrF++ (mayor es mejor) sobre 150 frases de test, con intervalos de confianza bootstrap al 95 % entre paréntesis:

| Configuración de entrenamiento | Pazih–Kaxabu → Mandarín | Mandarín → Pazih–Kaxabu |
|---|---:|---:|
| NLLB-200 distilled 600M original | 5,0 | 12,0 |
| Pares de frases | 33,4 (28,4–38,6) | 45,5 (42,0–49,2) |
| Pares de frases y entradas de pazih | 32,8 (28,2–37,7) | 47,2 (43,6–50,7) |
| Con entradas del diccionario de kaxabu | 33,1 (28,8–37,5) | 45,8 (42,2–49,6) |
| **Mismos datos con segmentación morfológica** | **34,6 (30,4–38,8)** | **48,8 (44,9–52,8)** |

Comparación entre las dos últimas filas con 2.000 muestras bootstrap pareadas: la ganancia desde mandarín tiene un intervalo del 95 % de +0,2 a +5,9 puntos; la ganancia hacia mandarín es +1,5 puntos (−1,4 a +4,4), por lo que el intervalo incluye cero. El conjunto de test son frases cortas mayoritariamente de un solo hablante y no establece precisión para kaxabu por separado. No hay evaluación humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo base (600 M de parámetros) sería del orden de 1–2,5 GB en fp16 y menos con cuantización, pero los pesos no se distribuyen.
- GPU recomendadas: no disponible; cualquier GPU con suficiente memoria para un transformer de 600 M sería adecuada en teoría.
- Cabe en GPU de consumo: probablemente sí (tamaño típico de un modelo de 600 M), aunque no hay confirmación del autor.
- Opciones de despliegue: la model card indica `inference: false` y solo ofrece una demo alojada en Hugging Face Spaces; no se publican instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pazih–Kaxabu ↔ Mandarin (este) | 600 M (base NLLB) | no disponible | 34,6 / 48,8 chrF++ (test) | no disponible; base CC BY-NC 4.0 | pesos no publicados; demo en Spaces |
| facebook/nllb-200-distilled-600M | 600 M | no disponible | 5,0 / 12,0 chrF++ antes del ajuste | CC BY-NC 4.0 | pesos públicos en HF |
| NLLB-200 (versiones mayores, p. ej. 1.3 B, 3.3 B) | 1.300 M / 3.300 M | no disponible | no evaluadas en esta tarea | CC BY-NC 4.0 | pesos públicos en HF |
| Otros traductores específicos de lenguas formosanas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las frases largas, los números y las palabras poco frecuentes pueden generar errores.
- Algunos caracteres del chino tradicional faltan en el vocabulario del tokenizador.
- El modelo puede mezclar formas dialectales o reproducir frases del entrenamiento; conviene verificar traducciones importantes con hablantes o profesores.
- La mayor parte de los datos de frases procede de la variedad ailan del pazih; para kaxabu solo hay palabras y frases, y el rendimiento no se estableció para kaxabu de forma separada.
- El análisis de palabras puede mostrar formas de pazih aunque se seleccione kaxabu.
- El conjunto de test es pequeño (150 frases), de frases cortas y mayoritariamente de un solo hablante; no hay evaluación humana.
- El autor restringe el uso a investigación y docencia no comerciales; la licencia del modelo base es CC BY-NC 4.0 y la publicación de la ficha no autoriza redistribuir los materiales fuente.
- Los pesos, datos, diccionarios y código no están disponibles para descarga, por lo que no se puede verificar ni desplegar localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mirusausiliq/pazih-kaxabu-mandarin
- Demo en Spaces: https://huggingface.co/spaces/mirusausiliq/pazih-kaxabu-translate
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
