# mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb

## Resumen

DeepSeek-R1-0528-Qwen3-8B-aries-rb es un paquete de despliegue publicado por Mobilint que contiene el modelo DeepSeek-R1-0528-Qwen3-8B (destilado de razonamiento de DeepSeek sobre la base Qwen3-8B) compilado para la NPU aries-rb del fabricante. No es un modelo nuevo: es una build cuantizada y compilada del checkpoint upstream `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B@6e8885a6`, con pesos en formato propietario (`decoder.mxq`) y un `model.safetensors` de 2,49 GB para el runtime de Mobilint.

Su interes practico es que permite ejecutar un modelo de razonamiento de 8B en hardware NPU de bajo consumo en lugar de GPU, con un runtime especifico (`transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0). La ficha incluye metricas de retencion frente al modelo en coma flotante: en MMLU validation (5-shot) obtiene 0,6819 frente a 0,7074 del float, es decir, un 96,40 % de retencion.

La relevancia es acotada: el repositorio tiene 466 descargas y 0 likes, y su uso esta condicionado al hardware aries-rb. Para quien no tenga esa NPU, el modelo upstream es la referencia a utilizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B, con modificaciones de compilacion para NPU) |
| Parametros totales | 8B nominales (metadatos del Hub: 622.329.856 parametros en pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens de cache maxima (`maxCacheLength`); `maxSequenceLength` de compilacion: 1024 |
| Tipos de cuantizacion | Pesos en 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones de 16 bits (ffn, output) y 8 bits (head, key, query, router, value). Sin override por capa |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo upstream) |
| Formato de pesos | `decoder.mxq` (formato propietario de Mobilint, 4,14 GB), `model.safetensors` (2,49 GB), `tokenizer.json`, `proxy_qwen3.py` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-0528-Qwen3-8B, un destilado de DeepSeek-R1-0528 sobre Qwen3-8B. La arquitectura subyacente es un transformer decoder-only con atencion completa, del que este repositorio no modifica la topologia sino el formato de ejecucion: Mobilint compila el grafo para su NPU aries-rb en la variante `llm-s1024-c16k-cut3-all`, con `maxSequenceLength` de 1024, `maxCacheLength` de 16384, `maxCoreDataLength` de 256 y caches de prefill en [4096, 8192, 12288]. El batch size de runtime es 1.

La compilacion soporta tres modos de nucleo (`single`, `global4`, `global8`), todos incluidos en el binario y seleccionables mediante `core_mode` en `config.json` (por defecto `global8`). El tamano de chunk de prefill depende del modo: 128 para `single`, 256 para `global4` y 512 para `global8`. La cuantizacion se aplica por proyeccion, con 4 bits en la mayoria de matrices y 8 bits en router y value. No hay informacion en la model card sobre el dataset de entrenamiento, el proceso de RLHF/DPO ni el numero de tokens; esos datos corresponden al modelo upstream. Si se documenta el dataset de calibracion usado para la cuantizacion: `mobilint/DeepSeek-R1-0528-Qwen3-8B_CalibrationDataset` (commit `b88ee18e`).

## Capacidades

- Generacion de texto conversacional, con soporte de etiquetas think heredado del modelo de razonamiento upstream.
- Razonamiento multi-paso y cadenas de pensamiento, propias de la familia R1.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas en esta build).
- Inferencia en NPU aries-rb con runtime `transformers-mblt` y `vllm-mblt`.
- Tres modos de nucleo seleccionables en carga para ajustar paralelismo y uso de recursos.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Despliegue en edge con NPU aries-rb: el modelo esta compilado especificamente para ese acelerador, con batch size 1, lo que encaja en dispositivos de bajo consumo que no pueden alojar una GPU.
- Asistentes conversacionales locales con razonamiento: la ventana de cache de 16384 tokens permite conversaciones multi-turno con historial largo, aunque el `maxSequenceLength` de compilacion limita la longitud por peticion a 1024 tokens.
- Evaluacion de retencion de cuantizacion: util para equipos que quieran medir el impacto de la cuantizacion 4/8 bits frente al float (96,40 % de retencion en MMLU validation 5-shot).
- Integracion con vLLM en entornos Mobilint: el repositorio se evaluo con `vllm-mblt` 0.11.0, por lo que es la via recomendada para servir el modelo con una API compatible con vLLM.
- Prototipado de pipelines de razonamiento en hardware NPU: permite validar flujos de pregunta-respuesta con cadenas de pensamiento antes de escalar a modelos mayores.
- Referencia de compilacion para otros modelos: el manifiesto `HF_RUNTIME_MANIFEST.json` y la estructura de ficheros sirven como plantilla para compilar otros checkpoints Qwen3 para aries-rb.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0,6819 | 0,7074 | 96,40 % |

La evaluacion se realizo en la celda `llm-b16-s1024-c4k-cut3-global8`, que segun la model card produce salidas bit-exactas respecto a la celda de despliegue `llm-s1024-c16k-cut3-all`. No se publican resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb. No se documenta soporte para GPU convencional.
- Memoria: el repositorio ocupa 14,6 GB en total; los artefactos de pesos son `decoder.mxq` (4,14 GB) y `model.safetensors` (2,49 GB). La VRAM o memoria de dispositivo necesaria no esta indicada de forma explicita.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`, o `vllm-mblt==0.11.0` con `LLM(model=..., trust_remote_code=True)`.
- Latencia y throughput: no disponibles. El batch size de runtime es 1 y el chunk de prefill varia entre 128 y 512 tokens segun el modo de nucleo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Rendimiento documentado |
|---|---|---|---|---|---|
| mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb | 8B (622,3 M en metadatos) | 16384 de cache / 1024 por secuencia | MIT | NPU aries-rb | MMLU 5-shot: 0,6819 (96,40 % vs float) |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B | 8B | no disponible en esta ficha | MIT | GPU generica | 0,7074 en MMLU 5-shot (referencia float de la misma evaluacion) |
| Qwen3-8B | 8B | no disponible en esta ficha | no disponible en esta ficha | GPU generica | no disponible |

La comparativa se limita al modelo upstream y a la base Qwen3-8B, que son las referencias citadas en la model card. No hay datos de otros modelos destilados de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware: el binario `decoder.mxq` y el runtime `transformers-mblt`/`vllm-mblt` solo funcionan en NPU aries-rb; no es portable a GPU sin usar el modelo upstream.
- Contexto efectivo reducido: aunque la cache llega a 16384 tokens, `maxSequenceLength` de compilacion es 1024, lo que limita la longitud de cada peticion.
- Batch size 1 en runtime: no apto para servir cargas concurrentes sin replicas.
- Perdida de precision: 3,6 puntos porcentuales de retencion en MMLU respecto al float; el impacto en tareas de codigo o matematicas no esta medido en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de razonamiento de 8B; no se documentan mitigaciones especificas en esta build.
- Sesgos: no disponibles; no hay evaluacion de sesgos ni de seguridad en la model card.
- Idiomas: no se especifican los idiomas soportados.
- Licencia MIT heredada del upstream; el repositorio no concede derechos adicionales. Verificar la atribucion al redistribuir.
- Repositorio con muy baja adopcion (466 descargas, 0 likes) y sin soporte comunitario documentado.
- El codigo remoto (`proxy_qwen3.py`, `trust_remote_code=True`) se ejecuta en carga; revisar su contenido antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb
- Modelo upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Checkpoint upstream: `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B@6e8885a6ff5c1dc5201574c8fd700323f23c25fa`
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/DeepSeek-R1-0528-Qwen3-8B_CalibrationDataset/tree/b88ee18e5d0b573686a150418fa1be64f6a96c10
- Licencia upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Paquetes PyPI: `transformers-mblt` 0.8.0, `vllm-mblt` 0.11.0
