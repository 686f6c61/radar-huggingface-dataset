# berilanadut/beril_fineweb_100k_32k

## Resumen
`beril_fineweb_100k_32k` es un tokenizador de tipo Byte-Level BPE entrenado sobre texto en turco por el usuario `berilanadut`. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizador y los metadatos de entrenamiento, sin pesos de red neuronal. Su función es segmentar texto turco en unidades subpalabra para alimentar modelos de lenguaje o pipelines de procesamiento de texto en ese idioma.

El tokenizador se ha entrenado con 100.000 documentos del subconjunto `tur_Latn` del dataset `HuggingFaceFW/fineweb-2` y con un tamaño de vocabulario objetivo de 32.000 tokens, con una frecuencia mínima de fusión BPE de 2. Su relevancia práctica radica en que ofrece una métrica de fertilidad documentada (1,6465 tokens por palabra y 4,65 caracteres por token) sobre un conjunto de evaluación fijado de 2.000 documentos y 770.088 palabras, lo que permite comparar su eficiencia de tokenización frente a otros tokenizadores turcos.

El repositorio se publicó el 23 de diciembre de 2026 y se distribuye bajo la librería `transformers`, con la etiqueta `endpoints_compatible`. Se trata de un recurso pequeño, sin descargas ni valoraciones registradas en el momento de la consulta, orientado a desarrolladores que necesiten un tokenizador específico para turco o quieran reproducir experimentos comparativos de vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizador; no es un modelo de red neuronal) |
| Parametros totales | no disponible (no aplica: no contiene pesos de modelo) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros de tokenizador de `transformers`, sin pesos) |

## Arquitectura y entrenamiento
Se trata de un tokenizador Byte-Level BPE sin componente neuronal. El entrenamiento se realizó sobre 100.000 documentos extraídos del split `train`, columna `text`, del config `tur_Latn` del dataset `HuggingFaceFW/fineweb-2`. El vocabulario objetivo es de 32.000 tokens y la frecuencia mínima de fusión BPE se fijó en 2.

Durante la construcción del vocabulario se descartaron coincidencias exactas con texto de test normalizado en cuanto a espacios. La evaluación se realizó sobre un conjunto reservado de 2.000 documentos (770.088 palabras separadas por espacios) procedente del primer experimento de FineWeb-2. No se documentan técnicas de regularización por interferencia de documentos ni mediciones de duplicados cercanos.

El autor mantiene un cuaderno final del proyecto dedicado a un tokenizador «Karma 200K» y a la comparación de 18 tokenizadores, así como un repositorio con los resultados comparativos y los metadatos de los experimentos.

## Capacidades
- Tokenización y detokenización de texto en turco con BPE byte-level, sin necesidad de normalización previa a nivel de bytes.
- Segmentar texto en unidades subpalabra aptas para modelos de lenguaje y pipelines de NLP.
- Generación de identificadores de token (`encode`) y representaciones intermedias (`tokenize`) con control de tokens especiales.
- Integración directa con `transformers` mediante `AutoTokenizer`.
- Uso como componente de un pipeline mayor (preprocesado, entrenamiento de embeddings, modelos de clasificación o generación).
- Comparación cuantitativa de eficiencia de vocabulario mediante métricas de fertilidad.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni agentes, porque no es un modelo de lenguaje.

## Casos de uso
- Preprocesado de corpus turcos: usar el tokenizador para convertir grandes volúmenes de texto en secuencias de enteros antes del entrenamiento o la inferencia de modelos de lenguaje en turco.
- Investigación sobre size de vocabulario: comparar su vocabulario de 32.000 tokens con alternativas de 64K o 128K mediante la fertilidad reportada (1,6465) y el número de tokens por 1.000 palabras (1.646).
- Construcción de datasets de entrenamiento: aplicar `encoder` y `decoder` para generar pares de entrada/salida en tareas de modelado del lenguaje sobre `FineWeb-2` español o turco.
- Integración en pipelines de serving: emplearlo como tokenizador dedicado cuando un modelo base carezca de cobertura adecuada del turco.
- Análisis de eficiencia de contexto: estimar cuántos tokens consumirá un texto turco antes de enviarlo a un LLM con ventana limitada, gracias a la ratio de 4,65 caracteres por token.
- Evaluación comparativa de tokenizadores: reproducir el benchmark de 2.000 documentos y 770.088 palabras para contrastar vocabularios candidatos en estudios de ablación.
- Prototipado educativo: demostrar un flujo completo de entrenamiento y evaluación de un tokenizador BPE sobre un dataset público real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Fertilidad (token/palabra) | 1,6465 |
| Tokens por 1.000 palabras | 1.646 |
| Caracteres/token | 4,65 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de las métricas de tokenización anteriores. El propio autor advierte que estas métricas evalúan únicamente la eficiencia del vocabulario sobre el conjunto de test, que el rendimiento en otros tipos de texto no queda representado por estos datos y que los duplicados cercanos no se midieron por separado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; no requiere GPU al no ser un modelo de red neuronal.
- GPU recomendadas: no aplica; el tokenizador puede ejecutarse en CPU.
- Cabe en cualquier equipo, incluidos entornos sin GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer.from_pretrained`), así como uso en librerías estándar de BPE y en entornos de servidor con API compatible con endpoints.
- Latencia y throughput: no disponibles en la documentación proporcionada; al ser un tokenizador BPE puro, el coste es de microsegundos a milisegundos por documento típico, aunque no se aporta medición concreta.

## Comparativa con modelos similares
No disponible. El autor menciona la existencia de un estudio comparativo con 18 tokenizadores en su repositorio de experimentos, pero no se han proporcionado los resultados por tokenizador ni el nombre o las métricas de los modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beril_fineweb_100k_32k` | no disponible (tokenizador) | no disponible | Fertilidad 1,6465 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documenta una evaluación de sesgos; el corpus `tur_Latn` de `FineWeb-2` sigue su propio proceso de filtrado y puede no ser representativo de todos los registros del turco.
- Riesgo de alucinación: no aplica directamente al ser un tokenizador, pero los modelos que lo usen heredarán los sesgos y limitaciones propias.
- Limitaciones de contexto o idioma: entrenado únicamente con texto latino en turco; no se ha medido su comportamiento en otros idiomas ni en variedades no latinizadas.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la ficha, por lo que conviene consultar el repositorio antes de un uso comercial o redistribución.
- Caveat para producción: no se midió la tasa de duplicados cercanos y la fertilidad se calcula solo sobre el conjunto de test; no debe extrapolarse a otros dominios sin nueva evaluación.
- El autor indica explícitamente que el trabajo se limita al entrenamiento del tokenizador y no incluye pesos de modelos de lenguaje, por lo que no puede usarse por sí solo para generación.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_100k_32k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Repositorio de experimentos y resultados comparativos: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Cuaderno final (Karma 200K y comparación de 18 tokenizadores): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadatos de experimentos: https://huggingface.co/berilanadut/beril_fineweb_100k_32k/blob/main/metadata.json
