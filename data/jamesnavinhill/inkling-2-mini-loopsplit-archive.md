# jamesnavinhill/Inkling-2-Mini-LoopSplit-Archive

## Resumen

Inkling 2 Mini LoopSplit Archive es un repositorio de Hugging Face publicado por el usuario jamesnavinhill que preserva pesos experimentales, resultados de benchmarks, codigo y caches de evaluacion de un modelo denominado Inkling 2 Mini Unbound v3.1. El repositorio se presenta explicitamente como un archivo de artefactos y no como la publicacion principal del modelo: la model card remite a un repositorio de release separado (Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF) como punto de entrada para el uso practico.

El dato mas concreto disponible es el recuento de parametros obtenido de los pesos en formato safetensors: 26.070.388.736 parametros (aproximadamente 26.000 millones). El repositorio ocupa 27,2 GB e incluye al menos una variante GGUF de 15.786.605.408 bytes (14,70 GiB) etiquetada como R07, descrita como una mezcla experimental de cuantizaciones por tensor y no como una cuantizacion estandar de archivo completo.

La informacion publica es muy limitada: no se declaran licencia, idiomas, pipeline ni arquitectura. Las etiquetas indican compatibilidad con llama.cpp y endpoints compatibles, y la model card menciona recetas denominadas L2, L3-fast y R07, que mezclan tipos de cuantizacion por tensor. Cualquier evaluacion rigurosa del modelo requiere consultar el repositorio de release y los resultados de benchmarks archivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.388.736 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con recetas de mezcla por tensor (L2, L3-fast, R07); no son cuantizaciones estandar de archivo completo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (recuento de parametros) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. El nombre "LoopSplit" sugiere algun tipo de esquema de division o bucle en el grafo de computo, pero la model card no describe la arquitectura interna, el tipo de transformer ni si emplea mezcla de expertos, atencion lineal u otro mecanismo. Tampoco se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es la existencia de pesos en safetensors con 26.070.388.736 parametros y de una build GGUF que mezcla cuantizaciones por tensor, lo que indica que el autor ha trabajado en tecnicas de compresion selectiva por capa o por tensor para reducir el tamano de descarga. La model card menciona recetas L2, L3-fast y R07 como combinaciones de cuantizacion, y remite a un fichero GGUF-INDEX.json con tipos de tensor y sumas SHA-256 para verificacion.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" indica un uso previsto de dialogo, aunque no se detallan capacidades concretas.
- Compatibilidad con llama.cpp: los pesos GGUF estan pensados para inferencia en llama.cpp.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse a traves de endpoints compatibles con la API de Hugging Face.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion por tensor: el repositorio incluye builds con mezclas de cuantizacion (L2, L3-fast, R07) y un indice de tensores con checksums, lo que permite reproducir y comparar estrategias de compresion selectiva sobre un modelo de 26.000 millones de parametros.
- Investigacion sobre preservacion de artefactos: el repositorio archiva pesos, caches de logits de referencia en formato .kld y resultados de benchmarks con tests aprobados y fallidos, util para estudiar reproducibilidad de evaluaciones.
- Despliegue local en llama.cpp para pruebas: la build GGUF de 14,70 GiB puede cargarse en llama.cpp para experimentar con el modelo en entornos de desarrollo, siempre que el hardware lo permita.
- Servicio mediante endpoints compatibles: la etiqueta endpoints_compatible permite integrar el modelo en infraestructuras que expongan una API compatible para pruebas de integracion.
- Analisis de divergencia entre cuantizaciones: las caches de logits de referencia (.kld) permiten calcular metricas de divergencia KL entre la build cuantizada y la referencia, util para validar perdida de calidad.
- Docencia y formacion en compresion de modelos: el material archivado (notas de procedencia, resultados y codigo) sirve como caso de estudio de un pipeline de publicacion de pesos experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el repositorio contiene resultados de benchmarks y diagnosticos en la ruta kaggle/results, con tests aprobados y fallidos, pero no se incluyen cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. La model card advierte explicitamente que los tamanos de descarga (15,79 GB / 14,70 GiB) no son requisitos de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; la build R07 se describe como "experimental mixed per-tensor build; no laptop-fit claim", es decir, sin garantia de que quepa en un portatil.
- Opciones de despliegue: llama.cpp (soporte declarado mediante GGUF) y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion con alternativas de tamano similar.

## Limitaciones y advertencias

- Repositorio de archivo, no de release: la model card remite al repositorio Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF para el uso practico; este repositorio preserva artefactos experimentales.
- Licencia no declarada: no se especifican terminos de uso, por lo que el uso comercial no esta autorizado de forma explicita y requiere consulta al autor.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en ningun otro idioma concreto.
- Sin datos de arquitectura ni de entrenamiento: imposible evaluar sesgos, calidad de alineacion o comportamiento en dominios especificos.
- Riesgo de alucinacion: no evaluado por falta de benchmarks publicados en la informacion disponible.
- Build R07 sin garantia de ajuste a portatil: el autor indica explicitamente que no reclama que quepa en un portatil.
- Caches de logits no utilizables como pesos: los ficheros .kld de archive/reference-logits no contienen pesos GGUF cargables.
- Popularidad minima: 0 descargas y 1 like en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-LoopSplit-Archive
- Repositorio de release: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF
- Descarga GGUF R07: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-LoopSplit-Archive/resolve/main/Inkling-2-Mini-Unbound-v3.1-R07_guIQ2S_dnFAJ_h6.gguf?download=true
- Visor de tensores de la build R07: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-LoopSplit-Archive/tree/main?show_tensors=Inkling-2-Mini-Unbound-v3.1-R07_guIQ2S_dnFAJ_h6.gguf
- Benchmarks y diagnosticos: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-LoopSplit-Archive/tree/main/kaggle/results
- Logits de referencia (.kld): https://huggingface.co/jamesnavinhill/Inkling-2-Mini-LoopSplit-Archive/tree/main/archive/reference-logits
- Notas del archivo: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-LoopSplit-Archive/blob/main/archive/ARTIFACT-ARCHIVE.md
- Indice GGUF: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-LoopSplit-Archive/blob/main/GGUF-INDEX.json
