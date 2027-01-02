# karwin7664/XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win16G

## Resumen
XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win16G es un checkpoint cuantizado en GGUF v3 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario karwin7664. Se trata de una variante "uncensored" del modelo Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de aproximadamente 55.500 millones de parametros totales. La cuantizacion se ha realizado con la herramienta XQ v4.0 y el preset ATXQ Win16G, disenado especificamente para encajar en GPUs de 16 GB de VRAM.

El modelo esta pensado para su uso con el motor de inferencia CUDAXceed y sus forks por arquitectura (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed), que ofrecen ejecucion nativa sobre CUDA en distintas generaciones de GPU NVIDIA. El repo ocupa 25,5 GB e incluye tanto el nucleo cuantizado como un sidecar PLE cuantizado en IQ4_NL que se carga en RAM del host.

La relevancia principal de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo con 16 GB de VRAM, a costa de depender de un ecosistema de inferencia especifico (cudaxceed) y de un formato de cuantizacion poco extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer, segun el modelo base Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XQ v4.0 ATXQ Win16G: expertos enrutados ATXQ_T2P5, capas densas NVFP4, LM head/embeddings Q8_0, sidecar PLE IQ4_NL |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (libreria cudaxceed) |

## Arquitectura y entrenamiento
El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo MoE de la familia Qwen4 con 55.518.065.792 parametros totales segun los metadatos del Hub. La model card del checkpoint cuantizado no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas como RLHF o DPO; toda esa informacion corresponde al modelo base, que no se incluye en esta ficha.

La innovacion principal de este checkpoint reside en la cuantizacion: el preset ATXQ Win16G aplica ATXQ_T2P5 a los expertos enrutados, NVFP4 a las capas densas y Q8_0 a la LM head y los embeddings, con un nucleo de 12,98 GiB en VRAM y un sidecar PLE en IQ4_NL de 10,74 GiB que se carga en RAM del host. Esta separacion permite ajustar la huella de VRAM a 16 GB manteniendo precisiones distintas segun el tipo de capa.

## Capacidades
- Generacion de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Soporte multilingue limitado a ingles, coreano, chino y japones segun las etiquetas del modelo.
- Modelo "uncensored": el autor indica que se ha eliminado o reducido el filtrado de contenido del modelo base, aunque no se documenta el metodo.
- Uso como modelo base para cuantizacion adicional (tag base_model:quantized).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso
- Despliegue en estaciones de trabajo con GPU de 16 GB: el preset Win16G esta disenado para encajar en GPUs como RTX 4060 Ti 16G, 4080S, 5060 Ti 16G, 5070 Ti o 5080, tanto en Windows (WDDM) como en Linux.
- Experimentacion con modelos MoE grandes en hardware de consumo: permite evaluar un MoE de 55.500 millones de parametros totales sin acceso a GPUs de datacenter.
- Generacion de texto multilingue en ingles, coreano, chino y japones en aplicaciones internas o de investigacion.
- Trabajos de investigacion sobre contenido no filtrado: el caracter "uncensored" lo hace adecuado para estudios academicos sobre sesgos y comportamiento de modelos sin salvaguardas.
- Inferencia en entornos airegapped con CUDAXceed o sus forks: al ser un GGUF v3 empaquetado con todos los shards (incluido el sidecar PLE), la carga es autocontenida una vez instalado el runtime.
- Evaluacion comparativa de esquemas de cuantizacion: sirve como caso de estudio de una cuantizacion hibrida (ATXQ_T2P5 + NVFP4 + Q8_0 + IQ4_NL) frente a GGUF convencionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: el preset esta disenado para encajar en GPUs de 16 GB. El nucleo cuantizado ocupa 12,98 GiB en VRAM y el sidecar PLE IQ4_NL (10,74 GiB) se carga en RAM del host; el tamano total del GGUF es de aproximadamente 23,706 GiB.
- GPUs objetivo declaradas: RTX 4060 Ti 16G, RTX 4080S, RTX 5060 Ti 16G, RTX 5070 Ti y RTX 5080 (Windows WDDM y Linux).
- Cabe en GPU de consumo: si, en las GPUs de 16 GB citadas, siempre que se disponga de al menos 10,74 GiB adicionales de RAM del host para el sidecar.
- Opciones de despliegue: CUDAXceed (hub unificado, NVIDIA sm_61 a sm_121a) y sus forks por arquitectura: TuringXceed (sm_75), AmpereXceed (sm_80/86), AdaXceed (sm_89), HopperXceed (sm_90a), BlackwellXceed (sm_100a/103a/120a/121a) y VoltaXceed (sm_70). La model card tambien enlaza plantillas de despliegue en Vast.ai y RunPod.
- Herramienta de cuantizacion: XQ / VTQ 1.0 (codec GGUF v3).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win16G | 55.518.065.792 totales | no disponible | Apache-2.0 | CUDAXceed y forks | Hugging Face (0 descargas, 0 likes) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Apache-2.0 | Se desconoce; es el modelo base sin cuantizar | Hugging Face |
| Otros modelos MoE de la familia Qwen4-35B-A3B | 55.518.065.792 totales (segun metadatos del base) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otras cuantizaciones del mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion agresiva (ATXQ_T2P5 en expertos, NVFP4 en capas densas, Q8_0 en head, IQ4_NL en el sidecar) puede degradar la calidad respecto al modelo base; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El modelo es "uncensored": carece de salvaguardas habituales, por lo que puede generar contenido inapropiado o danino y no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion y sesgos inherentes al modelo base y al proceso de cuantizacion; no se documentan evaluaciones de sesgo.
- Idiomas limitados a en, ko, zh y ja; no hay soporte declarado de castellano.
- Dependencia de un ecosistema especifico (CUDAXceed y sus forks) y de un codec de cuantizacion propio (XQ v4.0 ATXQ), poco extendido en el ecosistema general de GGUF (llama.cpp, Ollama, vLLM).
- El autor no documenta longitud de contexto, datos de entrenamiento ni parametros activos del MoE.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar el aviso legal y las condiciones derivadas del caracter "uncensored" y del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que supone poca validacion comunitaria.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/karwin7664/XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win16G)
- [Modelo base en Hugging Face](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [CUDAXceed (repositorio)](https://github.com/wjsghk7664/CUDAXceed)
- [CUDAXceed GPU Setup & Simulator](https://wjsghk7664.github.io/CUDAXceed/)
- [CUDAXceed Discussions & Benchmarks](https://github.com/wjsghk7664/CUDAXceed/discussions)
- [CUDAXceed en X (@CudaXceed)](https://x.com/CudaXceed)
- [Patrocinio del proyecto](https://github.com/sponsors/wjsghk7664)
- [Plantilla de despliegue en Vast.ai](https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Qwen4-35B-A3B-Uncensored-ATXQ-Win16G)
- [RunPod](https://runpod.io?ref=f5b5tjov)
- [Repositorio de plantillas CUDAXceed Cloud](https://github.com/wjsghk7664/cudaxceed-cloud)
- [TuringXceed](https://github.com/wjsghk7664/TuringXceed)
- [AmpereXceed](https://github.com/wjsghk7664/AmpereXceed)
- [AdaXceed](https://github.com/wjsghk7664/AdaXceed)
- [HopperXceed](https://github.com/wjsghk7664/HopperXceed)
- [BlackwellXceed](https://github.com/wjsghk7664/BlackwellXceed)
- [VoltaXceed](https://github.com/wjsghk7664/VoltaXceed)
- [XQ / VTQ (herramienta de cuantizacion)](https://github.com/wjsghk7664/XQ)
