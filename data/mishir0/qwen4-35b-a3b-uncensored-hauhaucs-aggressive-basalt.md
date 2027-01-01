# mishir0/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt

## Resumen
Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt es una conversión cuantizada, realizada por un tercero (mishir0), del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, que a su vez deriva del Qwen/Qwen4-35B-A3B. Se trata de un modelo multimodal (image-text-to-text) de arquitectura Mixture of Experts (MoE), con 35 000 millones de parámetros totales y 3 000 millones activos según su nomenclatura, orientado a generación de texto e imagen-texto.

La conversión emplea el formato propietario Basalt v2 (`.basalt`), una cuantización NVFP4 con método RTN (round-to-nearest, sin calibración) para los 40 expertos enrutados (40 x 256), junto con un layout canónico de una sola copia (`--one-copy`), cuantización Q8 para las proyecciones densas y la cabeza de salida, FP8 para hyper-connections y un drafter DFlash 2 de RadixArk para decodificación especulativa. El repo ocupa 44,5 GB.

Es relevante porque combina una variante "uncensored" (con las restricciones de alineación reducidas por el autor upstream) con un formato de cuantización agresivo pensado para reducir el coste de memoria frente al BF16 de 33 shards original, e incluye decodificación especulativa (DFlash 2) para acelerar la inferencia en entornos con soporte Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, transformer (detalles de capas no disponibles) |
| Parametros totales | 35B (según nombre del modelo; no detallado en la ficha) |
| Parametros activos | 3B (según nombre del modelo; no detallado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (RTN) en expertos enrutados; Q8_0 en proyecciones densas; INT8 en cabeza de salida; FP8 enhyper-connections |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-addendum (licencia custom con addendum de HauhauCS) |
| Formato de pesos | Basalt v2 (`.basalt`); conversión desde safetensors BF16 |

## Arquitectura y entrenamiento
El modelo base es un Mixture of Experts multimodal de tipo image-text-to-text. Según los detalles de cuantización de la ficha, el componente MoE consta de 40 expertos enrutados con 256 unidades cada uno (40 x 256). La conversión a Basalt utiliza cuantización NVFP4 con RTN (sin calibración de activaciones ni pase GPTQ) para los expertos enrutados, Q8 para proyecciones densas y cabeza de salida, FP8 para hyper-connections y un layout `--one-copy` con `--ple-q q8_0`, `--dense-i8 only` y `--head-i8`.

El paquete incluye un drafter DFlash 2 convertido (RadixArk/Qwen4-35B-A3B-Dflash2, licencia Apache 2.0) para decodificación especulativa, y la etiqueta `mtp` sugiere soporte de multi-token prediction. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base. La variante "Uncensored-HauhauCS-Aggressive" indica una reducción de restricciones de alineación respecto al modelo Qwen original, pero no se especifica la metodología exacta.

## Capacidades
- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Razonamiento y conversación multi-turno (capacidad estándar del modelo base; sin benchmarks disponibles).
- Capacidades de visión por la naturaleza multimodal del modelo.
- Soporte de decodificación especulativa mediante el drafter DFlash 2 incluido, orientado a acelerar la generación.
- Posible soporte de multi-token prediction (etiqueta `mtp`).
- Comportamiento "uncensored": menor rechazo a solicitudes que el modelo alineado estándar (según la denominación del autor upstream).
- Soporte de tool calling / function calling: no disponible (no se documenta en la ficha).
- Capacidades de agentes y razonamiento multi-paso: no disponible (no se documenta en la ficha).
- Idiomas soportados: no disponible.

## Casos de uso
- Análisis de documentos con imágenes: el modelo puede procesar capturas, diagramas o páginas escaneadas junto con texto para extraer información estructurada, aprovechando su pipeline image-text-to-text.
- Generación asistida en investigación sin filtros de contenido: la variante uncensored permite explorar temas sensibles o de seguridad ofensiva en entornos controlados de investigación, donde el modelo alineado estándar rechazaría las solicitudes.
- Prototipado de inferencia de bajo coste: la cuantización NVFP4 reduce la huella de memoria frente al BF16, lo que permite desplegar un MoE de 35B en GPUs con menos VRAM que las necesarias para el original de 33 shards.
- Aceleración de generación con decodificación especulativa: el drafter DFlash 2 incluido permite usar speculative decoding para reducir la latencia por token en entornos que soporten Basalt v2.
- Evaluación de formatos de cuantización: el modelo sirve como caso de estudio para medir la degradación de calidad de NVFP4 RTN (sin calibración) frente al BF16 de origen en tareas multimodales y de generación.
- Pipelines de visión-lenguaje en local: para desarrolladores que quieran un modelo MoE multimodal en hardware propio sin depender de APIs externas, siempre que dispongan de soporte Basalt.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo Basalt ocupa 44,5 GB en disco; con decodificación especulativa el drafter añade memoria adicional no cuantificada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del paquete (44,5 GB) supera la VRAM de GPUs de consumo de 24 GB en una sola unidad, por lo que requeriría offloading o GPUs de mayor capacidad.
- Opciones de despliegue: el formato `.basalt` requiere el runtime Basalt (repositorio jesdga95/basalt); no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mishir0/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt | 35B totales / 3B activos (según nombre) | no disponible | sin benchmarks | apache-2.0-with-hauhaucs-addendum | Basalt v2 (`.basalt`) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B / 3B activos (según nombre) | no disponible | sin benchmarks | licencia HauhauCS (addendum) | safetensors BF16 (33 shards) |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos (según nombre) | no disponible | sin benchmarks | no disponible en la búsqueda | no disponible en la búsqueda |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter especulativo | no disponible | no disponible | Apache 2.0 | no disponible en la búsqueda |

## Limitaciones y advertencias
- La cuantización NVFP4 con RTN (sin calibración ni pase GPTQ) puede introducir mayor degradación de calidad que métodos calibrados; no hay evaluaciones publicadas que cuantifiquen esta pérdida.
- El formato `.basalt` es propietario y poco extendido: sin el runtime Basalt no se puede cargar el modelo, lo que limita su portabilidad frente a GGUF o safetensors.
- El modelo es "uncensored": pueden aparecer respuestas inapropiadas, ofensivas o inseguras, y los mecanismos de rechazo están reducidos; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación no evaluado; al ser multimodal, puede generar descripciones incorrectas de imágenes.
- Contexto e idiomas no documentados: no se puede planificar su uso en conversaciones de contexto largo ni garantizar cobertura multilingüe.
- La licencia `apache-2.0-with-hauhaucs-addendum` exige para uso comercial atribución pública prominente a HauhauCS, enlace directo a la release oficial y divulgación de los SHA-256 upstream aplicables; incumplir estas condiciones puede infringir la licencia.
- El drafter DFlash 2 incluido está licenciado bajo Apache 2.0 de forma independiente y debe atribuirse por separado.
- El modelo raíz Qwen/Qwen4-35B-A3B no está documentado en la búsqueda; no se puede confirmar número de tokens de entrenamiento, contexto ni datos de alineación.

## Enlaces
- [Hugging Face: mishir0/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt](https://huggingface.co/mishir0/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt)
- [Modelo base: HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16](https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16)
- [Drafter: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Licencia Apache 2.0 del drafter](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8/LICENSE)
- [Runtime Basalt (repositorio GitHub)](https://github.com/jesdga95/basalt)
- Modelo raíz Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado como base en la model card; no verificado en la búsqueda)
