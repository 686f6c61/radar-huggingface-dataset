# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ3h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ3h-ngram-mtp es una cuantizacion de terceros (formato propietario `oqh-trellis` v2, libreria `mlx`) de un modelo MoE de la familia Qwen4 con 35B de parametros totales y ~3B activos, orientada a inferencia local en Apple Silicon. El autor, CreeJee, parte de `Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp` y le injerta en una sola pasada cuatro lineas de ajuste: razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B`, correcciones anti-fuga CJK de `Baguvics` y `LPFchan v3.2`, reduccion direccional de rechazos (`Heretic`) de `OS-Software`, y un doble ajuste de ciberseguridad (`Cyber-Frost-35B` + `rezraf@v3`).

El modelo resuelve un problema muy concreto: disponer de un MoE grande con capacidades de vision, modo de razonamiento, soporte multilingue y ajuste de seguridad ofensiva/defensiva, ejecutable en un Mac de 32 GB o mas de memoria unificada. La clave tecnica es que la tabla PLE N-gram en BF16 (`41,0 GB`) se descarga a SSD (`qwen4_ple_ssd_offload: true`) y consume 0 GB de RAM residente, de modo que los pesos activos en memoria son solo ~18,2 GB pese a un repositorio de 59,3 GB en disco.

Es relevante ahora porque demuestra una via practica de servir MoE de 35B en hardware de consumo Apple sin renunciar a la precision de tokens raros ni al encoder de vision, aunque a costa de una dependencia estricta de `oMLX v0.8.6rc2+` y de kernels Metal Trellis propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (`qwen4_moe`), con atencion/GDN, encoder de vision, cabecera MTP y tabla PLE N-gram |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (A3B, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `oQ3h` (Trellis `t6` de 3 bits) en expertos y atencion; `8-bit affine` (gs=64) en `lm_head` y 12 modulos; PLE N-gram en BF16 sin cuantizar |
| Idiomas soportados | no disponible (etiquetas indican `multilingual-fix` y `korean`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato propietario `oqh-trellis` v2 (`omlx_oqh.version: 2`), 16 shards, 59,3 GB en disco |

Datos adicionales del repositorio: pipeline `image-text-to-text`, libreria `mlx`, 0 descargas y 1 like en el momento de la consulta, creado el 2026-12-20. El autor advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Arquitectura y entrenamiento

La base es un transformer disperso (MoE) de la familia Qwen4 con modulos recurrentes GDN (Gated Delta Network) y atencion estandar conviviendo, mas un encoder de vision, una cabecera de prediccion multi-token (MTP) y una tabla PLE (Per-Layer Embedding) N-gram en BF16 que aporta precision a tokens raros, multilingues y de codigo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; la informacion disponible solo describe el proceso de fusion posterior.

El trabajo del autor es un injerto en una sola pasada con aritmetica FP32/FP64 sobre `Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp`, que a su vez usa una imatrix de 1024 muestras con 99,96% de cobertura de expertos. Los deltas se aplican directamente sobre los tensores Trellis `t6` nativos: `lm_head` en 8-bit affine (gs=64) con `Swift BF16 + LPFchan v3.2` (r=37, scale=0.80, coseno de filas activas 0,99879 sobre 223789 filas); atencion y GDN estandar (130 modulos `t6`/8-bit de >=128 filas mas 60 `in_proj_a/b`) con `Swift BF16 + Baguvics` (r=16, scale=1.0, coseno minimo 0,999844); 44 escritores de capas L18..L39 con `OS-Software Heretic BF16`; y 160 modulos no recurrentes (150 GDN congelados) con `Dual-Cyber v4`, combinando SVD de rango 32 de `Blackfrost Cyber-Frost-35B` y `rezraf@v3` (r=32, scale=0.80) con proyeccion ortogonal FP64 `(I - Q Q^T)` de residuo maximo 1,51e-16. En total se parchean 1023 claves; los expertos enrutados (`switch_mlp`), la cabecera MTP, el encoder de vision y los 8 shards PLE BF16 (41,0 GB) son byte-identicos a los del modelo base.

## Capacidades

- Generacion de texto y razonamiento conciso (herencia de `ukisai/Swift-Qwen4-35B-A3B`).
- Procesamiento de imagen y texto (`pipeline: image-text-to-text`, encoder de vision incluido).
- Modo de razonamiento con etiquetas think y decodificacion especulativa mediante cabecera MTP (`mtp_enabled: true`, "Lightning MTP").
- Capacidades multilingues con correcciones anti-fuga CJK (`Baguvics`, `LPFchan v3.2`) y enfasis en coreano.
- Ciberseguridad ofensiva y defensiva: red-team, blue-team, purple-team, AppSec y reglas YARA, segun las etiquetas del repositorio.
- Reduccion direccional de rechazos (`Heretic` + `abliterated`), es decir, menor tasa de negativas ante peticiones tecnicas sensibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque la cabecera MTP y el modo de razonamiento lo habilitan en la practica.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de vulnerabilidades y redaccion de reglas YARA: el ajuste Dual-Cyber v4 y las etiquetas `appsec`/`yara` permiten generar y revisar firmas de deteccion y descripciones de fallos en un portatil Apple, sin depender de GPU dedicada.
- Laboratorios de CTF y ejercicios de red-team: la reduccion de rechazos Heretic facilita explicaciones tecnicas de tecnicas de explotacion en entornos autorizados, con un modelo de 35B que cabe en 32 GB de memoria unificada.
- Deteccion y triaje blue-team: con vision activada puede procesar capturas de paneles, logs renderizados o diagramas de red junto a texto para priorizar alertas.
- Asistente de codigo multilingue en local: la correccion anti-fuga CJK y la tabla PLE en BF16 preservan precision en tokens raros y en codigo, util para repositorios con identificadores poco frecuentes.
- Analisis de documentos con imagenes: al ser `image-text-to-text`, sirve para extraer y resumir informacion de capturas, diagramas de arquitectura o PDF renderizados en flujos de auditoria.
- Evaluacion comparativa de cuantizaciones: el autor publica cinco niveles (`oQ2h` a `oQ6h`) con el mismo injerto, lo que permite medir el impacto de la cuantizacion en tareas de seguridad y multilingues sobre el mismo Mac.
- Servicio de chat tecnico con razonamiento: el modo de razonamiento conciso y la cabecera MTP reducen latencia en conversaciones multi-turno, aunque la longitud de contexto no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de calidad son las metricas de fidelidad del injerto frente al modelo base: coseno minimo 0,999844 y medio 0,999845 en los modulos Trellis `t6` parcheados, coseno minimo 0,999921 en los modulos 8-bit, y coseno de filas activas de `lm_head` de 0,99879. No son benchmarks de tarea.

## Requisitos de hardware

- RAM residente de pesos: ~18,2 GB para el tier `oQ3h`; la tabla PLE BF16 de 41,0 GB (38,15 GiB) reside en SSD con `qwen4_ple_ssd_offload: true` y consume 0 GB de RAM.
- Mac recomendado: 32 GB o mas de memoria unificada. La tabla del autor indica 24 GB+ para `oQ2h`/`oQ2.5h`, 36 GB+ para `oQ4h` y 48 GB+ para `oQ6h`.
- GPU: exclusivamente Apple Silicon con Metal; no hay soporte para CUDA, A100, H100 ni RTX 4090 en este formato.
- Software obligatorio: `oMLX v0.8.6rc2+` (se recomienda `v0.8.7+`) con motor MLX en proceso (`external_engine: None`), `trust_remote_code: true`, `mtp_enabled: true` y `qwen4_ple_ssd_offload: true`.
- Incompatibilidades explicitas: no funciona con `Splash` ni con `mlx-lm` estandar, porque no ejecutan los kernels Metal Trellis de `oQh v2`. Para esos entornos el autor remite a sus repositorios hermanos `-MLX-Splash-oQ*e-mtp`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato propietario impide su uso.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP y el offload a SSD introducen una dependencia fuerte de la velocidad del disco, que no se cuantifica en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (`oQ3h-ngram-mtp`) | 35B totales, ~3B activos | no disponible | `oqh-trellis` v2, solo oMLX | apache-2.0 | ~18,2 GB RAM residente, 59,1 GB en disco, vision y MTP |
| `Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp` | 35B totales, ~3B activos | no disponible | `oqh-trellis` v2, oMLX | no disponible | Modelo base sin injertos; misma cuantizacion y shards PLE identicos |
| Tiers hermanos `oQ2h` / `oQ4h` / `oQ6h` del mismo autor | 35B totales, ~3B activos | no disponible | `oqh-trellis` v2, oMLX | apache-2.0 | Mismo injerto con 14,6 / 22,4 / 30,6 GB residentes y 24 / 36 / 48 GB+ de Mac |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Aporta el razonamiento conciso; no incluye los ajustes de ciberseguridad ni Heretic |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Aporta la reduccion de rechazos; sin Dual-Cyber ni correcciones multilingues |

No se dispone de datos para comparar con modelos de la misma categoria fuera de la familia Qwen4 (por ejemplo, otros MoE de ~30-40B), por lo que la comparativa se limita a los derivados documentados en el propio repositorio.

## Limitaciones y advertencias

- Dependencia total de `oMLX v0.8.6rc2+` y de kernels Metal Trellis propietarios: no es portable a CUDA, vLLM, llama.cpp ni Ollama, y tampoco funciona con `mlx-lm` estandar ni con Splash.
- El offload de la tabla PLE a SSD exige `qwen4_ple_ssd_offload: true`; sin el, el consumo de RAM se dispara muy por encima de los 18,2 GB indicados.
- El modelo esta explicitamente "uncensored" y "abliterated": la reduccion de rechazos puede producir respuestas a peticiones peligrosas. El autor lo restringe a investigacion de seguridad autorizada, analisis de vulnerabilidades, reglas blue-team y laboratorios CTF; el uso en produccion sin filtros adicionales es un riesgo.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad en tareas de codigo, matematicas o seguridad.
- Longitud de contexto no documentada, lo que impide planificar cargas de trabajo de contexto largo.
- La cuantizacion de 3 bits (`oQ3h`) en expertos y atencion puede degradar tareas sensibles a precision, aunque las metricas de injerto frente al base son muy altas; no hay evaluacion de tarea que lo confirme.
- Los ajustes anti-fuga CJK y multilingues proceden de LoRAs de terceros sin evaluacion independiente publicada.
- La licencia apache-2.0 se declara en el repositorio, pero los modelos base y los LoRAs de origen no documentan su licencia en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Los datos de parametros (35B totales, ~3B activos) proceden del nombre del modelo y no han sido verificados, segun advierte el propio autor.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Tier `oQ2h`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Tier `oQ2.5h`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Tier `oQ4h`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Tier `oQ6h`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
- Modelo base: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp
- Ajuste de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga CJK: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Ajuste Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Ajuste Cyber: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Ajuste Cyber alternativo: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Papers, blogs, repositorios de codigo y demos: no disponibles en la informacion proporcionada.
