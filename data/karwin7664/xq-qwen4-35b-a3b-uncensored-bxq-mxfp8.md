# karwin7664/XQ-Qwen4-35B-A3B-Uncensored-BXQ-MXFP8

## Resumen
XQ-Qwen4-35B-A3B-Uncensored-BXQ-MXFP8 es un checkpoint cuantizado en formato GGUF v3 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, distribuido por el usuario karwin7664. Se trata de una cuantización de precision casi sin perdida a 8 bits (MXFP8, con bloques de 32 elementos y escalas UE8M0 + mantisa E4M3, identificador GGUF 70) generada con la herramienta XQ v4.0 y pensada para ejecutarse en el runtime CUDAXceed y sus forks por arquitectura.

El modelo subyacente es un Mixture-of-Experts (MoE) de la familia Qwen4, con aproximadamente 55.518.065.792 parametros totales segun los metadatos del Hub y una variante "A3B" que sugiere del orden de 3.000 millones de parametros activos por token. El peso del repositorio es de 48,8 GB repartido en dos shards principales (34,70 GiB) mas un shard complementario de tipo PLE en IQ4_NL de 10,74 GiB destinado a memoria host. La licencia Apache-2.0 se mantiene del modelo base.

La relevancia de esta publicacion es limitada pero concreta: sirve como ejemplo de cuantizacion orientada a hardware Blackwell (sm_120a) con un codec propietario (BXQ-MXFP8), y demuestra la ruta de despliegue de MoE de gran tamano con particionado de pesos entre VRAM y RAM del host. Su ecosistema de ejecucion es exclusivo de la familia CUDAXceed, no de los runtimes estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; denominacion Qwen4, variante "Qwen4exp" segun tags |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B, sin confirmar en los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (bloques de 32, UE8M0 + E4M3, id GGUF 70) en capas MoE y densas; Q8_0 en cabeza y embeddings; IQ4_NL en el shard PLE |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (mayoritariamente), mas shards de cuantizacion y sidecar IQ4_NL |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura Mixture-of-Experts de la serie Qwen4 (etiquetas "qwen4", "qwen4exp", "moe"). Sobre ese modelo, esta publicacion no entrena: aplica una cuantizacion con el codec XQ v4.0 BXQ-MXFP8, que combina escalas UE8M0 en bloques de 32 con mantisas E4M3 para capas MoE y densas, y deja cabeza y embeddings en Q8_0. El objetivo declarado es preservar el rendimiento de Tensor Cores en Blackwell (sm_120a) con MMA de escala por bloque a tasa completa.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens procesados, si hubo etapas de RLHF o DPO, ni detalles de innovaciones del modelo base aparte del propio procedimiento de cuantizacion. Tampoco se documenta el metodo de seleccion de expertos ni el ratio de activacion. No se puede confirmar a partir de los datos disponibles si el modelo incorpora atencion lineal, decodificacion especulativa o modos de razonamiento extendido.

## Capacidades
- Generacion de texto conversacional (pipeline text-generation con etiqueta "conversational").
- Racionalizacion en modelos MoE con parametros activos reducidos: el perfil "A3B" sugiere inferencia mas ligera que un denso de 55B, aunque el dato exacto de activacion no esta confirmado.
- Multilingue: soporto declarado para ingles, coreano, chino y japones.
- Variante "Uncensored": el modelo base elimina o reduce las restricciones de alineacion, lo que afecta al comportamiento de rechazo.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Modos especiales (thinking, vision, audio): no disponibles.

## Casos de uso
- Inferencia local en Blackwell de alta gama: ejecutar el modelo con el runtime CUDAXceed en dos RTX 5090 o en RTX PRO 5000-6000, aprovechando el codec MXFP8 para dispatch a Tensor Cores con escala por bloque.
- Prototipado de cuantizacion MXFP8: usar este checkpoint como referencia de como se comporta un MoE de 55B con MXFP8 frente a Q8_0 y otras cuantizaciones para decidir formatos en produccion.
- Despliegue hibrido VRAM + RAM: el particionado (34,70 GiB en GPU mas 10,74 GiB de shard PLE en RAM) permite ejecutar un modelo de este tamano en un solo nodo con memoria insuficiente, delegando parte de los expertos o componentes al host.
- Generacion conversacional multilingue en ingles, coreano, chino y japones para prototipos de atencion al cliente o asistencia interna donde se requiere cobertura de esos cuatro idiomas.
- Investigacion sobre alineacion y comportamiento "uncensored": comparar respuestas del checkpoint sin moderacion frente a variantes alineadas del mismo modelo base para estudiar sesgos y rechazos.
- Evaluacion de rendimiento del ecosistema CUDAXceed: servir de carga de trabajo representativa para benchmarks de throughput de MoE en las distintas arquitecturas (Blackwell, Hopper, Ada, Ampere, Turing, Volta).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~34,7 GiB en GPU segun el autor (shards principales), mas ~10,7 GiB en RAM del host para el shard PLE IQ4_NL. Total efectivo en disco: 48,8 GB.
- GPU recomendadas: Blackwell de consumo o profesional (dos RTX 5090, RTX PRO 5000 a 6000); tambien con soporte mediante forks para Hopper (H100, H200, GH200), Ada (RTX 40, L40S, RTX 6000 Ada), Ampere (A100, RTX 30), Turing (2080 Ti, T4) y Volta (V100).
- Cabe en consumer GPU: unicamente en configuraciones multi-GPU o con particionado VRAM + RAM; no cabe en una sola RTX 4090 (24 GB).
- Opciones de despliegue: CUDAXceed como hub principal y sus forks de arquitectura (BlackwellXceed, HopperXceed, AdaXceed, AmpereXceed, TuringXceed, VoltaXceed). El autor ofrece plantillas de despliegue en Vast.ai y RunPod. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Runtime |
|---|---|---|---|---|---|
| XQ-Qwen4-35B-A3B-Uncensored-BXQ-MXFP8 | 55,5B totales | no disponible | Apache-2.0 | GGUF v3 (MXFP8) | CUDAXceed |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~55B (modelo base) | no disponible | Apache-2.0 | safetensors originales | Transformers o runtimes estandar |
| Qwen4-35B-A3B (version no censurada o estandar) | ~55B MoE | no disponible | Apache-2.0 | safetensors / GGUF | vLLM, llama.cpp, etc. |

No se dispone de resultados de benchmarks del modelo ni de datos de contexto que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias
- Ecosistema restringido: depende de CUDAXceed y sus forks propietarios; no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI, lo que bloquea su uso en pipelines estandar.
- Exclusividad de hardware: aunque existen forks para sm_61 a sm_121a, el optimo es Blackwell (sm_120a). En arquitecturas anteriores el rendimiento puede no coincidir con el esperado.
- Variante "Uncensored": la ausencia de moderacion aumenta el riesgo de contenido sensible y de alucinaciones en dominios de seguridad o salud, y puede complicar el cumplimiento normativo en produccion.
- Riesgo de alucinacion: no hay benchmarks ni evaluaciones publicadas que cuantifiquen su tasa de acierto.
- Cobertura idiomatica limitada al ingles, coreano, chino y japones; el espanol no esta listado.
- Datos incompletos: no se informa la longitud de contexto, los parametros activos reales ni el detalle de entrenamiento, lo que impide planificar despliegues de alta concurrencia.
- Repositorio practicamente sin uso: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad que haya validado el checkpoint.
- Licencia Apache-2.0 permisiva para uso comercial, pero el checkpoint hereda tambien las condiciones del modelo base, que no se detallan en la page.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/XQ-Qwen4-35B-A3B-Uncensored-BXQ-MXFP8
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Demo y configurador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Repository del cuantizador XQ: https://github.com/wjsghk7664/XQ
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Qwen4-35B-A3B-Uncensored-BXQ-MXFP8
- RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio cloud (CUDAXceed Cloud): https://github.com/wjsghk7664/cudaxceed-cloud
- Forks de arquitectura: https://github.com/wjsghk7664/BlackwellXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/VoltaXceed
- Red social del autor: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
