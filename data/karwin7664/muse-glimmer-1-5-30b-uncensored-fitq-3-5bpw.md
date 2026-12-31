# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw es un checkpoint cuantizado del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 bajo el esquema FITQ 1.0 (Fewest-Instruction Trellis Quantization). Su proposito principal es reducir el requisito de memoria del modelo original de 30B a unos 20 GiB de VRAM (formato efectivo de 15,66 GB, 3,50 bits por peso), manteniendo una ventana de contexto de 32 000 tokens y un perfil de calidad `fast`.

El checkpoint deriva de un modelo de la familia Muse-Glimmer y conserva la licencia Apache 2.0 del modelo base. El pipeline declarado en el Hub es `image-text-to-text`, por lo que el modelo está orientado a tareas multimodales de entrada imagen+texto y salida de texto, además de conversacion generica.

Su relevancia actual radica en la portabilidad de hardware: el formato FITQ está pensado para ejecutarse en GPUs CUDA `sm_70+` (Volta), `sm_80+` (Ampere) y Metal, con los repositorios CUDAXceed y forks por arquitectura como motores de inferencia. El modelo tiene 392 descargas y 0 likes en el Hub, y fue actualizado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal temporal (base Muse-Glimmer); arquitectura interna exacta no disponible |
| Parametros totales | 2.772.159.744 segun metadatos del Hub (el nombre del repositorio indica 30B; discrepancia no aclarada por el autor) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32 000 tokens (objetivo de la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,50 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (FITQ 1.0); el tag del repositorio incluye `gguf` |

El repo ocupa 17,1 GB y la cuantizacion efectiva se declara en 15,66 GB. El tamaño del repo y el presupuesto de VRAM (20 GiB) son coherentes con un modelo de orden 30B cuantizado a 3,50 bpw, mientras que el valor de parametros del Hub (2,77 mil millones) es incompatible con esa cifra y no viene explicado en la model card.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo original: no se especifica si es un transformer denso, híbrido o multimodal con vision encoder, ni el numero de capas, dimensiones o mecanismo de atencion. Lo que si se indica es que el modelo es multimodal (`image-text-to-text`), conversacional y que el checkpoint es una conversion cuantizada con la herramienta `fitq-Volta`, bajo el esquema FITQ 1.0 / FITQ-128 trellis quantizer & verifier.

Tampoco se detallan los datos de entrenamiento del modelo base: no hay informacion sobre el numero de tokens, composicion del dataset, uso de RLHF/DPO ni tecnicas como decodificacion especulativa. El proceso de cuantizacion se declara verificado (`fitq verify PASS`, resultado truncado en la model card) y dirigido a ejecucion portable en CUDA `sm_70+`, `sm_80+` y Metal, con un filtro de calidad `fast` y un contexto objetivo de 32 000 tokens. La naturaleza "Uncensored" del modelo base sugiere que se ha aplicado un ajuste alineado para reducir rechazos en contenido sensible, aunque el autor no aporta detalles metodologicos.

## Capacidades

- Generacion de texto en modalidad conversacional multi-turno.
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`).
- Ventana de contexto declarada de 32 000 tokens.
- Ejecucion portable en GPU CUDA `sm_70+` (Volta), `sm_80+` (Ampere) y Metal, mediante motores compatibles CUDAXceed y sus forks por arquitectura.
- Cuantizacion trellis altamente comprimida (3,50 bpw) pensada para desplegar modelos grandes en GPUs de 20 GiB.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think), audio u otras capacidades especiales: no disponibles en la informacion.

## Casos de uso

- **Asistente conversacional multimodal en GPU de gama profesional**: el modelo puede gestionar conversaciones con imagenes (por ejemplo, analisis de capturas o documentos escaneados) en una RTX A4500 de 20 GB, lo que permite desplegar una alternativa local sin recurrir a API externas mientras se respeta el presupuesto de VRAM declarado de 20 GiB.
- **Chat de contexto largo (hasta 32 000 tokens)**: util para resumen y pregunta-respuesta sobre documentos extensos o hilos de conversacion largos, dado el contexto objetivo de 32k indicado por el autor.
- **Investigacion sobre cuantizacion de modelos grandes**: el checkpoint sirve como caso practico para evaluar la fidelidad de FITQ 1.0 a 3,50 bpw frente al modelo base de 30B, usando el verificador `fitq` y comparando perplejidad o salidas cualitativas.
- **Desarrollo con motores CUDAXceed y forks por arquitectura**: permite probar el ecosistema de ejecucion (Volta, Ampere, Ada, Hopper, Blackwell) sobre un modelo multimodal real, usando los tags `sm_86` y `rtx-a4500` como referencia de perfil de hardware.
- **Prototipos de aplicaciones de vision-lenguaje en entornos con GPU Ampere**: las tareas de descripcion de imagenes, extraccion de informacion de documentos o moderacion asistida pueden ejecutarse en GPUs como la A100 o la RTX 30 series, dado el soporte declarado para `sm_80/86`.
- **Aplicaciones orientadas a contenido sin restricciones de alineacion**: por su herencia del modelo base "Uncensored", puede emplearse en escenarios creativos o de investigacion donde se quiera reducir rechazos, siempre que las condiciones de la licencia Apache 2.0 y las politicas del producto lo permitan.
- **Presupuesto de inferencia limitado**: con 15,66 GB efectivos de pesos y KV en `q8`, es una opcion realista para despliegue local en una unica GPU de 20-24 GB frente a las necesidades mucho mayores del modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona verificacion de integridad (`fitq verify PASS`) pero no incluye tablas de MMLU, HumanEval, GSM8K ni otras metricas comparativas.

## Requisitos de hardware

- VRAM estimada: 20 GiB segun la model card, con un presupuesto de pesos de 15,66 GB (3,50 bpw) y KV cache cuantizado en `q8`.
- GPU de referencia declarada: NVIDIA RTX A4500 de 20 GB (`sm_86`).
- Compatibilidad declarada: CUDA `sm_70+` (Volta), `sm_80+` (Ampere) y Metal; hay forks especificos para Volta, Turing, Ampere, Ada, Hopper y Blackwell.
- GPUs recomendadas: RTX A4500 20 GB (objetivo), A100, H100, RTX 30/40/50 series y GPUs profesionales compatibles segun los repositorios CUDAXceed.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas (por ejemplo, RTX 3090 o 4090) con el formato de 3,50 bpw; en GPUs de 16 GB no se garantiza, ya que el propio autor fija un presupuesto de 20 GiB.
- Opciones de despliegue: los motores propios del ecosistema Xceed (CUDAXceed y forks por arquitectura) y `fitq-Volta`, con soporte declarado de Metal; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw | 30B (segun nombre) / 2,77B segun Hub | 32k | FITQ `.fitq` | Apache 2.0 | Hugging Face (392 descargas) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | Pesos del modelo base | Apache 2.0 | Hugging Face |
| Otros modelos de ~30B cuantizados a 3-4 bpw | ~30B | 4k-32k | GGUF / otros | variable | no disponible |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. El modelo mas directamente comparable es su modelo base, que comparte licencia Apache 2.0 pero requiere una VRAM sustancialmente mayor al no estar cuantizado.

## Limitaciones y advertencias

- El modelo deriva de un modelo base marcado como "Uncensored"; es previsible una menor tasa de rechazos ante contenido sensible, con el consiguiente riesgo de salidas no deseadas en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas por el autor del checkpoint.
- La cuantizacion a 3,50 bpw con perfil `fast` introduce perdidas de calidad frente al modelo original, y no se reportan metricas de fidelidad.
- Inconsistencia de metadatos: el Hub declara 2.772.159.744 parametros mientras el nombre del repositorio indica 30B; el usuario debe verificar el tamaño real antes de planificar hardware.
- Arquitectura y datos de entrenamiento no documentados: no se puede evaluar el sesgo del modelo ni su comportamiento multilingue.
- Idiomas soportados no indicados; se recomienda validar el idioma objetivo antes de desplegar.
- La ejecucion depende del ecosistema Xceed (CUDAXceed y forks), con menor madurez y comunidad que vLLM, llama.cpp u Ollama; no se garantiza interoperabilidad con otras herramientas.
- Licencia Apache 2.0: permite uso comercial, pero deben verificarse los terminos del modelo base y los componentes de terceros incluidos en los repositorios de inferencia.
- El contexto de 32k es el objetivo declarado de la configuracion de cuantizacion; el comportamiento real en contextos largos no esta verificado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FMuse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed-Dense , https://github.com/wjsghk7664/VoltaXceed-Dense , https://github.com/wjsghk7664/TuringXceed-Dense , https://github.com/wjsghk7664/AdaXceed-Dense , https://github.com/wjsghk7664/HopperXceed-Dense , https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantizacion: https://github.com/wjsghk7664/fitq-Volta
