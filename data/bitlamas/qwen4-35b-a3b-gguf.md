# bitlamas/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) dispersa de Qwen que procesa texto e imagenes y ofrece una ventana de contexto nativa de 1.048.576 tokens. Esta ficha corresponde a la cuantizacion GGUF publicada por bitlamas, orientada a llama.cpp y con especial atencion a equipos AMD Strix Halo con 128 GB de memoria unificada (Ryzen AI MAX+ 395 y Radeon 8060S) bajo Windows 11.

El modelo combina 35B de parametros en el cuerpo con 8 de 256 expertos enrutados mas un experto compartido activo por token, una capa de prediccion multi-token (MTP) de 0,86B y una tabla de embeddings por capa (PLE) de 20,5B valores que llama.cpp mantiene en RAM del host. La arquitectura qwen4exp tiene 40 capas con atencion completa en cada cuarta capa.

La relevancia de esta publicacion radica en que ofrece cinco cuantizaciones por debajo de Q8_0 con una matriz de importancia propia, mediciones de calidad (KLD frente a BF16), memoria y velocidad en Windows, y recetas concretas para ejecutar el modelo a 1M de contexto en hardware de consumo de gama alta con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp, MoE dispersa, 40 capas, atencion completa en cada cuarta capa |
| Parametros totales | 35B en el cuerpo (metadatos del Hub: 56.376.690.560 parametros de pesos completos) |
| Parametros activos | 8 de 256 expertos enrutados mas un experto compartido por token; capa MTP de 0,86B |
| Longitud de contexto | 1.048.576 tokens nativos; cache KV de 25,0 KiB por token en f16 (25 GiB a 1M) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL y tres cuantizaciones mas pequenas (IQ4_NL en la tabla PLE); proyector mmproj en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj-Qwen4-35B-A3B-Q8_0.gguf |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un transformer de mezcla de expertos dispersa con 40 capas y atencion completa aplicada en cada cuarta capa. Por token se activan 8 de los 256 expertos enrutados ademas de un experto compartido. Incluye una capa de prediccion multi-token (MTP) de 0,86B parametros, utilizada para decodificacion especulativa, y una tabla de embeddings por capa (PLE) de 20,5B valores que en llama.cpp reside en RAM del host y se lee por filas segun los tokens lo requieren.

El autor de la cuantizacion genero las cinco variantes mas pequenas a partir del GGUF BF16 de bartowski usando su propia matriz de importancia y una receta unica de tipos de tensor, manteniendo los tensores no expertos en Q8_0 o superior e injertando la capa MTP de unsloth. El shard 2 de cada cuantizacion contiene la tabla PLE: Q8_0 en Q8_0 y Q6_K_XL, Q5_1 en Q5_K_XL e IQ4_NL en las tres cuantizaciones menores. Las mediciones se realizaron con llama.cpp b13323 y un parche propio que acumula los productos matriciales por lotes en FP32 y desactiva la ruta int8 de matrices cooperativas. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` en `chat_template_kwargs`: `xhigh`, `high` (por defecto), `low` u `off`.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) a traves del proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Soporte de tool calling y function calling, con enfasis del autor en tareas agenticas con herramientas y ficheros.
- Contexto nativo de 1M tokens, adecuado para tareas de codigo y agentes sobre repositorios extensos.
- Decodificacion especulativa mediante drafting ngram-mod y soporte de la capa MTP con `draft-mtp` en llama.cpp.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, lo que permite incluir historial extenso y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de cambios, generacion de pruebas o refactorizacion asistida sobre repositorios completos.
- Agentes autonomos con acceso a ficheros: el autor lo describe como competente en trabajo agentico con herramientas y ficheros, por lo que encaja en flujos de edicion de codigo y ejecucion de comandos con multiples pasos.
- Analisis de documentos e imagenes: al aceptar entrada de texto e imagen, sirve para extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo.
- Asistente de investigacion sobre corpus extensos: con 1M de contexto puede ingerir libros tecnicos, papers o transcripciones completas y responder preguntas sobre ellos en una sola sesion.
- Despliegue local en equipos Strix Halo: las recetas del autor permiten ejecutar Q8_0 a 1M de contexto en un Ryzen AI MAX+ 395 con 128 GB DDR5, util para desarrollo sin dependencia de la nube.
- Servidor multimodal con multiples slots: la configuracion `-c 1048576 -ub 1024 -np 4 --kv-unified --cache-ram 0` permite cuatro ranuras de 262k tokens para atender varias peticiones concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de calidad (KLD frente a BF16 en wikitext-2 y transcripciones agenticas), memoria y velocidad:

| Metrica | Valor |
|---|---|
| Prefill de 64k tokens con Q8_0 | 986-990 tok/s en arranque limpio; 689-721 tok/s tras 5,6 dias encendido |
| Decodificacion con Q8_0 | 39,7-40,0 tok/s tras prompt de 600 tokens |
| Llenado de contexto | 1.044.527 tokens a 426 tok/s de media |
| KLD Q6_K_XL | inferior al UD-Q6_K_XL de unsloth |
| KLD desde Q5_K_XL hacia abajo | superior o igual a los ficheros de unsloth de tamano similar |
| Memoria GPU Q8_0 a 1M | 66,2 GiB tras llenado completo (65,4 GiB en modo carve-out de 96 GB) |

## Requisitos de hardware

- VRAM estimada: Q8_0 a 1M de contexto requiere 66,2 GiB de memoria GPU tras llenado completo; el modo carve-out fijo de 96 GB deja 65,4 GiB en GPU y 31,6 GiB para Windows.
- GPU recomendadas: el autor valida AMD Strix Halo (Ryzen AI MAX+ 395 con Radeon 8060S y 128 GB DDR5) bajo Windows 11; no se han probado Linux ni Mac, aunque el autor espera que funcionen.
- En GPU de consumo discreta: no disponible; el modelo no cabe en tarjetas de 24 GB como la RTX 4090 en cuantizaciones altas con contexto largo.
- Opciones de despliegue: llama.cpp (release b13017 para construccion y b13323 para mediciones) mediante `llama-server`, con flags `-ngl 99 -fa on -ctk f16 -ctv f16 --jinja`, `-lm none` y `-lzm on`; drafting ngram-mod o `draft-mtp`.
- Memoria del host: con `-ub 1024` el buffer de computo en host es de 567 MiB; con `-ub 2048` reserva 3,2 GiB.
- Latencia y throughput: ver tabla de benchmarks; las cifras absolutas de prefill varian con el tiempo desde el arranque.
- En Windows, el modo de asignacion dinamica al maximo (123 GB) da un heap de dispositivo de 82,56 GiB y los cargas empiezan a fallar alrededor de 79,9 GiB con el escritorio compartiendo memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta cuantizacion, bitlamas) | 35B MoE, 8 de 256 expertos activos | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (BF16 de bartowski) | 35B MoE | 1.048.576 | Apache 2.0 | GGUF BF16 en Hugging Face |
| Qwen4-35B-A3B UD-Q6_K_XL (unsloth) | 35B MoE | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (ggml-org) | 35B MoE | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |

La comparativa de calidad del autor indica que Q6_K_XL mide un KLD menor que el UD-Q6_K_XL de unsloth, mientras que desde Q5_K_XL hacia abajo los ficheros de unsloth de tamano similar miden igual o mejor. No se dispone de comparativas frente a modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion esta orientada y medida en Windows 11 sobre AMD Strix Halo; Linux y Mac no han sido probados por el autor.
- En Windows, el modo de asignacion de memoria condiciona lo que cabe: con asignacion dinamica los cargas fallan por encima de unos 79,9 GiB si el escritorio comparte memoria.
- `reasoning_effort` solo acepta `xhigh`, `high`, `low` u `off`; cualquier otro valor provoca un error en la plantilla.
- La tabla PLE se mantiene en disco con `-lzm on` y se lee por filas, lo que introduce dependencia de E/S; su tipo de cuantizacion varia segun la variante.
- El rendimiento absoluto de prefill deriva con el tiempo desde el arranque (de 986-990 a 689-721 tok/s tras 5,6 dias), por lo que las cifras no son estables entre sesiones.
- La decodificacion especulativa con `draft-mtp` solo paso una prueba de 128 tokens en las cinco cuantizaciones menores; no se midio su velocidad ni su tasa de aceptacion.
- El parche de llama.cpp usado en las mediciones (acumulacion FP32 en productos por lotes, desactivacion de la ruta int8 cooperativa) es necesario para reproducir las cifras.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- El repositorio ocupa 207,4 GB, por lo que la descarga y el almacenamiento requieren planificacion.

## Enlaces

- Hugging Face: https://huggingface.co/bitlamas/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Arnés de evaluacion gatto: https://github.com/bitlamas/gatto
- Documentacion tecnica y recetas: TECHNICAL.md y carpeta `method/` dentro del repositorio de Hugging Face
