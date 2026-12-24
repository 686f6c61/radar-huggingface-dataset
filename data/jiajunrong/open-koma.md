# JiajunRong/open-koma

## Resumen

`open-koma` es un proyecto de generacion de video texto-a-video orientado a anime, publicado por el usuario JiajunRong en Hugging Face bajo el pipeline `text-to-video`. Se presenta como una alternativa local y sin coste por generacion ("Wish-to-Video") a las APIs cerradas de video, con el objetivo declarado de ejecutar la generacion en GPUs de 8 GB de VRAM. El repositorio de Hugging Face no contiene pesos: solo incluye codigo fuente, esquemas, imagenes CC0 de ejemplo y pruebas offline.

El proyecto se estructura como un arnes de direccion ("director harness") de cinco etapas que cubre la planificacion narrativa, el diseno de planos, la gestion de audio, la generacion de prefijos de video con `Real-CUGAN 4K` y una fase final de criticos y reparaciones deterministas. Las etiquetas del repositorio lo describen como `8gb-vram`, `zero-gacha` y `open-weight`, y la licencia declarada es Apache-2.0, pero la propia model card indica que no se distribuyen pesos en este repositorio.

Es relevante ahora por su propuesta de flujo local reproducible y por la combinacion de planificacion de planos, control de audio y reparacion de defectos sin volver a generar clips completos, frente a los flujos de pago por reintento de las APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal del generador no especificada; el repositorio contiene un arnes de planificacion y postprocesado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, de, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos, 0 bytes) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura de la red generadora ni sobre el entrenamiento del modelo en la documentacion disponible. La model card describe un pipeline de generacion en cinco etapas: `StoryRoom` con comprobacion `G6` para la planificacion narrativa, `ShotDirector` con `DirectorIR` en cuatro dialectos de prompt, `audio_acting` con mezcla en cuatro bandas (`DX/MX/FX/AMX`), `PrefixStream` de 39 fotogramas con `Real-CUGAN 4K` a 2x y control de cadencia `on-2s`, y una fase de criticos `G1-G6` con 19 rutas de reparacion determinista y salida en `VIDEO.md`.

Los datos tecnicos concretos mencionados en la model card incluyen: generacion con longitud de 39 fotogramas de prefijo, remuestreo `2xHFA2kReal-CUGAN` bajo licencia MIT, control de cadencia de 10,9 a 13,4 `eff_dps`, `temp=0.90` y `top_p=0.92` en la planificacion narrativa, hasta 3 reintentos de guion, cabeza de audio de -2.5 dBFS previa a AAC y un esquema de puntuacion de criticos con `AWE = 0.0`. Se indica ademas 365/365 pruebas de CPU aprobadas (la insignia menciona 345/345; la cifra no es consistente entre elementos de la model card). No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de video texto-a-video con estilizacion anime, a partir de una descripcion textual ("wish").
- Planificacion narrativa y de planos: seleccion de arquetipo, extraccion de anclas del prompt, borradores en prosa libre y control de climax y setup-payoff.
- Diseno de planos con `ShotDirector`: staging en tres planos, `ColorScript`, reglas de eje 180, remapeo de movimientos no seguros en 2D plano y alineacion a bloques `17k+5` y `4n+1`.
- Soporte de cuatro dialectos de prompt para direccion: `minimax_h3`, `wan22_apache` (en silencio, hasta 100 palabras), `seedance_style` y `kling_style`.
- Gestion de audio: actuacion de voz sintetica o CC0, mezcla en cuatro bandas `DX/MX/FX/AMX`, foley basado en contacto y silencios "Ma" con atenuacion coseno.
- Generacion de prefijos de 39 fotogramas con continuidad de costura por fundido coseno.
- Reescalado a 4K con `Real-CUGAN` bajo licencia MIT.
- Criticos automaticos y reparacion: deteccion de sobreexposicion, congelacion de movimiento, saturacion de texto, fallos intrinsecos y saltos de eje 180, con 19 rutas de correccion determinista.
- Salida documental: generacion de `VIDEO.md` y de archivos `video/*.md` con el registro del proceso.
- Multilingue en la documentacion y prompts: ingles, chino, aleman y japones.
- Ejecucion local sin dependencia de APIs de pago, con guarda de backend `--apache-only`.

## Casos de uso

- Prototipado de cortos anime en local: un usuario con una GPU de 8 GB puede introducir una descripcion textual y obtener un plano secuenciado con planificacion de varias tomas, sin coste por reintento, gracias a la ventana de contexto narrativo del pipeline y a la fase de criticos.
- Previsualizacion de storyboards: el `ShotDirector` genera un desglose de planos con duraciones del orden de 1,25 a 3,08 segundos por corte, util para validar el ritmo de una escena antes de una produccion mayor.
- Generacion de clips de redes sociales: el control de cadencia `on-2s` y la salida a traves de `PrefixStream` de 39 fotogramas permiten producir clips cortos en bucles de iteracion rapidos.
- Edicion y reparacion selectiva de planos: las 19 rutas de reparacion de `surgical_repair.py` permiten corregir defectos como sobreexposicion o saltos de eje sin regenerar todo el clip, lo que reduce el consumo de VRAM y de tiempo.
- Investigacion sobre arneses de direccion: el codigo de `StoryRoom`, `DirectorIR` y la gestion de audio de cuatro bandas sirve como base reproducible para experimentos sobre control estructural en generacion de video.
- Produccion de doblaje y audio integrado: el modulo `audio_acting` con lineas persistentes y control de niveles previo a AAC permite montar pistas de voz sintetica o CC0 junto con el video generado.
- Integracion en pipelines de CI para pruebas de regresion visual: las 365 pruebas offline de CPU y los criticos con puntuacion `AWE` permiten validar cambios en el arnes antes de desplegar en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita cifras internas de pruebas y de continuidad (`AWE = 0.0`, reduccion del error de costura de 5,454 a 0,810 en `R12-001`, atenuacion de -72,0 dB en `R16-001` y 365/365 pruebas de CPU), pero no incluye comparativas contra modelos de referencia ni metricas estandar como FVD, CLIP score o MMLU.

## Requisitos de hardware

- VRAM: el proyecto declara ejecucion en 8 GB de VRAM; la model card cita explicitamente una RTX 5060 para portatil con 8 GB.
- GPU recomendadas: RTX 5060 (caso de referencia); no se publican requisitos para A100, H100 u otras GPU profesionales.
- Compatibilidad con GPU de consumo: si, segun la model card cabe en GPUs de 8 GB, aunque el generador concreto no se distribuye en este repositorio.
- Opciones de despliegue: no se documentan servidores de inferencia como vLLM, TGI u Ollama; el proyecto se describe como un arnes de scripts en Python con reescalado mediante `spandrel` y `Real-CUGAN`.
- Rendimiento y latencia: no disponible. Solo se indica la cadencia de 10,9 a 13,4 `eff_dps` y la generacion de prefijos de 39 fotogramas.
- Tamaño del repositorio: 0,0 GB; no se incluyen pesos.

## Comparativa con modelos similares

| Aspecto | `open-koma` | APIs cerradas de video (generico) | Flujos locales tipo nodos (generico) |
|---|---|---|---|
| Pesos | No incluidos en el repositorio | No publicados | Depende del modelo subyacente |
| Licencia del arnes | Apache-2.0 | Cerrada | Variable |
| Coste por generacion | Electricidad (segun autor) | Pago por clip y reintento | Electricidad |
| VPU/VRAM objetivo | 8 GB declarados | No aplica | Depende del modelo |
| Control de planos | `ShotDirector` y `DirectorIR` | Prompt unico | Grafos manuales |
| Reparacion | 19 rutas deterministas | Repeticion completa | Retrabajo manual |

No se dispone de datos de rendimiento cuantitativos que permitan comparar la calidad de generacion con modelos similares; la comparativa anterior refleja unicamente lo declarado en la model card.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: sin un modelo generador subyacente no es posible ejecutar la generacion solo con este repositorio.
- No se ha publicado informacion sobre la arquitectura, el numero de parametros ni los datos de entrenamiento del generador, lo que impide evaluar su calidad de forma independiente.
- Los idiomas de la documentacion y prompts son ingles, chino, aleman y japones; no se garantiza el castellano.
- Las cifras de pruebas citadas son contradictorias en la model card (365/365 en texto y 345/345 en la insignia), por lo que deben tomarse con cautela.
- La licencia Apache-2.0 cubre el codigo y los esquemas del arnes, pero los pesos de los modelos de terceros utilizados (por ejemplo, `Real-CUGAN` bajo MIT) pueden tener condiciones propias que hay que verificar antes de produccion.
- El uso de voz sintetica se documenta como basado en anclas CC0 sin clones biometricos; cualquier flujo personalizado con voces reales queda fuera de lo descrito.
- Al ser un proyecto con 0 descargas y 2 me gusta, no existe evidencia publica de uso en produccion ni de soporte de la comunidad.
- El aviso legal y la responsabilidad sobre contenido generado con estilos anime recaen en el usuario; no se documentan politicas de moderacion del contenido.

## Enlaces

- Hugging Face: https://huggingface.co/JiajunRong/open-koma
- Repositorio de codigo: https://github.com/jjjjjjjjnnjnn/open-koma
- Licencia: https://github.com/jjjjjjjjnnjnn/open-koma/blob/main/LICENSE
- Release v1.0.0-rc2: https://github.com/jjjjjjjjnnjnn/open-koma/releases/tag/v1.0.0-rc2
- Demo visual (hero): https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/hero-live-demo.webp
- Diagrama del pipeline: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/method.webp
- Galerias de ejemplo: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-01-rooftop-train.webp ; https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-02-shoulder-turn.webp ; https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-03-ribbon-wind.webp ; https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-04-smile-4k.webp
- Storyboard de ejemplo: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/step01-storyboard.webp
