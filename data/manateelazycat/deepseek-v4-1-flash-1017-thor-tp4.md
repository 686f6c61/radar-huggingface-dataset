# manateelazycat/DeepSeek-V4.1-Flash-1017-Thor-TP4

## Resumen

DeepSeek-V4.1-Flash-1017-Thor-TP4 es un paquete de artefactos de inferencia pre-fragmentado en TP=4 (tensor parallelism de 4 vias) para el modelo multimodal DeepSeek-V4.1-Flash-1017, publicado por el usuario manateelazycat en Hugging Face. No es un modelo entrenado desde cero por este autor: es un reempaquetado optimizado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, pasado por una variante intermedia `MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored`, con cuantizacion mixta FP8 y MXFP4 y un encoder multimodal de vision y video habilitado por defecto.

El objetivo del repositorio es ejecutar el modelo sobre un cluster de 4 unidades NVIDIA Jetson AGX Thor (T5000) interconectadas mediante un switch optico de 25GbE por enlace (100GbE agregados), usando un runtime ARM64 CUDA `sm_110a` con colectivos zero-copy sobre `/dev/mgbe_zc` y decodificacion especulativa DSpark de 7 borradores en una sola pasada. El paquete se distribuye como un `.lpk` instalable para LazyCat AI Pod, junto con binarios de plano de control en Go y el codigo fuente auditable.

Su relevancia radica en que demuestra un despliegue de un modelo de gran tamano (el repositorio ocupa 533 GB) sobre hardware edge de NVIDIA en lugar de GPUs de centro de datos, con tecnicas de compresion agresivas (MXFP4 en el drafter), tablas hash Engram y aceleracion especulativa. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision/video) con sharding TP=4; detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (cuantizacion mixta; MXFP4 aplicado al drafter) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (vision) y `.dsw` particionado por rank (`rank{r}.dsw.part0` / `.part1`), mas tablas Engram `.bin` |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1017, en su variante `uncensored` de MoonMath-ai, derivada del modelo oficial de deepseek-ai. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la informacion disponible.

La innovacion tecnica de este paquete esta en el runtime y en el particionado. El motor se ha portado desde `Picom-code/pico-dgx-ds4` (configuracion `ds41f-4xgx10-switchless`) a Thor `sm_110a` con colectivos TMR sobre un anillo optico zero-copy. Incluye decodificacion especulativa DSpark sin perdida con 7 borradores en una sola pasada, consensus PLD, omision condicional de `cf_mlp`, aceleracion MXFP4 solo en el drafter, auto-reparacion de topologia de switch L2/L3 y FEC de enlace optico. Ademas, el modelo incorpora tablas hash Engram (`engram_hashmap.bin`, `engram-l1` y `engram-l14` fragmentadas en 4 vias) y una tabla de lookup CFMLP (`cfmlp_cml.bin`). El encoder multimodal de vision y video (`vision.safetensors`) se monta en el Rank 0 y esta habilitado por defecto.

## Capacidades

- Generacion de texto y razonamiento conversacional en modo multimodal image-text-to-text.
- Procesamiento de imagen y video mediante el encoder multimodal habilitado por defecto.
- Decodificacion especulativa con 7 borradores DSpark para reducir latencia en generacion autoregresiva.
- Ejecucion distribuida en TP=4 sobre 4 nodos Jetson AGX Thor con colectivos sobre anillo optico.
- Soporte de cuantizacion mixta FP8/MXFP4 para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia multimodal en edge: el modelo puede procesar imagenes y video junto con texto en un cluster de 4 Jetson AGX Thor, adecuado para escenarios donde no hay acceso a GPUs de centro de datos.
- Analisis de video en tiempo real en entornos industriales: el encoder de vision/video habilitado por defecto permite describir o resumir flujos de camara en el propio dispositivo, con la decodificacion especulativa DSpark reduciendo la latencia por token.
- Despliegue en LazyCat AI Pod: el paquete `.lpk` permite instalar el modelo completo con un solo artefacto, util para equipos que quieren una pila reproducible sin configurar manualmente el sharding TP=4.
- Prototipado de investigacion sobre decodificacion especulativa: el runtime incluye DSpark con 7 borradores, consensus PLD y omision condicional de `cf_mlp`, lo que permite medir el impacto de cada tecnica sobre throughput real.
- Evaluacion de cuantizacion mixta FP8/MXFP4: el repositorio separa los pesos por rank y por tipo de cuantizacion, facilitando experimentos comparativos de calidad frente a precision completa.
- Demostracion de colectivos zero-copy sobre red optica: el uso de `/dev/mgbe_zc` y el anillo TMR sirve como referencia para disenar comunicacion de baja latencia en clusters ARM64.
- Base para fine-tuning o adaptacion: al estar bajo licencia MIT y con el codigo fuente auditable incluido (`deepseek41-1017-tp4-source-0.1.15.tar.gz`), es posible inspeccionar y modificar el runtime para otros despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 533 GB, repartidos entre 4 ranks, lo que implica del orden de 130 GB por nodo antes de overhead de runtime.
- GPU recomendadas: 4 x NVIDIA Jetson AGX Thor (T5000), arquitectura `sm_110a`, interconectadas por 4 x 25GbE (100GbE agregados) mediante switch optico.
- No cabe en GPU consumer: el diseno exige el cluster de 4 Thor con enlaces opticos y colectivos TMR.
- Opciones de despliegue: runtime ARM64 CUDA `sm_110a` incluido en `deepseek-v4.1-flash-1017-thor-tp4-runtime-0.1.6.tar.gz`, plano de control Go (`deepseek41-1017-tp4-control-0.1.15-linux-{amd64,arm64}.tar.gz`) y paquete instalable `.lpk` para LazyCat AI Pod. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Thor-TP4 (este) | no disponible | no disponible | MIT | Hugging Face y ModelScope |
| DeepSeek-V4.1-Flash-1017 (base, deepseek-ai) | no disponible | no disponible | no disponible | Hugging Face |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card; no se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo base es la variante `uncensored`, lo que implica que se han relajado las salvaguardas de contenido del modelo original; debe revisarse antes de cualquier uso en produccion orientado al publico.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan indicados, por lo que no se puede garantizar un comportamiento multilingue ni ventanas largas.
- El despliegue esta fuertemente acoplado a hardware concreto (4 x Jetson AGX Thor, `sm_110a`, enlaces opticos 25GbE y `/dev/mgbe_zc`); no es portable a GPUs x86 convencionales sin adaptar el runtime.
- El plano de control se distribuye como binarios Go estaticos congelados y el runtime como contenedor ARM64; la reproducibilidad depende del bundle de codigo fuente incluido.
- La licencia MIT se hereda del modelo base y de la variante intermedia; conviene verificar que las condiciones del modelo original de deepseek-ai son compatibles con el uso previsto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/DeepSeek-V4.1-Flash-1017-Thor-TP4
- Modelo base citado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante intermedia citada: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Motor de origen citado: https://github.com/Picom-code/pico-dgx-ds4 (referencia textual en la model card; no se ha verificado el enlace)
