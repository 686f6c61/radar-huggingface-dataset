# kurcontko/indor-tokenizer-128k-v2.9

## Resumen

Indor Tokenizer 128K V2.9 es un tokenizador de tipo Unigram con un vocabulario de 131 072 entradas, desarrollado por el usuario kurcontko y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje completo, sino el componente de tokenizacion que acompana a la familia de modelos Indor V2.9: define como se segmenta el texto en tokens, que IDs reciben y que pesos tiene cada pieza del vocabulario.

El vocabulario esta disenado especificamente para polaco, ingles, codigo fuente, JSON y llamadas a funciones (function calling), con soporte adicional para aleman, espanol y frances. Se construye como un subconjunto de 131 072 entradas derivado del tokenizador Indor V2.9 256K, combinando entradas de Indor V2.8 256K, del tokenizador CILLM-Splot Multi 256K de ciborro y fragmentos de esquemas del dataset Toucan.

Su relevancia practica es directa para quien entrene o ajuste modelos con vocabulario propio: el repositorio incluye un mapa de IDs (`id_map.json`) para migrar desde V2.8 128K y para seleccionar filas de embeddings y cabeza de salida desde el tokenizador de 256K, junto con los ficheros de composicion (`build.json`) y atribucion de fuentes (`NOTICE`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador; 131 072 entradas de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | pl, en, de, es, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de `transformers` (vocabulario y pesos Unigram); `id_map.json`, `build.json`, `NOTICE`, `LICENSE` |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo Unigram, con pesos heredados de la variante Indor V2.9 256K. El vocabulario final tiene 131 072 entradas, seleccionadas con criterio de cobertura para polaco, ingles, codigo y llamadas a herramientas. La composicion declarada por el autor es la siguiente: 97 254 entradas compartidas entre Indor V2.8 256K y CILLM-Splot Multi 256K; 15 532 entradas exclusivas de Indor V2.8 256K; 17 262 entradas exclusivas de CILLM-Splot Multi 256K; y 1 024 fragmentos de esquemas procedentes del dataset Toucan 1.5M. El autor indica que el 87,37 % de las entradas de este vocabulario aparecen tambien en CILLM-Splot Multi 256K, aunque los IDs y los pesos pueden diferir.

El tratamiento de numeros (division de digitos) y los tokens especiales provienen igualmente de la variante V2.9 256K. Respecto a la version anterior V2.8 128K, se conservan 93 487 IDs y 37 585 cambian de significado, por lo que cualquier modelo entrenado con la version previa debe reindexar sus embeddings y recodificar los textos, ya que las fronteras de token pueden variar. El autor recomienda almacenar los IDs en al menos `uint32`, coherente con un vocabulario que supera los 65 536 indices.

## Capacidades

- Segmentacion de texto en polaco, ingles, aleman, espanol y frances con un unico vocabulario compartido.
- Cobertura reforzada de codigo fuente y de estructuras JSON, orientada a tareas de generacion de codigo y de datos estructurados.
- Soporte de function calling y tool calling mediante tokens y segmentaciones adaptadas a llamadas a herramientas.
- Tratamiento especifico de numeros (division de digitos) heredado de V2.9 256K.
- Tokens especiales definidos, compatibles con el flujo de `AutoTokenizer` de `transformers` con `trust_remote_code=False`.
- Round-trip verificado en el ejemplo del autor: `encode` con `add_special_tokens=False` y `split_special_tokens=True` seguido de `decode` con `skip_special_tokens=False` reproduce el texto original, incluidos caracteres como `Ł`.
- Migracion asistida: `id_map.json` mapea indices V2.8 128K a V2.9 128K (`null` para entradas eliminadas) y V2.9 128K a V2.9 256K, lo que permite recortar filas de embeddings y de la cabeza de salida desde el vocabulario de 256K.

## Casos de uso

- Entrenamiento de modelos desde cero con vocabulario propio: el tokenizador sirve como base para un LLM multilingue (pl, en, de, es, fr) con enfasis en codigo, evitando fragmentar en exceso identificadores y literales JSON.
- Migracion de checkpoints existentes de V2.8 128K a V2.9 128K: usando `id_map.json` se reasignan las filas de la matriz de embeddings y de la proyeccion de salida para los 93 487 IDs conservados, y se inicializan las 37 585 entradas restantes; despues se recodifica el corpus de entrenamiento o de evaluacion.
- Reduccion de un modelo entrenado con el tokenizador de 256K: el mapeo V2.9 128K a V2.9 256K permite seleccionar las filas correspondientes de embeddings y cabeza de salida y operar con la mitad de entradas de vocabulario.
- Generacion de codigo y JSON en pipelines de agentes: la cobertura de JSON y de llamadas a herramientas reduce el numero de tokens necesarios para representar objetos estructurados y nombres de funciones, lo que abarata el coste por peticion en produccion.
- Normalizacion y tokenizacion de datos tabulares o de eventos con identificadores alfanumericos (por ejemplo, codigos tipo `FX-000123`), gracias a la division de digitos y a la preservacion de caracteres diacriticos polacos.
- Evaluacion comparativa de tokenizadores: al declarar la composicion exacta del vocabulario y las fuentes, permite medir la tasa de compresion (tokens por caracter) frente a CILLM-Splot Multi 256K o frente al tokenizador de 256K en corpus de codigo, JSON y texto polaco.
- Integracion en servidores de inferencia compatibles con `transformers`: el tag `endpoints_compatible` indica que el repositorio puede cargarse en despliegues gestionados que esperan un tokenizador estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por palabra o por caracter) ni comparativas cuantitativas frente a otros tokenizadores.

## Requisitos de hardware

- Un tokenizador no requiere GPU: la carga y la codificacion se ejecutan en CPU.
- Memoria estimada: el vocabulario de 131 072 entradas con pesos Unigram ocupa del orden de decenas de megabytes en RAM; no se dispone de una cifra exacta en la informacion proporcionada.
- GPU recomendadas: no aplica. Cualquier GPU es innecesaria para el tokenizador; los requisitos vendran del modelo de lenguaje al que acompane.
- Cabe en cualquier equipo, incluidos portatiles sin GPU y entornos de CI.
- Opciones de despliegue: `transformers` (`AutoTokenizer.from_pretrained` con `trust_remote_code=False`), y cualquier runtime que consuma tokenizadores compatibles con `transformers` (por ejemplo, servidores de inferencia con soporte de tokenizador HF).
- Latencia y throughput: no disponibles. Al ser un tokenizador Unigram de 131 072 entradas, la codificacion es sensiblemente mas costosa que en tokenizadores BPE pequenos, pero no se aportan mediciones.

## Comparativa con modelos similares

| Tokenizador | Entradas | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indor Tokenizer 128K V2.9 | 131 072 | pl, en, de, es, fr | Unigram, codigo, JSON, function calling | Apache 2.0 | Hugging Face (kurcontko) |
| Indor Tokenizer 256K V2.9 | 262 144 (segun nombre y mapeo) | pl, en, de, es, fr | Unigram, misma familia | No disponible en la informacion | Hugging Face (kurcontko) |
| CILLM-Splot Multi 256K | 262 144 (segun nombre) | No disponible | Multi proposito | No disponible en la informacion | Hugging Face (ciborro) |
| Indor Tokenizer 128K V2.8 | 131 072 (segun nombre) | No disponible | Version previa de la misma familia | No disponible en la informacion | Hugging Face (kurcontko) |

El dato mas concreto de comparacion es la superposicion declarada: el 87,37 % de las entradas de Indor 128K V2.9 aparecen tambien en CILLM-Splot Multi 256K, y 97 254 entradas son comunes con Indor V2.8 256K. No hay datos publicados de tasas de compresion ni de calidad downstream para establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde preguntas; solo tokeniza y detokeniza.
- Cambio de IDs respecto a V2.8 128K: 37 585 entradas cambian de significado. Reutilizar pesos entrenados con V2.8 sin aplicar `id_map.json` produce resultados incorrectos.
- Las fronteras de token pueden cambiar entre versiones, por lo que hay que recodificar los textos y no solo remapear IDs.
- Los IDs superan los 65 536 indices: guardarlos en `uint16` provoca desbordamiento; el autor recomienda `uint32` como minimo.
- La cobertura de idiomas declarada se limita a pl, en, de, es y fr; el comportamiento en otros idiomas no esta documentado y previsiblemente sera peor.
- El vocabulario esta optimizado para polaco, ingles, codigo, JSON y llamadas a herramientas; para dominios muy alejados (por ejemplo, texto cientifico en otros idiomas) la eficiencia de segmentacion puede degradarse.
- No se han publicado metricas de compresion ni evaluaciones de calidad, por lo que la eleccion frente a alternativas debe validarse con mediciones propias.
- La licencia Apache 2.0 permite uso comercial, pero el fichero `NOTICE` recoge atribuciones a terceros (CILLM-Splot Multi 256K de ciborro y el dataset Toucan de Agent-Ark) que conviene revisar y conservar en la redistribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni soporte comunitario documentado.
- No se especifica la longitud de contexto: depende exclusivamente del modelo que utilice el tokenizador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.9
- Variante 256K de la misma familia: https://huggingface.co/kurcontko/indor-tokenizer-256k-v2.9/tree/2b2a4c76e8e8d594a3781ac47c6a55f2b8e324e5
- Tokenizador CILLM-Splot Multi 256K (ciborro): https://huggingface.co/ciborro/CILLM-Splot-Multi-256K/tree/81acd16be66b0c029c566a34d78123ca4e622444
- Dataset Toucan 1.5M (Agent-Ark): https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M/tree/0df3cf37f2abefb380370cfb02eabea2a35ae782
- Mapa de IDs: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.9/blob/main/id_map.json
- Composicion del vocabulario: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.9/blob/main/build.json
- Atribucion de fuentes: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.9/blob/main/NOTICE
- Licencia: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.9/blob/main/LICENSE
