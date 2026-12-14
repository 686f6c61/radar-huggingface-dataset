# eduardocintas/Swift-Qwen4-35B-A3B-exl3-3.17bpw

## Resumen

Swift Qwen4-35B-A3B es un ajuste fino (derivado post-entrenado) del modelo Qwen4-35B-A3B de Qwen, desarrollado por UkisAI. Su objetivo es reducir el "sobrepensamiento" (overthinking) del modelo base: genera muchas menos etiquetas think durante el razonamiento, manteniendo o mejorando la precision en tareas de codigo, matematicas, seguimiento de instrucciones y uso de agentes. Segun la model card, logra una reduccion mediana del 54,2% en tokens de pensamiento (48,2% de media) en Terminal-Bench 2.1, a la vez que supera al modelo base en varios benchmarks.

El modelo conserva la arquitectura del Qwen4-35B-A3B: un transformer MoE hibrido con atencion hibrida, orientado a tareas multimodales (pipeline image-text-to-text) y a razonamiento agentico. La model card menciona que el ajuste se realizo con destilacion on-policy contextual combinada con "adaptive entropy-sparing" y una variante de destilacion desacoplada por modulos especifica para la arquitectura MoE de atencion hibrida de Qwen4.

La ficha que nos ocupa, `eduardocintas/Swift-Qwen4-35B-A3B-exl3-3.17bpw`, es una cuantizacion EXL3 a 3,17 bits por peso del modelo Swift, publicada por un tercero (eduardocintas), no por UkisAI. Su relevancia practica es que permite ejecutar un modelo de 35B totales (con ~3B activos) en hardware mas modesto, a costa de cierta perdida de fidelidad respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion hibrida (qwen4_moe) |
| Parametros totales | 35B (nominal, segun nombre del modelo); 8.275.189.376 parametros de pesos completos en metadatos del Hub para esta cuantizacion |
| Parametros activos | ~3B (segun nombre "A3B"); valor exacto no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,17 bits por peso (esta version); existen GGUF y GSQ-RCO GGUF del modelo original de UkisAI |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3); compatible con transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atencion hibrida, disenado para tareas multimodales (image-text-to-text) y razonamiento agentico. El ajuste de UkisAI se apoya en dos trabajos: destilacion on-policy contextual (arXiv:2608.07935) y adaptive entropy-sparing (arXiv:2611.11901). La idea central es identificar tokens de alta entropia asociados a sobrepensamiento patologico y penalizarlos, sin recompensar directamente la brevedad del razonamiento. Ademas, se introduce una destilacion desacoplada por modulos: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y mejoras en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar la precision agentica de largo horizonte.

La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset de ajuste. La cuantizacion EXL3 a 3,17 bpw de esta ficha es una conversion de terceros; no se documentan en la informacion disponible los detalles del proceso de cuantizacion ni la calibracion empleada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) mas eficiente en tokens que el modelo base.
- Codigo: mejora reportada de +7,1pp en LiveCodeBench y +1,2pp en DeepSWE v1.1 frente al base.
- Matematicas: mejora de +1,3pp en AIME 2026.
- Seguimiento de instrucciones y razonamiento agentico: +7,0pp en Terminal-Bench 2.1.
- Capacidades multimodales de entrada (image-text-to-text), heredadas del modelo base.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo esta optimizado para Terminal-Bench, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y corrigen errores con menos tokens de razonamiento.
- Asistentes de codigo en IDE: la mejora en LiveCodeBench y su menor verbosidad lo hacen adecuado para autocompletado y refactorizacion con latencia reducida.
- Resolucion de problemas matematicos: util en tutoria o verificacion de calculos, con cadenas de razonamiento mas cortas que el base.
- Pipelines de CI/CD con agentes: su capacidad agentica y el menor consumo de tokens reducen coste por ejecucion en bucles de correccion automatica.
- Despliegue en hardware limitado: la cuantizacion EXL3 a 3,17 bpw permite servir un modelo de 35B totales en GPUs de gama alta de consumo, aunque con perdida de fidelidad.
- Prototipado de aplicaciones multimodales: al heredar el pipeline image-text-to-text, sirve para experimentar con entrada de imagenes y texto en local.
- Evaluacion comparativa de eficiencia de razonamiento: util para investigadores que estudian sobrepensamiento y tecnicas de destilacion.

## Benchmarks y rendimiento

Datos de la model card (media de cinco semillas, 0-4, en evaluaciones de un solo turno):

| Benchmark | Base | Swift | Reduccion media de tokens | Reduccion mediana de tokens |
|---|---|---|---|---|
| Terminal-Bench 2.1 | referencia | +7,0pp | 48,2% | 54,2% |
| LiveCodeBench | referencia | +7,1pp | no disponible | no disponible |
| AIME 2026 | referencia | +1,3pp | no disponible | no disponible |
| DeepSWE v1.1 | referencia | +1,2pp | no disponible | no disponible |

Los valores absolutos de cada benchmark no estan disponibles en la informacion proporcionada. Los datos corresponden al modelo Swift original de UkisAI, no a esta cuantizacion EXL3, cuyo rendimiento puede diferir.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 24,6 GB, por lo que la inferencia EXL3 requiere aproximadamente 24-26 GB de VRAM mas overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB) al limite, A6000 (48 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con contexto limitado; en GPUs de 16 GB probablemente no sin offloading.
- Opciones de despliegue: transformers con soporte EXL3; vLLM, llama.cpp u Ollama no estan confirmados para este formato (los GGUF del modelo original de UkisAI si serian compatibles con llama.cpp/Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B (esta cuantizacion EXL3) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Cuantizacion de terceros a 3,17 bpw |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 (segun model card) | Modelo original sin ajuste de eficiencia |
| Swift Qwen4-35B-A3B (original UkisAI) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Pesos completos y variantes GGUF/MLX |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion EXL3 a 3,17 bpw puede degradar la precision respecto al modelo Swift original; los benchmarks de la model card no corresponden a esta version.
- Es una publicacion de un tercero (eduardocintas); no hay garantia de fidelidad ni soporte por parte de UkisAI.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; el rendimiento fuera del ingles no esta garantizado.
- Longitud de contexto: no disponible; el contexto practico puede verse reducido por la VRAM necesaria con esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y los terminos de la model card original de UkisAI.
- El modelo aparece como `gated: true` en la model card original; el acceso puede requerir aceptacion de condiciones.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/eduardocintas/Swift-Qwen4-35B-A3B-exl3-3.17bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Swift original (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web de UkisAI: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Paper destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
