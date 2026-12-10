# jakeatx/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF es una cuantizacion de terceros del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jakeatx. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parametros totales, de los que solo un subconjunto se activa por token (de ahi la denominacion A3B, aproximadamente 3.000 millones de parametros activos). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La particularidad de esta publicacion no es el modelo en si, sino el formato de cuantizacion. Los pesos se han comprimido a 3.1 bits por peso mediante formatos propietarios (AI6.5NL, AmpInt+, Q8_0, BF16) definidos por el runtime llamAmpere, un fork de llama.cpp orientado a tarjetas Ampere (RTX 30-series). El objetivo declarado es ejecutar el modelo completo con 262.144 tokens de contexto en una GPU de 10 GB de VRAM (RTX 3080), manteniendo los expertos enrutados en RAM del sistema y una cache automatica de expertos en VRAM.

Es relevante ahora porque demuestra una via practica para servir un MoE de casi 36.000 millones de parametros con contexto de 256K en hardware de consumo, algo que las cuantizaciones estandar de llama.cpp no permiten. No obstante, los ficheros no cargan en llama.cpp estandar: requieren llamAmpere v0.8.1 o superior, y se recomienda v0.8.2.2 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion y expertos compartidos; capa MTP integrada (blk.40) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos; cifra exacta no confirmada) |
| Longitud de contexto | 262.144 tokens (256K) en 10 GB VRAM; hasta 1M en GPU completa de 24 GB |
| Tipos de cuantizacion | 3.1 bpw global; AI6.5NL (6.5-bit), AmpInt+ (5-bit y 2.5/3-bit), Q8_0, BF16; KV cache 4-bit SJ-KVaRN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere runtime llamAmpere, no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.900 millones de parametros totales. La model card de esta cuantizacion describe la estructura de pesos: atencion sensible, expertos compartidos y cabeza de salida en AI6.5NL (6.5 bits) y AmpInt+ (5 bits); una mezcla hibrida de expertos enrutados con 80 tensores a 2.5 bits y 40 a 3 bits ponderados por Hessiano; embeddings de tokens e hiperconexiones en Q8_0; normas y puertas en BF16. Ademas, el modelo incorpora una tabla de embeddings N-gram por capa de aproximadamente 20.000 millones de parametros, distribuida como fichero externo (companion) y no incluida en el GGUF principal.

La innovacion tecnica mas destacable de esta publicacion es la capa MTP (multi-token prediction) integrada en el propio GGUF como bloque blk.40, actualizada en diciembre de 2026 a la cabeza MTP oficial de Qwen. Esta capa actua como drafter para decodificacion especulativa sin fichero separado ni VRAM adicional, y se ejecuta de forma nativa en llamAmpere v0.8.2.2 o superior. El resto de los 40 niveles principales del modelo permanece intacto bit a bit respecto a la version anterior. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con modo thinking (etiquetas think) y muestreo recomendado de temperature=1.0, top_p=0.95, top_k=20.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y se ofrece un proyector mmproj BF16 opcional para imagenes y video.
- Procesamiento de contexto largo: hasta 262.144 tokens en 10 GB de VRAM y hasta 1M en tarjetas de 24 GB.
- Decodificacion especulativa mediante la cabeza MTP integrada (blk.40), que acelera la generacion sin drafter externo.
- Servidor compatible con API de OpenAI en http://127.0.0.1:8080, lo que facilita integracion con clientes existentes.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo con RTX 3080: el modelo cabe en 10 GB de VRAM con contexto de 256K, lo que permite cargar repositorios completos o varios ficheros en una sola sesion sin truncar.
- Analisis de documentos largos y RAG: la ventana de 262.144 tokens y la tabla N-gram externa orientada a recuperacion permiten procesar informes, contratos o bases de conocimiento extensas en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y contexto persistente, servidas mediante la API compatible con OpenAI del llama-server de llamAmpere.
- Procesamiento de imagenes y video en local: con el proyector mmproj BF16 se pueden describir capturas, transcribir diagramas o resumir fotogramas sin enviar datos a la nube.
- Agentes de razonamiento multi-paso: el modo thinking y la decodificacion especulativa MTP permiten cadenas de razonamiento largas con latencia reducida en hardware de consumo.
- Prototipado e investigacion en hardware limitado: permite evaluar un MoE de 36B con contexto de 256K en una unica GPU consumer, algo imposible con cuantizaciones estandar de llama.cpp.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local (expertos en RAM, tabla N-gram en NVMe), los datos no salen del equipo.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL frente a la referencia BF16, medidas sobre 9 ejecuciones y 48.600 tokens puntuados (16.200 de codigo, 16.200 agenticos y 16.200 de RAG), usando KV cache SJ-KVaRN de 4 bits en ambos casos:

| Modelo | Tamano del tronco | Tabla N-gram | KLD media | Mismo token top | KLD codigo | KLD agentico | KLD RAG |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B ATX 10 GB 3.1 bpw | 13,95 GB | 8-bit (por defecto) | coincide con BF16 a 2 cifras significativas (dentro de 0,0003 KLD) | no disponible | no disponible | no disponible | no disponible |

La tabla de la model card queda truncada en el texto proporcionado, por lo que no se dispone de los valores numericos completos de KLD por categoria ni de la tasa de coincidencia de token superior. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 10 GB (RTX 3080 10 GB) con tope de 9.216 MiB en modo con escritorio, reservando unos 4,7 GB para la cache de expertos calientes y el KV cache de 256K.
- En tarjetas de 24 GB se puede mantener el modelo completo en GPU con contexto de hasta 1M.
- RAM del sistema: al menos el tamano del fichero (13,95 GB) libres, ademas de lo que use el sistema operativo; los expertos enrutados residen en RAM.
- Almacenamiento: SSD NVMe para el streaming bajo demanda de la tabla N-gram externa (21,76 GB en 8 bits, 15,36 GB en 5 bits o 11,52 GB en 4 bits).
- GPU recomendadas: RTX 3080 10 GB (objetivo principal), RTX 3090/4090 de 24 GB para modo GPU completa; arquitectura Ampere o superior.
- Runtime obligatorio: llamAmpere v0.8.1 o superior (v0.8.2.2+ recomendado), disponible para Linux y Windows. No carga en llama.cpp estandar.
- Opciones de despliegue: llama-server de llamAmpere con flags --cpu-moe, --moe-cache auto, -fa on, -ctk sjkvarn4, -ctv sjkvarn4, --fit on.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Runtime | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B ATX 10 GB 3.1 bpw (esta ficha) | 35,9B totales (MoE) | 256K en 10 GB; 1M en 24 GB | 3.1 bpw propietaria | llamAmpere | Apache 2.0 |
| Qwen4-35B-A3B (base BF16) | 35,9B totales (MoE) | no disponible | BF16 | llama.cpp / vLLM | Apache 2.0 |
| Cuantizaciones GGUF estandar de llama.cpp | 35,9B totales (MoE) | limitado por VRAM disponible | Q4_K_M, Q5_K_M, etc. | llama.cpp | Apache 2.0 |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La diferencia principal es que la cuantizacion ATX permite contexto de 256K en 10 GB de VRAM, mientras que las cuantizaciones estandar de llama.cpp exigen mas VRAM o reducen drasticamente el contexto.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los ficheros no cargan en llama.cpp estandar y requieren llamAmpere, un fork de terceros con menor base de usuarios y soporte.
- La cuantizacion a 3.1 bpw introduce degradacion medible frente a BF16 (KLD dentro de 0,0003 con la tabla de 8 bits; hasta 0,0008 adicional con la tabla de 4 bits).
- La tabla N-gram externa es obligatoria y anade entre 11,52 y 21,76 GB de almacenamiento, ademas de requerir streaming desde NVMe.
- El modo de decodificacion especulativa con sesgo de modo usa una distribucion de muestreo ligeramente distinta al muestreo exacto, lo que puede afectar a la reproducibilidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a los modelos de lenguaje.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento en castellano.
- Soporte de tool calling y function calling: no confirmado.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de responsabilidad sobre el modelo base y la cuantizacion de terceros debe verificarse antes de produccion.
- En tarjetas con escritorio activo, el flag --fit on reduce automaticamente el contexto si otros programas consumen VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros companion (tabla N-gram y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere (repositorio): https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
