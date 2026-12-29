# hypermnesic/Qwen2.5-1.5B-TS2

## Resumen

Qwen2.5-1.5B-TS2 es un checkpoint derivado de Qwen/Qwen2.5-1.5B publicado por hypermnesic el 23 de diciembre de 2026. Su interes no esta en ser un modelo nuevo, sino en la tecnica con la que se ha obtenido: Toposynthesis (TS²), un metodo de poda estructurada guiada por uso que elimina fisicamente el 30 % de las unidades MLP de cada capa (6.272 de 8.960 unidades conservadas en las 28 capas), sin mascara dispersa en inferencia. El resultado es un safetensors autonomo de 2.293,8 MB en disco (2,4 GB de repositorio) que puede cuantizarse a posteriori con INT8, INT4 o GGUF.

La propuesta relevante es practica: reducir huella de memoria manteniendo la estructura densa del transformer, de modo que el modelo sigue siendo compatible con los flujos habituales de transformers y text-generation-inference. El coste medido es una perdida de calidad apreciable frente al checkpoint base, documentada por el autor tanto en perdida de validacion como en tareas de razonamiento zero-shot. El modelo esta orientado a despliegue local-first, con etiquetas que declaran frances e ingles como idiomas, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con MLP podado fisicamente (TS², 30 % de unidades MLP eliminadas) |
| Parametros totales | 1.196.897.792 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con cuantizacion post-hoc INT8, INT4 y GGUF |
| Idiomas soportados | Frances, ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B y aplica Toposynthesis (TS²), una poda estructurada de anchura guiada por uso con compactacion fisica directa de los tensores MLP. En las 28 capas del modelo se conservan 6.272 de las 8.960 unidades MLP originales, es decir, se elimina el 30 %. Al no mantenerse ninguna mascara dispersa en tiempo de inferencia, el checkpoint resultante es un safetensors autonomo de 2.293,8 MB, con un pico de VRAM asignada de 2,30 GB en BF16 midiendo 512 tokens de prompt mas 128 generados.

La model card no documenta un proceso de reentrenamiento ni de ajuste posterior al podado: se trata de extraccion de pesos compactados a partir del checkpoint base. El autor indica que extender el enfoque a arquitecturas distintas es objeto de trabajo interno dedicado, y describe TS2 como una herramienta de adaptacion local y reduccion de huella que se situa junto a RAG y QLoRA, antes de una cuantizacion opcional.

## Capacidades

- Generacion de texto conversacional, la tarea declarada en el pipeline text-generation.
- Razonamiento zero-shot, evaluado en arc_challenge, hellaswag y winogrande (con degradacion respecto al modelo base).
- Poda estructurada combinable con cuantizacion post-hoc INT8, INT4 y GGUF para reducir aun mas la huella.
- Despliegue compatible con transformers y text-generation-inference (etiqueta endpoints_compatible).
- Trabajo en local y entornos con presupuesto de memoria reducido (etiqueta local-first).
- Idiomas: frances e ingles segun la model card; el campo de idiomas del Hub figura como no disponible.
- No se declara soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia local en equipos modestos: al ocupar alrededor de 2,3 GB de VRAM en BF16 y poder cuantizarse a INT4 o GGUF, el modelo cabe en GPU de consumo y en CPU con llama.cpp, lo que permite prototipar asistentes textuales sin servidor.
- Validacion de tecnicas de compresion: como caso de estudio reproducible de poda estructurada, sirve para medir el compromiso entre huella de memoria y calidad (3,7671 de NLL frente a 3,0790 del modelo completo en el conjunto held-out del autor).
- Investigacion sobre perdida por podado: comparar TS² frente a poda por magnitud, que en la misma prueba arroja una NLL de 11,2635, para disenar mejores criterios de seleccion de unidades.
- Pipeline de adaptacion local: situar TS2 antes de un ajuste QLoRA o de una cuantizacion GGUF en flujos que combinan reduccion de huella con RAG, tal como propone el autor.
- Generacion conversacional en frances e ingles: util para asistentes de texto breves, resumenes o chat en entornos donde no hay acceso a GPU de datacenter.
- Evaluacion comparativa interna: emplear el checkpoint como referencia degradada frente a Qwen2.5-1.5B en pruebas de regresion de calidad antes de adoptar una politica de compresion en produccion.

## Benchmarks y rendimiento

Perdida de validacion en presupuesto igual (30 % de unidades MLP eliminadas, conjunto held-out):

| Variante | NLL de referencia completa | NLL con poda por magnitud | NLL con TS² | Tamano exportado | Pico de VRAM asignada |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-1.5B-TS2 | 3,0790 | 11,2635 | 3,7671 | 2.293,8 MB | 2,30 GB |

Subconjunto de razonamiento zero-shot (lm-eval, BF16, 200 elementos por tarea, sin ajuste posterior):

| Tarea (0-shot, n=200) | Metrica | Qwen/Qwen2.5-1.5B | Qwen2.5-1.5B-TS2 |
|---|---:|---:|---:|
| arc_challenge | acc_norm | 0,430 (±0,0351) | 0,315 (±0,0329) |
| hellaswag | acc_norm | 0,625 (±0,0343) | 0,485 (±0,0354) |
| winogrande | acc | 0,650 (±0,0338) | 0,555 (±0,0352) |

Evaluado con lm-eval (seed=0, use_kernels=False, batch_size=16 en cuda:0). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: pico de 2,30 GB asignada con 512 tokens de prompt y 128 generados; el checkpoint en disco pesa 2.293,8 MB.
- VRAM tras cuantizacion: los pesos BF16 venian de un modelo de 1,2 B parametros; INT8 e INT4 reducen la huella de forma proporcional segun el esquema aplicado, aunque el autor no publica cifras concretas de VRAM por cuantizacion.
- Cabe en GPU de consumo: con 2,30 GB de pico en BF16 es viable en tarjetas de 4 GB o superiores, como GTX 1650 de 4 GB, RTX 3050, RTX 3060 o cualquier RTX 40/50 con 8 GB o mas.
- GPU de datacenter: no son necesarias; A100, H100 o L40S quedan sobredimensionadas para un modelo de este tamano.
- Despliegue: transformers y text-generation-inference estan declarados; llama.cpp, Ollama y vLLM son opciones compatibles con la cuantizacion GGUF o con la arquitectura Qwen2, sin cifras de rendimiento publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen2.5-1.5B-TS2 | 1,20 B (MLP podado al 70 %) | No disponible | arc_challenge 0,315; hellaswag 0,485; winogrande 0,555 (n=200) | Apache 2.0 | Hugging Face, 232 descargas |
| Qwen/Qwen2.5-1.5B (base) | 1,54 B | No disponible | arc_challenge 0,430; hellaswag 0,625; winogrande 0,650 (n=200) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B con poda por magnitud | 1,20 B (misma tasa) | No disponible | NLL 11,2635 frente a 3,7671 de TS² | Apache 2.0 | Resultado experimental del autor |

No se dispone de datos de otros modelos comparables de 1,5 B publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad medible: la NLL pasa de 3,0790 a 3,7671 y la precision cae 11,5 puntos en arc_challenge, 14 en hellaswag y 9,5 en winogrande respecto al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el deterioro observado en razonamiento sugiere mayor probabilidad de respuestas incorrectas en tareas que exigen inferencia logica.
- Cobertura de idiomas limitada: la model card declara frances e ingles; no hay datos de rendimiento por idioma ni de espanol.
- Longitud de contexto: el autor no publica la ventana efectiva tras el podado, por lo que no hay garantia de que el comportamiento en contextos largos se mantenga igual que en el modelo base.
- El checkpoint es un experimento de evaluacion tecnica, no un modelo afinado para tareas de produccion concretas.
- Compatibilidad no garantizada con kernels optimizados especificos de Qwen2.5, dado que la anchura de las capas MLP ha cambiado; conviene validar la carga antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado modificado de Qwen2.5-1.5B conviene conservar los avisos de atribucion del modelo base.
- Comunidad practicamente nula: 0 likes y 232 descargas, sin historial de incidencias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen2.5-1.5B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Sitio del autor: https://hypermnesic.ai
