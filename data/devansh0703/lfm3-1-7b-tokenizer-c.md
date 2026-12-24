# devansh0703/LFM3-1.7B-tokenizer-c

## Resumen

LFM3-1.7B-tokenizer-c es una reimplementación en C11 con optimizaciones AVX2 del tokenizador BPE del modelo LFM3-1.7B. Lo desarrolla el usuario devansh0703 y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es una pieza de infraestructura de tokenización, verificada token a token frente a la implementación de referencia de Hugging Face `tokenizers` (Rust) y `transformers` (fast).

El problema que resuelve es el coste de la tokenización en pipelines de inferencia y preprocesado. La implementación nativa en C alcanza 74,8 MB/s de media ponderada sobre 24 corpus de tokbench frente a 3,91 MB/s de la implementación Rust equivalente, un factor de 19,1x en el mismo hardware (Intel i7-13620H, gcc 16.2, `-O3 -mavx2 -march=native`). En corpus concretos las cifras son 202,2 MB/s en inglés (24,7x) y 65,2 MB/s en código (10,9x).

El repositorio tiene 3,5 GB e incluye las tablas generadas `build/data.bin`, el `tokenizer.json` original y la librería `lfm-tok`. El modelo asociado (LFM3 de 1,7B) no se distribuye aquí y sus especificaciones no están disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE en C11 con tablas generadas y kernels AVX2 (no es un modelo neuronal) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (tag `en` en la model card); CJK soportado con menor rendimiento (6,6-11,8x de speedup) |
| Licencia | MIT |
| Formato de pesos | `build/data.bin` (tablas generadas) y `tokenizer.json` (configuracion BPE de referencia) |

## Arquitectura y entrenamiento

No es un modelo entrenado sino un tokenizador BPE derivado del `tokenizer.json` de LFM3-1.7B. La implementación reproduce exactamente el pipeline de la referencia: pre-tokenización, aplicación de reglas BPE y gestión de los 140 tokens añadidos. Las tablas del vocabulario y de fusiones se precompilan a un fichero binario (`build/data.bin`) mediante `make data LFM_MODEL=hf_data/tokenizer.json`, eliminando el coste de carga y de construcción de estructuras en tiempo de ejecución.

La innovación técnica es el uso de rutinas AVX2 para acelerar la búsqueda de fusiones y el matching de tokens añadidos, junto con una implementación determinista del Aho-Corasick de los added tokens. La referencia `tokenizers` es no determinista para los tokens añadidos `' thinking'` y `''` entre procesos, porque el desempate del Aho-Corasick depende del orden de un HashMap; esta implementación coincide de forma determinista en los 140 tokens añadidos.

## Capacidades

- Codificación y decodificación BPE compatible token a token con `tokenizers` (Rust) y `transformers` (fast).
- Pre-tokenización equivalente pieza a pieza a la referencia.
- Roundtrip encode-decode con identidad exacta.
- Manejo determinista de los 140 tokens añadidos, incluidos los tokens de plantilla de chat.
- Kernel de búsqueda de fusiones y matching acelerado con AVX2.
- Herramienta de línea de comandos `lfm-tok` (`encode`, `bench`) y librería `lfm-tok` reutilizable desde C.
- Verificación automatizada mediante 83.001 casos diferenciales y hash SHA-256 de la secuencia completa de IDs fijado en `tests/crosscheck.py`.

## Casos de uso

- **Inferencia de baja latencia con LFM3-1.7B**: sustituir el tokenizador de Python/Rust por `lfm-tok` en el servidor de inferencia reduce el tiempo de preprocesado, relevante en escenarios de generación corta y alto QPS donde la tokenización puede dominar el presupuesto de latencia por petición.
- **Preprocesado masivo de corpus**: con 74,8 MB/s de media ponderada, un corpus de 100 GB se procesa en torno a 1300 segundos en un solo núcleo, frente a más de 7 horas con la implementación Rust de referencia.
- **Sistemas embebidos y contenedores mínimos**: al no depender de Python ni de la librería `tokenizers` de Rust, se elimina la cadena de dependencias y el binario puede incluirse en imágenes Docker muy reducidas o en dispositivos con poca memoria.
- **Alineación de proyectos con verificación estricta**: el hash SHA-256 fijado de la secuencia de IDs y los 83.001 casos diferenciales permiten integrar la tokenización en pipelines regulados o de evaluación donde la reproducibilidad exacta entre entornos es un requisito.
- **Cuantificación del ahorro en pipeline de entrenamiento**: el binario `lfm-tok bench` sobre corpus de tokbench permite comparar directamente la implementación C frente a Rust con el mismo harness y decidir si el cambio compensa en cada caso.
- **Reproducción determinista en entornos paralelos**: frente a la no determinismo de la referencia para dos tokens añadidos, esta implementación produce siempre la misma secuencia, lo que evita discrepancias entre procesos a la hora de validar resultados.

## Benchmarks y rendimiento

Los datos publicados corresponden a la comparación del núcleo C frente al núcleo Rust de `tokenizers`, ejecutado en Intel i7-13620H con gcc 16.2 y los flags `-O3 -mavx2 -march=native`.

| Corpus | Rust core | C core | Speedup |
|---|---|---|---|
| corpus_english (35 KB) | 8,2 MB/s (553 ns/tok) | 202,2 MB/s (22,5 ns/tok) | 24,7x |
| corpus_code (33 KB) | 6,0 MB/s (486 ns/tok) | 65,2 MB/s (45,1 ns/tok) | 10,9x |
| corpus_mixed (92 KB) | 6,1 MB/s (580 ns/tok) | 122,7 MB/s (28,8 ns/tok) | 20,1x |
| corpus_1mb (1,1 MB) | 6,3 MB/s (563 ns/tok) | 128,8 MB/s (27,4 ns/tok) | 20,4x |
| Total ponderado (24 corpus, 400 KB cada uno) | 3,91 MB/s | 74,8 MB/s | 19,1x |

Por familia de contenido, los peores resultados aparecen en escrituras CJK (6,6-11,8x) y los mejores en inglés, plantillas de chat y matemáticas (40-46x).

## Requisitos de hardware

- CPU x86-64 con AVX2 recomendada por los kernels de la implementación; no se ha publicado un benchmark equivalente para ARM u otras arquitecturas.
- No requiere GPU: todo el cómputo es en CPU.
- Memoria: el repositorio ocupa 3,5 GB, pero el fichero de tablas `build/data.bin` y el consumo en ejecución no tienen cifras publicadas; el benchmark se ejecutó en un portátil con i7-13620H.
- Despliegue: compilación directa con `make data` y `make`, invocación nativa `./build/lfm-tok`, o enlace de la librería `lfm-tok` en aplicaciones C. No hay integraciones con vLLM, llama.cpp, Ollama o TGI publicadas.
- Latencia y rendimiento medidos: 22,5 ns/token en inglés, 27,4 ns/token en corpus de 1,1 MB y 45,1 ns/token en código.

## Comparativa con modelos similares

| Aspecto | LFM3-1.7B-tokenizer-c | Tokenizers (Hugging Face, Rust) | Transformers (fast, Python) |
|---|---|---|---|
| Tipo | Tokenizador nativo C + AVX2 | Biblioteca de tokenización Rust | Biblioteca de tokenización Python sobre Rust |
| Rendimiento (mismo hardware, tokbench) | 74,8 MB/s | 3,91 MB/s | No medido en tokbench |
| Equivalencia token a token | Verificada (83.001 casos) | Referencia | Referencia (fast) |
| Determinismo en added tokens | Determinista (140 tokens) | No determinista para dos tokens añadidos | No disponible |
| Dependencias | Ninguna más allá de C11 y AVX2 | Crate `tokenizers` | Python y librería Rust subyacente |
| Licencia | MIT | Apache 2.0 (según la distribución de la librería) | Apache 2.0 (según la distribución de la librería) |
| Disponibilidad | Repo Hugging Face y GitHub | Paquete estándar | Paquete estándar |

## Limitaciones y advertencias

- Reimplementación específica del vocabulario y de las fusiones de LFM3-1.7B; no sirve como tokenizador genérico para otros modelos sin regenerar las tablas con su `tokenizer.json`.
- Requiere CPU con soporte AVX2 para las rutinas optimizadas; en CPUs anteriores el comportamiento no está documentado.
- El rendimiento relativo cae en CJK (6,6-11,8x frente a 40-46x en inglés, plantillas y matemáticas), por lo que en cargas mayoritariamente CJK el margen práctico puede ser menor.
- La model card registra explícitamente una discrepancia de la referencia con los added tokens `' thinking'` y `''`; si un pipeline compara salidas entre ambas implementaciones para esos tokens, aparecerán diferencias atribuibles a la referencia y no al port.
- El repo tiene 3,5 GB y el despliegue necesita descargar el `tokenizer.json` del modelo LFM3 original, que no está incluido.
- No se publican cifras de latencia o throughput para escenarios multihilo ni de recursos de memoria en ejecución.
- La licencia MIT aplica al código del port; la redacción de este ficha no detecta restricciones comerciales adicionales, pero no se dispone de un análisis jurídico formal.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/devansh0703/LFM3-1.7B-tokenizer-c
- Codigo fuente en GitHub: https://github.com/devansh0703/lfm3-tokenizer-c
- Resultados completos de tokbench: https://github.com/devansh0703/lfm3-tokenizer-c/blob/main/bench/tokbench_results.txt
