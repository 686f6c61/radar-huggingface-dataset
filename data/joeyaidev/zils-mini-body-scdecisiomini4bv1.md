# joeyAIDev/zils-mini-body-scdecisiomini4bv1

## Resumen

Zils d3-mini body es un modelo de lenguaje de aproximadamente 4.660 millones de parametros publicado por joeyAIDev bajo licencia Apache 2.0. No se trata de un entrenamiento original: el autor indica explicitamente que los pesos son identicos a los de tachara-ai/Decisio-mini-4b-v1 (revision `8f905688d87a9f75b56c25661d63f176f1d65562`), un fine-tune de Qwen/Qwen3.5-4B, y que se publica como "cuerpo" (body) para el ensamblaje de un modelo tipo soup destinado a la subnet Zils.

El modelo se etiqueta como decision-model y como parte de la familia d3-mini, lo que sugiere un uso orientado a tareas de decision o clasificacion dentro de un pipeline mayor. La model card es minima y no documenta datos de entrenamiento, composicion del dataset ni proceso de alineacion mas alla de la herencia del modelo base.

Por su tamano (4,6B parametros) y su licencia permisiva, es un candidato razonable para despliegues en una sola GPU, aunque la ausencia de benchmarks, de idiomas declarados y de documentacion tecnica limita seriamente su evaluacion previa a produccion. El repositorio tiene 18 descargas y ningun "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9,3 GB |
| Modelo base | tachara-ai/Decisio-mini-4b-v1 (fine-tune de Qwen/Qwen3.5-4B) |
| Relacion con el base | fine-tune (pesos sin modificar) |
| Tag de familia | qwen3_5, zils, d3-mini, decision-model |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de aproximadamente 4,66B parametros, segun se deduce del recuento real de safetensors. El autor no aporta ninguna descripcion arquitectonica propia: no se especifican tipo de atencion, uso de GQA, vocabulario, ni si incorpora modos de razonamiento extendido. La unica informacion tecnica fiable es el numero de parametros y el formato de pesos.

Respecto al entrenamiento, la model card declara que los pesos son "unchanged weights" del modelo tachara-ai/Decisio-mini-4b-v1, es decir, este repositorio no introduce ningun entrenamiento adicional. No se documentan tokens de entrenamiento, composicion del dataset, fases de SFT, RLHF o DPO, ni tecnicas de alineacion. Tampoco se describe la innovacion tecnica que justifica la etiqueta decision-model ni el rol concreto del "body" dentro del ensamblaje soup de la subnet Zils.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.5-4B.
- Razonamiento y respuesta a instrucciones en la medida en que lo soporte el fine-tune Decisio-mini-4b-v1.
- Orientacion declarada a tareas de decision (tag decision-model), sin especificacion del formato de entrada o salida esperado.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de modelos de decision en prototipos: al estar etiquetado como decision-model, puede probarse como componente de clasificacion o seleccion dentro de un pipeline experimental, siempre validando su comportamiento con datos propios antes de confiar en el.
- Base para experimentos de model soup: su proposito declarado es servir de "body" en el ensamblaje Zils d3-mini, por lo que encaja en flujos de mezcla de pesos o investigacion sobre ensembles.
- Despliegue local en una sola GPU: con 4,66B parametros y pesos safetensors de 9,3 GB en fp16, es viable en tarjetas consumer de 16-24 GB para pruebas de inferencia.
- Fine-tuning posterior: la licencia Apache 2.0 y el formato safetensors facilitan reentrenar o adaptar el modelo con LoRA sobre dominios propios.
- Sustitucion directa del modelo base: al conservar los pesos de Decisio-mini-4b-v1, puede usarse como reemplazo en pipelines que ya consumen ese modelo, sin cambios de integracion.
- Investigacion reproducible: la referencia explicita a la revision del modelo base permite reproducir exactamente el estado de pesos para experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 12 y 16 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB de pesos; en 4 bits, en torno a 3 GB, aunque no se publican cuantizaciones oficiales en el repo.
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) con margen amplio.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090, RTX 4080, RTX 3090 y tarjetas de 16 GB o mas en fp16; en 8 bits podria caber en 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama requeririan conversion a los formatos correspondientes, ya que el repo solo distribuye safetensors; transformers es la via directa.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zils d3-mini body (este) | ~4,66B | no disponible | Apache 2.0 | Hugging Face, 18 descargas | Pesos identicos a Decisio-mini-4b-v1 |
| tachara-ai/Decisio-mini-4b-v1 | ~4,66B (heredado) | no disponible | Apache 2.0 | Hugging Face | Modelo base directo de este repo |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible en la informacion | Hugging Face | Modelo original de la cadena de fine-tunes |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni ninguna otra tarea.
- Documentacion minima: no se declaran idiomas, contexto, formato de prompt ni comportamiento esperado del modo decision.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; sin datos de alineacion documentados no puede acotarse.
- Sesgos: no documentados; al heredar los pesos de un fine-tune de Qwen3.5-4B, arrastra los sesgos del modelo original y del fine-tune intermedio.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y remite a LICENSE y NOTICE del repositorio; conviene revisar ambos antes de produccion.
- Trazabilidad: al ser pesos sin modificar, cualquier problema del modelo base Decisio-mini-4b-v1 se traslada integramente a este repositorio.
- Adopcion muy baja (18 descargas, 0 likes) y creado en diciembre de 2026: no hay validacion comunitaria ni casos de uso reportados.
- No se distribuyen cuantizaciones GGUF ni versiones optimizadas, lo que anade trabajo de conversion para despliegues con llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joeyAIDev/zils-mini-body-scdecisiomini4bv1
- Modelo base: https://huggingface.co/tachara-ai/Decisio-mini-4b-v1
- Modelo original de la cadena: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base referenciada: `8f905688d87a9f75b56c25661d63f176f1d65562`
