# Asadullah1569/bytelm-local64-350m

## Resumen

bytelm-local64-350m es un modelo de lenguaje experimental de tipo byte-level sin tokenizador (tokenizer-free) desarrollado por Asadullah Maliyawala y Andrej Lisal. Emplea la arquitectura ContinuousPool4LM, con 350 millones de parametros, y procesa el texto como bytes crudos agrupados en parches de 4 bytes, seguidos de un decodificador local deslizante de 64 bytes (de ahi "local64").

El modelo se entrena sobre 10^10 bytes (10.000 millones) de texto en bruto procedente de FineWeb-Edu (~85 %), codeparrot-clean (~10 %) y OpenWebMath (~5 %), con contextos de 2.048 bytes. Su relevancia radica en que representa una comparacion controlada, a igualdad de datos y parametros, entre modelos byte-level y modelos basados en BPE, publicada en arXiv:2611.31790.

El checkpoint esta empaquetado en un unico archivo PyTorch (`matched350m_local64.pt`) bajo licencia Apache-2.0, con el codigo de entrenamiento y evaluacion disponible en GitHub y un dataset de validacion publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ContinuousPool4LM (transformer byte-level con parches de 4 bytes y decodificador local de 64 bytes) |
| Parametros totales | ~350M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 bytes |
| Tipos de cuantizacion | no disponible en la model card (checkpoint en precision original PyTorch; el formato GGUF o cuantizaciones INT8/INT4 no estan publicados) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (checkpoint y codigo); los datos de entrenamiento mantienen sus licencias de origen |
| Formato de pesos | PyTorch (`matched350m_local64.pt`); el autor advierte de no re-guardar el checkpoint |

Dimensiones arquitectonicas: anchura 1024, profundidad 26 capas, 16 cabezas de atencion, patch de 4 bytes y ventana local de 64 bytes.

## Arquitectura y entrenamiento

ContinuousPool4LM es un transformer byte-level sin tokenizador. La entrada se agrupa en parches de 4 bytes (equivalente a una "tokenizacion" fija por bloques) que se procesan como unidades, mientras que un decodificador local deslizante de 64 bytes gestiona el contexto inmediato a nivel de byte. La anchura es de 1024, con 26 capas y 16 cabezas de atencion, totalizando aproximadamente 350 millones de parametros, entrenados con contextos de 2.048 bytes.

Los datos de entrenamiento suman 10^10 bytes brutos: aproximadamente 85 % de FineWeb-Edu (ODC-By 1.0 y terminos de Common Crawl), 10 % de codeparrot-clean (licencias permisivas por archivo) y 5 % de OpenWebMath (ODC-By 1.0 y terminos de Common Crawl). La model card no menciona fases de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base de generacion de texto. El paper asociado (arXiv:2611.31790) describe una comparacion "matched-twin" a 350M contra un gemelo BPE de 8k tokens entrenado con datos equivalentes.

## Capacidades

- Generacion de texto a nivel de byte sin dependencia de un tokenizador BPE.
- Modelado de lenguaje en ingles sobre datos web, codigo y matematicas (FineWeb-Edu, codeparrot-clean, OpenWebMath).
- Procesamiento de codigo (10 % del corpus proviene de codeparrot-clean), con contextos de codigo que promedio rondan los 900 bytes.
- Procesamiento de contenido matematico (5 % de OpenWebMath).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingue: la model card indica unicamente ingles.

## Casos de uso

- Investigacion academica en modelado de lenguaje byte-level: sirve como punto de comparacion controlado frente al gemelo BPE (`bytelm-bpe8k-350m-baseline`) para medir el efecto de eliminar el tokenizador a igualdad de datos y parametros.
- Experimentos de reproducibilidad: el repositorio incluye scripts (`release_d7_hash_check.py`, `release_d6_matched_span.py`) y hashes SHA-256 para verificar pesos y reproducir la Tabla 3 del paper (BPB overall 0.9634 vs 0.9155).
- Preentrenamiento y fine-tuning desde cero en entornos de investigacion: al tener 350M de parametros y licencia Apache-2.0, puede ser base para experimentos academicos de arquitectura con bajo coste de computo.
- Evaluacion de BPB en dominios especificos: la ventana de 2.048 bytes permite medir bits per byte en texto web, codigo y matematicas mediante el dataset de validacion `bytelm-local64-val`.
- Prototipos de text generation sobre texto en ingles sin gestion de vocabulario: util en entornos donde evitar el tokenizador simplifica el pipeline (por ejemplo, preprocesado de texto con caracteres raros o binarios en investigacion).
- Estudio de arquitecturas hibridas patch+local-decoder: el modelo documenta una variante concreta (patch de 4 bytes con decodificador local de 64 bytes) que puede servir de inspiracion o linea base en trabajos sobre representaciones subword fijas.

## Benchmarks y rendimiento

La informacion disponible solo reporta BPB (bits per byte) bajo el protocolo matched-span, comparando el modelo con el gemelo BPE de 8k tokens:

| Metrica | bytelm-local64-350m | bytelm-bpe8k-350m-baseline |
|---|---|---|
| BPB overall (matched-span) | 0.9634 | 0.9155 |
| Brecha relativa overall | -5.2 % (local64 es peor) | referencia |

La model card indica que el gemelo BPE tiene BPB inferior en todos los dominios bajo este protocolo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni HellaSwag (este ultimo se describe como "near chance" e inutil a este tamano).

## Requisitos de hardware

- VRAM estimada en precision original (fp32): aproximadamente 1,4 GB para los 350M de parametros; no se han publicado cuantizaciones del checkpoint.
- Inferencia en fp32 con batch 1 cabe en cualquier GPU consumer con mas de 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090).
- GPU recomendadas para entrenamiento o evaluacion: no se especifican en la model card; para fine-tuning a este tamano es razonable una RTX 4090 (24 GB) o superior.
- Opciones de despliegue: PyTorch nativo (la libreria declarada es pytorch). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizador | BPB (matched-span) | Licencia |
|---|---|---|---|---|---|
| bytelm-local64-350m | ~350M | 2048 bytes | Ninguno (bytes, patch 4) | 0.9634 | Apache-2.0 |
| bytelm-bpe8k-350m-baseline | ~350M | no disponible | BPE 8k | 0.9155 | Apache-2.0 |
| Otros modelos byte-level / BPE de 350M | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el gemelo BPE del mismo autor y mismo presupuesto de datos; en la comparacion matched-span el BPE obtiene ~5,2 % mejor BPB en agregado.

## Limitaciones y advertencias

- Bajo el protocolo matched-span, el gemelo BPE tiene BPB inferior en todos los dominios (brecha relativa overall de aproximadamente -5,2 %).
- Los resultados provienen de una unica semilla a 350M; no hay estimacion de varianza entre ejecuciones.
- HellaSwag esta cerca del azar y no es informativo a este tamano.
- El modelo fue entrenado con contextos de 2048 bytes; los contextos de codigo en la evaluacion promedio rondan los 900 bytes, por lo que el rendimiento en secuencias mas largas no esta validado.
- Solo ingles: no hay soporte documentado de otros idiomas.
- Es un modelo base sin RLHF ni instrucciones: no cabe esperar comportamiento de asistente ni seguimiento de instrucciones.
- Riesgo de alucinacion no evaluado; al ser un LM base entrenado sobre web, codigo y matematicas, es esperable.
- Restricciones de licencia: el checkpoint y el codigo son Apache-2.0, pero los datos de entrenamiento conservan sus licencias originales (FineWeb-Edu y OpenWebMath bajo ODC-By 1.0 y terminos de Common Crawl; codeparrot-clean con licencias permisivas por archivo); revisar `NOTICE` antes de un uso comercial.
- La model card advierte de no re-guardar el checkpoint (`matched350m_local64.pt`), ya que los hashes SHA-256 publicados dependen del archivo exacto.

## Enlaces

- Hugging Face: https://huggingface.co/Asadullah1569/bytelm-local64-350m
- Codigo: https://github.com/AsadullahMaliyawala/bytelm-local64
- Paper (arXiv): https://arxiv.org/abs/2611.31790
- Baseline BPE gemelo: https://huggingface.co/Asadullah1569/bytelm-bpe8k-350m-baseline
- Dataset de validacion: https://huggingface.co/datasets/Asadullah1569/bytelm-local64-val
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
