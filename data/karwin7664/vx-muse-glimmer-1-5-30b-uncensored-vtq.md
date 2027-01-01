# karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ

## Resumen

VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ es un empaquetado cuantizado en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 dentro del ecosistema VoltaXceed. Se distribuye como un bundle que incluye variantes cuantizadas con el esquema propietario VTQ 1.0 (All-VTQ_T3P5, All-VTQ_T4 y All-VTQ_T5), un borrador especulativo DFlash-2 de 5 capas y un proyector de visión mmproj de 50 capas. El objetivo es ofrecer un modelo de visión-lenguaje de aproximadamente 30.000 millones de parametros ejecutable integramente en una unica GPU TESLA V100 de 16 GB.

El modelo base procede de meta-models/Muse-Glimmer-1.5-30B y fue modificado por OpenUncensored para eliminar mecanismos de rechazo (técnica conocida como abliteration), editando unicamente las 104 matrices self_attn.o_proj y mlp.down_proj. Segun la model card, esto reduce las tasas de rechazo de 99/100 a 5/100 manteniendo MMLU en 87,7 % y con una deriva KL de 0,017. El resto de tensores (torre de visión, embeddings, lm_head, norms) permanecen idénticos al modelo original.

Su relevancia radica en que propone una solución de inferencia nativa para hardware Volta (sm_70), una arquitectura que las herramientas mainstream como llama.cpp o vLLM ya apenas soportan de forma optimizada, mediante el motor VoltaXceed-Dense (vxd) y la cuantización vectorial/enrejado VTQ 1.0 alineada con los Tensor Cores FP16 m8n8k4 de Volta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision de 50 capas; biblioteca voltaxceed-dense, formato GGUF cualizado con VTQ 1.0 |
| Parametros totales | 2.772.159.744 (metadatos del Hub para los pesos empaquetados; el modelo base nominal es de 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K con KV cache en INT8 (segun la model card) |
| Tipos de cuantizacion | VTQ 1.0 (variantes T3P5, T4 y T5); T4 corresponde a 4,125 bits por peso con 22,31 dB de SQNR |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3) con cuantizacion VTQ 1.0; bundle con drafter DFlash-2 y mmproj de vision |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de entorno a 30.000 millones de parametros con un componente de vision de 50 capas, orientado a la tarea image-text-to-text. La arquitectura del modelo base no se detalla en la informacion disponible; los datos concreto que proporciona la model card se refieren al proceso de modificacion: OpenUncensored edito exclusivamente las 104 matrices self_attn.o_proj y mlp.down_proj para reducir rechazos, conservando sin cambios el resto de tensores, incluida la torre de vision, embeddings, lm_head y normalizaciones.

La innovacion tecnica mas destacable es la cuantizacion VTQ 1.0 (Quadpair), descrita como un cuantizador vectorial/de lattice sin calibracion para GGUF v3. El esquema busca alinear la representacion de pesos con los Tensor Cores FP16 m8n8k4 de Volta, de modo que un modelo de 30B puede caber en 16 GB de VRAM. El paquete incluye ademas decodificacion especulativa mediante un drafter DFlash-2 de 5 capas, verificado como sin perdida (lossless) por el autor. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue.
- Comprension de imagenes y generacion de texto condicionada a imagen (pipeline image-text-to-text) gracias al mmproj de 50 capas.
- Decodificacion especulativa compatible con el drafter DFlash-2, que acelera la generacion manteniendo verificacion lossless.
- Modo sin censura (abliterated): se ha eliminado parcialmente el comportamiento de rechazo.
- Contexto extendido de hasta 32K con KV cache INT8.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades especiales adicionales (modo thinking, audio): no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteration con un modelo de referencia que conserva metricas de MMLU sin cambios.
- Analisis de imagenes en entornos con hardware heredado: un equipo con Tesla V100 de 16 GB puede ejecutar un modelo VLM de 30B sin descargar capas a CPU (offload 0 %), lo que resulta util en laboratorios con GPUs de datacenter antiguas.
- Documentacion tecnica multilingue EN-KO: generacion y traduccion de contenidos en ingles y coreano con 32K de contexto.
- Prototipado de asistentes visuales en servidores Volta: integracion del mmproj con el motor VoltaXceed-Dense para pipelines de captioning y respuesta visual.
- Evaluacion de cuantizacion VTQ: comparar las variantes T3P5, T4 y T5 y cuantificar el compromiso entre bits por peso y calidad (SQNR) en tareas reales.
- Servicio con baja latencia mediante decodificacion especulativa: despliegue del drafter DFlash-2 para reducir la latencia percibida en aplicaciones interactivas.
- Experimentos de jailbreak y robustez: el modelo serve como plataforma controlada para medir tasas de rechazo en condiciones reproducibles.

## Benchmarks y rendimiento

| Metrica | Base (Muse-Glimmer-1.5-30B) | Modelo uncensored | Fuente |
|---|---|---|---|
| MMLU | 87,7 % | 87,7 % | Model card |
| Tasa de rechazo | 99/100 | 5/100 | Model card |
| Deriva KL respecto al base | — | 0,017 | Model card |
| SQNR de cuantizacion VTQ_T4 | — | 22,31 dB | Model card |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, evaluaciones VQA, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: segun la model card, All-VTQ_T4 (4,125 bpw) junto con DFlash-2 y KV cache INT8 de 32K ocupa 14,87 de 15,51 GiB en una Tesla V100 de 16 GB, con 0 % de offload.
- Con All-VTQ_T3P5 + DFlash-2 + mmproj de vision VTQ_T5 completo (50/50) + KV de 32K cabe tambien en una V100 de 16 GB, con 649,5 MiB de VRAM libre.
- GPU recomendadas: Tesla V100-SXM2-16GB (verificacion primaria, 300W), V100 de 32 GB y configuraciones de 2x V100 NVLink con TP=2. Tambien se listan foros compatibles para Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- GPU de consumo: no se menciona compatibilidad con RTX 4090 u otras GPU de consumo; el foco es Volta y, por extension del ecosistema, todas las arquitecturas sm_61 a sm_121a con el motor CUDAXceed.
- Opciones de despliegue: VoltaXceed-Dense (vxd) como motor nativo principal, CUDAXceed como hub unificado y foros especificos por arquitectura (TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). No se menciona soporte directo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; la model card no aporta numeros concretos, aunque menciona aceleracion mediante DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Ejecucion en V100 |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ | ~30B (2,77B empaquetados) | 32K | Apache 2.0 | Si (VLM) | Si, nativa con VTQ |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | No disponible | No disponible | Si (VLM) | No confirmado |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30B | No disponible | No disponible | Si (VLM) | No confirmado |
| CUDAXceed / VoltaXceed | — | — | — | — | Motor, no modelo |

La comparativa se limita a los tres modelos de la cadena de derivacion, ya que no se ha proporcionado informacion sobre otros modelos comparables en la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: los filtros de rechazo estan parcialmente desactivados, lo que aumenta el riesgo de generar contenido inapropiado o inseguro. No es recomendable su despliegue directo en aplicaciones orientadas al publico sin capas de moderacion externas.
- Sesgos: al ser derivado de un modelo base no documentado en la informacion, no se detallan sesgos conocidos; deben asumirse los del modelo original.
- Riesgo de alucinacion: no se ofrece ninguna evaluacion de fidelidad; los modelos de 30B tienden a alucinar hechos y detalles en respuestas largas.
- Cobertura de idiomas: se declaran ingles, coreano y multilingue, pero no se documenta cobertura ni calidad en castellano. Su uso en produccion en espanol exigiria evaluacion adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del proceso de abliteration, cuya documentacion no esta incluida en la informacion disponible.
- Discrepancia nominal: los metadatos del Hub reportan 2,77B de parametros frente a los 30B del nombre y del modelo base; no hay explicacion publicada sobre esta diferencia.
- Dependencia de motor no estandar: la cuantizacion VTQ 1.0 requiere herramientas concretas (VoltaXceed-Dense, CUDAXceed o los foros por arquitectura) que no forman parte del ecosistema mainstream, lo que limita portabilidad y mantenimiento.
- Contexto: los 32K se declaran con KV cache en INT8; el comportamiento con contextos mas largos no se documenta.
- Compatibilidad lossless: la model card afirma verificacion sin perdida del drafter DFlash-2, pero no aporta metodologia ni logs publicos detallados.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense (motor nativo): https://github.com/wjsghk7664/VoltaXceed-Dense
- CUDAXceed setup interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de hardware en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Muse-Glimmer-1.5-30B-Uncensored-VTQ
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
