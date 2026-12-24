# addiesam/Qwen3.5-0.8B_qvb8_1e-3_mobile

## Resumen
Qwen3.5-0.8B_qvb8_1e-3_mobile es un pack de inferencia en dispositivo del modelo base Qwen/Qwen3.5-0.8B, comprimido con el paradigma de compresion certificada qvb8 (tau = 1e-3) y distribuido por addiesam (Dr. Addie Sam, Sam, Chi Ngai) para su motor de inferencia qvb8. El pack ocupa 688 MB en un unico fichero `.qvbm` de 688.364.787 bytes con mapeo en memoria, pensado para ejecutarse en la CPU de un telefono Android de forma totalmente offline.

El motivo de su relevancia es que habilita inferencia local de un modelo de 0,8B parametros en hardware movil de gama media con un limite de error garantizado por fila: cada peso no escapado cumple |error| <= tau (1e-3). El motor incluye ademas un drafter DeepONet para decodificacion especulativa, lo que eleva el rendimiento en texto repetitivo hasta aproximadamente 22 tok/s.

El pack NO es compatible con transformers, llama.cpp/GGUF ni SGLang: solo carga en el motor qvb8 y requiere la aplicacion Android version 1.6.25 o posterior. La model card no especifica arquitectura ni ventana de contexto del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (denominacion del base: 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | qvb8 con tau = 1e-3; filas empaquetadas a 4-8 bits (formato `qvb8p`), descomprimidas al vuelo a int8, escapes exactos como pares (columna, delta); reconstruccion identica a bit con el layout de un byte |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | apache-2.0 (base Qwen3.5-0.8B tambien Apache-2.0) |
| Formato de pesos | `.qvbm` (688 MB, mapeo en memoria); no compatible con safetensors, GGUF ni otros formatos |

## Arquitectura y entrenamiento
La ficha disponible no describe la arquitectura del modelo base Qwen3.5-0.8B mas alla de su nombre y su procedencia del equipo Qwen. Tampoco se informan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO.

La innovacion tecnica del pack es el esquema qvb8 de compresion certificada: cada fila de pesos se codifica en una banda virtual con `min_s = row_min + tau`, `tau_s = 2 * tau` e `id = floor((w - row_min) / tau_s)`, de modo que todo peso no escapado lleva un certificado de error acotado |error| <= tau. Los valores outliers se almacenan como escapes exactos y las filas que requieren mas de 8 bits se conservan enteras. El proceso de construccion tiene dos pasos: `qv_band pack_model` calibra y certifica cada tensor del checkpoint bf16 original por fila (restauracion verificada en fp16 y bf16), y `tools/convert.py --pack --bits packed` empaqueta el resultado en un unico `.qvbm` con cada fila al ancho de bits que necesita (4-8 bits), escapes como pares (columna, delta) y un byte alto para filas anchas, sin recuantizacion en ese paso. El kernel opera sobre la forma propia del pack mediante decodificacion de id al vuelo, producto escalar factorizado y operaciones amigables con shift-add (kernel ARM `sdot`), y el pack incorpora un drafter DeepONet para decodificacion especulativa.

## Capacidades
- Generacion de texto y conversacion en ingles, chino, japones y coreano.
- Traduccion en tiempo real (escucha-traduccion, 聽譯) y subtitulado de conferencias: la model card lo presenta como el pack mas rapido para estos casos.
- ASR offline, traduccion y TTS opcional dentro de la aplicacion Android.
- Chat local totalmente offline en la CPU del telefono.
- Servidor compatible con la API de OpenAI en la red local (`http://PHONE-IP:8080/v1`, cualquier API key) para usar el telefono como backend de inferencia, incluso como replica detras del router ai_engine.
- Decodificacion especulativa mediante n-gram y DeepONet.
- No se documentan tool calling, function calling, agentes, modo de razonamiento ni vision en la informacion disponible.

## Casos de uso
- Escucha-traduccion en tiempo real: el motor ejecuta el pack offline en la CPU del telefono con ASR, traduccion y TTS opcional; con ~22 tok/s en decodificacion especulativa sobre texto repetitivo es el candidato recomendado para esta tarea.
- Subtitulacion de clases o conferencias: la model card lo designa como la opcion recomendada para subtitulos en directo por ser el pack mas rapido del catalogo.
- Chat offline en zona sin conectividad: la aplicacion Android sirve conversacion local sin red, apropiada para entornos con restricciones de privacidad o de comunicaciones.
- Backend de inferencia en redes locales: la API compatible con OpenAI expone el modelo en la LAN para que otros dispositivos o gadgets consuman el telefono como servidor, lo que permite usar un movil como replica economica.
- Prototipado y pruebas de motores de inferencia moviles: util para investigar compresion con cota L-infinito (tau = 1e-3) y medir el compromiso entre tamano, tasa de bits (4-8 bits) y latencia en CPU ARM.
- Despliegue multilingue en cuatro idiomas (en, zh, ja, ko): adecuado para aplicaciones de traduccion de bolsillo que requieran estos idiomas sin depender de un servicio en la nube.
- Despliegue en entornos aislados con requisito de licencia permisiva: la combinacion de Apache-2.0 en pack y base facilita la redistribucion en productos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son mediciones del pack en un Redmi Note 12 5G (Snapdragon 4 Gen 1, Adreno 619), en CPU pura:

| Metrica | Valor medido |
|---|---|
| Saturaci\u00f3n de lectura de memoria | ~12.6 GB/s desde 1 hilo; la decodificacion esta limitada por ancho de banda |
| Decode (2 hilos, nucleos rapidos) | 14.5 tok/s |
| Decode (8 hilos) | 11.8 tok/s |
| Decode especulativo (n-gram + DeepONet) | hasta ~22 tok/s en texto repetitivo |
| Prompt | ~47.7 tok/s en CPU |
| Vulkan/GPU | mas lento en esa GPU y copia el fichero a RAM; se recomienda solo CPU |
| OpenCL | sin runtime en ese dispositivo |

## Requisitos de hardware
- Tamano del pack en disco/memoria: 688 MB (688.364.787 bytes) para el fichero `.qvbm`.
- VRAM: no disponible; el pack esta disenado para ejecutarse en CPU, con mapeo en memoria del fichero.
- GPU recomendadas: no aplica; la model card recomienda CPU solo en el dispositivo probado (Adreno 619) y reporta que Vulkan es mas lento y duplica el uso de RAM.
- Cabida en hardware de consumo: si, en telefonos Android de gama media como el Redmi Note 12 5G (Snapdragon 4 Gen 1); no se documentan pruebas en GPU de escritorio ni en RTX/A100/H100.
- Opciones de despliegue: exclusivamente la aplicacion qvb8 para Android (version 1.6.25 o posterior), cargando el fichero `.qvbm` desde el catalogo `models.json` o colocandolo en `Android/data/com.addiesam.qvb8engine/files/models/`. No compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni transformers.
- Latencia y throughput: 14.5 tok/s de decode a 2 hilos, 11.8 tok/s a 8 hilos, hasta ~22 tok/s con decodificacion especulativa y ~47.7 tok/s de prompt en CPU del Redmi Note 12 5G.

## Comparativa con modelos similares
| Modelo | Base | tau | Tamano | Mejor para |
|---|---|---|---|---|
| Qwen3.5-0.8B_qvb8_1e-3_mobile (este) | Qwen3.5-0.8B | 1e-3 | 688 MB | Traduccion en tiempo real y subtitulos (el mas rapido) |
| Qwen3.5-2B_qvb8_1e-3_mobile | Qwen3.5-2B | 1e-3 | no disponible | Mejor calidad de traduccion, mas lento |
| Qwen3.5-2B_qvb8_2e-3_mobile | Qwen3.5-2B | 2e-3 | no disponible | Misma velocidad y tamano que el 1e-3, cota de error mas laxa |

Los tres comparten licencia Apache-2.0, motor qvb8 y el mismo catalogo `models.json`, por lo que la aplicacion puede alternar entre ellos. Comparativas con modelos de otros formatos (GGUF, safetensors) no estan disponibles, ya que estos packs no cargan en esos motores.

## Limitaciones y advertencias
- Compatibilidad restringida: el pack solo funciona en el motor qvb8 y requiere la aplicacion Android 1.6.25 o superior; las versiones anteriores no pueden leer el fichero.
- No es un modelo para pipelines estandar: no carga en transformers, llama.cpp/GGUF ni SGLang, lo que bloquea el uso en infraestructura habitual de servidor.
- La cota de error es por fila y por tensor (|error| <= tau = 1e-3) tras la certificacion; la model card no publica evaluaciones de calidad downstream (perplejidad, benchmarks) para este tau.
- Idiomas soportados limitados a en, zh, ja y ko; no se declara castellano.
- La model card no documenta sesgos, tasa de alucinacion ni longitud de contexto, por lo que no es posible evaluar riesgos de produccion en esos ambitos.
- Rendimiento dependiente del ancho de banda de memoria del dispositivo: los datos medidos corresponden a un Snapdragon 4 Gen 1 y no deben extrapolarse a otros SoC.
- El uso de Vulkan desaconsejado por el autor en el dispositivo probado; OpenCL no disponible alli.
- Licencia Apache-2.0 en pack y en el modelo base Qwen3.5-0.8B, permisiva para uso comercial; conviene revisar igualmente los terminos del motor qvb8 y de la aplicacion Android, no detallados en la informacion disponible.
- Repo recien creado (15-12-2026) con 0 descargas y 0 likes: madurez y soporte comunitario no verificables.

## Enlaces
- Hugging Face: https://huggingface.co/addiesam/Qwen3.5-0.8B_qvb8_1e-3_mobile
- Packs relacionados: https://huggingface.co/addiesam/Qwen3.5-2B_qvb8_1e-3_mobile
- Packs relacionados: https://huggingface.co/addiesam/Qwen3.5-2B_qvb8_2e-3_mobile
- Motor qvb8: https://github.com/addiesam/qvb8
- Cita bibliografica: Sam, Chi Ngai, Certified L-infinity-Bounded Compression for AI Models I & II, Zenodo, doi:10.5281/zenodo.23815007 y doi:10.5281/zenodo.23816044
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
