# manateelazycat/DeepSeek-V4.1-Flash-1214-Thor-TP4

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo multimodal de texto e imagen desarrollado originalmente por DeepSeek, aquí distribuido como artefacto pre-fragmentado en TP=4 (tensor parallelism de 4 vías) por el usuario manateelazycat. El paquete incluye los 48 shards oficiales del modelo base en safetensors, más una superposición de 124 tensores residuales (1,58 GiB) denominada Scheme A1 Uncensored que modifica el comportamiento del modelo. La distribución está orientada específicamente al despliegue en 4 unidades NVIDIA Jetson AGX Thor (T5000) conectadas mediante un switch óptico de 100 GbE.

El interés de este repositorio radica en que no es una simple copia de pesos, sino un paquete de despliegue completo para hardware edge ARM64: incluye un runtime CUDA `sm_110a` que aprovecha instrucciones nativas de Blackwell (formato MXFP4, atención sparse en PTX), decodificación especulativa con 7 borradores, colectivos de reducción sobre anillo óptico y un sidecar multimodal de visión y vídeo activado por defecto. El tamaño total del repositorio es de 529,2 GB, y el modelo se publica bajo licencia MIT.

La relevancia actual de esta ficha es que documenta una variante de despliegue muy especializada (Jetson Thor, TP=4, FP8 + MXFP4) de un modelo cuya información oficial de arquitectura, contexto y benchmarks no está incluida en la información disponible, por lo que varios campos de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el paquete menciona atención sparse nativa Blackwell, bloques Engram y CFMLP, y decoder multimodal (vision/video sidecar). No se confirma si es transformer denso, MoE o híbrido |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8, MXFP4 (E2M1/E4M3 en PTX nativo Blackwell); el overlay A1 se distribuye en safetensors sin cuantizar especificada |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards base + overlay A1), DSW pre-fragmentado (rank0..rank3), binarios Engram, binarios CFMLP, runtime tar.gz ARM64, LPK |
| Tamano del repositorio | 529,2 GB |
| Pipeline declarado | image-text-to-text |
| Hardware objetivo | 4 x NVIDIA Jetson AGX Thor (T5000), CUDA sm_110a, ARM64, interconexión 4 x 25GbE (100GbE agregado) |
| Version del paquete | 0.1.21 (runtime/control/source 0.1.20) |
| Libreria | dsgb10 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (número de capas, dimensiones, presupuesto de contexto ni si emplea mezcla de expertos). Lo que sí se detalla es la ingeniería de despliegue: un pipeline de inferencia portado desde `Picom-code/pico-dgx-ds4` a CUDA `sm_110a`, con atención sparse nativa basada en instrucciones PTX en formatos E2M1/E4M3, reducción allreduce de baja anchura tipo MXI6 HC, prefill con mHC y política `L2::evict_first`, allgather de 256 bits (`v4.u64`), decodificación especulativa DSpark de un solo paso con 7 borradores, PLD por consenso, saltos condicionales de `cf_mlp` y aceleración MXFP4 restringida al borrador. También se menciona un mecanismo de auto-recuperación de topología de switch L2/L3 y de FEC en los enlaces ópticos.

El modelo base declarado es `deepseek-ai/DeepSeek-V4.1-Flash-1214` con 48 shards oficiales sin modificar, más una superposición denominada Scheme A1 Uncensored de 124 tensores de proyección residual (1,58 GiB) que altera el comportamiento de alineación del modelo. No se proporcionan datos sobre volumen de entrenamiento, composición del dataset ni proceso de post-entrenamiento (RLHF/DPO). El sidecar multimodal de visión y vídeo se monta en el Rank 0 y está activado por defecto, con su propio procesador y tokenizador.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`).
- Comprensión de imagen y vídeo mediante el sidecar multimodal incluido por defecto.
- Razonamiento multi-turno y generación de código: no hay documentación específica, pero son capacidades esperables de la familia; no se confirman por falta de datos oficiales.
- Decodificación especulativa con 7 borradores y PLD por consenso integrada en el runtime, orientada a reducir latencia de generación.
- Soportado en despliegue paralelo TP=4 sobre Jetson Thor con colectivos por anillo óptico.
- Comportamiento "uncensored" mediante la superposición Scheme A1, que reduce las restricciones de alineación del modelo base.
- Tool calling / function calling: no disponible como dato explícito en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible como capacidad confirmada.
- Idiomas adicionales al inglés: no disponibles.

## Casos de uso

- Inferencia multimodal en edge: despliegue de un modelo de texto-imagen en 4 x Jetson AGX Thor con red óptica de 100GbE, útil en entornos sin acceso a nube donde se requiere procesar imagen y vídeo en local.
- Procesamiento de vídeo en tiempo real con baja latencia: aprovechando la decodificación especulativa DSpark y el sidecar de visión/vídeo, indicado para análisis de flujos de cámara en robótica industrial o inspección visual.
- Aplicaciones de investigación sin restricciones de alineación: el overlay Scheme A1 permite estudiar comportamiento del modelo con censura reducida, útil en evaluación de seguridad y taxonomía de riesgos.
- Prototipado de asistentes multimodales auto-hospedados: el paquete incluye control-plane Go y launcher `.lpk` para instalar y gestionar el modelo como servicio local.
- Clúster edge distribuido: la configuración TP=4 con auto-recuperación de topología de switch y FEC óptica facilita operación en campo con tolerancia a fallos de enlace.
- Reproducibilidad de investigación: el tarball de source y verificación (`deepseek41-1214-tp4-source-0.1.20.tar.gz`) permite auditar y replicar el pipeline de inferencia en hardware equivalente.
- Pruebas de rendimiento de MXFP4/FP8 nativo en Blackwell edge: el runtime sirve como referencia para medir throughput de atención sparse en Jetson Thor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- 4 x NVIDIA Jetson AGX Thor (T5000) obligatorias: el repositorio está pre-fragmentado en 4 ranks y el runtime está compilado para ARM64 CUDA `sm_110a` (arquitectura Blackwell de los Jetson Thor).
- Interconexión: 4 x 25GbE por switch óptico (100GbE agregado), con colectivos por anillo zero-copy sobre `/dev/mgbe_zc`.
- VRAM: no se publica el reparto por rankfile; el tamaño total del repo (529,2 GB) sugiere que el modelo no cabe en una sola GPU Thor ni en GPUs consumer tipo RTX 4090.
- ES: la información no cubre despliegue en A100, H100, RTX 4090 ni otras GPUs; el runtime está restringido a sm_110a.
- Opciones de despliegue: solo las incluidas en el paquete (runtime ARM64 + control-plane Go + instalador `.lpk`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (no se publican cifras de tokens/s ni de tiempo a primer token).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma familia ni de la misma tarea, y no se pueden presentar cifras sin inventarlas.

## Limitaciones y advertencias

- Ausencia de información oficial: no se publican parámetros, contexto, idiomas ni benchmarks, lo que impide comparar el modelo con alternativas de forma rigurosa.
- Overlay "uncensored": la superposición Scheme A1 modifica 124 tensores residuales para reducir la alineación. No hay evaluación pública de su impacto en seguridad, tasas de alucinación o calidad.
- Licencia MIT: es permisiva y no restringe uso comercial, pero el modelo base proviene de DeepSeek; conviene verificar las condiciones originales del modelo base antes de explotación comercial, porque la información disponible solo confirma el tag MIT en este repo.
- Hardware muy específico: el paquete solo funciona en 4 x Jetson AGX Thor con interconexión óptica y CUDA sm_110a. No es portable a GPUs estándar sin reescribir el runtime.
- Idiomas y contexto desconocidos: no se puede garantizar un buen rendimiento multilingüe ni una ventana de contexto suficiente para casos concretos.
- Riesgo de alucinación no medido: sin benchmarks ni evaluación de fidelidad publicada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de estabilidad ni de reproducción independiente a la fecha de la ficha.
- El runtime y control-plane están versionados como 0.1.20 mientras el paquete es 0.1.21; conviene comprobar consistencia al instalar.
- La activación por defecto del sidecar de visión y vídeo implica mayor consumo de memoria y enlaces; debe tenerse en cuenta en despliegues ajustados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/DeepSeek-V4.1-Flash-1214-Thor-TP4
- Modelo base declarado: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referencia al modelo upstream citado en la model card; no se incluye URL en la información disponible)
- Motor de inferencia de origen referenciado: Picom-code/pico-dgx-ds4 (referencia en la model card; no se incluye URL)
- No se han encontrado en la búsqueda web más enlaces (papers, blogs, demos, repos) además de los anteriores.
