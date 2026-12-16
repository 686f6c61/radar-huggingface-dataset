# MusicForge/MusicBrewer

## Resumen

MusicBrewer es un repositorio de pesos en formato GGUF publicado por MusicForge que empaqueta el conjunto completo de modelos necesarios para ejecutar ACE-Step 1.5, un sistema de generacion de audio y musica. El repositorio no contiene un modelo unico, sino seis ficheros GGUF que cubren todo el pipeline: dos variantes del DiT (modelo de difusion transformer), dos modelos de lenguaje de 1.7B y 0.6B parametros, un codificador de texto basado en Qwen3-Embedding-0.6B y un VAE AutoencoderOobleck para decodificacion estéreo a 48 kHz.

El objetivo declarado del autor es servir de cache local y espejo de los pesos que usan tanto una aplicacion movil como una CLI, de modo que los ficheros no se descarguen dos veces. La model card detalla decisiones de despliegue muy concretas para SoCs moviles (Qualcomm Hexagon DSP), incluyendo la seleccion dinamica entre el LM de 1.7B y el de 0.6B segun el tamano del pool CMA del dispositivo.

El repositorio tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y ocupa 8.9 GB. La licencia y los idiomas no estan declarados en el Hub; la model card remite a la licencia del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: DiT (diffusion transformer) + LM de 1.7B/0.6B + text encoder Qwen3-Embedding-0.6B + VAE AutoencoderOobleck |
| Parametros totales | 662.884.352 (metadatos del Hub; corresponde al LM de 0.6B, no al conjunto completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (todos los ficheros salvo el VAE, en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el Hub; la model card remite a la LICENSE del repositorio upstream |
| Formato de pesos | GGUF |

Desglose de ficheros del repositorio:

| Fichero | Bytes | Rol |
|---|---:|---|
| `acestep-v15-turbo-Q8_0.gguf` | 2.549.528.000 | DiT, 8 pasos (opcion por defecto, mas rapida) |
| `acestep-v15-sft-Q8_0.gguf` | 2.549.527.936 | DiT, 50 pasos (opcion de mayor calidad) |
| `acestep-5Hz-lm-1.7B-Q8_0.gguf` | 1.975.837.568 | LM de 1.7B para SoCs con pool CMA grande |
| `acestep-5Hz-lm-0.6B-Q8_0.gguf` | 709.846.656 | LM de 0.6B para SoCs con CMA restringida |
| `Qwen3-Embedding-0.6B-Q8_0.gguf` | 784.144.960 | Codificador de texto |
| `vae-BF16.gguf` | 337.420.928 | VAE AutoencoderOobleck, decodificacion estéreo a 48 kHz |

## Arquitectura y entrenamiento

El pipeline combina un codificador de texto (Qwen3-Embedding-0.6B) que convierte la entrada textual en representaciones, un modelo de lenguaje de 5 Hz (1.7B o 0.6B) que actua como planificador semantico, un DiT que genera el audio latente mediante difusion y un VAE AutoencoderOobleck que decodifica a audio estéreo de 48 kHz. El DiT se distribuye en dos variantes: `turbo`, configurada para 8 pasos de difusion, y `sft`, configurada para 50 pasos y orientada a calidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La model card tampoco describe innovaciones tecnicas del modelo en si; su contenido se centra en el empaquetado GGUF y en la gestion de memoria en dispositivos moviles.

Un detalle tecnico relevante es la seleccion adaptativa del LM: el DSP Hexagon mapea buffers de host desde el pool CMA (memoria contigua) del kernel. Un Galaxy S26 dispone de 733 MB de CMA mas 483 MB de Gcma y puede mapear el buffer de pesos de ~900 MB del LM de 1.7B junto con una cache KV de ~470 MB; un Moto G Stylus 2025 solo tiene 356 MB y `fastrpc_mmap` devuelve `EPERM` por encima de ese limite, provocando el error `LM load failed`. La aplicacion lee `CmaTotal` al arrancar (`DeviceProfile`) y en esos dispositivos elige el LM de 0.6B y un VAE en CPU, manteniendo DiT, codificadores y detokenizador en la NPU.

## Capacidades

- Generacion de audio y musica a partir de descripciones textuales, con decodificacion estéreo a 48 kHz.
- Dos modos de calidad/latencia: DiT `turbo` de 8 pasos (rapido) y DiT `sft` de 50 pasos (mayor calidad).
- Planificacion semantica mediante un LM de 5 Hz en dos tamanos (1.7B y 0.6B) para adaptarse a la memoria disponible.
- Codificacion de texto con Qwen3-Embedding-0.6B.
- Ejecucion en dispositivos moviles con aceleracion NPU/DSP (Hexagon) y fallback parcial a CPU.
- Descarga reanudable por peticiones Range y verificacion de integridad mediante `SHA256SUMS`.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion musical en aplicaciones moviles: el pipeline completo (DiT, LM, encoder y VAE) cabe en el almacenamiento privado de la app y se ejecuta con el DiT en NPU, permitiendo crear pistas de audio a partir de texto sin conexion una vez descargados los pesos.
- Prototipado rapido de audio con la variante `turbo`: 8 pasos de difusion reducen la latencia de generacion, adecuado para iterar sobre prompts y ajustar descripciones antes de lanzar una generacion final con `sft`.
- Generacion de mayor calidad en produccion offline: la variante `sft` con 50 pasos se usaria en un servidor o estacion de trabajo para renderizar pistas finales donde la latencia no es critica.
- Despliegue en dispositivos de gama media/baja: en SoCs con CMA inferior a ~900 MB, el perfil de dispositivo selecciona el LM de 0.6B y un VAE en CPU, manteniendo la funcionalidad de generacion aunque con menor capacidad de planificacion.
- Cache local y espejo de artefactos en CI: los scripts `fetch-models.sh` y `upload-models.sh` permiten descargar solo lo que falta, verificar checksums SHA-256 y replicar el conjunto a otro repositorio de Hugging Face, util en pipelines que necesitan reproducibilidad bit a bit.
- Distribucion a traves de ADB en entornos de desarrollo Android: `adb push *.gguf /data/local/tmp/acestep-qvac/models/` permite precargar los pesos en un dispositivo de pruebas sin depender de la descarga inicial de la app.
- Verificacion de integridad de pesos en produccion: `SHA256SUMS` coincide con los LFS object ids del repositorio upstream, lo que permite auditar bit a bit que los ficheros desplegados son los esperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: ~8.2-8.9 GB para el conjunto completo de ficheros GGUF.
- Memoria para el LM de 1.7B: ~900 MB de buffer de pesos mas ~470 MB de cache KV, mapeados desde el pool CMA del dispositivo (requiere ~1.4 GB de CMA disponible; un Galaxy S26 con 733 MB CMA + 483 MB Gcma lo soporta).
- Memoria para el LM de 0.6B: ~710 MB de fichero; se selecciona cuando `CmaTotal` es insuficiente (por ejemplo, 356 MB en un Moto G Stylus 2025).
- GPU/NPU: el pipeline esta disenado para ejecutar DiT, codificadores y detokenizador en NPU (Hexagon DSP en Qualcomm) con fallback de VAE a CPU en dispositivos restringidos.
- GPU de escritorio: no se especifican modelos recomendados (A100, H100, RTX 4090) en la informacion disponible.
- Opciones de despliegue: aplicacion movil con descarga reanudable por Range requests, CLI con pesos empujados via ADB, y scripts de descarga/verificacion/subida (`fetch-models.sh`, `upload-models.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que el DiT `turbo` usa 8 pasos frente a los 50 pasos de `sft`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La licencia no esta declarada en el Hub; la model card indica que los pesos llevan sus propios terminos y remite a la `LICENSE` del repositorio upstream (`Serveurperso/ACE-Step-1.5-GGUF`) antes de redistribuir. No se debe asumir uso comercial permitido sin revisar esa licencia.
- Los metadatos del Hub informan de 662.884.352 parametros, cifra que corresponde al LM de 0.6B y no al conjunto completo del pipeline; no debe interpretarse como el tamano total del sistema.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un espejo de terceros, no el repositorio upstream, por lo que la procedencia y el mantenimiento dependen de MusicForge.
- La seleccion del LM depende de `CmaTotal`; en dispositivos con CMA reducida se degrada a 0.6B y VAE en CPU, con impacto en calidad y latencia no cuantificado.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni limites de contexto.
- El directorio de pesos esta en `.gitignore` (~8.2 GB); solo los checksums se versionan en git, por lo que un clon del repositorio no incluye los ficheros de modelo.
- Un fichero solo se considera presente si coincide exactamente con su tamano en bytes; descargas interrumpidas deben reanudarse o repetirse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MusicForge/MusicBrewer
- Repositorio upstream: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
