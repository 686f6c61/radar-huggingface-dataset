# bde31/weight-noise-writers

## Resumen

Weight-noise writers es una colección de modelos derivados del repositorio `bde31/weight-noise-writers`, publicada por el autor Siheon Lee (usuario bde31). No se trata de un modelo entrenado, sino de un conjunto de copias de modelos base de gran tamano a las que se ha inyectado ruido gaussiano con semilla en los pesos, de forma deliberada, para convertirlas en "escritores" distintos entre sí. El objetivo es la investigacion en estilometria (stylometry) y atribucion de autoria: cada perturbacion con una semilla distinta produce un estilo de escritura medible y atribuible, y el repositorio documenta el procedimiento y los poemas generados en un dataset asociado.

Los modelos estan degradados a proposito y el propio autor advierte que no son para uso general. El repositorio agrupa varias familias base: Gemma 4 31B it (carpeta `main15/`), Qwen3.5-27B, Gemma 4 12B it en Q8_0 y BF16, y EXAONE-4.5-33B. La mayoria de los ficheros son GGUF Q8_0, pensados para ejecutarse con llama.cpp como el modelo base. El parametro total reportado para el repositorio (33.063.614.784) corresponde a la variante de mayor tamano presente, EXAONE-4.5-33B.

El interes actual reside en que ofrece un banco de pruebas reproducible para estudiar como una perturbacion controlada de los pesos (nivel sigma 0.14, 0.17 y 0.20) altera el estilo de generacion sin cambiar la arquitectura, lo que resulta util para investigacion sobre huellas de autoria, deteccion de modelos y robustez frente a modificaciones de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de los modelos base: Gemma 4 31B it, Qwen3.5-27B, Gemma 4 12B it, EXAONE-4.5-33B) |
| Parametros totales | 33.063.614.784 (variante mayor, EXAONE-4.5-33B); el resto varia segun el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (mayoria de carpetas) y BF16 (`gemma-4-12b-bf16/`) |
| Idiomas soportados | no disponible (la model card menciona poemas en coreano en el dataset asociado) |
| Licencia | Apache 2.0 para los ficheros fuera de `EXAONE-4.5-33B/`; EXAONE AI Model License Agreement 1.2 - NC (solo investigacion y educacion, sin uso comercial) para `EXAONE-4.5-33B/` |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. Cada fichero es una copia de un modelo base a la que se le anade ruido gaussiano con semilla sobre los pesos. El nivel de ruido sigma es 0.14 para las series K1-K6 (seis semillas, de 910301 a 910306), y hay variantes con sigma 0.17 (L4) y 0.20 (M3) en la carpeta `main15/`. La model card documenta ademas un nivel sigma 0.07 para Gemma 4 12B, registrado en un pre-registro (`PREREG_gemma-4-12b_sigma0.07.md`) con fecha previa a la escritura de los poemas de ese nivel, aunque esos modelos no se han subido.

La innovacion tecnica no esta en la arquitectura, que es la del modelo base, sino en el metodo: la perturbacion controlada y reproducible de los pesos como mecanismo para inducir variacion estilistica medible. El repositorio incluye `SHA256SUMS` para verificar la integridad de los ficheros y remite al dataset `bde31/weight-noise-writers-poems` para el procedimiento completo, los registros y el codigo. Los ficheros estan pensados para ejecutarse con llama.cpp igual que el modelo base.

## Capacidades

- Generacion de texto y poesia, en particular poemas en coreano segun el dataset asociado.
- Estilometria y atribucion de autoria: cada semilla produce un estilo diferenciable.
- Investigacion sobre perturbacion de pesos y robustez de modelos.
- Ejecucion con llama.cpp en formato GGUF, compatible con el flujo del modelo base.
- Capacidades heredadas del modelo base (razonamiento, codigo, etc.), aunque degradadas por el ruido.
- Soporte de tool calling: no disponible de forma especifica; depende del modelo base y del ruido aplicado.
- Capacidades de agente y razonamiento multi-paso: no disponibles como caracteristica propia.

## Casos de uso

- Investigacion en estilometria: comparar los poemas generados por cada semilla (K1-K6) para medir hasta que punto el ruido en los pesos deja una huella de autoria identificable y estable.
- Atribucion de autoria y deteccion de modelos: usar las variantes como banco de pruebas para entrenar o validar clasificadores que distingan entre "escritores" con pesos casi identicos.
- Estudio de robustez frente a perturbaciones: evaluar como cambia la calidad y el estilo con sigma 0.14, 0.17 y 0.20 para caracterizar la sensibilidad de los modelos base.
- Reproducibilidad metodologica: replicar el procedimiento documentado en `docs/02_noise.md` y `docs/03_released_models.md` del dataset para generar nuevas variantes con otras semillas.
- Analisis forense de modelos: comprobar si tecnicas de deteccion de contenido generado sobreviven a modificaciones de pesos, usando los GGUF con llama.cpp.
- Docencia e investigacion educativa: la variante EXAONE, bajo licencia NC, sirve para practicas de analisis de texto generado sin fines comerciales.
- Comparacion entre familias base: contrastar el efecto del mismo ruido (mismas semillas) sobre Gemma 4 12B, Gemma 4 31B, Qwen3.5-27B y EXAONE-4.5-33B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni similares, y advierte que los modelos estan degradados a proposito, por lo que las metricas del modelo base no serian representativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 33B en Q8_0 requiere del orden de decenas de GB de memoria; el BF16 de 12B es aun mayor por peso. No se dispone de cifras oficiales en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para los tamanos de 27B-33B en Q8_0 se necesitarian GPU de clase profesional (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; depende de la variante. Las de 12B en Q8_0 podrian ser candidatas en GPU de consumo de gama alta, pero no se confirma en la informacion.
- Opciones de despliegue: llama.cpp, segun indica la model card ("Run them with llama.cpp as you would the base model"). Otras opciones (vLLM, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Weight-noise writers (este repositorio) | hasta 33B (segun variante) | no disponible | Apache 2.0 / EXAONE NC | GGUF en Hugging Face |
| Modelo base Gemma 4 31B it | 31B (aprox.) | no disponible | segun Google DeepMind | Hugging Face |
| Modelo base Qwen3.5-27B | 27B (aprox.) | no disponible | segun Qwen Team | Hugging Face |
| Modelo base EXAONE-4.5-33B | 33B (aprox.) | no disponible | EXAONE NC | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. La comparacion relevante no es de rendimiento sino de proposito: este repositorio es un banco de pruebas de perturbacion, no un modelo de produccion, por lo que no es directamente comparable con los modelos base en tareas generales.

## Limitaciones y advertencias

- Los modelos estan degradados a proposito; el autor indica explicitamente que no son para uso general.
- Riesgo de alucinacion y de generacion incoherente elevado por el ruido inyectado en los pesos.
- Sesgos: no documentados en la informacion disponible; heredados en parte de los modelos base.
- Limitaciones de contexto e idioma: no disponibles; el dataset asociado se centra en poemas en coreano.
- Restricciones de licencia: los ficheros de `EXAONE-4.5-33B/` estan bajo EXAONE AI Model License Agreement 1.2 - NC, solo para investigacion y educacion, sin uso comercial. El resto es Apache 2.0, pero hereda las condiciones de los modelos base.
- El repositorio es muy grande (862,5 GB) y contiene multiples variantes; conviene descargar solo la carpeta necesaria.
- La model card remite a un paper "under review" (Lee, 2026); los resultados no estan publicados de forma definitiva.
- No se han subido los modelos del nivel sigma 0.07 pese a estar pre-registrados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/bde31/weight-noise-writers
- Dataset de poemas y registros: https://huggingface.co/datasets/bde31/weight-noise-writers-poems
- Licencia (seccion del repositorio): https://huggingface.co/bde31/weight-noise-writers#licence
- Modelo base Gemma 4 31B it: https://huggingface.co/google/gemma-4-31B-it
- Citacion (CITATION.cff): https://huggingface.co/bde31/weight-noise-writers/blob/main/CITATION.cff
