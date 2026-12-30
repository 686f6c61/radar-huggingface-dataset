# alberto-jant/Sparse-Subloops-16

## Resumen

Sparse Subloops 16 es un modelo de lenguaje de investigación desarrollado por alberto-jant, publicado en Hugging Face con el identificador `alberto-jant/Sparse-Subloops-16`. Se trata de un modelo base sin ajuste para instrucciones, orientado a experimentación en arquitecturas Mixture-of-Experts (MoE) sobre lenguas iberorromances: castellano, catalán, gallego y euskera. Su interés radica en una variante MoE con enrutamiento top-1 sin descarte de tokens, routers independientes por bloque central y reutilización de expertos entre pasadas.

La arquitectura emplea dos capas de entrada ABABCDCD y dos de salida, ancho 640, diez cabezas de atención y FFN ReLU² de 2816, con un banco de 16 expertos de ancho 512 por cada letra central. El modelo tiene 109.305.584 parámetros físicos y 93.579.944 ejecutados en la variante `sub`. La longitud de contexto es de 1000 tokens, tanto en entrenamiento como en evaluación.

El entrenamiento se realizó sobre las primeras 500.000 filas de la revisión oficial del dataset `rubenfb23/parametro-golfo-train`, sin repeticiones, con un presupuesto estimado de 2,84433 × 10¹⁷ FLOPs. Se publica como modelo de investigación con código personalizado (`trust_remote_code`), por lo que su uso requiere revisar `modeling_cauce.py` antes de ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Mixture-of-Experts, diseño ABABCDCD (dos capas de entrada, dos centrales con expertos, dos de salida) |
| Parametros totales | 109.305.584 fisicos |
| Parametros activos | 93.579.944 ejecutados en variante `sub` |
| Longitud de contexto | 1000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | no disponible (el código deriva de Cauce Léxico y Cauce Subloops bajo Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño transformer con dos capas de entrada (patrón ABAB), dos capas centrales con Mixture-of-Experts (patrón CDCD) y dos capas de salida. El ancho es de 640, con diez cabezas de atención y FFN ReLU² de 2816. Cada letra central añade un banco de 16 expertos de ancho 512. La ruta MoE es top-1: selecciona un experto por token sin descartar tokens y escala su contribución por la probabilidad softmax correspondiente. La función de pérdida añade 0,01 veces el balance de carga medio sobre las ocho llamadas. Los recuentos del microlote no intervienen en los logits y los expertos se reutilizan entre pasadas.

El optimizador es una variante de NorMuon con segundo momento por fila, beta 0,95 y reescalado de Frobenius, combinado con AdamW para routers y parámetros auxiliares. El entrenamiento leyó en orden las primeras 500.000 filas de la revisión oficial del dataset sin repeticiones, con contexto de 1000 tokens. En una NVIDIA L4 consumió 6,425 horas de GPU a 21.618 tokens/s con 6,634 GB de memoria asignada. No se especifica si hubo RLHF, DPO u otro ajuste posterior; el autor indica explícitamente que se trata de un modelo base sin ajuste para instrucciones.

## Capacidades

- Generación de texto en castellano, catalán, gallego y euskera.
- Modelado de lenguaje autoregresivo con contexto de 1000 tokens.
- Enrutamiento MoE top-1 con expertos reutilizados entre pasadas.
- No dispone de ajuste para instrucciones, por lo que no está optimizado para diálogo ni seguimiento de órdenes.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a las cuatro lenguas iberorromances indicadas.

## Casos de uso

- Experimentación en arquitecturas MoE: el modelo sirve como referencia reproducible para estudiar enrutamiento top-1 sin descarte de tokens y comparar variantes `sub`, `shared` y `block` sobre el mismo dataset.
- Evaluación de modelos base en lenguas minorizadas: permite medir perplejidad y BPB en catalán, gallego y euskera con un modelo de tamaño reducido (109 M de parámetros físicos) entrenado explícitamente sobre esas lenguas.
- Investigación sobre optimizadores: la variante de NorMuon con segundo momento por fila y reescalado de Frobenius puede reproducirse y compararse frente a AdamW en un entorno de 6,6 GB de memoria en una NVIDIA L4.
- Reproducción de pipelines de entrenamiento: el desglose de tokens (50 M a 500 M), FLOPs y configuración del microlote permite replicar curvas de escalado de BPB.
- Fine-tuning posterior como base de investigación: al ser un modelo base sin ajuste para instrucciones, es adecuado como punto de partida para SFT o DPO en las cuatro lenguas soportadas.
- Análisis de balanceo de carga en MoE: la pérdida con 0,01 veces el balance de carga medio sobre ocho llamadas permite estudiar el efecto de la regularización de carga sin descartar tokens.

## Benchmarks y rendimiento

El autor publica únicamente métricas de BPB ponderado (v1.2, semilla 101, prefijo EOS 1, ventana de 1000 tokens) sobre pesos EMA, comparando con Cauce Subloops (#128):

| Tokens | Cauce Subloops (#128) | Sparse Subloops 16 |
|---|---:|---:|
| 50 M | 1,269871 | 1,261115 |
| 125 M | 1,181401 | 1,170582 |
| 250 M | 1,137121 | 1,124019 |
| 375 M | 1,098484 | 1,083861 |
| 500 M | 1,052098 | 1,036643 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 109.305.584 parámetros físicos en pesos de 32 bits serían aproximadamente 437 MB, y en 16 bits unos 219 MB; en el repositorio el tamaño total es de 2,2 GB, lo que incluye el checkpoint `ck_100` completo.
- GPU recomendadas: el autor reporta entrenamiento en una NVIDIA L4 (6,634 GB de memoria asignada), por lo que la inferencia cabe en GPUs de gama media.
- Cabe en GPU de consumo: sí, dado el tamaño de parámetros; no se especifican modelos concretos validados.
- Opciones de despliegue: el autor indica carga con `AutoModelForCausalLM.from_pretrained("./ck_100", trust_remote_code=True)` y Transformers 4.57.6. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato GGUF no está listado.
- Latencia y throughput: no se reporta throughput de inferencia. En entrenamiento se midieron 21.618 tokens/s en una NVIDIA L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Sparse Subloops 16 | 109.305.584 (93.579.944 activos en `sub`) | 1000 | es, ca, gl, eu | no disponible | BPB 1,036643 a 500 M tokens |
| Cauce Subloops (#128) | no disponible | 1000 (evaluacion) | no disponible | Apache-2.0 (codigo base) | BPB 1,052098 a 500 M tokens |
| Cauce Léxico | no disponible | no disponible | no disponible | Apache-2.0 (codigo base) | no disponible |

No se dispone de datos de otros modelos comparables de tamaño y lengua similares en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste para instrucciones: no debe esperarse seguimiento fiable de órdenes ni formato conversacional.
- Ventana de contexto muy reducida (1000 tokens), lo que limita tareas que requieran documentos largos o conversaciones multi-turno extensas.
- No hay evaluación estándar publicada (MMLU, HumanEval, GSM8K): solo se reporta BPB, y no se puede extrapolar capacidad de razonamiento o código.
- Licencia no explícita en la model card; el código se declara derivado de Cauce Léxico y Cauce Subloops bajo Apache-2.0, pero debe confirmarse la licencia del modelo antes de uso comercial.
- Requiere `trust_remote_code=True`; el autor recomienda revisar `modeling_cauce.py` antes de ejecutar código personalizado.
- Está pendiente la comparación con la variante `shared` para aislar el efecto de los routers independientes, por lo que la contribución de cada cambio no está completamente separada.
- Los costes de operaciones auxiliares en la estimación de FLOPs son aproximaciones según el propio autor.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: inherente a un modelo base de este tamaño sin evaluación específica; no cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/alberto-jant/Sparse-Subloops-16
- Implementación y pruebas (commit del repositorio): https://github.com/alberto-guilabert/parametro-golfo/commit/6bef966f428775d350239cab2aa8f5a44c6ce6a6
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Referencia a PR 48 (documentación de la estimación extendida): no disponible como enlace directo
