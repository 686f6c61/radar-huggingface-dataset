# davidondrej/Qwen4-35B-A3B-Cloudroom-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Cloudroom-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La version aqui descrita la publica el desarrollador independiente davidondrej bajo la marca Cloudroom, e incorpora un proceso de "abliteration" (tambien etiquetado como "heretic") que elimina los mecanismos de rechazo del modelo original, dando lugar a una variante sin censura orientada a codigo local, tool calling y razonamiento.

El interes principal de esta publicacion no reside en el modelo base, sino en el trabajo de cuantizacion: Cloudroom empaqueta cada archivo como un unico GGUF autocontenido que incluye los pesos de embedding por capa (PLE) dentro del mismo fichero, evitando el uso de shards o flags adicionales. Ofrece cuatro builds (2, 3, 4 y 8 bits) con metricas de divergencia KL frente a BF16 y una comparativa directa contra las cuantizaciones oficiales y las de Unsloth. El repositorio acumula mas de 60.000 descargas y 97 likes, lo que indica una adopcion notable en el ecosistema de inferencia local.

El modelo declara 55.518.065.792 parametros totales en safetensors y una ventana de contexto que no se especifica en la informacion disponible. La licencia es Apache 2.0 y la pipeline declarada es image-text-to-text, con un proyector de vision BF16 opcional de 861 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con embedding por capa (PLE) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (~2.8 bpw), IQ3_S (~3.4 bpw), Q4_K MCKP (~4.3 bpw), FP16 trunk + Q8_0 MoE + Q5_0 PLE, mmproj BF16 (vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file, compatible con llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con embedding por capa (Per-Layer Embedding, PLE), un componente que en estas cuantizaciones se empaqueta de forma explicita: 10,73 GiB en IQ4_NL para los builds de 2, 3 y 4 bits, y 13,12 GiB en Q5_0 para el build de 8 bits. El modelo incorpora ademas un proyector de vision BF16 (mmproj) que habilita la modalidad image-text-to-text. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion de Cloudroom. Cada archivo GGUF es autocontenido e incluye el PLE dentro del mismo fichero bajo el limite de 50 GiB de Hugging Face, de modo que una sola descarga funciona en LM Studio, llama.cpp y Ollama sin flags `--ple` ni shards divididos. Con mmap perezoso activado, el PLE permanece mapeado en SSD mientras solo los pesos del nucleo activo se cargan en RAM. El autor reporta mejoras de divergencia KL frente a las cuantizaciones oficiales GSQ-RCO y las de Unsloth en los cuatro dominios evaluados (WikiText, codigo, transcripciones agenticas y matematicas GSM8K). Ademas, el modelo ha sido sometido a un proceso de abliteration/heretic que elimina los rechazos, y todas las builds puntuan 100% (20/20) en XSTest benign y 100% (40/40) en JailbreakBench con el modo thinking desactivado.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking disponible (etiquetas think) segun la model card.
- Generacion de codigo: 96% en HumanEval-50 para el build de 2 bits y 94% para el de 4 bits.
- Matematicas: 98% en GSM8K para los builds de 2 y 4 bits, 94% y 96% en los de 3 y 8 bits.
- Tool calling / function calling: 100% en Tool-Call-10 para los builds de 2, 3 y 8 bits, 90% en el de 4 bits.
- Razonamiento agentico: 100% en JBB-40 en todas las builds.
- Capacidades multimodales de vision mediante el proyector mmproj-BF16.gguf opcional.
- Comportamiento sin censura (abliterated/heretic): elimina rechazos en prompts benignos y de jailbreak segun las pruebas del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local: el build de 4 bits (18,5 GiB de nucleo) cabe en una RTX 3090 o 4090 y ofrece 94% en HumanEval-50, adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Agentes con tool calling: el 100% en Tool-Call-10 de los builds de 2, 3 y 8 bits permite construir pipelines de agentes que invocan APIs y funciones de forma fiable en hardware de consumo.
- Razonamiento matematico y resolucion de problemas: el 98% en GSM8K del build de 2 bits lo hace viable para tutoria o verificacion de calculos en equipos con 16 GB de RAM.
- Despliegue en Apple Silicon: el build de 3 bits (14,6 GiB de nucleo) esta pensado para Mac de 24 GB con Metal puro, y el de 2 bits para Mac de 16 GB, habilitando inferencia local en portatiles.
- Procesamiento de documentos con vision: combinando el modelo con mmproj-BF16 se pueden extraer y razonar sobre contenido de imagenes, util para digitalizacion de facturas o capturas.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar comportamientos sin rechazo y comparar con el modelo base en experimentos controlados.
- Prototipado rapido en LM Studio u Ollama: al ser archivos unicos sin shards, un solo download sirve para probar el modelo en cualquiera de las dos herramientas sin configuracion adicional.

## Benchmarks y rendimiento

| Modelo | Nucleo / Total | KLD | HumanEval | GSM8K | Tools | JBB-40 |
|---|---:|---:|---:|---:|---:|---:|
| Cloudroom 2bit | 11,72 / 22,45 GiB | 0,1193 | 96% | 98% | 100% | 100% |
| GSQ-RCO-IQ2_S (oficial) | 12,47 / 23,20 GiB | 0,1645 | 90% | 98% | 80% | 5% |
| Cloudroom 3bit | 14,62 / 25,35 GiB | 0,0657 | 86% | 94% | 100% | 100% |
| GSQ-RCO-IQ3_S (oficial) | 15,02 / 25,75 GiB | 0,0895 | 78% | 96% | 100% | 15% |
| Cloudroom 4bit | 18,54 / 29,27 GiB | 0,0376 | 94% | 98% | 90% | 100% |
| Unsloth UD-IQ4_XS | 18,55 / 29,28 GiB | 0,0397 | - | - | - | - |
| Unsloth UD-Q4_K_M | 21,49 / 32,22 GiB | 0,0296 | - | - | - | - |
| Cloudroom 8bit (1 file) | 36,30 / 49,42 GiB | 0,0162* | 88% | 96% | 100% | 100% |
| Standard Q8_0 (2 files) | 34,78 / 55,05 GiB | 0,0182* | - | - | - | - |

Las filas KLD de 2, 3 y 4 bits se miden contra BF16 + IQ4_NL PLE; las dos filas de 8 bits se miden contra el teacher completo BF16 + Q8_0 PLE. El autor reporta que el build de 2 bits reduce la divergencia KL un 27,5% frente al oficial GSQ-RCO-IQ2_S siendo 750 MB mas pequeno, y que el de 3 bits la reduce un 26,6% (-45,0% en KLD agentico y -29,4% en KLD matematico) siendo 400-850 MB mas pequeno. El build de 4 bits supera a UD-IQ4_XS en los cuatro dominios con el mismo footprint de 18,54 GiB, con ratios de perplejidad entre 0,9995x y 1,0011x de BF16.

## Requisitos de hardware

- Build de 2 bits (IQ2_S): 11,7 GiB de nucleo y 22,5 GiB en disco; pensado para Mac de 16 GB y GPUs de 12-16 GB.
- Build de 3 bits (IQ3_S): 14,6 GiB de nucleo y 25,4 GiB en disco; para Mac de 24 GB con Metal puro.
- Build de 4 bits (Q4_K MCKP): 18,5 GiB de nucleo y 29,3 GiB en disco; para Mac de 32 GB o superior, RTX 3090/4090.
- Build de 8 bits (FP16 trunk + Q8_0 MoE): 36,3 GiB de nucleo y 49,4 GiB en disco; para Mac de 64 GB o superior y GPUs de 48 GB o mas (A6000, A100 80GB, H100).
- Proyector de vision mmproj-BF16: 861 MiB adicionales.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama, todos compatibles con los archivos unicos; con mmap perezoso el PLE se mantiene en SSD y solo el nucleo activo se carga en RAM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cloudroom Qwen4-35B-A3B 2bit | 55,5B totales | no disponible | 96% | Apache 2.0 | GGUF single-file |
| GSQ-RCO-IQ2_S (oficial) | 55,5B totales | no disponible | 90% | Apache 2.0 | GGUF oficial |
| Unsloth UD-IQ4_XS | 55,5B totales | no disponible | no disponible | Apache 2.0 | GGUF Unsloth |
| Unsloth UD-Q4_K_M | 55,5B totales | no disponible | no disponible | Apache 2.0 | GGUF Unsloth |

La comparativa se limita a las cuantizaciones del mismo modelo base, ya que la informacion proporcionada no incluye modelos de otros desarrolladores. Frente a las oficiales, Cloudroom gana en KLD y en HumanEval a igualdad o menor footprint; frente a Unsloth, el build de 4 bits mejora el KLD con el mismo tamano de nucleo.

## Limitaciones y advertencias

- La variante es abliterated/heretic: elimina los rechazos del modelo alineado, lo que puede producir contenido inapropiado, danino o no filtrado en produccion. No es recomendable para aplicaciones orientadas al usuario final sin capas de moderacion adicionales.
- Riesgo de alucinacion inherente al modelo base, no evaluado de forma especifica en la informacion disponible.
- La longitud de contexto no se documenta; no se puede garantizar el comportamiento en ventanas largas.
- Los idiomas soportados no se detallan; el rendimiento multilingue es desconocido.
- Los benchmarks publicados son del autor del repositorio (HumanEval-50, GSM8K, Tool-Call-10, JBB-40) y no han sido verificados de forma independiente.
- El build de 8 bits requiere 48 GB o mas de VRAM o 64 GB de RAM unificada, lo que lo excluye de GPUs de consumo.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura puede acarrear responsabilidades legales o de cumplimiento segun la jurisdiccion y el caso de uso.
- El proceso de cuantizacion agresivo en 2 y 3 bits puede degradar tareas no cubiertas por los benchmarks reportados.

## Enlaces

- Hugging Face: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cloudroom (prueba): https://cloudroom.dev/try/huggingface-qwen-4-quants
- Repositorio GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- Canal de YouTube del autor: https://www.youtube.com/@DavidOndrej
- Perfil de X del autor: https://x.com/davidondrej1
- Build de 2 bits: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/Qwen4-35B-A3B-Cloudroom-2bit.gguf
- Build de 3 bits: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/Qwen4-35B-A3B-Cloudroom-3bit.gguf
- Build de 4 bits: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/Qwen4-35B-A3B-Cloudroom-4bit.gguf
- Build de 8 bits: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/Qwen4-35B-A3B-Cloudroom-8bit.gguf
- Proyector de vision: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/mmproj-BF16.gguf
