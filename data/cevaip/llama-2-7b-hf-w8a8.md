# CevaIP/Llama-2-7b-hf-W8A8

## Resumen

CevaIP/Llama-2-7b-hf-W8A8 es una version cuantizada en INT8 (pesos y activaciones, W8A8) del modelo meta-llama/Llama-2-7b-hf, publicada por CEVA (CevaIP) mediante su flujo CEVA LiteML y GenAI Model Factory 0.19.1. El checkpoint se ha generado combinando rotacion y GPTQ con calibracion sobre un 10 % del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens, y esta pensado como entrada para el flujo NeuPro-M de CEVA: exportacion a grafos QDQ ONNX y compilacion posterior con el compilador de grafos de la compania.

El modelo mantiene la arquitectura y el tamano del Llama-2-7b original (6.738.415.680 parametros, transformer decoder-only con atencion de contexto largo de 4096 tokens en el modelo base) pero con pesos y activaciones en INT8 en 289 capas cuantizadas, dejando en float16 embeddings, normas y cache KV. La motivacion es disponer de un checkpoint cuantizado de Llama-2-7b con perdida de calidad medida y pequena (perplejidad +1,2 % en wikitext-2 y variaciones de +-0,5 puntos en tareas de lm-evaluation-harness) y, sobre todo, con un formato exportable a ONNX para despliegue en aceleradores de borde.

Es relevante ahora porque los repositorios de pesos cuantizados específicos para compiladores de hardware (QDQ ONNX por etapas: prompt, decode y lm_head_decode) son escasos y suelen estar reservados a flujos propietarios; este checkpoint convierte un modelo abierto de referencia en un artefacto de despliegue reproducible para el ecosistema NeuPro-M. El repositorio ocupa 6,9 GB y la licencia es la del modelo base (`llama2`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2), con cuantizacion W8A8 INT8 en 289 capas |
| Parametros totales | 6.738.415.680 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de exportacion usa `--context_len 1024` y la evaluacion usa ventanas de 1024 tokens |
| Tipos de cuantizacion | W8A8: pesos INT8 simetricos por canal con escalas en float32; activaciones INT8 simetricas dinamicas por token; `lm_head` con activaciones INT8 estaticas por tensor; embeddings, normas y cache KV en float16; `matmul_qkt` y `matmul_pv` con pesos sin cuantizar y activaciones INT8 (dinamicas por cabeza y token, estaticas por tensor) |
| Idiomas soportados | No disponible (heredados del modelo base Llama-2, sin listado en la ficha) |
| Licencia | llama2 (texto en `LICENSE`, aviso de atribucion en `NOTICE`) |
| Formato de pesos | safetensors en formato de checkpoint LiteML 2.0; exportable a QDQ ONNX por etapas (`.onnx.data`) |

## Arquitectura y entrenamiento

El checkpoint no se ha entrenado: es una cuantizacion post-entrenamiento del Llama-2-7b-hf. La cuantizacion combina rotacion y GPTQ; la calibracion se realizo con el 10 % del split `train` de wikitext-2-raw-v1 en ventanas de 1024 tokens, y el repo incluye un `recipe.yaml` con la receta exacta. El reparto de precision es mixto: 289 capas cuantizadas en INT8, mientras que embeddings, capas de normalizacion y cache KV permanecen en float16. En las matrices de evaluacion de atencion (`matmul_qkt` y `matmul_pv`) los pesos no se cuantizan; solo se cuantizan las activaciones (INT8 dinamico por cabeza y token, y INT8 estatico por tensor). El `lm_head` usa pesos INT8 por canal y activaciones INT8 estaticas por tensor.

La reproducion se documenta con CEVA GenAI Model Factory 0.19.1 y LiteML 30.10.0 mediante `genai-quantize`, `genai-evaluate` y `genai-export`. La exportacion a ONNX genera tres grafos QDQ (prompt, decode y lm_head_decode) con sus pesos adyacentes en `.onnx.data`, junto con la tabla de embeddings, las frecuencias RoPE y el tokenizer; el parametro `--context_len` fija la longitud de la cache KV y requiere GenAI Model Factory 0.18.0 o superior.

## Capacidades

- Generacion de texto autoregresiva en ingles (heredada de Llama-2-7b).
- Razonamiento, codigo y matematicas basicas, con el rendimiento del modelo base ajustado por la cuantizacion (ver benchmaks).
- Compatible con `transformers` (pipeline `text-generation`) y con el import `liteml.ailabs_liteml.hf`, que debe cargarse antes de `from_pretrained`.
- Exportable a QDQ ONNX por etapas para compilacion en el compilador de grafos de CEVA (flujo NeuPro-M).
- Compatible con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible (no documentado en la ficha).
- Capacidades de agente, modo thinking, vision o audio: no disponibles.

## Casos de uso

- Despliegue en aceleradores NeuPro-M: el checkpoint es la entrada directa del flujo de exportacion a QDQ ONNX y compilacion con el compilador de grafos de CEVA, lo que permite llevar Llama-2-7b a hardware de borde con INT8 sin reescribir el modelo.
- Inferencia de bajo coste en entorno servidor: al cuantizar pesos y activaciones a INT8, se reduce el ancho de banda de memoria frente a fp16, lo que abarata la generacion de texto con el modelo en GPUs de gama media.
- Evaluacion de tolerancia a cuantizacion: el repo documenta `genai-evaluate` y las tareas de lm-evaluation-harness con settings identicos para el modelo base y el cuantizado, util para validar la perdida de calidad antes de adoptar INT8 en produccion.
- Generacion de texto en ingles en pipelines de `transformers` o `text-generation-inference`: la ficha indica compatibilidad con endpoints, lo que facilita servir el modelo detras de una API compatible con el Hub.
- Prototipado de cuantizacion y recetas: al incluir `recipe.yaml` y las versiones exactas de herramienta, sirve de referencia reproducible para ajustar rotacion, GPTQ y calibracion en otros modelos Llama.
- Pruebas de integracion con la cache KV fija: `--context_len` permite generar grafos con un tamano de cache determinista, adecuado para escenarios de longitud fija como clasificacion, resumen o extraccion de campos.

## Benchmarks y rendimiento

Datos publicados por el autor sobre wikitext-2-raw-v1 (test completo, ventanas no solapadas de 1024 tokens) y lm-evaluation-harness con los shots por defecto:

| Benchmark | Metrica | meta-llama/Llama-2-7b-hf | CevaIP/Llama-2-7b-hf-W8A8 | Cambio |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor mejor) | 6.098 | 6.174 | +1.2 % |
| arc_easy | acc_norm, % | 73.78 | 73.27 | -0.51 puntos |
| hellaswag | acc_norm, % | 76.17 | 75.79 | -0.38 puntos |
| piqa | acc, % | 78.13 | 77.69 | -0.44 puntos |
| openbookqa | acc_norm, % | 44.00 | 44.20 | +0.20 puntos |
| winogrande | acc, % | 69.30 | 69.46 | +0.16 puntos |

Los resultados de tareas abiertas (openbookqa, winogrande) mejoran ligeramente, posiblemente por ruido de evaluacion; las tareas de sentido comun (arc_easy, hellaswag, piqa) caen entre 0,38 y 0,51 puntos. No hay datos publicados de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 6,9 GB en disco; en GPUs se espera una huella similar en pesos INT8 mas la cache KV en float16 y activaciones, pero no hay cifras oficiales publicadas.
- GPU recomendadas: no disponibles; el destino declarado es el acelerador CEVA NeuPro-M.
- GPU de consumo: no hay confirmacion en la ficha; un modelo de ~6,7 mm de parametros en INT8 cabe en GPUs con 12-16 GB, pero no esta verificado por el autor.
- Despliegue: requiere LiteML instalado (`import liteml.ailabs_liteml.hf` antes de `from_pretrained`); compatible con `transformers` y `text-generation-inference`; exportable a ONNX con `genai-export` para el compilador de CEVA. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Llama-2-7b-hf-W8A8 | 6.738 M | W8A8 INT8 (rotation + GPTQ) | no disponible (exportacion a 1024) | llama2 | Hugging Face, flujo NeuPro-M |
| meta-llama/Llama-2-7b-hf | 6.738 M | float16 | 4096 | llama2 | Hugging Face |
| Otros checkpoints W8A8 de Llama-2-7b | no disponible | no disponible | no disponible | llama2 | no disponible |

La comparativa se limita al modelo base porque no se han encontrado en la informacion proporcionada otros checkpoints W8A8 de Llama-2-7b con datos comparables.

## Limitaciones y advertencias

- Solo se evalua la cuantizacion en tareas en ingles; no hay listado de idiomas soportados.
- La perplejidad aumenta un 1,2 % y tres de las cinco tareas de lm-evaluation-harness empeoran entre 0,38 y 0,51 puntos; no debe asumirse equivalencia exacta con el modelo en float16.
- El modelo depende de LiteML para cargarse; sin esa libreria y el import previo, `from_pretrained` no funciona.
- Los resultados de evaluacion dependen de las versiones de herramienta: GenAI Model Factory 0.19.1 y LiteML 30.10.0; otras versiones pueden dar cifras distintas.
- La licencia `llama2` impone restricciones de uso comercial y de redistribucion; deben cumplirse los terminos del modelo base y conservar `LICENSE` y `NOTICE`.
- Soporte "provided as is" para evaluacion en NeuPro-M; no hay compromiso de soporte salvo contacto con CEVA.
- Sin datos publicados de latencia, throughput ni estabilidad en produccion, y el modelo se acaba de publicar (0 descargas, 0 likes).
- Riesgo de alucinacion y sesgos propios de Llama-2-7b, no mitigados por la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/CevaIP/Llama-2-7b-hf-W8A8
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Paper de Llama 2: no disponible en la informacion proporcionada
- Blog o documentacion de CEVA: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
