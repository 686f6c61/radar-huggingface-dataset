# muhamedsahin/QuatronTokenizer

## Resumen

QuatronTokenizer es un tokenizador unificado desarrollado por muhamedsahin que combina tres componentes especializados en un unico vocabulario: KoktenV2 para segmentacion morfologica del turco, CodexTokenizer para codigo fuente en 22 lenguajes y LaTeX-Math, y EnglishTokenizer con BPE de raiz/afijo. El resultado es un tokenizador byte-lossless (reconstruccion exacta del texto original a nivel de byte) con complejidad estrictamente causal O(N), pensado para alimentar modelos de lenguaje que deban cubrir turco, ingles y codigo sin sacrificar compresion en ninguno de los tres dominios.

A diferencia de un tokenizador BPE generico, Quatron expone 20 canales FiLM causales unificados que codifican informacion morfologica y estructural, lo que permite a un modelo downstream condicionar su representacion segun la naturaleza del token. Se distribuye en tres tamanos de vocabulario alineados a 128 (65.536, 81.920 y 97.920 entradas) para ajustarse a distintos presupuestos de parametros de embedding.

La implementacion esta escrita en Rust con bindings PyO3, se publica en PyPI como `quatron-tokenizer` y en crates.io como `quatron-core` y `quatron-cli`, e incluye un playground WASM en navegador. Es relevante para proyectos que necesiten un tokenizador reproducible, sin perdida de bytes y con buen rendimiento en turco, un idioma tradicionalmente mal cubierto por los vocabularios BPE dominantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador hibrido: segmentacion morfologica (KoktenV2) + BPE de raiz/afijo (EnglishTokenizer) + tokenizacion de codigo multi-lenguaje (CodexTokenizer); 20 canales FiLM causales unificados |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr), ingles (en), codigo (code, 22 lenguajes), shell y LaTeX-Math |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`quatron-unified-65536.json`, `quatron-unified-81920.json`, `quatron-unified-97920.json`) |

## Arquitectura y entrenamiento

QuatronTokenizer no es un modelo neuronal sino un tokenizador determinista. Su diseno combina tres tokenizadores especializados bajo un unico vocabulario alineado a 128 entradas: KoktenV2 aporta segmentacion morfologica del turco con 19 canales de Universal Dependencies, CodexTokenizer cubre codigo fuente de 22 lenguajes, shell y matematicas LaTeX preservando aritmetica de un solo digito, y EnglishTokenizer implementa BPE de raiz/afijo (`en-seg-v1`). Sobre esa base se anaden 20 canales FiLM causales unificados que enriquecen cada token con senal estructural.

El tokenizador garantiza reconstruccion byte a byte del texto original (100% byte-lossless) y mantiene causalidad estricta con coste lineal O(N). El vocabulario se ofrece en tres tamanos (65.536, 81.920 y 97.920 entradas), correspondientes a rejillas de 512x128, 640x128 y 765x128 respectivamente, lo que permite elegir el compromiso entre compresion y numero de parametros de embedding del modelo que lo use. No se han publicado detalles sobre el corpus de entrenamiento del tokenizador ni sobre procesos de RLHF o DPO, que no aplican a este tipo de componente.

## Capacidades

- Tokenizacion byte-lossless: `decode(encode(text))` reproduce exactamente el texto original a nivel de byte, incluidos caracteres UTF-8 multibyte.
- Segmentacion morfologica del turco mediante KoktenV2, con 19 canales de Universal Dependencies.
- Tokenizacion de codigo fuente en 22 lenguajes, ademas de shell y LaTeX-Math.
- Preservacion de aritmetica de un solo digito en expresiones matematicas.
- Tokenizacion de ingles con BPE de raiz/afijo (`en-seg-v1`).
- 20 canales FiLM causales unificados que exponen informacion estructural por token.
- Causalidad estricta con complejidad lineal O(N), adecuada para flujos de generacion autoregresiva.
- Tres tamanos de vocabulario alineados a 128 para ajuste al presupuesto de embedding.
- API en Python (PyO3) y en Rust, ademas de CLI (`quatron-cli`) y playground WASM.
- Soporte de etiquetas think en el texto de entrada (tratadas como texto normal por el tokenizador).

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de LLM: la segmentacion morfologica de KoktenV2 reduce la fragmentacion de palabras aglutinantes turcas y mejora la compresion efectiva frente a BPE generico, lo que se traduce en menos tokens por documento y ventanas mas aprovechadas.
- Modelos de codigo multilingues: CodexTokenizer cubre 22 lenguajes con preservacion de aritmetica de un solo digito, util para modelos que generan expresiones matematicas o scripts shell sin degradar la tokenizacion de numeros.
- Pipelines bilingues turco-ingles: un unico vocabulario evita duplicar tokenizadores o mantener vocabularios separados, simplificando el entrenamiento de modelos que alternan ambos idiomas.
- Verificacion de integridad en produccion: la propiedad byte-lossless permite validar que el texto reconstruido coincide exactamente con el original, util en sistemas de registro, auditoria o cumplimiento donde la fidelidad del texto es critica.
- Investigacion en morfologia computacional: los 19 canales UD y los 20 canales FiLM causales permiten experimentar con senal morfologica explicita en lugar de delegar toda la informacion a embeddings aprendidos.
- Integracion en toolchains Rust: mediante `quatron-core` y `quatron-cli` se puede tokenizar en servicios de alto rendimiento sin dependencia de Python.
- Prototipado rapido en navegador: el playground WASM permite probar la tokenizacion sin instalar nada, util para validar compresion antes de comprometerse con un tamano de vocabulario.
- Seleccion de tamano de vocabulario para un LLM: los tres ficheros (65.536, 81.920, 97.920) permiten medir compresion sobre el corpus propio y elegir el que mejor equilibre embedding y secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador no es un modelo neuronal y no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica (se ejecuta en CPU).
- Despliegue: paquete Python `quatron-tokenizer` (PyO3), crate Rust `quatron-core`, binario `quatron-cli` y build WASM para navegador.
- Latencia y throughput: no disponibles; la model card solo declara complejidad O(N) estricta.
- Memoria: el vocabulario se carga desde un fichero JSON de hasta 97.920 entradas, con huella de memoria no especificada.

## Comparativa con modelos similares

| Tokenizador | Tipo | Idiomas | Vocabulario | Byte-lossless | Licencia |
|---|---|---|---|---|---|
| QuatronTokenizer | Morfologico + BPE + codigo | tr, en, code | 65.536 / 81.920 / 97.920 | Si | Apache-2.0 |
| tiktoken (OpenAI) | BPE | multilingue | 100.000 aprox. | No garantizado | MIT |
| SentencePiece | BPE / unigram | multilingue | configurable | No garantizado | Apache-2.0 |
| Hugging Face Tokenizers | BPE / WordPiece / Unigram | multilingue | configurable | No garantizado | Apache-2.0 |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de compresion comparada ni de benchmarks publicados para QuatronTokenizer.

## Limitaciones y advertencias

- Componente muy reciente y con nula adopcion publica (0 descargas, 0 likes en el momento de la ficha), por lo que no existe validacion independiente de sus propiedades.
- No se han publicado metricas de compresion, velocidad ni comparativas cuantitativas frente a tokenizadores establecidos; las afirmaciones de la model card no estan verificadas externamente.
- La cobertura linguistica se limita a turco, ingles y codigo; no hay soporte declarado para otras lenguas, lo que lo hace inadecuado como tokenizador generalista multilingue.
- El ecosistema depende de una libreria propia (`quatron-tokenizer` / `quatron-core`); la integracion con frameworks como Transformers, vLLM o llama.cpp no esta documentada.
- Los 20 canales FiLM causales requieren que el modelo downstream se disene para consumirlos; un transformer estandar no los aprovechara sin adaptacion.
- No se documenta el corpus de entrenamiento del tokenizador ni posibles sesgos derivados de la composicion del mismo.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar `CITATION.cff` en el repositorio para condiciones de atribucion.
- Riesgo de mantenimiento: proyecto de un unico autor sin historial de versiones publicado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/muhamedsahin/QuatronTokenizer
- GitHub: https://github.com/muhamedsahin/Quatron_Tokenizer
- Playground WASM: https://muhamedsahin.github.io/Quatron_Tokenizer/
- PyPI: https://pypi.org/project/quatron-tokenizer/
- crates.io (`quatron-core`): https://crates.io/crates/quatron-core
- crates.io (`quatron-cli`): https://crates.io/crates/quatron-cli
- CITATION.cff: https://github.com/muhamedsahin/Quatron_Tokenizer/blob/main/CITATION.cff
