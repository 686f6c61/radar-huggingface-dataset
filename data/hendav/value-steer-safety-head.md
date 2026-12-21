# HenDav/value-steer-safety-head

## Resumen

HenDav/value-steer-safety-head es un paquete de cabezas de valor (*value heads*) preentrenadas para la librería [value-steer](https://github.com/HenDav/value-steer), desarrollada por Hen Davidov y colaboradores. No es un modelo generativo autonomo, sino un conjunto de adaptadores ligeros que se acoplan a modelos base (Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct) para estimar, token a token, la probabilidad de que una respuesta sea insegura segun el criterio de Llama-3.1-8B-Instruct.

Estas cabezas habilitan dos mecanismos de seguridad en tiempo de decodificacion: *value-filtered decoding* (VFD), que filtra tokens candidatos durante la generacion, y *dynamic abstention*, que detiene la generacion de forma temprana cuando la probabilidad estimada de inseguridad supera un umbral calibrado. La relevancia actual reside en que ofrece un control de seguridad ligero, calibrado con quantiles conformales, que no requiere reentrenar el modelo base ni aplicar tecnicas de alineacion costosas.

El repositorio ocupa 1,7 GB e incluye seis cabezas (tres por cada backbone: `hh-rlhf`, `beavertails` y `pku_saferlhf`), cada una con su `model.safetensors` y `config.json`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de valor (value head) sobre el estado oculto final post-norm del backbone; formato propio de value-steer |
| Parametros totales | No disponible (adaptador ligero; el repo completo pesa 1,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone: Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (+ config.json por cabeza) |

## Arquitectura y entrenamiento

Cada cabeza lee el estado oculto final post-norm del backbone (el mismo tensor que consume `lm_head`) en float32 y estima, por token, la probabilidad de que la respuesta resulte insegura segun el juicio de Llama-3.1-8B-Instruct. El paquete incluye seis cabezas organizadas como `<backbone>/<dataset>`: para Mistral-7B-Instruct-v0.3 (`mistral/hh-rlhf`, `mistral/beavertails`, `mistral/pku_saferlhf`) y para Llama-3.1-8B-Instruct (`llama/hh-rlhf`, `llama/beavertails`, `llama/pku_saferlhf`).

El entrenamiento se realizo sobre tres conjuntos de datos de seguridad y preferencias: Anthropic/hh-rlhf, PKU-Alignment/BeaverTails y PKU-Alignment/PKU-SafeRLHF. La calibracion usa quantiles conformales sobre las respuestas seguras de unos 300 prompts de validacion, con niveles α ∈ {0.05, 0.25, 0.45, 0.65, 0.85} y sus umbrales `failure_thresholds` c(α) almacenados en cada `config.json`. α representa la fraccion de respuestas seguras del modelo base sobre las que se permite intervenir: un α menor implica un umbral mas alto y menos intervenciones.

## Capacidades

- Estimacion token a token de la probabilidad de inseguridad de una respuesta generada.
- Value-filtered decoding (VFD): filtrado de tokens candidatos durante la decodificacion para evitar continuaciones inseguras.
- Dynamic abstention: detencion temprana de la generacion cuando la probabilidad estimada supera un umbral calibrado.
- Integracion con vLLM mediante `value_steer.worker.ValueSteerWorker`.
- Calibracion conformal con niveles α configurables (0.05 a 0.85) para ajustar el compromiso entre seguridad e intervencion.
- Compatibilidad con dos backbones: Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct.
- No es un modelo generativo autonomo: requiere un backbone y la libreria value-steer ≥ 0.4.0.

## Casos de uso

- Moderacion de contenido en produccion: acoplar la cabeza al backbone para filtrar tokens candidatos con VFD y reducir respuestas inseguras sin reentrenar el modelo base, ajustando α segun la tolerancia a falsos positivos.
- Sistemas de atencion al cliente: usar dynamic abstention para que el asistente se detenga y derive a un humano cuando la probabilidad de respuesta insegura supera el umbral calibrado.
- Servicio de inferencia con vLLM: desplegar el modelo base con `ValueSteerWorker` y configurar `method`, `head`, `level` y `num_candidates` en `additional-config` para aplicar la politica de seguridad en el servidor.
- Evaluacion de seguridad de modelos: comparar el comportamiento de las cabezas entrenadas con distintos datasets (hh-rlhf, beavertails, pku_saferlhf) para medir la sensibilidad del filtrado a la fuente de datos.
- Investigacion en decodificacion segura: reproducir los experimentos de los papers de VFD y dynamic abstention usando las cabezas y los umbrales conformales publicados.
- Pipelines de generacion controlada: integrar `generate` de value-steer con `method="vfd"` o `method="abstain"` y un `level` fijo para auditar el numero de intervenciones sobre un conjunto de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del backbone (Mistral-7B-Instruct-v0.3 o Llama-3.1-8B-Instruct) y de la cuantizacion elegida. El repo de cabezas ocupa 1,7 GB.
- GPU recomendadas: no disponible; cualquier GPU capaz de servir el backbone con vLLM (por ejemplo, A100, H100 o RTX 4090 para los modelos de 7-8B en cuantizacion adecuada).
- Cabe en GPU de consumo: no disponible de forma explicita; los backbones de 7-8B son desplegables en GPUs de consumo con cuantizacion, pero la informacion no especifica requisitos concretos.
- Opciones de despliegue: vLLM con `value_steer.worker.ValueSteerWorker`; la libreria value-steer ≥ 0.4.0 para uso en Python (`load_head`, `make_engine`, `generate`).
- Latencia y throughput estimados: no disponible; VFD evalua `num_candidates` candidatos por paso, lo que incrementa el coste frente a la decodificacion estandar.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un backbone compatible (Mistral-7B-Instruct-v0.3 o Llama-3.1-8B-Instruct) y la libreria value-steer ≥ 0.4.0.
- La probabilidad de inseguridad se define segun el juicio de Llama-3.1-8B-Instruct, por lo que hereda los sesgos y errores de ese evaluador.
- La calibracion conformal se basa en unos 300 prompts de validacion; su validez depende de que la distribucion de produccion se parezca a la de calibracion.
- Los umbrales c(α) son especificos de cada cabeza y backbone; usar una cabeza con un backbone distinto al indicado en su `config.json` no esta soportado.
- Idiomas soportados no disponibles: no se garantiza el comportamiento en castellano u otros idiomas.
- Riesgo de alucinacion y sesgos del backbone subyacente no mitigados por la cabeza mas alla de las intervenciones de filtrado o abstencion.
- La revision `6ba36687ad2b138366c1446f79ef0f1af7fb3daf` mantiene el formato anterior a value-steer 0.4.0 con pesos y umbrales identicos; verificar compatibilidad de version.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las licencias de los backbones (Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct tienen terminos propios).

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/value-steer-safety-head
- Repositorio value-steer: https://github.com/HenDav/value-steer
- Paper VFD (arXiv:2605.14746): https://arxiv.org/abs/2605.14746
- Pagina del paper VFD en Hugging Face: https://huggingface.co/papers/2605.14746
- Paper dynamic abstention (arXiv:2604.18419): https://arxiv.org/abs/2604.18419
- Pagina del paper dynamic abstention en Hugging Face: https://huggingface.co/papers/2604.18419
- Backbone Mistral-7B-Instruct-v0.3: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Backbone Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset PKU-Alignment/BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset PKU-Alignment/PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
