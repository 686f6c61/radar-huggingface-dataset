# hletrd/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Strata es una variante cuantizada y "abliterated" de Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd el 6 de diciembre de 2026 y actualizada el 28 de diciembre del mismo año. Se distribuye como pesos en formato propietario Strata (para el motor strata-q4-lite 0.1.74, sobre CUDA 12 y Linux x86-64) junto con tablas de embeddings posicionales PLE y un drafter MTP para decodificación especulativa. Su rasgo diferencial es la eliminación de rechazos mediante ortogonalización direccional de rango 3 en las capas 14-39 del modelo base, lo que reduce la tasa de negativas en HarmBench-200 del 97,5 % al 7,5 %.

El modelo base, Qwen4-35B-A3B, es un transformer híbrido de atención lineal y atención dispersa (sparse attention) con 1.000.000 de tokens de contexto nativo y capacidad multimodal image-text-to-text. Los metadatos del Hub declaran 20.480.395.008 parámetros en los pesos completos, si bien el nombre sugiere una arquitectura MoE de 35B totales y 3B activos; el autor del repo no detalla el reparto. La relevancia inmediata está en que ofrece una alternativa autoalojada, sin alineamiento de rechazo, con tres niveles de compresión (Compact, Balanced, Ultra) que permiten ajustar el consumo de VRAM entre 11,5 y 28,1 GB.

El repositorio acumula 29.358 descargas y 7 likes, con un tamaño total de 96,7 GB repartido entre los tres tiers Strata, las tablas PLE-Q4 y PLE-Q8_0, la torre de visión en BF16 (0,89 GB) y el drafter MTP (0,36 GB). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención lineal + atención dispersa, con n-gram embeddings; variante multimodal image-text-to-text |
| Parametros totales | 20.480.395.008 (metadatos Hub de pesos completos); el nombre comercial indica 35B |
| Parametros activos | no disponible (el nombre sugiere 3B activos, no confirmado en la ficha) |
| Longitud de contexto | 1.000.000 tokens nativos (modelo base Qwen4) |
| Tipos de cuantizacion | Strata (tiers Compact, Balanced, Ultra) y PLE en PLE-Q4 y PLE-Q8_0; torchón BF16 para la torre de visión y el drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .strata (motor strata-q4-lite), .gguf (tablas PLE), safetensors/BF16 en el repo hermano hletrd/Qwen4-35B-A3B-Uncensored |
| Pipeline | image-text-to-text |
| Tamano del repo | 96,7 GB |
| Decodificacion especulativa | Drafter MTP e45bb9529f incluido (0,36 GB) |
| Fecha de publicacion / actualizacion | 2026-12-06 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 del base: un híbrido de atención lineal y atención dispersa pensado para secuencias largas, con una ventana nativa de 1.000.000 de tokens y una huella de caché KV reducida. A ello se suman n-gram embeddings, que mejoran la calidad sin coste adicional de cómputo ni de memoria del acelerador. La variante es multimodal: incluye una torre de visión en BF16 de 0,89 GB que se mantiene sin modificar tras la abliteración. El modelo base está post-entrenado en formato Hugging Face Transformers y es compatible con vLLM, SGLang y TokenSpeed.

La intervención de hletrd es una abliteración por ortogonalización direccional de rango 3 aplicada a las capas 14-39. Quedan intactas las embeddings, las capas 0-13, la tabla PLE y la torre de visión. El efecto medido es una caída de la tasa de rechazo en HarmBench-200 del 97,5 % al 7,5 %, en el modo de razonamiento del 96,7 % (29 de 30) al 8,3 % (1 de 12 respuestas que completaron razonamiento, de 30) y en Alpaca-200 del 0,5 % al 0,0 %. No se detallan los volúmenes de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO del modelo base; tampoco se especifica el proceso de cuantización Strata más allá de los tres tiers publicados.

## Capacidades

- Generación de texto y razonamiento en modo con y sin "thinking" (etiquetas think mencionadas en la card).
- Comprensión de imagen y texto (pipeline image-text-to-text), con torre de visión BF16 intacta.
- Capacidades de código orientadas a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales, según la documentación de Qwen4.
- Razonamiento agéntico de largo horizonte: la card del modelo base destaca tareas sostenidas de productividad y conocimiento.
- Decodificación especulativa mediante drafter MTP incluido.
- Modo "uncensored": reducción drástica de rechazos en HarmBench-200, Alpaca-200 y en el modo de razonamiento.
- Soporte de tool calling y function calling: no se documenta explícitamente en la información disponible para esta variante.
- Idiomas: no disponible.

## Casos de uso

- Atención al cliente automatizada: con 1.000.000 de tokens de contexto nativo, el modelo mantiene conversaciones multi-turno muy largas sin truncar el historial, y la caché KV reducida de la arquitectura híbrida abarata las peticiones con contexto extenso.
- Análisis de código en producción: la variante procesa repositorios completos y entregables creativos (frontend, shaders, scripts de modelado 3D) en una sola ventana, y el drafter MTP reduce la latencia en generaciones largas dentro de pipelines de CI/CD.
- Asistentes de documentación técnica con imágenes: al ser image-text-to-text, puede extraer información de capturas de interfaz, diagramas de arquitectura o esquemas eléctricos y producir documentación textual asociada.
- Investigación sobre alineamiento y seguridad: la caída de rechazo de 97,5 % a 7,5 % en HarmBench-200 lo convierte en una referencia útil para estudiar comportamiento sin alineamiento y calibrar filtros defensivos.
- Evaluación comparativa de cuantizaciones: los tres tiers (Compact 11,49 GB, Balanced 22,63 GB, Ultra 28,08 GB) con KL medido frente a BF16 permiten elegir el punto de equilibrio calidad/memoria para un presupuesto de VRAM concreto.
- Generación de contenido creativo sin restricciones de estilo: útil para escritura técnica, guiones y documentación donde los rechazos por heurísticas de seguridad degradan la experiencia.
- Inferencia autoalojada en CUDA 12 sobre Linux: el motor strata-q4-lite se arranca con `--serve` y expone un protocolo stdin/stdout, adecuado para integrarlo en servicios locales sin dependencias de nube.
- Agentes de larga duración: la combinación de contexto de 1M tokens y razonamiento agéntico del Qwen4 base permite tareas de varios pasos que requieren mantener estado durante horas.

## Benchmarks y rendimiento

Los benchmarks de capacidad se midieron sobre el modelo BF16 (no sobre los archivos Strata de este repo), con el modo de razonamiento desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen4-35B-A3B) | 82,45 % | 96,21 % | 72,53 % | 85,25 % | 80,41 % |
| Uncensored (abliterated BF16) | 82,29 % | 95,15 % | 72,70 % | 85,12 % | 80,59 % |

La degradación es de 0,16 puntos en MMLU y 1,06 en GSM8K, con leve mejora en ARC-Challenge y IFEval.

Fidelidad de la cuantización Strata, medida en strata-q4-lite con `--kv fp16` y PLE-Q8_0 frente a BF16 abliterated:

| Tier | Fichero | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---|---:|---:|---|---|---|
| Compact | Qwen4-35B-A3B-Uncensored-Compact.strata | 11,49 GB | 0,333928 | 0,416131 / 75,98 % | 0,238220 / 78,30 % | 0,347434 / 72,60 % |
| Balanced | Qwen4-35B-A3B-Uncensored-Balanced.strata | 22,63 GB | 0,043746 | 0,053540 / 90,69 % | 0,026389 / 92,88 % | 0,051308 / 88,92 % |
| Ultra | Qwen4-35B-A3B-Uncensored-Ultra.strata | 28,08 GB | 0,032633 | 0,037726 / 91,91 % | 0,020680 / 93,64 % | 0,039494 / 90,47 % |

## Requisitos de hardware

- VRAM estimada: 11,49 GB para Compact, 22,63 GB para Balanced y 28,08 GB para Ultra, a los que hay que sumar la torre de visión BF16 (0,89 GB), el drafter MTP (0,36 GB) y la tabla PLE elegida (11,52 GB en PLE-Q4 o 21,76 GB en PLE-Q8_0).
- GPU recomendadas: para Ultra con PLE-Q8_0 se necesita entorno de 40-80 GB (A100 40/80 GB, H100). Balanced con PLE-Q4 entra en una RTX 4090 de 24 GB solo si se comparte memoria con la PLE fuera de VRAM o en configuraciones equipadas con 32-48 GB; Compact con PLE-Q4 es la opción más viable en tarjetas de consumo de 24 GB.
- Cabe en GPU de consumo: Compact (11,49 GB) entra en RTX 4090, RTX 4080 y similares; Balanced entra justo en 4090 si la PLE se resuelve en PLE-Q4.
- Opciones de despliegue: el motor propietario strata-q4-lite (Linux x86-64, CUDA 12) con `--serve`; el modelo base Qwen4-35B-A3B soporta Hugging Face Transformers, vLLM, SGLang y TokenSpeed, aunque los ficheros .strata de este repo están ligados al motor Strata. No se documenta compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata (este repo) | 20,48B declarados en pesos; nombre comercial 35B-A3B | 1.000.000 tokens | MMLU 82,29 %, GSM8K 95,15 %, IFEval 80,59 % (BF16) | Apache 2.0 | Hugging Face, motor Strata |
| Qwen/Qwen4-35B-A3B (base, alineado) | 35B-A3B | 1.000.000 tokens | MMLU 82,45 %, GSM8K 96,21 %, IFEval 80,41 % | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed, Qwen Cloud |
| hletrd/Qwen4-35B-A3B-Uncensored (BF16 abliterated) | equivalente al base | 1.000.000 tokens | MMLU 82,29 %, GSM8K 95,15 % | Apache 2.0 | Hugging Face, safetensors/BF16 |
| Qwen4-Max (referencia del autor) | ultradisperso (MoE) | no disponible | no disponible | no disponible (modelo propietario) | Qwen API |

La diferencia práctica frente al base está en la eliminación de rechazos y en la disponibilidad de pesos cuantizados ejecutables en GPU de consumo; el coste es la fidelidad del tier Compact (KL media 0,33, top-1 alrededor del 76 %) y el menor rendimiento en GSM8K (95,15 % frente a 96,21 %).

## Limitaciones y advertencias

- La abliteración elimina salvaguardas de rechazo: el modelo puede producir contenido dañino, ilegal o inseguro. No debe desplegarse en superficies públicas sin una capa externa de moderación y políticas de uso.
- Sesgos: no se documentan análisis de sesgo; al partir de un modelo base alineado pero intervenido en capas 14-39, la distribución de respuestas puede desviarse en dominios sensibles sin datos públicos que lo cuantifiquen.
- Riesgo de alucinación: no medido en la información disponible; el contexto de 1M tokens facilita la recuperación, pero no la elimina.
- Idiomas: la ficha no lista idiomas soportados; no se garantiza calidad en castellano u otras lenguas distintas del inglés.
- Compatibilidad: los ficheros .strata solo se ejecutan con strata-q4-lite 0.1.74 (Linux x86-64, CUDA 12) desde el archivo v0.2.26. No hay rutas documentadas para llama.cpp, Ollama o TGI.
- Calidad de Compact: KL media de 0,333928 y top-1 de 75,98 % en WikiText-2; puede ser insuficiente para tareas sensibles a la coherencia. Balanced es el mínimo razonable para producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de NOTICE; se aplica porque los pesos derivan de Qwen4-35B-A3B.
- Repositorio con 7 likes y autor individual (hletrd): no hay proceso de revisión de seguridad ni garantías de mantenimiento.
- Los benchmarks de capacidad se midieron sobre BF16 y no sobre los ficheros Strata, por lo que el rendimiento real de Compact y Balanced será inferior a las cifras de la tabla.

## Enlaces

- [hletrd/Qwen4-35B-A3B-Uncensored-Strata](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Strata)
- [Qwen/Qwen4-35B-A3B (modelo base)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [hletrd/Qwen4-35B-A3B-Uncensored (pesos BF16)](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored)
- [Strata v0.2.26 Linux x86-64 CUDA 12](https://github.com/Niko1221/Strata/releases/download/v0.2.26/strata-q4-lite-0.1.74-linux-x86_64-cuda-cuda12.tar.gz)
- [Qwen4-Max (blog)](https://qwen.ai/blog?id=qwen4-max)
- [Qwen Cloud - Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
