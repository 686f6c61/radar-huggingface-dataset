# berilanadut/beril_fineweb_10k_64k

## Resumen

`beril_fineweb_10k_64k` es un tokenizer Byte-Level BPE entrenado por el usuario `berilanadut` sobre textos en turco del dataset `HuggingFaceFW/fineweb-2` (configuración `tur_Latn`, split `train`, columna `text`). No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y su metadata de entrenamiento, sin pesos. El vocabulario objetivo es de 64.000 entradas y se entrenó con 10.000 documentos y una frecuencia mínima de merge BPE de 2.

Su relevancia práctica es acotada pero concreta: sirve para construir o ajustar modelos de lenguaje en turco con una tokenización más eficiente que la de tokenizers multilingües generalistas, que suelen fragmentar agresivamente el turco por su morfología aglutinante. Sobre un conjunto de validación de 2.000 documentos y 770.088 palabras separadas por espacios, el autor reporta una fertility de 1,5399 tokens por palabra (1.540 tokens por cada 1.000 palabras) y 4,97 caracteres por token.

El proyecto se enmarca en una serie de experimentos comparativos con 18 tokenizers, publicados en el repositorio `berilanadut/turkce-bpe-tokenizer-deneyleri`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo con pesos) |
| Parametros totales | no disponible (el repositorio no contiene pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (`tr`), alfabeto latino (`tur_Latn`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer compatibles con `transformers` (`AutoTokenizer`); no contiene safetensors ni GGUF |

Metadatos adicionales del entrenamiento:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario objetivo | 64.000 |
| Documentos de entrenamiento | 10.000 |
| Frecuencia minima de merge BPE | 2 |
| Dataset | `HuggingFaceFW/fineweb-2`, config `tur_Latn`, split `train`, columna `text` |
| Filtrado de fugas | Se filtraron coincidencias exactas con el texto de test completo en las versiones 64K y 128K |
| Fertility (token/palabra) | 1,5399 |
| Tokens por 1.000 palabras | 1540 |
| Caracteres por token | 4,97 |
| Conjunto de evaluacion | 2.000 documentos, 770.088 palabras separadas por espacios |

## Arquitectura y entrenamiento

El tokenizer emplea Byte-Level BPE, es decir, parte de representaciones en bytes para evitar tokens fuera de vocabulario y aplica merges BPE hasta alcanzar un vocabulario de 64.000 entradas, con un umbral mínimo de frecuencia de 2 para aceptar un merge. El entrenamiento se realizó sobre 10.000 documentos turcos extraídos de la configuración `tur_Latn` de FineWeb-2.

La evaluación se realizó sobre el conjunto de test reservado en el primer experimento de FineWeb-2 (2.000 documentos, 770.088 palabras), reportando fertility, tokens por cada 1.000 palabras y caracteres por token. En las versiones de 64K y 128K se eliminaron coincidencias exactas con el texto de test completo para reducir fugas de datos. El autor advierte que estas métricas describen la eficiencia de tokenización en ese test de FineWeb-2 y no representan por sí solas el comportamiento sobre otros registros del turco, y que no se midió la presencia de copias cercanas.

## Capacidades

- Tokenizacion de texto turco en bytes con BPE, sin tokens fuera de vocabulario.
- Codificacion y decodificacion mediante `AutoTokenizer` de `transformers`.
- Compatibilidad declarada con `endpoints_compatible`.
- Eficiencia de tokenizacion medida: 4,97 caracteres por token y fertility de 1,5399 en el conjunto de evaluacion indicado.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento: el repositorio no contiene pesos de modelo.

## Casos de uso

- Preentrenamiento de modelos de lenguaje en turco: usar este tokenizer como pie del pipeline de tokenizacion en modelos tipo transformer entrenados desde cero sobre corpus en turco, aprovechando el vocabulario de 64.000 entradas para reducir la longitud de las secuencias frente a tokenizers multilingues.
- Ajuste fino supervisado de modelos turcos: al reentrenar un modelo base con un tokenizer especifico de turco, se evita la fragmentacion excesiva de sufijos y raices aglutinantes, lo que reduce el coste de secuencia y el consumo de memoria de activacion.
- Estimacion de costes de inferencia y entrenamiento: las metricas de 1.540 tokens por 1.000 palabras permiten calcular presupuestos de tokens y de GPU para un corpus turco antes de lanzar el entrenamiento.
- Construccion de datasets y pipelines de preprocesado: integrarlo en scripts de tokenizacion masiva con `AutoTokenizer` para normalizar, truncar y contar tokens en corpus turcos.
- Medicion comparativa de tokenizers: reproducir la evaluation de fertility y caracteres por token sobre un conjunto de validacion propio para elegir entre este tokenizer, el de 32K, el de 128K u otros candidatos del repositorio de experimentos.
- Investigacion en morfologia del turco: analizar como se segmentan sufijos flexivos y derivativos con un vocabulario BPE de 64.000 entradas entrenado con un umbral de merge bajo (2), util para estudios de segmentacion morfologica.
- Sistemas de recuperacion y busqueda lexica en turco: usar la tokenizacion como base para indices de texto completo o para entrenar modelos de embedding especificos de turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas proporcionadas son de eficiencia de tokenizacion, no de calidad de modelo:

| Metrica | Valor |
|---|---:|
| Fertility (token/palabra) | 1,5399 |
| Tokens por 1.000 palabras | 1540 |
| Caracteres por token | 4,97 |
| Documentos de evaluacion | 2.000 |
| Palabras evaluadas | 770.088 |

No se dispone de comparativa numerica de estas metricas frente a los demas tokenizers del proyecto; el repositorio de experimentos las publica de forma comparativa, pero esos datos no aparecen en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica en el sentido habitual; el tokenizer solo requiere CPU y memoria del orden de unos pocos megabytes para cargar los ficheros de vocabulario.
- GPU recomendadas: ninguna; el proceso de tokenizacion es CPU y no requiere acelerador.
- GPU de consumo: irrelevante para el tokenizer, aunque el modelo que se entrene con el dependera de su propio tamano.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), y, en tanto que tokenizer, puede cargarse en el pipeline de tokenizacion de frameworks de entrenamiento e inferencia; no aplica vLLM, llama.cpp, Ollama ni TGI con pesos, porque no hay pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Documentos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `berilanadut/beril_fineweb_10k_64k` | 64.000 | 10.000 | no disponible | Hugging Face, 0 descargas, 0 likes |
| `berilanadut` version 32K | 32.000 (del texto) | 10.000 (primeros 10.000 registros) | no disponible | misma serie de experimentos |
| `berilanadut` version 128K | 128.000 (del texto) | no disponible | no disponible | misma serie de experimentos |
| Tokenizer multilingue de modelos base abiertos (por ejemplo Llama 3) | distinto | no disponible | no disponible | no disponible |

Las versiones de 32K, 64K y 128K comparten dataset y metodologia, con la diferencia de que en 64K y 128K se filtraron coincidencias exactas del texto de test completo. No se dispone de resultados de benchmarks comparativos utilizables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; quien espere pesos o inferencia encontrara solo ficheros de tokenizer.
- Licencia no disponible: no se puede asumir uso comercial permitido sin consultar con el autor.
- Dominio y idioma restringidos: entrenado solo con turco latino de FineWeb-2 (10.000 documentos); el comportamiento en turco de otros registros (tecnico, juridico, conversacional) o en otras lenguas no esta documentado.
- Dataset pequeno y sesgado al contenido de FineWeb: la fertility medida puede no trasladarse a corpus con otra distribucion.
- Datos de evaluacion procedentes de FineWeb-2: aunque se filtraron coincidencias exactas con el test en 64K y 128K, el autor no midio copias cercanas.
- Sin garantias reportadas de reproducibilidad: no se indican semillas, versiones de libreria ni tamano total del corpus procesado en el caso de 64K.
- Popularidad nula (0 descargas, 0 likes) y actualizacion reciente (23-26 de diciembre de 2026): no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_10k_64k
- Noteboko final del proyecto (comparativa de 18 tokenizers): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Repositorio de experimentos: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Dataset de origen: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
