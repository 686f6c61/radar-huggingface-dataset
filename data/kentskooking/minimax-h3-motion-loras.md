# kentskooking/MiniMax-H3-Motion-LoRAs

## Resumen

MiniMax-H3-Motion-LoRAs es una coleccion de adaptadores LoRA "attention-only" publicados por el usuario kentskooking para el modelo de generacion de video MiniMaxAI/MiniMax-H3. El paquete incluye cuatro LoRA de movimiento (Anim2D Motion V1, StopMot Motion V1, AnimateDiff V2 y AnimateDiff V2 Ref2VA) que transfieren dinamicas de animacion concretas —motion 2D clasico con smears y squash-and-stretch, cadencia de stop-motion con arcilla, y morphing surrealista estilo AnimateDiff— sobre los pipelines image-to-video FL2VA y Ref2VA del modelo base, preservando la textura fotografica, la iluminacion y el detalle originales de H3.

El repo ocupa 0,4 GB, se distribuye bajo licencia MIT y esta pensado para ejecutarse en ComfyUI mediante la extension ComfyUI-MiniMaxH3-Experiments (v0.4.0 o superior). Cada LoRA se activa con un trigger textual especifico (`Anim2D, `, `StopMot, `, `AnimateDiff, ` o `admv2`) y se carga en modo bypass para no descomprimir ni recomprimir los pesos cuantizados del modelo base.

Su relevancia actual radica en que permite controlar el estilo de movimiento de un modelo de video sin reentrenar el modelo completo, algo especialmente util en flujos de produccion con checkpoints cuantizados (INT8 ConvRot, NVFP4) y en tareas de animacion musical reactiva al audio. El repo acumula 33.952 descargas y 78 likes desde su creacion el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA attention-only sobre el transformer de difusion MiniMax-H3 (modelo base de generacion de video) |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de video; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible para los LoRA; compatibles con checkpoints base INT8 ConvRot y NVFP4 del modelo H3 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (ficheros individuales de LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA "attention-only", es decir, modifican unicamente las proyecciones de atencion del transformer de MiniMax H3, dejando intactas el resto de capas. El entrenamiento se estructuro por fases: la model card menciona explicitamente un "Phase 3" con un suelo de sigma de 0,75, lo que indica un esquema de entrenamiento con niveles de ruido acotados para concentrar la adaptacion en fases tardias del proceso de difusion. Los LoRA estan orientados a dos variantes del modelo base: FL2VA (first/last frame to video/audio) y Ref2VA (referencia a video/audio).

Cada adaptador se entrenó para una dinamica de movimiento especifica: Anim2D reproduce movimiento de animacion 2D clasica con smears, squash-and-stretch y arcos rapidos; StopMot reproduce la cadencia escalonada de la arcilla y el stop-motion; AnimateDiff V2 reproduce el morphing surrealista del estilo AnimateDiff evitando el "waxy drift"; y la variante Ref2VA adapta ese mismo estilo al pipeline Ref2VA. La carga en bypass (`H3ExperimentsBypassLoRA`) evita la descompresion y recompresion de los pesos cuantizados del checkpoint base, preservando la precision numerica. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Transferencia de dinamicas de movimiento especificas sobre imagenes o fotogramas clave: motion 2D con smears y squash-and-stretch, cadencia stop-motion con arcilla, y morphing surrealista estilo AnimateDiff.
- Control del estilo de movimiento mediante un trigger textual al inicio del prompt (`Anim2D, `, `StopMot, `, `AnimateDiff, ` o `admv2`).
- Compatibilidad con pipelines FL2VA (first/last frame to video/audio) y Ref2VA del modelo base.
- Control fino de la fuerza del estilo mediante `start_sigma` y `end_sigma`, y de la fuerza del adaptador (0,75-1,5 segun el LoRA).
- Integracion con `H3ExperimentsStyleAnchor` para fijar textura y iluminacion del fotograma clave mientras el LoRA dirige el movimiento.
- Flujos reactivos al audio (v0.4.0+) con `H3 Audio-Envelope LoRA (Beta)` y `H3 Audio-CFG Guidance (Beta)` para que los golpes musicales dirijan el movimiento en bucles sin costura.
- Compatibilidad con muestreo Turbo de 8 pasos en FL2V y con el Turbo LoRA Ref2V.
- Generacion de bucles multi-imagen sin costura (hasta 8 fotogramas clave encadenados en el flujo de ejemplo).

## Casos de uso

- Animacion de personajes con estetica 2D sobre material fotografico: aplicar `Anim2D, ` sobre un fotograma clave permite obtener movimiento con smears y squash-and-stretch manteniendo la textura y la iluminacion realistas del original, algo util para piezas de branding o transiciones que mezclan foto y animacion.
- Produccion de anuncios en estilo stop-motion: el LoRA `StopMot, ` reproduce una cadencia escalonada y tactil sobre productos o figuras, reduciendo el coste de rodar animacion en plastilina real para piezas de publicidad o contenido de redes.
- Transiciones y morphs surrealistas en video musical: `AnimateDiff, ` con muestreo de 8 pasos y flujo multi-imagen permite encadenar fotogramas clave en un bucle continuo, combinable con el flujo audio-reactivo para que los golpes de la cancion sincronicen el movimiento.
- Generacion de video a partir de una sola imagen en ComfyUI: el flujo basico incluido trae cargadores de primer y ultimo fotograma pre-cableados en modo bypass, de modo que se puede alternar entre text-to-video e image-to-video con `Ctrl+B` sin reconstruir el grafo.
- Postproduccion de video existente con guia de referencia: la variante Ref2VA (trigger `admv2`) permite reestilizar el movimiento de un video de referencia sobre un nuevo fotograma clave, util para versionar campanas o adaptar un plano a distintos mercados.
- Prototipado rapido de storyboards animados: con automuestreo Turbo de 8 pasos y 20 pasos maximos, un estudio puede generar previsualizaciones de movimiento de un plano en minutos antes de pasar a produccion, verificando encuadre y timing con el estilo deseado.
- Investigacion sobre control de movimiento en modelos de difusion de video: el paquete combina adaptadores attention-only con anclaje de estilo y control por sigma, lo que lo convierte en una base reproducible para experimentos comparativos de estilizado de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del checkpoint base de MiniMax H3 utilizado (los LoRA anaden una fraccion minima, el repo completo ocupa 0,4 GB).
- GPU recomendadas: no disponible; la model card menciona checkpoints cuantizados INT8 ConvRot y NVFP4 del modelo base, lo que sugiere despliegues en GPUs con soporte de precision reducida (tipo Ada Lovelace o posteriores), si bien no se detalla un listado concreto.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con la extension ComfyUI-MiniMaxH3-Experiments (v0.4.0+, disponible en ComfyUI Manager como `comfyui-minimaxh3-experiments`), nodo `H3ExperimentsBypassLoRA`, `H3ExperimentsCustomSigmas`, `H3ExperimentsStyleAnchor`, y LoRA de envelope y CFG de audio.
- Latencia y throughput: no disponibles. Se documentan 8 pasos con el LoRA Turbo de FL2V y 20 pasos sin Turbo.

## Comparativa con modelos similares

Comparativa con el modelo base y las variantes de referencia publicadas por el mismo autor:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Motion-LoRAs (este repo) | LoRA de movimiento, FL2VA + Ref2VA | No disponible (adaptador, 0,4 GB) | No aplica | MIT | Hugging Face; 33.952 descargas, 78 likes |
| MiniMax-H3-AnimateDiff-LoRAs | LoRA de morphing AnimateDiff (repo original) | No disponible | No aplica | No disponible | Hugging Face (enlazado desde la model card) |
| MiniMaxAI/MiniMax-H3 | Modelo base de generacion de video | No disponible | No disponible | No disponible | Hugging Face (modelo base referenciado) |

## Limitaciones y advertencias

- El entrenamiento de AnimateDiff V2 (Ref2VA) esta documentado como "aun en pruebas": los valores recomendados de uso y ajuste no estan consolidados, por lo que no se recomienda en produccion sin validacion previa.
- Requieren el extension ComfyUI-MiniMaxH3-Experiments v0.4.0+; con el nodo generico `LoraLoaderModelOnly` sobre checkpoints cuantizados se descomprimen y recomprimen los pesos, lo que degrada la calidad y el rendimiento.
- Los triggers `Anim2D, `, `StopMot, ` y `AnimateDiff, ` exigen coma y espacio finales para alcanzar la fuerza completa; `admv2` no la requiere, lo que es una fuente frecuente de error.
- El suelo de sigma (`end_sigma = 0,75`) y el techo (`0,82`) alteran la fidelidad fotografica frente a la intensidad del movimiento: valores mas bajos producen mas artefactos visuales; la model card no cuantifica el riesgo.
- No hay informacion sobre sesgos, alucinacion visual, topes de longitud de video ni composicion del dataset de entrenamiento.
- Los LoRA no deben usarse con checkpoints del modelo base que no sean los pipelines FL2VA o Ref2VA de MiniMax H3: la model card restringe explicitamente su uso a esas variantes.
- La investigacion sobre latencia, throughput y requisitos de VRAM no esta documentada; cualquier estimacion de despliegue debe medirse sobre el checkpoint base elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-Motion-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repo original de los LoRA AnimateDiff: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Extension de ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Flujos de ejemplo: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment/tree/main/example_workflows
- Instagram del autor: https://instagram.com/kentskooking
- X del autor: https://x.com/kentskooking
