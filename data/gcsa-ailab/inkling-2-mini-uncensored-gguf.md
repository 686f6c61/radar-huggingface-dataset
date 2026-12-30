# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es un archivo comunitario de cuantizaciones GGUF para llama.cpp derivado de thinkingmachines/Inkling-2-Mini, un modelo vision-language (image-text-to-text) desarrollado por Thinking Machines. El modelo original es un MoE disperso de 26,4 mil millones de parámetros totales con 128 expertos por capa y 8 expertos activados por token (3,4B parámetros activos, equivalentes a 5,4B contando las pasadas repetidas), disenado para chat multilingue, asistencia de codigo, respuestas basadas en recuperacion y uso de herramientas.

La innovacion arquitectonica clave es el bloque de capas recurrentes: de las 24 capas del decodificador, las 12 centrales comparten pesos y se ejecutan tres veces, sumando 48 aplicaciones de capa por token. Incluye atencion local y global, y una ventana de contexto de hasta 1.048.576 tokens (1M). Esta derivacion concreta aplica "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir los filtros de seguridad del modelo base, y ofrece tres cuantizaciones GGUF (Q4_K_M, Q6_K, Q8_0) junto con un proyector de vision BF16 separado para entrada de imagen.

Es relevante porque combina un MoE de 26B con activaciones de 3,4B y ventana de 1M en un formato ejecutable en llama.cpp, lo que permite desplegarlo en GPUs de consumo y estaciones de trabajo. La contrapartida es que, al tratarse de una variante "uncensored", carece de garantias de seguridad, por lo que su uso recomendado por el autor es investigacion y entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 24 capas de decodificador, 12 capas centrales compartidas y ejecutadas 3 veces (48 aplicaciones por token); atencion local y global; vision-language |
| Parametros totales | 26,07B (26,4B segun la model card del modelo base; metadatos del Hub: 26.070.385.152) |
| Parametros activos | 3,4B por token (5,4B equivalentes contando las pasadas repetidas); 8 de 128 expertos por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF Q4_K_M (16,875 GiB), Q6_K (22,474 GiB), Q8_0 (26,507 GiB); proyector de vision BF16 separado (mmproj) |
| Idiomas soportados | no disponible (la model card menciona chat multilingue y guias en EN, ZH-Hans, ZH-Hant, JA, KO, FR y PT) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision BF16 en archivo mmproj independiente |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 26,4B parametros totales con 128 expertos por capa, de los que se enrutan 8 por token. El decodificador tiene 24 capas y las 12 centrales son recurrentes con pesos compartidos: se ejecutan tres veces, de modo que cada token atraviesa 48 aplicaciones de capa, lo que eleva el computo efectivo a 5,4B parametros activos. El bloque de atencion combina atencion local y global, ventana de hasta 1M tokens y procesamiento conjunto de imagen y texto (pipeline image-text-to-text).

No hay datos disponibles sobre composicion del dataset de entrenamiento, numero de tokens, tecnicas de alineacion como RLHF o DPO, ni detalles del proceso de "abliteration" aplicado a esta derivacion. La model card del repositorio de cuantizaciones no describe el procedimiento de entrenamiento ni de cuantizacion, y se limita a remitir a la model card y la configuracion oficiales del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, en modo conversacional.
- Procesamiento de entrada multimodal (imagen + texto) mediante el proyector de vision BF16 suministrado en el mismo repositorio GGUF.
- Asistencia de codigo, segun la descripcion del modelo base.
- Respuestas basadas en recuperacion (RAG) y contexto muy largo, con ventana de hasta 1M tokens.
- Llamada a herramientas y function calling, incluyendo salida de codigo o llamadas a herramientas.
- Chat multilingue: la model card del base indica soporte multilingue, aunque no detalla la lista completa de idiomas.
- Distribucion de pesos en cuantizaciones GGUF para llama.cpp, con compatibilidad con endpoints.
- Reduccion deliberada de rechazos y filtros de seguridad por abliteration (capacidad de la variante, no del base).
- Capacidad de razonamiento con etiquetas think no documentada en la informacion disponible.

## Casos de uso

- Investigacion sobre conducta de modelos sin censura: uso controlado para estudiar como se distribuyen pesos y respuestas tras la abliteration, evaluando el desplazamiento de rechazos y los efectos colaterales en tareas benignas.
- Analisis de imagenes en local: carga del GGUF Q4_K_M junto con el mmproj BF16 en llama.cpp para describir capturas, diagramas o documentos en una estacion de trabajo con RTX 4090 o superior.
- Q&A sobre documentos extensos: aprovechando la ventana de 1M tokens, procesar repositorios de codigo, expedientes o manuales completos en una sola pasada sin troceado agresivo.
- Asistencia de codigo autoalojada: generacion y revision de codigo con llamada a funciones en entornos sin salida a internet, ejecutando el Q4_K_M en una GPU de 24 GB.
- Agentes de multiples pasos en entornos aislados: uso de tool calling para orquestar busquedas, ejecucion de scripts y analisis de imagenes en bancos de pruebas de agentes.
- Evaluacion de cuantizaciones: comparacion de degradacion de calidad entre Q4_K_M, Q6_K y Q8_0 sobre tareas de codigo y vision, usando el Q8_0 como referencia cercana al modelo base.
- Chat multilingue de investigacion: pruebas de calidad en castellano, frances o portugues en entornos de laboratorio, dado el caracter multilingue descrito del modelo base.
- Analisis forense o de seguridad de contenido: estudio de riesgos de generacion de contenido sensible con fines de auditoria y construccion de filtros posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion y solo pesos: Q4_K_M 16,875 GiB; Q6_K 22,474 GiB; Q8_0 26,507 GiB. A esto se suma el proyector de vision BF16 (mmproj), de tamano no especificado, y la memoria de la cache KV, que con 1M tokens de contexto puede ser muy elevada.
- Q4_K_M cabe con margen en una RTX 4090 (24 GB) para contexto moderado; con contexto muy largo o imagen se requerira mas VRAM o reparto entre GPU y CPU.
- Q6_K y Q8_0 encajan en GPUs de 24 GB solo con contexto corto; para despliegues comodos se recomiendan A100 40/80 GB, H100 80 GB o dos GPUs consumer en paralelo.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama o interfaces basadas en GGUF; el modelo no se distribuye en safetensors. Compatible con endpoints segun los tags del Hub.
- Latencia y throughput: no disponibles. Con 3,4B parametros activos (5,4B efectivos) y 8 expertos de 128 por token, el coste por token es inferior al de un denso de 26B, pero depende del reparto de expertos en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF | 26,4B totales, 3,4B activos (5,4B efectivos) | 1.048.576 tokens | GGUF (Q4_K_M, Q6_K, Q8_0) | Apache 2.0 | Derivacion comunitaria con abliteration; proyector de vision BF16 |
| thinkingmachines/Inkling-2-Mini | 26,4B totales, 3,4B activos (5,4B efectivos) | 1.048.576 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Modelo base oficial, con filtros de seguridad estandar |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- Filtros de seguridad muy reducidos por abliteration: puede generar contenido sensible, controvertido o inapropiado; el autor recomienda revision manual y monitorizacion en tiempo real.
- No apto para publico general, menores ni aplicaciones con requisitos altos de seguridad, segun la propia model card.
- No ofrece garantias de seguridad por defecto; el autor declina responsabilidad por consecuencias de uso.
- Uso recomendado para investigacion, pruebas o entornos controlados, evitando produccion y aplicaciones comerciales orientadas al publico.
- Responsabilidad legal y etica plenamente del usuario; el contenido generado puede implicar riesgos legales.
- El modelo base no ha recibido optimizacion de seguridad rigurosa; los sesgos concretos no estan documentados en la informacion disponible.
- Riesgo de alucinacion no cuantificado; no se han publicado benchmarks ni evaluaciones de fiabilidad.
- Calidad dependiente de la cuantizacion; las versiones Q4_K_M y Q6_K pueden degradar mas que Q8_0 en tareas de codigo o lectura de imagen.
- El contexto de 1M tokens es una especificacion del modelo base; su uso real en llama.cpp con GGUF esta limitado por VRAM disponible y por el soporte del runtime.
- Los idiomas no aparecen listados en los metadatos; el soporte multilingue se menciona solo de forma cualitativa para el modelo base.
- El repositorio es un archivo comunitario que agrupa varias cuantizaciones (69,4 GB en total); elegir una version concreta para evitar descargas innecesarias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial del base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivos del archivo GGUF: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/tree/main
- README en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/README.en.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/README.zh-CN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/README.zh-Hant.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/docs/pt.md
