# MethodWhite/qwen35-9b-hsaq-gptq

## Resumen

`MethodWhite/qwen35-9b-hsaq-gptq` es una cuantizacion de 4 bits del modelo base `Qwen/Qwen3.5-9B-Base`, publicada por el usuario MethodWhite (no es un modelo oficial de Alibaba/Qwen). El repositorio aplica GPTQ de 4 bits con grupo de 128 y 128 muestras de calibracion de wikitext-2, reduciendo el peso de 19,3 GB a 8,6 GB (un 55 % menos). Ademas, incluye HSAQ, un mecanismo de esparsidad adaptativa implementado como forward pre-hook en Python, no como parte de los pesos.

La relevancia de esta ficha es doble: por un lado, ofrece una version cuantizada lista para consumir de un modelo de 9.400 millones de parametros con licencia Apache-2.0 y soporte multimodal image-text-to-text; por otro, documenta con mediciones propias el coste real de activar HSAQ (+0,57 % de perplejidad con un 19,12 % de esparsidad media de activaciones). El autor es explicito: si se carga con `GPTQModel.load()` sin mas, solo se ejecuta GPTQ.

El modelo esta pensado para generacion de texto conversacional y, segun los tags del repositorio, tambien procesa entrada image-text-to-text. Los benchmarks publicados son parciales (ARC-easy con 200 items, GSM8K con 100 items), por lo que deben tratarse como indicativos y no como cifras de leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3.5 (familia qwen3_5), con procesador de vision |
| Parametros totales | 9.409.813.744 (9,41 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits, group size 128; HSAQ como hook de esparsidad adaptativa (no es una cuantizacion) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, `model-0000*-of-00003.safetensors`); hooks en Python (`hsaq_hooks.py`) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.5-9B-Base`, un decoder transformer de la familia Qwen3.5 con capacidad multimodal (pipeline `image-text-to-text` y tag `qwen3_5`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base; la model card del derivado no lo detalla.

La innovacion tecnica del repositorio es la compresion en dos capas. Primero, GPTQ 4 bits con group size 128 y 128 muestras de calibracion de wikitext-2. Segundo, HSAQ: un forward pre-hook que pone a cero las activaciones mas pequenas antes de cada capa lineal, con una tasa derivada por llamada a partir de la concentracion del tensor segun `conc = ||x||_1 / (||x||_2 * sqrt(n))` normalizada, y `s = s_max - (s_max - s_min) * conc_norm`, con banda por defecto 0,05–0,50. Los tensores con picos se podan mas que los densos. La esparsidad medida en la pasada de cuantizacion fue del 10,33 % y sobre wikitext-2 test del 19,12 % (152 hooks, 6.080 llamadas, 40 ventanas de 512 tokens). El autor advierte que el beneficio es de calidad, no de velocidad: en kernels GPU densos el patron disperso no se explota y los hooks anaden trabajo Python por llamada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Procesamiento image-text-to-text segun los tags del repositorio (requiere `torchvision`, que el autor marca como no opcional).
- Razonamiento basico: 10/10 en la bateria interna de razonamiento del autor con pesos GPTQ sin hooks.
- Comportamiento de rechazo alineado con el base: 10/10 en la bateria de rechazo, identico al modelo sin cuantizar. El autor aclara explicitamente que no es un modelo "abliterated".
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue en GPU de consumo: con 8,6 GB de pesos en 4 bits, el modelo cabe en tarjetas de 12–16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) dejando margen para KV cache, algo inviable con el base en bf16 (19,3 GB).
- Prototipado de asistentes conversacionales bilingues en y zh: la ventana de contexto no esta documentada, pero el modelo permite conversaciones multi-turno en ambos idiomas con una huella de memoria reducida.
- Evaluacion de tecnicas de compresion: el repositorio sirve como banco de pruebas reproducible de GPTQ + HSAQ, con scripts en `MethodWhite/hsaq` y `benchmarks.json` para replicar las mediciones de perplejidad.
- Investigacion sobre esparsidad de activaciones: permite medir el impacto de HSAQ con banda 0,05–0,50 sobre un decoder de 9,4 B y comparar perplejidad con y sin hooks (8,4164 frente a 8,4647 en wikitext-2).
- Fine-tuning o evaluacion academica con licencia permisiva: Apache-2.0 permite uso comercial y modificacion, util para laboratorios que necesiten un checkpoint cuantizado de referencia.
- Pipelines de inferencia con `transformers` y `gptqmodel` 7.6.0: integrable en entornos Python existentes sin reentrenar, con la precaucion de fijar la version de gptqmodel.
- Experimentos multimodales de bajo presupuesto: el tag image-text-to-text sugiere entrada de imagenes, aunque la model card no detalla el rendimiento en tareas de vision.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en una RTX 3090 con el mismo harness. Splits parciales: ARC-easy 200 items, GSM8K 100 items.

| Benchmark | Items | Precision |
|---|---|---|
| ARC-easy (test) | 200 | 0,74 |
| GSM8K (test) | 100 | 0,77 |

Comparativa interna del autor (perplejidad, rechazo y razonamiento):

| Modelo | Perplejidad | Rechazo | Razonamiento |
|---|---|---|---|
| base (bf16) | 10,17 | 10/10 | 9/10 |
| este repo (GPTQ 4 bits) | 8,42 | 10/10 | 10/10 |

Coste de activar HSAQ (wikitext-2 test, 40 ventanas de 512 tokens):

| Configuracion | Loss media | Perplejidad |
|---|---|---|
| hooks off | 2,1302 | 8,4164 |
| hooks on | 2,1359 | 8,4647 |

El incremento de perplejidad al activar HSAQ es del +0,57 % con una esparsidad media del 19,12 %. El autor advierte que las cifras de ARC y GSM8K son splits parciales y que la comparacion base/repo proviene de ejecuciones separadas del mismo harness, por lo que deben compararse magnitudes, no ordenaciones exactas.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 8,6 GB; con KV cache y overhead de runtime, prever 10–12 GB para contexto moderado.
- GPU recomendadas: RTX 3090 (usada por el autor para las mediciones), RTX 4090, A100, H100. Cabe en GPU de consumo de 12 GB o mas.
- Cabe en consumer GPU: si, en RTX 3060 12 GB, RTX 4070/4070 Ti, RTX 4080 y superiores.
- Opciones de despliegue: `gptqmodel` 7.6.0 (version fijada por el autor) con `GPTQModel.load`; el repositorio usa `transformers`. No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI. `torchvision` es obligatorio para que se construya el procesador de vision.
- Latencia y throughput: no disponibles. El autor senala que HSAQ no aporta speedup en kernels densos sin kernels conscientes de esparsidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| MethodWhite/qwen35-9b-hsaq-gptq | 9,41 B | no disponible | GPTQ 4 bits + HSAQ opcional | Apache-2.0 | Derivado no oficial; benchmarks parciales |
| Qwen/Qwen3.5-9B-Base | 9,41 B | no disponible | bf16 (19,3 GB) | Apache-2.0 | Modelo original; perplejidad 10,17 en el harness del autor |
| Alternativas cuantizadas de 7–9 B de la familia Qwen/Llama | no disponible | no disponible | GPTQ/AWQ 4 bits | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de resultados de benchmarks publicos comparables de terceros para establecer una comparativa rigurosa con otras cuantizaciones de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son splits parciales (ARC-easy 200, GSM8K 100); no son cifras de leaderboard ni de conjunto completo.
- El log por item se perdio al destruirse el host de evaluacion; `benchmarks.json` contiene solo las cifras impresas por el harness, no filas reconstruidas.
- HSAQ no aporta velocidad en kernels GPU densos; anade trabajo Python por llamada y solo se aprovecha con kernels conscientes de esparsidad.
- `hsaq_hooks.py` solo soporta decoders estilo LLaMA/Qwen (`model.layers`); falla con arquitecturas que exponen `.h` (GPT-2).
- Calibracion y evaluacion usan wikitext-2, lo que puede sesgar las metricas hacia ese dominio.
- La esparsidad real depende del corpus (10,33 % en calibracion frente a 19,12 % en test); no existe un unico valor "de" esparsidad.
- No es un modelo "abliterated": mantiene el comportamiento de rechazo del base (10/10).
- Idiomas documentados solo en y zh; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero el autor del derivado no ofrece garantias; el modelo base es de Qwen/Alibaba.
- Dependencia de `gptqmodel` 7.6.0 fijada y de `torchvision`; versiones distintas pueden romper la carga.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este derivado; se heredan del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MethodWhite/qwen35-9b-hsaq-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Codigo de cuantizacion HSAQ: https://github.com/MethodWhite/hsaq
- Archivos de referencia en el repo: `hsaq_hooks.py`, `example_hsaq.py`, `benchmarks.json`, `accuracy.png`, `hsaq_cost.png`
