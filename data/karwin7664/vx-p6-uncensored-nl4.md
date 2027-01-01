# karwin7664/VX-P6-Uncensored-NL4

## Resumen

VX-P6-Uncensored-NL4 es una cuantización personalizada de 4 bits no lineales del modelo Qwen/Qwen3.8-Flash-Next, en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se distribuye en formato GGUF con el esquema propietario `NL4_16` (códec no lineal de 16 niveles aplicado a las proyecciones gate y up) combinado con `IQ4_NL` en las proyecciones down, calibrado sobre 300.000 tokens del corpus sin censura. El resultado ocupa 71,26 GB en shards de GPU más 28,80 GB en memoria RAM para los embeddings PLE en IQ4_NL, con un peso efectivo de 4,36 bits por parámetro (sin contar PLE).

El modelo base pertenece a la familia qwen4exp de Qwen, con arquitectura MoE y un total de 176.943.899.520 parámetros según los metadatos del Hub. Incluye soporte de decodificación especulativa mediante `mtp.vxd` (multi-token prediction), lo que acelera la fase de decode. Está pensado para despliegue en GPUs de la gama de 80 GB VRAM, con especial énfasis en Volta (V100) mediante el motor VoltaXceed, y es relevante ahora porque demuestra cómo cuatizar modelos MoE de gran tamaño en formatos no lineales que aprovechan Tensor Cores en arquitecturas antiguas sin perder demasiada calidad.

El proyecto forma parte del ecosistema Xceed (CUDAXceed y sus forks por arquitectura: VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). La licencia es `qwen-community-1.0` (marcada como `other` en el Hub), lo que implica revisar los términos comunitarios de Qwen antes de un uso comercial. Los idiomas declarados son inglés, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia qwen4exp) con decodificacion especulativa MTP (`mtp.vxd`) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (benchmarks de prefill hasta 32K) |
| Tipos de cuantizacion | NL4_16 (gate/up) + IQ4_NL (down y PLE); ~4,36 bpw sin PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (`other` en el Hub) |
| Formato de pesos | GGUF (5 shards, 71,26 GB GPU) + PLE IQ4_NL en RAM (28,80 GB) + `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de la familia qwen4exp del modelo base Qwen/Qwen3.8-Flash-Next. La variante sin censura proviene de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez se cuantizó en GGUF por mradermacher antes de servir como base para esta recuantización. La innovación técnica principal es el formato `NL4_16`: un códec no lineal de 16 niveles aplicado a las proyecciones `gate` y `up` de los expertos, con empaquetado L4 y decodificación nativa en VoltaXceed (incluye un mecanismo de shared-unpack MoE prefill en `sm_70`). Las proyecciones `down` y los embeddings PLE usan `IQ4_NL` estándar.

No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO. La calibración de la cuantización sí está documentada: 300.000 tokens procedentes del corpus sin censura. El modelo integra decodificación especulativa mediante `mtp.vxd` (multi-token prediction), lo que aporta aproximadamente un +7,7 % de throughput en decode respecto a la variante T4 PP-5 según los benchmarks del autor. No es compatible con `llama.cpp` estándar, ya que los tipos `NL4_*` solo los decodifica VoltaXceed (>= v0.1.3).

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento de multiples pasos y generacion de codigo (capacidades heredadas del modelo base Qwen3.8-Flash-Next).
- Decodificacion especulativa integrada mediante `mtp.vxd` para acelerar la inferencia.
- Despliegue en GPUs antiguas (Volta V100) con Tensor Cores nativos mediante decodificacion no lineal `NL4_16`.
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- Variante sin censura: rechazos reducidos en contenido sensible respecto al modelo base.
- MoE con enrutamiento dinamico a expertos, aunque el numero de expertos activos no esta documentado en la informacion disponible.
- Tool calling y function calling: no documentado explicitamente en la model card.

## Casos de uso

- Inferencia en clusters de V100: el modelo esta optimizado para ejecutarse en 5 x V100-SXM2-16GB (80 GB totales) con decodificacion a 173,58 tok/s y prefill S4 de hasta 3.680 tok/s a 32K. Aprovecha GPUs Volta que otros motores modernos descartan por incompatibilidad de tipos cuantizados.
- Servicio conversacional multilingue (en/ko/zh): util para aplicaciones de atencion al cliente en esos idiomas, con bajo rechazo en temas sensibles gracias a la variante uncensored.
- Investigacion sobre cuantizacion no lineal: permite validar empíricamente el impacto del esquema `NL4_16` frente a `IQ4_XS`/`IQ4_NL` estándar en modelos MoE grandes.
- Evaluacion de decodificacion especulativa: `mtp.vxd` permite medir el impacto de multi-token prediction en throughput de decode sobre MoE de 177B de parametros.
- Despliegue en infraestructura CUDAXceed: el ecosistema CUDAXceed/VoltaXceed ofrece un runtime unificado con soporte multi-arquitectura (`sm_61..sm_121a`) para el mismo artefacto cuantizado.
- Prototipado de agentes conversacionales sin restricciones de contenido: util en escenarios de investigacion sobre alineacion, evaluacion de seguridad o generacion de datos sinteticos sin filtrado.
- Benchmark de MoE grande en hardware de gama media: con 80 GB repartidos en varias GPUs de 16 GB, permite comparar frente a variantes T4/IQ4XS para medir trade-offs de calidad y velocidad.

## Benchmarks y rendimiento

| Hardware y modo | VRAM misses | Decode (#120, 512t, + mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|---:|
| 5x V100-16GB (80 GB, `--stages auto` PP-5) | 0 | 173,58 tok/s (+7,7 vs T4 PP-5) | 2.162,4 / 3.526,0 / 3.680,2 tok/s (8,91 s a 32K) |
| 5x V100-16GB (80 GB, `--parallel hybrid --split 10` PIX 1+4) | 0 | 164,59 tok/s | usar `--stages auto` para S4 prefill |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los unicos datos verificados son los del throughput en 5x V100-SXM2-16GB a 1.053 MHz con 1 PIX x8 + 4 NVLink.

## Requisitos de hardware

- VRAM: 80 GB en GPU (5 shards que suman 71,26 GB) mas 28,80 GB adicionales en RAM para los embeddings PLE en `IQ4_NL`.
- GPU recomendadas: 5 x V100-SXM2-16GB verificadas (80 GB totales). El ecosistema Xceed soporta adicionalmente Ampere (A100), Ada (RTX 40 / L40S / RTX 6000 Ada), Hopper (H100, H200) y Blackwell (B200/RTX PRO 6000) mediante los forks correspondientes.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en tarjetas de 32/48 GB. Requiere configuracion multi-GPU o GPUs de 80 GB.
- Opciones de despliegue: VoltaXceed >= v0.1.3 (`./build-volta/vx chat` o `vx serve`), CUDAXceed y sus forks por arquitectura. No compatible con `llama.cpp` estandar para los tipos `NL4_*`.
- Latencia y throughput medidos (5x V100, PP-5): decode 173,58 tok/s, prefill 32K en 8,91 s (3.680,2 tok/s).
- Requiere NVLink/PCIe configuracion como 1 PIX x8 + 4 NVLink segun el benchmark publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL4 | 176,9 B (MoE) | no disponible | NL4_16 + IQ4_NL (~4,36 bpw sin PLE) | qwen-community-1.0 | Solo VoltaXceed/CUDAXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible (mismo base) | no disponible | IQ4_XS + IQ4_NL | qwen-community-1.0 | llama.cpp compatible |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | mismo base | no disponible | GGUF estandar | qwen-community-1.0 | llama.cpp |
| Qwen/Qwen3.8-Flash-Next (base sin cuantizar) | 176,9 B | no disponible | BF16 | qwen-community-1.0 | Multiples runtimes |

## Limitaciones y advertencias

- La variante "Uncensored" reduce los rechazos en contenido sensible, lo que puede incrementar el riesgo de alucinaciones y de generar contenido no deseado; requiere politicas de moderacion aguas arriba en produccion.
- El formato `NL4_16` es propietario del ecosistema Xceed: no es portable a `llama.cpp`, vLLM, TGI ni Ollama. Si se necesita portabilidad, hay que usar la variante T4 (`IQ4_XS` + `IQ4_NL`).
- No se han publicado benchmarks de calidad (MMLU, HumanEval, etc.) en la informacion disponible, por lo que el impacto de la cuantizacion no lineal sobre la precision del modelo base no es cuantificable con los datos ofrecidos.
- Requiere RAM adicional (28,80 GB) para los embeddings PLE, lo que eleva los requisitos totales a ~100 GB entre GPU y RAM.
- Licencia `qwen-community-1.0` con nombre `other`: revisar los terminos comunitarios de Qwen antes de uso comercial, ya que no es una licencia permisiva standard.
- Idiomas soportados limitados a en/ko/zh; el castellano no esta declarado como idioma soportado.
- El numero de parametros activos no esta documentado, por lo que no se puede estimar con precision la latencia en funcion del coste por token.
- La model card incluye enlaces a servicios externos (Vast.ai, RunPod) con codigos de referido y un numero cuantioso de repositorios del ecosistema Xceed; el modelo depende del motor VoltaXceed >= v0.1.3, no verificado de forma independiente en los datos disponibles.
- El repositorio ocupa 102 GB, lo que implica una descarga y almacenamiento considerables antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Modelo base (sin cuantizar): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizacion GGUF intermedia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Deploy 1-click Vast.ai (enlace con referido): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-Uncensored-NL4
- Deploy RunPod (enlace con referido): https://runpod.io?ref=f5b5tjov
- X / Twitter: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
