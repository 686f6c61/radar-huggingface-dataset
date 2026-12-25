# hypermnesic/Mistral-Small-24B-TS2

## Resumen

Mistral-Small-24B-TS2 es un checkpoint derivado de `mistralai/Mistral-Small-24B-Instruct-2501`, publicado por el usuario de Hugging Face `hypermnesic`. Aplica una tecnica propietaria denominada Toposynthesis (TS²), que se presenta como una cuarta via de reduccion de modelos junto a pruning, cuantizacion y destilacion. En concreto, elimina fisicamente el 20 % de las unidades MLP de cada capa (26.214 de 32.768 unidades mantenidas en las 40 capas), generando un checkpoint `safetensors` autonomo de 37.296,7 MB en BF16.

El modelo conserva la arquitectura Mistral Small de 24B, si bien los metadatos del Hub reportan 19.545.625.600 parametros de pesos completos tras la poda. La relevancia inmediata es metodologica: el autor publica una evaluacion a igual presupuesto comparando TS² frente a poda por magnitud y frente al modelo completo, mostrando que TS² degrada menos la distribucion de salida. El modelo esta orientado a despliegue local ("local-first") y a evaluacion tecnica.

La ficha se limita a los datos disponibles en la informacion proporcionada; el repositorio no incluye documentacion adicional sobre datos de entrenamiento, benchmarks estandar ni detalles de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (heredada de Mistral-Small-24B-Instruct-2501); MLP reducido a 26.214 de 32.768 unidades por capa en 40 capas |
| Parametros totales | 19.545.625.600 (metadatos del Hub, tras la poda) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el checkpoint; combinable con cuantizacion post-hoc INT8/INT4/GGUF segun la model card |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Small-24B-Instruct-2501` y le aplica Toposynthesis (TS²), que, segun la model card, elimina fisicamente el 20 % de las unidades MLP (26.214 de 32.768 por capa, en 40 capas). El resultado es un checkpoint autonomo en BF16 de 37.296,7 MB, directamente combinable con cuantizacion posterior (INT8, INT4, GGUF).

La model card no documenta el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se especifica si hubo etapas de RLHF o DPO adicionales; al heredar de un checkpoint Instruct-2501, se asume la alineacion del modelo base, pero no se detalla en la informacion disponible. La innovacion tecnica destacable es precisamente el metodo TS² y su evaluacion a igual presupuesto: ante la misma reduccion del 20 % de unidades MLP, TS² obtiene NLL de 3,5874 frente a 4,4409 de la poda por magnitud, con una referencia completa de 3,1847 y una divergencia KL respecto al modelo completo de 0,7267.

## Capacidades

- Generacion de texto en frances e ingles, heredada de Mistral-Small-24B-Instruct-2501.
- Razonamiento, generacion de codigo y matematicas: capacidades del modelo base, no re-evaluadas en la model card.
- Soporte de tool calling / function calling: no documentado especificamente en esta model card; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: limitadas a fr y en segun los metadatos.
- Capacidad especial: checkpoint reducido en un 20 % de unidades MLP con el metodo Toposynthesis (TS²), pensado para despliegue local y evaluacion tecnica.

## Casos de uso

- Evaluacion comparativa de metodos de reduccion de modelos: usar TS² frente a poda por magnitud (reference NLL 3,1847; pruning NLL 4,4409; TS² NLL 3,5874) en un conjunto de validacion retenido permite medir la eficacia del metodo antes de integrarlo en pipelines propios.
- Despliegue local con cuantizacion posterior: al publicarse en `safetensors` BF16 e indicarse su combinacion con INT8/INT4/GGUF, encaja en flujos donde se convierte a GGUF y se sirve con runtimes de inferencia local para entornos sin GPU de gran memoria.
- Generacion de texto en ingles y frances en produccion: tareas como resumenes, redaccion y clasificacion en esos dos idiomas, aprovechando la herencia del checkpoint Instruct-2501.
- Base para tecnicas de compresion complementarias: aplicar cuantizacion post-hoc sobre el checkpoint ya podado para reducir aun mas el footprint de memoria en infraestructura propia.
- Investigacion sobre arquitecturas de MLP reducido: analisis de curvas NLL/KL frente al modelo completo para estudiar sensibilidad de capas y unidades.
- Experimentacion academica o industrial con modelos "compact" y "local-first": validacion de checkpoints derivados antes de adoptar un metodo propietario en produccion.

## Benchmarks y rendimiento

La model card publica una evaluacion a igual presupuesto (20 % de unidades MLP eliminadas, conjunto de validacion retenido):

| Variante | NLL (referencia completa) | NLL (poda por magnitud) | NLL TS² | KL vs completo | Tamano export |
|---|---:|---:|---:|---:|---:|
| `Mistral-Small-24B-TS2` | 3,1847 | 4,4409 | 3,5874 | 0,7267 | 37.296,7 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: el checkpoint exporta 37.296,7 MB en BF16, por lo que requiere aproximadamente 37-40 GB solo para los pesos, mas overhead de activaciones y contexto.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB u equivalentes con 48 GB o mas (por ejemplo, L40S 48 GB) para inferencia holgada.
- Cuantizacion post-hoc: al ser combinable con INT8/INT4/GGUF, el modelo puede reducir su huella y acercarse a GPUs consumer de alta gama (RTX 4090 con 24 GB en configuraciones agresivas, sujetas a validacion propia).
- Opciones de despliegue: Transformers (libreria indicada en el Hub); el Hub incluye tag `text-generation-inference` y `endpoints_compatible`. No se documentan formatos GGUF ni recetas de llama.cpp/Ollama/VLLM en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NLL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hypermnesic/Mistral-Small-24B-TS2` | 19,5 B (metadatos Hub) | No disponible | 3,5874 (TS², 20 % MLP) | Apache 2.0 | Hugging Face (repo propio) |
| `mistralai/Mistral-Small-24B-Instruct-2501` (referencia) | No disponible en la informacion | No disponible | 3,1847 (referencia completa) | Apache 2.0 | Hugging Face |
| Poda por magnitud al 20 % (variante experimental) | No disponible | No disponible | 4,4409 | No disponible | No disponible |

En la informacion disponible no se ofrece comparativa con otros modelos de terceros de la misma categoria; la unica comparacion documentada es frente al modelo base completo y frente a la poda por magnitud en la misma condicion de reduccion.

## Limitaciones y advertencias

- La model card indica explicitamente que el checkpoint se publica "para evaluacion tecnica" y que los pesos son modificados respecto al modelo base.
- El metodo Toposynthesis (TS²) es propietario y la extension a arquitecturas distintas queda declarada como trabajo interno; no hay garantia de que los resultados de reduccion se trasladen a otros modelos.
- Deterioro medible en la distribucion de salida: KL de 0,7267 frente al modelo completo y NLL 3,5874 frente a 3,1847 de referencia; util como filtro de calidad antes de uso en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan, en su caso, del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: contexto no especificado; idiomas declarados limitados a fr y en.
- Restricciones de licencia: Apache 2.0; se debe mantener la atribucion y las notas de licencia del modelo base.
- Caveat de produccion: no hay benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos de latencia/throughput publicados; conviene validar el modelo en tareas propias antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypermnesic/Mistral-Small-24B-TS2
- Sitio del autor del metodo: https://hypermnesic.ai
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
