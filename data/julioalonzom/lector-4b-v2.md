# julioalonzom/lector-4b-v2

## Resumen

`lector-4b-v2` es un modelo de vision-lenguaje de 4.539 millones de parametros (4.5B) desarrollado por julioalonzom, especializado en transcripcion diplomatica de documentos historicos impresos en latin de los siglos XVI a XX. Se trata de un ajuste fino completo del modelo base `lightonai/LightOnOCR-3-4B`, que emplea la arquitectura Qwen3.5 VLM. Dado un escaneo de una pagina completa, el modelo genera Markdown estructurado que preserva la ortografia original de la imprenta: la s larga (ſ), ligaduras como æ y œ, el ampersand, acentos, la distincion u/v e i/j, marcas de abreviatura, cursivas, negritas, notas al pie y notas marginales.

El modelo resuelve un problema especifico y tecnicamente dificil: la transcripcion diplomatica a nivel de pagina de impresos historicos, donde la mayoria de los sistemas OCR genericos fallan al normalizar caracteres historicos o perder la estructura editorial. La version v2 mejora respecto a v1 al cambiar el modelo base a LightOnOCR-3-4B, aumentar la resolucion de entrada de 1280 a 1600 px en el lado mas largo, ampliar los datos de entrenamiento a 6.569 paginas completas y 1.500 lineas de latin historico, y preservar directamente la s larga en lugar de plegarla a s.

Es relevante porque ofrece un rendimiento comparable a modelos propietarios de frontera como Gemini 3.8 Flash en su benchmark publico (lector-bench, 116 paginas), con una licencia Apache 2.0 permisiva y la posibilidad de ejecutarse en una unica GPU L40S a 1,1-1,5 paginas por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 VLM (vision-lenguaje, transformer multimodal) |
| Parametros totales | 4.539.265.536 (4.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (max_model_len=8192 configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (la model card solo documenta bfloat16) |
| Idiomas soportados | latin (la) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `lightonai/LightOnOCR-3-4B`, un VLM de arquitectura Qwen3.5 con aproximadamente 9 GB de pesos en bfloat16. El pipeline es `image-text-to-text`: recibe una imagen de pagina y un prompt de texto (almacenado en `prompt.txt` dentro del repositorio) y produce Markdown estructurado. La resolucion de entrada se fija en un maximo de 1600 px en el lado mas largo (redimensionado con Lanczos), con `min_pixels` de 256*32*32 y `max_pixels` de 1600*1600 en el procesador de imagen.

El entrenamiento se realizo sobre 6.569 paginas completas (3.328 de imprenta moderna temprana y 3.241 de imprenta moderna) mas 1.500 lineas de latin historico. La model card no detalla el numero total de tokens ni si se emplearon tecnicas de RLHF o DPO. Respecto a la version v1, se cambio el modelo base de `Qwen/Qwen3.5-4B` a `lightonai/LightOnOCR-3-4B`, se aumento la resolucion de entrada y se preservo la s larga directamente. El modelo admite un modo de razonamiento controlable mediante la etiqueta think (`enable_thinking=False` en los ejemplos de uso).

## Capacidades

- Transcripcion diplomatica de paginas completas de impresos historicos en latin (siglos XVI-XX), preservando ortografia original.
- Generacion de Markdown estructurado con parrafos, cursivas (`*italic*`), negritas (`**bold**`) y encabezados en negrita.
- Preservacion de caracteres historicos: s larga (ſ), ligaduras æ/œ, ampersand, acentos, distincion u/v e i/j, marcas de abreviatura.
- Gestion de notas al pie inline en su ancla (`^[1. Texto]`) y notas marginales (`^[⟦M⟧ Texto]`).
- Continuidad de notas al pie entre paginas mediante el prefijo `⟦CONTINUED-NOTE⟧`.
- Omision de elementos no deseados: encabezados corridos, numeros de pagina, signaturas y reclamos.
- Capacidad conversacional y de vision-lenguaje (pipeline image-text-to-text).
- Soporte de modo de razonamiento controlable (etiqueta think desactivable).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- Capacidad multilingue limitada al latin segun los metadatos de idioma.

## Casos de uso

- Digitalizacion de fondos historicos en bibliotecas y archivos: el modelo procesa escaneos de pagina completa a 1600 px y genera Markdown con la ortografia diplomatica preservada, lo que permite catalogar impresos latinos de los siglos XVI-XX sin normalizacion manual de caracteres historicos.
- Edicion critica y filologia: la preservacion de la s larga (F1 de 0.996), ligaduras y marcas de abreviatura permite a investigadores trabajar directamente sobre transcripciones fieles al original, reduciendo el trabajo de correccion posterior.
- Procesamiento de libros con aparato critico: el modelo gestiona notas al pie en su ancla y notas marginales inline, ademas de notas continuadas entre paginas, lo que resulta adecuado para ediciones academicas con estructura editorial compleja.
- Pipelines de digitalizacion a gran escala: con vLLM en una GPU L40S alcanza 1,1-1,5 paginas por segundo, lo que permite procesar colecciones de miles de paginas en horas con decodificacion greedy determinista (`temperature=0`).
- Integracion en repositorios digitales y buscadores: la salida en Markdown estructurado facilita la indexacion y busqueda full-text de colecciones historicas, incluyendo la recuperacion de terminos con caracteres historicos.
- Entrenamiento y evaluacion de modelos OCR: el benchmark `lector-bench` y el codigo de evaluacion (`lector score --fold`) permiten comparar sistematicamente modelos en transcripcion diplomatica con metricas como md_cer, F1 de s larga y confusion f/ſ.
- Extraccion de texto para proyectos de humanidades digitales: la omision controlada de encabezados corridos, numeros de pagina y reclamos reduce el ruido en corpus textuales destinados a analisis linguistico o mineria de texto.

## Benchmarks y rendimiento

Resultados en el benchmark publico `lector-bench` (116 paginas, 11 obras), evaluados con `lector score --fold` a traves del post-procesador `unloop`:

| Modelo | Imprenta antigua (81p) | Imprenta moderna (35p) | Total publico (116p) | omit30 / insert30 | Notas marginales | Error f/ſ | F1 s larga |
|---|---:|---:|---:|---:|---:|---:|---:|
| lector-4b-v1 | 0.040 (med 0.026) | 0.010 (med 0.003) | 0.031 | 3 / 1 | 145 / 231 | 0.021 | — (ſ→s) |
| Gemini 3.8 Flash (prompt generico) | 0.022 (med 0.008) | 0.007 (med 0.006) | 0.017 | 2 / 2 | 220 / 231 | 0.014 | 0.988 |
| lector-4b-v2 | 0.022 (med 0.011) | 0.004 (med 0.002) | 0.016 | 1 / 0 | 210 / 231 | 0.010 | 0.996 |

En una prueba bootstrap emparejada a nivel de obra sobre 136 paginas auditadas (116 publicas + 20 privadas modernas), `lector-4b-v2` (0.0149) y Gemini 3.8 Flash (0.0158) quedan estadisticamente empatados (el intervalo de confianza al 95% incluye cero). La model card advierte de que Gemini redacto el gold inicial de 2 de las 13 obras antes de la auditoria de escaneos, un modelo lector anterior redacto 3, y `lector-4b-v2` se entreno con paginas no solapadas de 4 obras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en bfloat16 para los pesos, mas memoria adicional para activaciones y KV cache (la model card no detalla el total exacto).
- GPU recomendadas: L40S para el rendimiento documentado (1,1-1,5 paginas por segundo con vLLM en una sola GPU); por tamano, cabe en GPUs con al menos 16-24 GB de VRAM.
- Cabe en GPU de consumo: si, en GPUs consumer con 16 GB o mas (por ejemplo RTX 4090 de 24 GB) en bfloat16, segun el tamano de los pesos.
- Opciones de despliegue: vLLM (recomendado por el autor), transformers con `AutoModelForImageTextToText` y `AutoProcessor`. No se documentan otras opciones como llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 1,1-1,5 paginas por segundo en una L40S con vLLM, decodificacion greedy (`temperature=0`), `max_tokens=3500` y `max_model_len=8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (lector-bench, total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lector-4b-v2 | 4.5B | no disponible (8192 en ejemplo vLLM) | 0.016 | Apache 2.0 | Hugging Face (67 descargas) |
| lector-4b-v1 | no disponible (4B por nombre) | no disponible | 0.031 | Apache 2.0 | Hugging Face |
| Gemini 3.8 Flash | no disponible (propietario) | no disponible | 0.017 | propietaria | API de pago |
| lightonai/LightOnOCR-3-4B | 4B (modelo base) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo esta entrenado exclusivamente con impresos historicos en latin, por lo que su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; la decodificacion greedy y el post-procesador `unloop` (que elimina bucles de repeticion) mitigan artefactos, pero no garantizan fidelidad absoluta.
- Limitaciones de contexto o idioma: el unico idioma soportado es el latin; la longitud de contexto no se especifica en la model card (el ejemplo de vLLM usa 8192). La resolucion de entrada esta limitada a 1600 px en el lado mas largo, y las paginas dobles deben dividirse por el pliegue antes de la inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `lightonai/LightOnOCR-3-4B` tambien es Apache 2.0; conviene verificar las condiciones del modelo base.
- Caveats para produccion: se requiere cargar `prompt.txt` del repositorio como prompt de usuario, usar `bfloat16`, `enable_thinking=False` y aplicar el post-procesador `unloop` para eliminar bucles de repeticion. El modelo tiene pocas descargas (67) y 0 likes, lo que indica una adopcion temprana y poca validacion comunitaria. La prueba estadistica frente a Gemini 3.8 Flash muestra empate, con la salvedad de que parte del gold de evaluacion fue redactado por modelos previos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julioalonzom/lector-4b-v2
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Version anterior: https://huggingface.co/julioalonzom/lector-4b-v1
- Codigo y suite de evaluacion: https://github.com/julioalonzom/lector
- Benchmark: https://huggingface.co/datasets/julioalonzom/lector-bench
