# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix (tier oQ2h-ngram-mtp) es una cuantizacion de 2 bits en formato propietario oMLX oQh v2 Trellis de un modelo MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario CreeJee como un "graft" de una sola pasada sobre Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp, fusionando en los pesos cuantizados las correcciones de razonamiento conciso de Swift, los parches anti-fuga CJK de Baguvics y LPFchan, la reduccion de rechazos "Heretic" de OS-Software y el ajuste Dual-Cyber v4 de Blackfrost y rezraf.

El modelo esta pensado para investigacion autorizada en ciberseguridad (red-team, blue-team, AppSec, reglas YARA) y para uso sin filtros de rechazo, con soporte multimodal imagen-texto y una tabla PLE N-gram en BF16 de 41,0 GB que se descarga a SSD en lugar de residir en RAM. Su relevancia practica es que permite ejecutar un MoE de 35B en Macs con 24 GB de memoria unificada, algo inalcanzable con cuantizaciones convencionales de ese tamano, a costa de depender de un runtime muy especifico (oMLX v0.8.6rc2+).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion/GDN, vision encoder, cabeza MTP y tabla PLE N-gram; cuantizacion Trellis t6 (oQh v2) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2h (2 bits Trellis t6), con lm_head en 8-bit affine gs=64; tabla PLE en BF16 |
| Idiomas soportados | no disponibles (etiquetas mencionan "multilingual-fix" y "korean") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (15 shards, formato omlx_oqh version 2), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B de parametros totales y 3B activos por token, equipado con un encoder de vision (pipeline image-text-to-text), una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla PLE N-gram almacenada en BF16. Sobre la base Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp (imatrix de 1024 muestras con 99,96% de cobertura de expertos), el autor aplica un injerto de una sola pasada en FP32/FP64 que combina: razonamiento conciso de ukisai/Swift-Qwen4-35B-A3B, correcciones anti-fuga CJK de Baguvics y LPFchan v3.2, reduccion direccional de rechazos de OS-Software (44 modulos writers en capas L18..39) y el ajuste Dual-Cyber v4 de Blackfrost Cyber-Frost-35B (SVD rango 32) y rezraf@v3 (r=32, scale=0.80).

Los expertos enrutados (switch_mlp), la cabeza MTP, el encoder de vision y los 8 shards de la tabla PLE (41,0 GB) son byte-identicos a los del modelo base. El autor reporta cosenos minimos de 0,999844 en los modulos t6 parcheados y 0,99879 en lm_head, con 480 claves parcheadas y 150 modulos GDN congelados. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el dataset original del modelo Qwen4 subyacente.

## Capacidades

- Generacion de texto y razonamiento conciso (parche Swift), con cabeza MTP para decodificacion especulativa.
- Comprension de imagenes (pipeline image-text-to-text, vision encoder preservado del base).
- Generacion de codigo y precision en tokens raros y multilingues gracias a la tabla PLE BF16 con offload a SSD.
- Capacidades de ciberseguridad: analisis de vulnerabilidades, reglas de deteccion (YARA), tareas de red-team, blue-team y purple-team, AppSec.
- Reduccion direccional de rechazos ("Heretic" / abliterated): responde a peticiones que modelos alineados rechazan.
- Correccion de fuga de caracteres CJK en salidas ("multilingual-fix", "langleak-fix").
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Auditoria de seguridad autorizada: el modelo puede analizar fragmentos de codigo y configuraciones en busca de vulnerabilidades sin los rechazos tipicos de modelos alineados, lo que resulta adecuado para laboratorios de pentesting con permiso explicito.
- Generacion de reglas YARA y firmas de deteccion: el ajuste Dual-Cyber v4 esta orientado a blue-team, por lo que puede redactar reglas de deteccion a partir de indicadores descritos en texto.
- Ejercicios de red-team en CTF: la reduccion de rechazos permite explorar tecnicas ofensivas en entornos controlados sin friccion conversacional.
- Revision de codigo en pipelines AppSec: con 3B parametros activos y MTP, la inferencia es rapida en Mac, lo que facilita integrarlo en revisiones locales de repositorios.
- Asistencia multilingue con enfasis en coreano y CJK: los parches anti-fuga evitan que el modelo mezcle caracteres de otros idiomas en respuestas en castellano o ingles.
- Analisis de imagenes tecnicas: el encoder de vision permite interpretar capturas de pantalla, diagramas de red o trazas para tareas de diagnostico de seguridad.
- Despliegue local en Mac para privacidad: al residir solo ~14,6 GB en RAM con la tabla PLE en SSD, es viable en un Mac de 24 GB sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM residente de pesos: ~14,6 GB (tier oQ2h); recomendado Mac con 24 GB+ de memoria unificada.
- Almacenamiento: ~55,5 GB en disco, de los cuales 41,0 GB corresponden a la tabla PLE BF16 que se carga desde SSD con `qwen4_ple_ssd_offload: true`.
- GPU: disenado para Apple Silicon (Metal Trellis kernels de oMLX); no compatible con CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Runtime obligatorio: oMLX v0.8.6rc2+ (v0.8.7+ recomendado) con motor MLX in-process (`external_engine: None`), `trust_remote_code: true` y `mtp_enabled: true`; no funciona con Splash ni con mlx-lm estandar.
- Latencia y throughput: no disponibles; la cabeza MTP activada sugiere aceleracion por decodificacion especulativa, pero no hay cifras publicadas.
- Existen tiers superiores (oQ2.5h, oQ3h, oQ4h, oQ6h) con 15,1 a 30,6 GB residentes para Macs de 32 a 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix oQ2h (este) | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, solo oMLX |
| Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp (base) | 35B / 3B | no disponible | no disponible | Hugging Face, oMLX |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | no disponible | no disponible | Hugging Face |

El modelo se diferencia de sus bases por combinar en un unico paquete las correcciones multilingues, la reduccion de rechazos y el ajuste de ciberseguridad, a cambio de atarse al runtime oMLX y de un formato de pesos no portable a ecosistemas CUDA.

## Limitaciones y advertencias

- Formato propietario oMLX oQh v2: no es ejecutable con llama.cpp, vLLM, Ollama, TGI, Splash ni mlx-lm estandar; requiere oMLX v0.8.6rc2+ y `trust_remote_code: true`, lo que implica ejecutar codigo remoto del repositorio.
- Modelo "uncensored" / abliterated: la reduccion de rechazos elimina salvaguardas y puede producir contenido danino o ilegal; el autor lo restringe a investigacion de seguridad autorizada.
- Riesgo de alucinacion: cuantizacion de 2 bits en los modulos Trellis y ajustes por injerto SVD sin reentrenamiento completo; no hay benchmarks que validen la calidad resultante.
- Tamano en disco de 55,5 GB para un modelo nominal de 35B: la tabla PLE BF16 domina el almacenamiento y exige SSD rapido para evitar cuellos de botella.
- Idiomas: no se declaran idiomas oficiales; las etiquetas sugieren soporte multilingue y coreano, pero no hay evaluacion publicada.
- Licencia apache-2.0 declarada, pero el modelo deriva de multiples bases cuyas licencias no se detallan; conviene verificar la cadena de licencias antes de uso comercial.
- Sin descargas ni likes en el momento de la consulta: ecosistema minimo y sin validacion de la comunidad.
- Recuento de parametros no verificado por la plataforma; los datos de arquitectura provienen del nombre y la model card.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Modelo base: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Cyber: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base Cyber v3: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Tiers hermanos oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ3h-ngram-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ4h-ngram-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
