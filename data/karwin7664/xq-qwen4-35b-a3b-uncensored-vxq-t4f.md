# karwin7664/XQ-Qwen4-35B-A3B-Uncensored-VXQ-T4F

## Resumen

XQ-Qwen4-35B-A3B-Uncensored-VXQ-T4F es un checkpoint cuantizado en formato GGUF v3 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario karwin7664. El modelo base es una variante "uncensored" del Qwen4 de 35B de parametros con arquitectura MoE (expertos activos A3B), y esta version aplica la cuantizacion propietaria XQ v4.0 en el perfil VXQ_T4F, un esquema de 4 bits (4,125 bits por peso) orientado a GPUs Volta (sm_70), como la V100.

La relevancia de esta ficha es principalmente tecnica: es un ejemplo de cuantizacion agresiva de un MoE grande (55.518.065.792 pesos en los metadatos del Hub, 29,268 GiB en GGUF) disenada para ejecutarse con el motor CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). El repo ocupa 31,4 GB e incluye un sidecar PLE en IQ4_NL pensado para cargarse en RAM del host.

Se trata de un modelo de generacion de texto multilingue (en, ko, zh, ja) con licencia Apache-2.0, sin descargas ni likes en el momento de la consulta y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B, segun el nombre del modelo y los tags `moe`/`qwen4`/`qwen4exp`) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B totales y 3B activos |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B del nombre (no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | XQ v4.0 VXQ_T4F (4,125 bpw, trellis de 4 bits para MoE/Dense; cabecera y embeddings en Q8_0); sidecar PLE en IQ4_NL |
| Idiomas soportados | Ingles, coreano, chino y japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (shards); cuantizador XQ v4.0 / codec VTQ 1.0 |

## Arquitectura y entrenamiento

El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 con arquitectura de mezcla de expertos (MoE). Esta publicacion no es un entrenamiento nuevo, sino una cuantizacion del modelo base realizada con la herramienta XQ v4.0 y el codec VTQ 1.0 GGUF v3. El perfil VXQ_T4F emplea cuantizacion trellis/microscaling de 4 bits a 4,125 bits por peso, con la cabecera y los embeddings en Q8_0, y separa un sidecar PLE (n-gram embeddings) en IQ4_NL que se carga en RAM del host.

La cuantizacion esta optimizada para la ejecucion nativa con HMMA FP16 en GPUs Volta (sm_70), con un nucleo de 18,54 GiB en GPU y 10,74 GiB en RAM del host. La model card no detalla datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esa informacion no esta disponible. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidades multilingues limitadas a ingles, coreano, chino y japones segun los metadatos.
- Modelo de mezcla de expertos con activacion dispersa (A3B), pensado para reducir el coste de inferencia frente a un modelo denso del mismo tamano.
- Variante "uncensored": se presenta como un ajuste con menos rechazos de contenido, aunque la model card no detalla el proceso de desbloqueo.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Soporte de tool calling, agentes, vision o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat multilingue en ingles, coreano, chino y japones: el modelo puede atender conversaciones en esos cuatro idiomas, que coinciden con los idiomas declarados en la model card.
- Despliegue autoalojado en GPUs Volta: es adecuado para entornos con V100 (2x V100 con NVLink o GPUs de 24 GB o mas), donde el perfil VXQ_T4F aprovecha las instrucciones HMMA FP16 nativas.
- Investigacion sobre cuantizacion de MoE: sirve como referencia practica para medir la perdida de calidad de un esquema trellis de 4 bits con sidecar PLE en RAM del host.
- Evaluacion de motores CUDAXceed y sus forks por arquitectura: el checkpoint esta pensado para ejecutarse con VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed o BlackwellXceed, por lo que es util para comparar rendimiento entre generaciones de GPU.
- Prototipos conversacionales sin censura en entornos controlados: la variante "uncensored" reduce los rechazos en dominios creativos o de analisis sensible, siempre que el uso cumpla la licencia Apache-2.0 y las politicas aplicables.
- Despliegue en instancias cloud con GPU: la model card ofrece plantillas de un clic para Vast.ai y RunPod, lo que facilita pruebas de inferencia sin infraestructura propia.
- Integracion en pipelines de generacion de texto via API compatible con endpoints: el tag `endpoints_compatible` indica que puede exponerse como servicio de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de perplejidad para este checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada: el perfil VXQ_T4F declara 18,54 GiB de nucleo en GPU mas 10,74 GiB de sidecar PLE en RAM del host; el repo completo ocupa 31,4 GB (29,268 GiB en GGUF).
- GPU objetivo: Volta sm_70 (2x V100 con NVLink o GPUs de 24 GB o mas). La model card lista compatibilidad con forks para Turing (T4, 2080 Ti, Quadro RTX), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX 50, DGX Spark).
- GPU de consumo: el modelo esta optimizado para Volta y no se indica soporte explicito en RTX 4090 o similares; la compatibilidad con Ada se menciona a traves de AdaXceed, pero no hay datos de VRAM para ese perfil.
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks por arquitectura; tambien Vast.ai y RunPod mediante las plantillas enlazadas. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la libreria declarada es `cudaxceed`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XQ-Qwen4-35B-A3B-Uncensored-VXQ-T4F | 55.518.065.792 en metadatos (nombre: 35B-A3B MoE) | No disponible | Sin benchmarks publicados | Apache-2.0 | Repo de 31,4 GB; 0 descargas; motor CUDAXceed |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible (modelo base) | No disponible | No disponible | Apache-2.0 | Repo en Hugging Face |
| Qwen4-35B-A3B (familia base) | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone del modelo base como referencia directa. No hay datos suficientes para comparar rendimiento con otras alternativas.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay datos publicados de calidad tras la cuantizacion, por lo que no se puede cuantificar la perdida frente al modelo base.
- Etiqueta "uncensored": implica un filtrado de seguridad reducido, con mayor riesgo de generar contenido sensible; requiere politicas de uso y moderacion en produccion.
- Cobertura de idiomas limitada a en, ko, zh y ja; no se declara soporte de castellano.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones con contexto largo.
- Riesgo de alucinacion: no documentado por el autor; se aplican las advertencias habituales de los modelos generativos.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el archivo LICENSE; las variantes "uncensored" pueden requerir revision legal adicional segun el caso de uso.
- Dependencia de un motor especifico: la libreria `cudaxceed` y sus forks limitan la portabilidad frente a formatos GGUF estandar como llama.cpp.
- El sidecar PLE en IQ4_NL necesita 10,74 GiB de RAM del host, por lo que no basta con la VRAM de la GPU.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/XQ-Qwen4-35B-A3B-Uncensored-VXQ-T4F
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador XQ / VTQ: https://github.com/wjsghk7664/XQ
- Plantilla y guia de hardware en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai (plantilla de un clic): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Qwen4-35B-A3B-Uncensored-VXQ-T4F
- RunPod: https://runpod.io?ref=f5b5tjov
