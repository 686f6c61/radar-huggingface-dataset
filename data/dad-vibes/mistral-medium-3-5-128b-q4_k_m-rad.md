# dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad

## Resumen

Mistral-Medium-3.5-128B-Q4_K_M-rad es un contenedor de pesos cuantizados del modelo Mistral Medium 3.5 128B de Mistral AI, empaquetado por el usuario dad-vibes en el formato `.rad` que consume el motor de inferencia Radiance y su bifurcacion para Windows, Brilliance. No se trata de un modelo nuevo ni de un ajuste fino: es una importacion bit a bit de la cuantizacion Q4_K_M publicada por bartowski, sin recuantizar ni alterar los pesos, pensada para ejecutar el modelo en GPUs AMD RDNA4 mediante HIP.

El modelo base es un transformer denso de 128.000 millones de parametros, 88 capas y una ventana de contexto de 256.000 tokens, con configuracion RoPE YaRN corregida por Mistral el 1 de mayo de 2026. El contenedor ocupa 73,02 GiB y esta dividido en ocho partes alojadas en el Hub, con un plan de despliegue previsto sobre cuatro tarjetas Radeon AI PRO R9700 de 32 GB en paralelo tensorial 4.

La relevancia actual es doble: por un lado, demuestra un flujo de conversion que preserva exactamente los bloques cuantizados de un GGUF de referencia; por otro, abre la puerta a servir un modelo de 128B en hardware AMD de consumo profesional, un terreno hasta ahora dominado por CUDA. El estado es de vista previa: el contenedor aun no se ha cargado en GPUs y depende de un plugin `mistral3` que no esta en ninguna version publicada de Brilliance ni de Radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (88 capas), RoPE con YaRN |
| Parametros totales | 128.000 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (mezcla Q4_K, Q5_K, Q6_K y normas F32); el contenedor incluye tambien referencias a Q5_K y Q6_K en los tags |
| Idiomas soportados | no disponible |
| Licencia | Modified MIT (atribucion obligatoria; sin derechos para empresas con ingresos mensuales consolidados globales superiores a 20 millones de dolares) |
| Formato de pesos | Contenedor `.rad` (importacion bit a bit de GGUF Q4_K_M), dividido en 8 partes `.part-00` a `.part-07` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 88 capas con atencion multi-cabeza y RoPE extendido mediante YaRN (factor 64 sobre 4096, beta_fast 4, beta_slow 1, factor de atencion 1,4158883), lo que habilita la ventana de 256K tokens. La configuracion incorpora la correccion de contexto largo publicada por Mistral el 1 de mayo de 2026 (commit `c4be198`, `mscale_all_dim` a 0) y desactiva la escala de temperatura de Llama-4. El tokenizador es Tekken de Mistral, con los identificadores 34 a 37 reservados para las etiquetas think y para los marcadores `[MODEL_SETTINGS]` y `[/MODEL_SETTINGS]`; se verifico contra Hugging Face sobre 2.307 identificadores sin diferencias.

La cuantizacion procede del GGUF Q4_K_M de bartowski (commit `76e46d96`), generado con una imatrix tras la correccion de contexto. La distribucion por tipo de bloque es la siguiente: `ffn_gate` y `ffn_up` en Q4_K; `attn_q`, `attn_v` y `ffn_down` en Q6_K en 44 de las 88 capas y Q4_K en el resto; `attn_k` y `attn_output` en Q5_K; `output` en Q6_K; `token_embd` en Q4_K; normas en F32. El desglose de bytes por codificacion es Q4_K 48.554.311.680, Q6_K 19.941.949.440, Q5_K 9.896.460.288 y F32 8.699.904, cifras que coinciden exactamente con la cabecera del GGUF original.

La conversion se realizo con `rad-convert` sin receta, importando cada bloque sin recuantizar. Las parejas `ffn_gate` y `ffn_up` de cada capa se fusionan en un unico peso, de modo que el contenedor almacena 707 pesos frente a los 795 tensores del GGUF en dos shards. El tokenizador se toma directamente de `tokenizer.json` de Mistral porque la etiqueta `pixtral` del pre-tokenizador del GGUF produce una division distinta en el motor. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Mistral Medium 3.5 128B.
- Modo de razonamiento explicito mediante las etiquetas think integradas en el tokenizador (identificadores 34 y 35).
- Soporte de plantilla de chat propia, incrustada en el contenedor a partir del GGUF.
- Capacidad de vision (Pixtral) presente en el modelo base, pero no conectada en este contenedor segun la model card.
- Procesamiento de contexto largo de hasta 256K tokens gracias a la configuracion YaRN.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este contenedor.

## Casos de uso

- Analisis de documentos extensos: con 256K tokens de contexto, el modelo puede ingerir contratos, expedientes o bases de codigo completas en una sola pasada, algo inviable en modelos de contexto corto.
- Despliegue en infraestructura AMD: el contenedor esta pensado para cuatro Radeon AI PRO R9700 en paralelo tensorial 4, lo que permite servir un modelo de 128B en un nodo de GPUs AMD sin depender de CUDA.
- Investigacion en motores de inferencia: sirve como banco de pruebas para validar la paridad entre el motor Radiance/Brilliance y llama.cpp, dado que la importacion es bit a bit y verificable por hash.
- Razonamiento multi-paso con traza explicita: las etiquetas think permiten separar el razonamiento interno de la respuesta final en aplicaciones que auditan el proceso de decision.
- Reproducibilidad de cuantizaciones: al conservar exactamente los bloques del GGUF de bartowski, el contenedor es util para comparar resultados numericos entre motores sin que la cuantizacion introduzca variables adicionales.
- Prototipado en Windows con hardware de consumo profesional: la bifurcacion Brilliance esta orientada a Windows sobre RDNA4, lo que facilita entornos de desarrollo fuera de Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la carga en cuatro tarjetas y la comparacion contra llama.cpp estan pendientes, y que la verificacion realizada hasta la fecha se limita a una comprobacion byte a byte contra el GGUF y a una validacion del decodificador sobre Ministral-3-3B frente a Hugging Face transformers.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21 GiB de pesos por tarjeta en un despliegue de cuatro GPUs, mas el espacio para contexto.
- Configuracion prevista: cuatro tarjetas Radeon AI PRO R9700 de 32 GB (gfx1201, RDNA4) con paralelo tensorial 4.
- No cabe en una GPU de consumo convencional: el contenedor completo ocupa 73,02 GiB, por lo que se requiere agregacion de memoria entre varias tarjetas.
- Software: motor Brilliance con el plugin `mistral3` (trabajo de la version 0.4.1), aun no incluido en ninguna version publicada de Brilliance ni de Radiance.
- Los bloques Q4_K se sirven mediante los kernels Q5_K (con el quinto bit a cero) hasta que existan kernels nativos Q4_K.
- Latencia y throughput: no disponibles; no se ha realizado aun la carga en GPUs.
- Alternativas de despliegue no contempladas en la informacion: el GGUF original de bartowski puede usarse con llama.cpp u otros motores compatibles, pero este contenedor `.rad` esta atado al ecosistema Radiance/Brilliance.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Mistral-Medium-3.5-128B-Q4_K_M-rad | 128B denso | 256K | `.rad` (Q4_K_M) | Modified MIT | Vista previa, no cargado en GPU |
| mistralai/Mistral-Medium-3.5-128B | 128B denso | 256K | safetensors | Modified MIT | Modelo base oficial |
| bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF | 128B denso | 256K | GGUF (Q4_K_M) | Modified MIT | Publicado y verificado como referencia |
| Ministral-3-3B | 3B denso | no disponible | safetensors | no disponible | Usado para validar el decodificador |

La comparacion de rendimiento entre estas variantes no esta disponible: no se han publicado resultados de benchmarks ni mediciones de throughput para el contenedor `.rad`.

## Limitaciones y advertencias

- Estado de vista previa: el contenedor no se ha cargado en GPUs y depende de un plugin `mistral3` no publicado; no es apto para produccion en su estado actual.
- La vision (Pixtral) no esta conectada, por lo que las capacidades multimodales del modelo base no estan disponibles en este contenedor.
- Los kernels nativos Q4_K no existen aun en Brilliance; se emulan con kernels Q5_K, lo que puede afectar al rendimiento y no esta validado en carga real.
- Licencia Modified MIT con umbral de ingresos: las empresas con ingresos mensuales consolidados globales superiores a 20 millones de dolares no tienen derechos de uso. Requiere atribucion a Mistral AI y a bartowski.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada para este contenedor ni documentados en la model card.
- Idiomas soportados: no disponibles; no se puede confirmar el alcance multilingue del modelo base a partir de esta ficha.
- El proceso de reensamblado exige unos 74 GiB de espacio libre adicional durante la union de las ocho partes, ademas de la descarga.
- Dependencia de hardware muy especifico (RDNA4, gfx1201) y de un stack de software en desarrollo, lo que limita la portabilidad.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Cuantizacion GGUF de referencia: https://huggingface.co/bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF
- Repositorio de Brilliance: https://github.com/adamczhang/Brilliance
