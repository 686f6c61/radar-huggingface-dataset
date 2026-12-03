# bde31/weight-noise-writers

## Resumen

Weight-noise writers es una colección de modelos derivados de Gemma 4 31B it (y otros modelos base) a los que se les ha inyectado ruido gaussiano con semilla en los pesos, de forma que cada copia se convierte en un "escritor" distinto. El objetivo es la investigación en estilometría y atribución de autoría: se generan poemas con cada variante y se analiza si las diferencias de estilo permiten identificar qué modelo (qué semilla de ruido) los escribió. Lo desarrolla el usuario bde31 y se publica bajo una licencia mixta (Apache 2.0 para la mayoría de archivos, EXAONE NC para la carpeta EXAONE).

El modelo principal de la ficha es la variante sobre Gemma 4 31B it en cuantización Q8_0 GGUF, con 33.063.614.784 parámetros totales y un repositorio de 862,5 GB que incluye múltiples carpetas y semillas. Los modelos están degradados deliberadamente: no son aptos para uso general, sino para experimentos controlados de perturbación de pesos y análisis forense de texto.

La relevancia actual reside en que ofrece un banco de pruebas reproducible (semillas, sigmas y hashes documentados) para estudiar cómo pequeñas perturbaciones en los pesos de un LLM se traducen en señales estilométricas detectables, un problema abierto en atribución de autoría y detección de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 31B it; no se detalla en la información disponible) |
| Parametros totales | 33.063.614.784 (variante principal sobre Gemma 4 31B it) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y BF16 en los modelos base; los archivos liberados son GGUF (Q8_0 en la mayoría de carpetas) |
| Idiomas soportados | no disponible (la model card menciona poemas en coreano entre las etiquetas, pero no se especifica el conjunto de idiomas soportados) |
| Licencia | Apache 2.0 para los archivos fuera de `EXAONE-4.5-33B/`; EXAONE AI Model License Agreement 1.2 - NC (solo investigación y educación, sin uso comercial) para `EXAONE-4.5-33B/` |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los modelos no se entrenan desde cero: son copias de modelos base (Gemma 4 31B it, Gemma 4 12B it, Qwen3.5-27B y EXAONE-4.5-33B) a las que se añade ruido gaussiano con semilla directamente sobre los pesos. En la carpeta `main15/` se parte de Gemma 4 31B it en Q8_0 GGUF (cuantización de Unsloth) y se generan seis variantes `K1.gguf` a `K6.gguf` con sigma 0,14 y semillas 910301 a 910306; además hay variantes con sigma 0,17 (`L4.gguf`, semilla 910304) y sigma 0,20 (`M3.gguf`, semilla 910303). El resto de carpetas replica el esquema K1–K6 con sigma 0,14 sobre otros modelos base.

El procedimiento, las semillas y los hashes SHA-256 están documentados en el repositorio de dataset `bde31/weight-noise-writers-poems` (archivos `models/`, `docs/02_noise.md` y `docs/03_released_models.md`). Existe además un preregistro (`PREREG_gemma-4-12b_sigma0.07.md`) para un nivel de ruido sigma 0,07 sobre Gemma 4 12B, subido antes de escribir ningún poema a ese nivel, cuyos modelos no se han publicado. No se detalla en la información disponible si hubo ajuste fino adicional, RLHF o DPO; la única modificación declarada es la inyección de ruido.

## Capacidades

- Generación de texto y poesía: es el uso previsto, con poemas generados por cada variante y recogidos en el dataset asociado.
- Estilometría y atribución de autoría: cada semilla produce un estilo distinguible, lo que permite estudiar la trazabilidad de textos generados.
- Perturbación controlada de pesos: banco de pruebas reproducible para investigación sobre robustez y degradación de LLMs.
- Ejecución con llama.cpp: los archivos GGUF se ejecutan como el modelo base.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante infraestructura de endpoints estándar.
- Capacidades multilingües: no disponible (la etiqueta `korean` sugiere poemas en coreano, pero no se documenta el alcance multilingüe).
- Tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en atribución de autoría: comparar los poemas de K1–K6 y entrenar clasificadores estilométricos que identifiquen la semilla de ruido, evaluando hasta qué punto el estilo es una huella del modelo.
- Estudio de perturbación de pesos: medir cómo sigma 0,14, 0,17 y 0,20 afectan a la coherencia y al estilo, usando las variantes `L4` y `M3` como puntos de comparación dentro de `main15/`.
- Detección de texto generado por LLM: usar el corpus de poemas como conjunto etiquetado para evaluar detectores y estudiar falsos positivos entre variantes del mismo modelo base.
- Reproducibilidad metodológica: replicar el experimento con otras semillas siguiendo el preregistro y los hashes documentados, para validar resultados de estilometría.
- Análisis forense de modelos: estudiar si dos copias degradadas del mismo modelo base conservan rastros comunes que permitan rastrear su origen (Gemma 4 31B it, Qwen3.5-27B, EXAONE-4.5-33B).
- Docencia y formación en evaluación de LLM: emplear variantes deliberadamente degradadas para ilustrar límites de coherencia y sesgos de evaluación sin exponer modelos de producción.
- Comparación entre familias de modelos base: al replicar el esquema K1–K6 sobre cuatro modelos base distintos, permite analizar si la huella estilométrica depende de la arquitectura o del ruido aplicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para la variante principal de 33,06 mil millones de parámetros en Q8_0 GGUF, se requiere del orden de 33–36 GB solo para los pesos, más overhead de contexto; el tamaño exacto por archivo no se detalla en la información disponible.
- GPU recomendadas: A100 80 GB o H100 para servir la variante de 31B con contexto amplio; en GPUs de 48 GB (A6000, L40S) cabe en Q8_0 con contexto moderado.
- GPU de consumo: una RTX 4090 (24 GB) no permite cargar la variante de 31B en Q8_0; haría falta cuantización menor (no publicada en esta información) o descarga parcial a CPU.
- Despliegue: llama.cpp es el runtime indicado por el autor; también es compatible con endpoints estándar según las etiquetas. vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| weight-noise-writers (main15, sobre Gemma 4 31B it) | 33,06 B | no disponible | GGUF Q8_0 | Apache 2.0 (fuera de EXAONE) | Investigación en estilometría |
| Gemma 4 31B it (modelo base) | 31 B (aprox., según nombre) | no disponible | safetensors, GGUF | licencia de Google (no detallada aquí) | Uso general |
| Qwen3.5-27B (modelo base de otra carpeta) | 27 B (aprox., según nombre) | no disponible | GGUF Q8_0 | Apache 2.0 (según la model card) | Uso general |
| EXAONE-4.5-33B (modelo base de otra carpeta) | 33 B (aprox., según nombre) | no disponible | GGUF Q8_0 | EXAONE AI Model License 1.2 - NC | Investigación y educación, sin uso comercial |

La comparación directa de rendimiento no es posible porque no hay benchmarks publicados para estas variantes; además, están degradadas a propósito, por lo que no son alternativas funcionales a los modelos base.

## Limitaciones y advertencias

- Los modelos están degradados deliberadamente mediante ruido en los pesos; no deben usarse en producción ni como sustitutos de los modelos base.
- Riesgo elevado de incoherencia y alucinación por la perturbación aplicada, especialmente en las variantes con sigma 0,17 y 0,20.
- La carpeta `EXAONE-4.5-33B/` está bajo licencia NC: solo investigación y educación, prohibido el uso comercial.
- Los archivos fuera de esa carpeta heredan la licencia Apache 2.0 de sus modelos base, pero la model card advierte de que los nombres de los modelos base solo indican el origen de los pesos.
- El repositorio ocupa 862,5 GB; conviene descargar solo las carpetas necesarias.
- No se documentan idiomas soportados, longitud de contexto ni sesgos específicos; la evaluación debe hacerse empíricamente.
- El preregistro de sigma 0,07 sobre Gemma 4 12B corresponde a modelos no publicados; no deben confundirse con los archivos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bde31/weight-noise-writers
- Dataset de poemas y documentación: https://huggingface.co/datasets/bde31/weight-noise-writers-poems
- Licencia EXAONE (copia en el repositorio): `EXAONE-4.5-33B/LICENSE`
- Preregistro sigma 0,07: `PREREG_gemma-4-12b_sigma0.07.md` (raíz del repositorio)
- Documentación del procedimiento: `docs/02_noise.md` y `docs/03_released_models.md` del repositorio de dataset
- Cita: `CITATION.cff` del repositorio de dataset
