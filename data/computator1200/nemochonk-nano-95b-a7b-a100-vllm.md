# computator1200/NemoChonk-Nano-95B-A7B-A100-vLLM

## Resumen

NemoChonk-Nano-95B-A7B-A100-vLLM es un plugin de vLLM desarrollado por computator1200 que permite ejecutar el modelo Mistral 5 Nano 95B (variante MoE con 95B de parametros totales y 7B activos) en una unica GPU A100 de 80 GB. El problema que resuelve es concreto: vLLM rechaza por defecto esta arquitectura en tarjetas anteriores a Hopper porque ciertas partes del checkpoint estan en FP8 y el indice de atencion dispersa usa kernels DeepGEMM en FP8, que requieren H100 o superior.

El repositorio contiene unicamente codigo, no pesos: los pesos se transmiten por HTTP directamente a VRAM desde el modelo base oficial de Mistral (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) mediante un cargador `hf_stream`, sin escribir nada en disco. La licencia Apache 2.0 cubre solo el codigo del plugin, mientras que los pesos permanecen bajo la licencia de Mistral.

La relevancia practica es que habilita despliegues de un modelo de 95B en hardware Ampere (A100), ampliamente disponible en entornos de investigacion y produccion, con un rendimiento medido de aproximadamente 38 tok/s en decodificacion de una peticion y 289 tok/s agregados con ocho peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa e indice de atencion (base: Mistral 5 Nano 95B) |
| Parametros totales | 95B |
| Parametros activos | 7B (MoE) |
| Longitud de contexto | Probado hasta 32.768 tokens (contextos mayores no testeados) |
| Tipos de cuantizacion | MXFP4 (expertos 4-bit), FP8 en checkpoint convertido a BF16 en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (codigo del plugin); pesos bajo licencia de Mistral |
| Formato de pesos | Safetensors transmitidos en streaming desde el repo base (sin copia local) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 95B de parametros totales y 7B activos por token, desarrollado por Mistral AI. El plugin no modifica la arquitectura: adapta la ejecucion en GPUs Ampere mediante tres cambios. Primero, las capas lineales que el checkpoint almacena en FP8 se ejecutan en BF16 (su formato real de almacenamiento). Segundo, la cache KV pasa de FP8 a BF16. Tercero, el indexador de atencion dispersa, que en el modelo original usa kernels DeepGEMM en FP8, se reimplementa en PyTorch sobre una cache de claves BF16. Los expertos cuantizados a MXFP4 de 4 bits ya funcionan en A100 a traves del backend Marlin de vLLM.

El parche se aplica al arrancar vLLM y solo en tarjetas anteriores a Hopper; vLLM en si no se modifica. El indice reimplementado en PyTorch se valido con `test_indexer.py` frente a una suma por fuerza bruta: 332 casos sin discrepancias. En pruebas con el modelo oficial se copiaron correctamente 12 lineas de prompts de 15.9k y 26.9k tokens en cinco de cinco ejecuciones. No se han publicado datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto con modo de razonamiento configurable via `reasoning_effort` (`low`, `high`, `max`).
- Razonamiento multi-paso y cadenas de pensamiento extendidas en niveles `high` y `max`.
- Contexto largo de hasta 32.768 tokens probados; se reportan aciertos de copia precisa en prompts de ~27k tokens.
- Servidor compatible con la API OpenAI de vLLM en `http://127.0.0.1:8000/v1` bajo el nombre `mistral5-nano`.
- Compatibilidad con finetunes que compartan el mismo layout (probado con `nokeepai/Mistral-5-Nano-95B-A7B-Unbound`).
- Carga de pesos por streaming HTTP directo a VRAM sin uso de disco.
- Vision deshabilitada: el modelo es solo texto.
- Decodificacion especulativa (MTP) no disponible.

## Casos de uso

- Investigacion de modelos MoE grandes en hardware Ampere: permite estudiar y evaluar un modelo de 95B/7B activos en A100 sin acceso a H100, con un coste de 120 s de streaming de 63.1 GB y pico de 8.1 GB de RAM host.
- Servicio de inferencia con contexto largo: el modelo procesa prompts de hasta 32.768 tokens, adecuado para analisis de documentos extensos o conversaciones multi-turno con historial amplio.
- Razonamiento intensivo por lotes: el nivel `reasoning_effort: max` habilita respuestas con cadenas de pensamiento extendidas para tareas de analisis o resolucion de problemas.
- Despliegue multi-cliente: el plugin alcanza 289 tok/s agregados con ocho peticiones concurrentes en A100 80GB, apto para servicios con carga moderada.
- Experimentacion con finetunes: cualquier finetune con el mismo layout (como Unbound) se sirve con la misma configuracion sin cambios de codigo, util para evaluar variantes concretas.
- Entornos con almacenamiento restringido: el cargador `hf_stream` evita escribir 63 GB en disco, util en contenedores efimeros o nodos con disco limitado.
- Prototipado rapido de APIs compatibles con OpenAI: `serve.sh` expone un endpoint estandar que se integra con clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de hardware y validacion funcional:

| Metrica | Valor |
|---|---|
| Streaming de 63.1 GB a VRAM | 120 s |
| RAM host maxima | 8.1 GB |
| VRAM en uso | ~75 GB (`--gpu-memory-utilization 0.92`) |
| Decodificacion, una peticion | ~38 tok/s |
| Decodificacion, ocho peticiones | 289 tok/s totales (pesos dummy) |
| Validez del indexador | 332 casos, 0 discrepancias |
| Copia precisa en contexto largo | 12/12 lineas, 5/5 ejecuciones (prompts de 15.9k y 26.9k tokens) |

## Requisitos de hardware

- VRAM estimada: ~75 GB con `--gpu-memory-utilization 0.92` en A100 80GB.
- GPU objetivo: una unica A100 de 80 GB (medido en A100 PCIe). El plugin se activa solo en tarjetas anteriores a Hopper.
- No cabe en GPUs de consumo (RTX 4090, 24 GB); no hay estimaciones publicadas para cuantizaciones adicionales que lo permitan.
- RAM host minima: ~8.1 GB de pico durante la carga.
- Software: vLLM nightly `0.36.0rc1.dev734+g5e2296e44` (otras versiones pueden romper el parche), Triton con compilador de C instalado, `pip install .` y `bash serve.sh`.
- Latencia y throughput: ~38 tok/s en una peticion, 289 tok/s agregados con ocho peticiones (medido con pesos dummy).
- Restriccion de ejecucion: `cudagraph_mode` debe permanecer en `PIECEWISE`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad en A100 |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-A100-vLLM (con este plugin) | 95B totales / 7B activos | 32.768 probados | Apache 2.0 (codigo) | Si, con conversiones a BF16 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (oficial) | 95B totales / 7B activos | no disponible | Licencia de Mistral | No via vLLM estandar en Ampere |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound (finetune) | 95B totales / 7B activos | no disponible | no disponible | Si, con este mismo plugin |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: la vision esta deshabilitada en esta configuracion.
- Sin decodificacion especulativa (MTP), lo que limita el throughput en generaciones largas.
- `cudagraph_mode` restringido a `PIECEWISE`: los grafos completos reproducirian longitudes obsoletas en el indexador.
- Contextos por encima de 32.768 tokens no han sido probados.
- El parche sustituye internals de vLLM y puede romperse con otras versiones; solo se valido con el nightly `0.36.0rc1.dev734+g5e2296e44`.
- Los pesos no se distribuyen con el plugin: quedan bajo la licencia de Mistral, que hay que revisar para uso comercial, mientras que Apache 2.0 cubre solo el codigo.
- El plugin no es un proyecto oficial de Mistral.
- El finetune Unbound mencionado en la model card es una variante sin censura que, segun su propia documentacion, sigue instrucciones daninas y no deberia exponerse a usuarios finales sin moderacion propia.
- No hay medicion de sesgos ni evaluacion de idiomas en la informacion disponible.
- Riesgo de alucinacion no evaluado con benchmarks; la unica prueba funcional es de copia literal en contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/computator1200/NemoChonk-Nano-95B-A7B-A100-vLLM
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Finetune probado: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Indice de wheels de vLLM: https://wheels.vllm.ai/5e2296e447b9d076b231f87bc788b67ca693d271
