# IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6

## Resumen

QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6 es un checkpoint cuantizado en formato EXL3 del modelo multimodal Muse-Glimmer-1.5-30B, publicado por Intrinsic Bits Research (IBR). La cuantizacion se ha realizado con ExLlamaV3 1.7.0 aplicando un perfil de fidelidad de 4,50 bits por peso (bpw) en el tronco de lenguaje, con 6 bpw reservados para `embed_tokens`, `lm_head` y el codificador de vision incluido.

El objetivo del checkpoint es ofrecer un equilibrio entre fidelidad numerica y huella de memoria: los tensores de lenguaje ocupan 15,08 GiB y el conjunto de archivos `.safetensors` (incluyendo vision) suma 16,44 GiB, lo que permite ejecutar el modelo en una unica GPU consumer de 24 GB como la RTX 4090 con una ventana de 128K tokens reservada.

Es relevante porque demuestra una tecnica de asignacion desigual de bits: comprimir el embedding de entrada de 1,345B parametros a 6 bits libera 1,566 GiB que se reinvierten en subir todo el tronco de atencion y feedforward a 4,50 bpw, obteniendo un checkpoint 0,10 GiB mas pequeno que la variante externa de 4,00 bpw. Las evaluaciones publicadas son solo de texto; el soporte multimodal no ha sido validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa DFlash-2; arquitectura exacta del tronco no disponible |
| Parametros totales | 8.823.852.032 (metadatos del Hub, pesos cuantizados); modelo base etiquetado como 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128.000 tokens (ventana de 128K reservada en las pruebas del autor) |
| Tipos de cuantizacion | EXL3 4,50 bpw (tronco de lenguaje), 6 bpw (`embed_tokens`, `lm_head`, codificador de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3), 3 shards |

## Arquitectura y entrenamiento

El checkpoint deriva de `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de tipo image-text-to-text. IBR aplica cuantizacion post-entrenamiento con ExLlamaV3 1.7.0 y un perfil denominado Q30 4.50-eb6: 4,50 bits por peso en el tronco de atencion y feedforward, y 6 bits por peso en la capa de embedding de entrada, en la cabeza de salida (`lm_head`) y en el codificador de vision. La compresion del embedding de entrada (1,345B parametros, de 16 bits en BF16 a 6 bits) libera 1,566 GiB, que se reinvierten en elevar el tronco completo en +0,50 bpw respecto a un perfil de 4,00 bpw, manteniendo el conjunto 0,10 GiB mas pequeno.

El modelo incluye soporte de decodificacion especulativa mediante DFlash-2, activado en las pruebas de rendimiento publicadas. Los detalles sobre datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada, ya que se trata de una cuantizacion y no de un reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento: evaluado en MMLU-Pro con contexto de 8.192 tokens.
- Generacion de codigo: evaluado en LiveCodeBench (32.768 tokens) y en un subconjunto de SWE-bench Verified.
- Capacidades agenticas: la model card incluye las etiquetas `agentic` y `reasoning`.
- Contexto largo: ventana de hasta 128K tokens, con pruebas de recuperacion sintetica de aguja unica (single-needle) en la variante Q30S.
- Entrada de imagen y texto: el pipeline declarado es `image-text-to-text` y el checkpoint incluye codificador de vision a 6 bpw, aunque el autor indica que no ha probado el modo multimodal.
- Decodificacion especulativa: soporte DFlash-2 integrado para acelerar la generacion.
- Multilenguaje: no disponible (el campo de idiomas no esta informado).

## Casos de uso

- Asistente de codigo en local sobre una RTX 4090: el checkpoint ocupa 16,44 GiB en disco y pico 20,09 GiB de VRAM con 128K de contexto, de modo que un desarrollador puede mantener un asistente de autocompletado y refactorizacion sin salir a la nube.
- Reparacion automatizada de repositorios: las evaluaciones en SWE-bench Verified (33/50 frente a 32/50 del BF16) indican capacidad para resolver incidencias de codigo; encaja en un pipeline de agentes que recibe un issue y propone un parche.
- Analisis de documentos largos: con 128K de contexto se pueden cargar informes, expedientes o bases de codigo extensas en una sola pasada, util para resumenes y preguntas sobre documentos.
- Atencion al cliente multi-turno: el contexto extendido permite mantener conversaciones largas con historial completo y coherencia en hilos de soporte tecnicos.
- Evaluacion de modelos cuantizados: como referencia tecnica para investigadores que comparan perfiles EXL3 (4,00 bpw, 4,50 bpw) frente al modelo nativo en BF16 servido con vLLM.
- Procesamiento de capturas o diagramas acompanados de texto: aunque el modo multimodal no esta validado, el codificador de vision incluido a 6 bpw permite experimentar con tareas de imagen y texto en entornos con una sola GPU.
- Generacion de codigo en CI/CD: la compatibilidad con ExLlamaV3 y la decodificacion especulativa permiten desplegar el modelo como servicio local para pruebas unitarias generadas o revisiones automatizadas.

## Benchmarks y rendimiento

Evaluaciones de texto publicadas por el autor (28 de diciembre de 2026; el modelo nativo se sirvio con vLLM y los EXL3 con ExLlamaV3):

| Test | Native BF16 | Q30S | Q30 (este repo) | aktor 4.0 |
|---|---:|---:|---:|---:|
| MMLU-Pro · 8.192 tokens | 1.141/1.400 | 1.140/1.400 | 1.138/1.400 | 1.117/1.400 |
| LiveCodeBench · 32.768 tokens | 99/182 | 105/182 | 100/182 | 96/182 |
| SWE-bench Verified (subconjunto de 50 tareas) | 32/50 | 36/50 | 33/50 | — |

Notas del autor: en las dos primeras filas los numeros corresponden a tokens maximos de generacion; el subconjunto de SWE-bench usa un intento por tarea incluyendo timeouts; aktor solo probo cinco tareas piloto. El intervalo de confianza del 95% para la diferencia en codigo es de -0,55 a +10,99 puntos porcentuales.

Rendimiento en RTX 4090 24 GB (perfil Q30, ventana reservada de 128K, DFlash-2 activado): 16 peticiones cortas en 40,99 segundos, con pico de 20,09 GiB de VRAM.

## Requisitos de hardware

- VRAM estimada: los pesos de lenguaje ocupan 15,08 GiB; el checkpoint completo en disco suma 16,44 GiB (17,65 GB). Combinado con KV cache de 4 o 8 bits, el pico medido es de 20,09 GiB con 128K de contexto y DFlash-2 activo.
- GPU recomendadas por el autor: una RTX 4090 de 24 GB para uso rutinario.
- Otras GPU con resultados publicados para la variante Q30S (no directamente para Q30): RTX 4060 Ti / RTX 5060 Ti de 16 GB con KV en 4 y 8 bits (pico de 14.378 y 14.818 MiB en recuperacion de 128K); el KV en FP16 solo paso en 64K y fallo en 128K. La reutilizacion de sesion en RTX 5090 de 32 GB solo se probo con Q30S. No hay validacion de 16 GB para Q30.
- Opciones de despliegue: ExLlamaV3 1.7.0 (recomendado por el autor para este checkpoint); la model card menciona un QuantAll Runtime en version preliminar para API local con Q30S, pero la servicio completo de Q30 no esta validado. El modelo nativo se sirvio con vLLM.
- Latencia y throughput: 16 peticiones cortas en 40,99 segundos con 128K reservado en una RTX 4090 con DFlash-2 activo. No hay mas datos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Tronco | Peso de lenguaje | Licencia | Disponibilidad |
|---|---|---:|---|---|
| **QuantFirefly Q30 4.50-eb6** | 30B base, multimodal | 15,08 GiB | Apache-2.0 | Hugging Face, formato EXL3 |
| QuantFirefly Q30S 4.00-eb6 | 30B base, multimodal | no disponible | Apache-2.0 | Hugging Face, formato EXL3; probado en 16 GB y 32 GB |
| Muse-Glimmer-1.5-30B (BF16) | 30B base, multimodal | no disponible | no disponible | modelo base en Hugging Face |
| aktor 4.0 | no disponible | 15,18 GiB (perfil 4,00) | no disponible | checkpoint externo citado en la model card |

Las diferencias mas relevantes son de perfil de cuantizacion y de evaluacion: Q30 iguala practicamente al BF16 en MMLU-Pro (0,2% de diferencia) con 15,08 GiB de pesos, mientras que Q30S obtiene mejores resultados en LiveCodeBench (105/182) y SWE-bench (36/50) con un perfil de 4,00 bpw.

## Limitaciones y advertencias

- Evaluacion solo de texto: el modo multimodal (imagen y texto) no ha sido validado por el autor.
- Perfil no verificado en 16 GB: las pruebas de recuperacion de 128K en GPU de 16 GB y de reutilizacion de sesion en 32 GB se hicieron solo con Q30S, no con Q30.
- Servicio completo sin validar: la model card advierte que el servicio de Q30 a traves del QuantAll Runtime preliminar no ha sido probado.
- Sesgos: no disponible; no se publica analisis de sesgo.
- Riesgo de alucinacion: inherente a modelos de generacion; no hay evaluacion de calibracion publicada, y en MMLU-Pro el modelo responde correctamente a 1.138 de 1.400 preguntas.
- Idioma y cobertura: el campo de idiomas no esta informado; solo hay resultados en ingles.
- Licencia: Apache-2.0, sin restricciones conocidas para uso comercial; hay que verificar la licencia del modelo base para el codigo subyacente.
- El repo tiene 93 descargas y 0 likes, senal de uso bajo en la fecha de la ficha; la comunidad esta en fase temprana.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6)
- [Modelo base](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Variante Q30S 4.00-eb6](https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6)
- [QuantAll Runtime (inicio rapido)](https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart)
- [Proyecto QuantFirefly](https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/#q30)
- [Informe bilingue (PDF)](https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/QuantFirefly-Report.pdf?v=20261229)
- [Pagina de pruebas de cache](https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/#sessions)
- [Video bilingue de 60 segundos](https://kelvinfkr.github.io/IntrinsicBitsResearch/?cut=bi#quantall)
