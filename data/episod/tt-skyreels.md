# episod/tt-skyreels

## Resumen

tt-skyreels es un paquete de despliegue que ejecuta el modelo de difusion texto-a-video SkyReels-V2-DF-1.3B-540P sobre hardware Tenstorrent Blackhole mediante TTNN. El autor del paquete es el usuario episod, y el modelo base lo desarrolla Skywork. El repositorio no contiene pesos propios: es un "thin bundle" (manifiesto schema 6) que instala un entorno virtual con `ttnn`, `torch` y la pila de diffusers, y descarga los pesos del modelo base desde Hugging Face.

El problema que resuelve es la portabilidad del modelo a aceleradores Tenstorrent: reutiliza el `WanTransformer3DModel` de tt-metal, ya que el transformer de SkyReelsV2 es compatible en pesos con Wan, y lo envuelve en un servidor ASGI siguiendo el patron `tt-dit-server` que introdujo tt-animatediff. La salida esta fijada a 480x272 a 24 fps, con un rango de 1 a 97 frames.

Es relevante ahora como ejemplo experimental de bring-up comunitario sobre un mesh 2x2 de cuatro chips Blackhole (placa P300x2), con latencia medida pero sin validacion de precision frente a una referencia. No es un modelo nuevo ni un fine-tune: es una receta de empaquetado e inferencia. El tamano del repo es de 0,9 GB, mientras que los pesos del modelo base ocupan unos 29 GB, mayoritariamente el codificador de texto UMT5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SkyReels-V2 DF 1.3B diffusion transformer (compatible con Wan), codificador de texto UMT5, VAE de Wan |
| Parametros totales | 1,3 mil millones (modelo base SkyReels-V2-DF-1.3B-540P) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada es un prompt de texto y la salida esta fijada a 480x272, 24 fps, 1-97 frames con `(N-1) % 4 == 0` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | pesos: Skywork Community License (`other`); codigo: Apache-2.0 |
| Formato de pesos | pesos del modelo base en el formato de diffusers (revision fijada `958acd6`); el bundle instala `ttnn` y `torch` en un venv, no es una imagen de contenedor |

## Arquitectura y entrenamiento

La arquitectura es un diffusion transformer de SkyReels-V2 en variante DF (diffusion forcing) de 1,3B parametros, con un codificador de texto UMT5 y un VAE de Wan. El paquete reutiliza integramente el `WanTransformer3DModel` de tt-metal porque el transformer de SkyReelsV2 es compatible en pesos con el de Wan, lo que evita reimplementar el grafo. La inferencia se ejecuta sobre un mesh 2x2 `QB2` de cuatro chips Blackhole en una placa P300x2, con `SKYREELS_MESH_SHAPE=2x2` en el perfil por defecto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica del paquete es de despliegue, no de modelado: empaquetado reproducible con tt-model-manager 0.1.0, servidor ASGI con endpoint `/v1/videos/generations` compatible en nombres de campo con tt-inference-server y tt-animatediff, y serializacion de peticiones mediante un lock porque el pipeline posee el mesh. El codigo del servidor acepta tambien un mesh `1x4` (por ejemplo P150x4), pero ningun bundle lo incluye y no esta validado.

## Capacidades

- Generacion de video a partir de texto: clips cortos de 480x272 a 24 fps.
- Control de duracion: de 1 a 97 frames, con la restriccion `(N-1) % 4 == 0` (9, 13, 17, ..., 33, 65, 97); por defecto 33 frames, aproximadamente 1,4 s.
- Control de muestreo: `num_inference_steps` de 1 a 100 (por defecto 20), `guidance_scale` de 0 a 20 (por defecto 6,0; SkyReels recomienda 5-7) y `seed` para reproducibilidad.
- Prompt negativo mediante el campo `negative_prompt`.
- Salida determinista verificada en hardware y latencia medida.
- Servidor HTTP con rutas `/health`, `/tt-liveness`, `/v1/models` y `/v1/videos/generations`; respuesta en `b64_json` con un MP4 H.264 en base64.
- Interfaz Gradio local en el puerto 7861, disponible en el repositorio de codigo.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- No soporta image-to-video, resoluciones distintas de 480x272, extension autorregresiva de video largo ni servicio concurrente multiusuario.

## Casos de uso

- Prototipado de clips cortos en local: generar videos de aproximadamente 1,4 s a partir de un prompt para validar ideas de guion o storyboard, usando el endpoint HTTP en una maquina con P300x2 y sin depender de servicios en la nube.
- Pruebas de integracion en pipelines de video: el endpoint devuelve MP4 en base64 con nombres de campo compatibles con tt-inference-server, lo que permite sustituir el backend en un pipeline existente con cambios minimos.
- Evaluacion de hardware Tenstorrent: sirve como referencia de bring-up de un diffusion transformer sobre un mesh 2x2 Blackhole, con latencias medidas por frame y por pasos de denoising.
- Demostraciones y material docente: la interfaz Gradio en el puerto 7861 y el arranque con `tt serve episod/tt-skyreels` permiten mostrar generacion texto-a-video en directo sobre aceleradores no GPU.
- Generacion de variantes controladas por semilla: fijando `seed` y variando el prompt se pueden producir comparativas reproducibles de un mismo concepto para seleccion de estilo.
- Base para experimentos de empaquetado: el bundle v6 con `install.sh`/`run.sh` y dos wheels sirve de plantilla para publicar otros modelos DiT con tt-model-manager.
- Exploracion de prompts con prompt negativo: ajustar `negative_prompt` y `guidance_scale` en el rango recomendado de 5-7 para reducir artefactos en clips de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card indica explicitamente que la precision frente a una referencia no se ha medido y que Model CI v0 no se ha ejecutado. Si hay datos de latencia medidos en hardware (QuietBox 2, 2026-09-27):

| Metrica | Valor |
|---|---|
| Perfil | p300x2 / QB2 2x2 |
| Frames / pasos / resolucion | 33 / 20 (por defecto del servidor) / 480x272 a 24 fps |
| Latencia por video, mediana (min-max) | 57,64 s (57,50-58,18) |
| Precision frente a referencia | no medida |
| `pull --with-weights` (venv mas 29 GB de pesos) | 8 min 13 s |
| Arranque hasta listo | 30 s |
| Primera peticion | 89 s, incluidos unos 30 s de compilacion de kernels |
| Reinicio en caliente hasta listo | 19 s o menos |

## Requisitos de hardware

- Acelerador: una placa Tenstorrent P300x2 con cuatro chips Blackhole en mesh 2x2 `QB2`; es el unico perfil validado.
- Mesh alternativo: el codigo acepta `1x4` (por ejemplo P150x4), pero no hay bundle publicado ni validacion.
- VRAM: no aplica; el modelo se ejecuta sobre memoria de los chips Blackhole, no sobre GPU convencional.
- GPU de consumo: no soportado; el paquete no esta pensado para A100, H100 ni RTX 4090.
- Almacenamiento: unos 29 GB de pesos del modelo base mas el venv con `ttnn`, `torch` y la pila de diffusers.
- Despliegue: instalacion con `uv tool install tenstorrent` y `tt model pull episod/tt-skyreels`, o bien `tt-model pull --with-weights` y `tt-model serve`; servidor en el puerto 20000 o el siguiente libre.
- Concurrencia: una peticion a la vez; las peticiones concurrentes se serializan en un lock.
- Throughput y latencia: aproximadamente 57,6 s por video de 33 frames y 20 pasos en el perfil por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Hardware | Licencia | Estado |
|---|---|---|---|---|---|
| tt-skyreels (este paquete) | 1,3B | prompt de texto; 480x272, 24 fps, 1-97 frames | P300x2, 4 chips Blackhole | Skywork Community License (pesos), Apache-2.0 (codigo) | Experimental, sin validacion de precision |
| Skywork/SkyReels-V2-DF-1.3B-540P-Diffusers | 1,3B | 540P segun el nombre del modelo base; detalles no disponibles en esta ficha | GPU convencional mediante diffusers | Skywork Community License | Modelo base publicado |
| SkyReels-V2-I2V-14B | 14B | image-to-video; detalles no disponibles en esta ficha | GPU convencional | Skywork Community License | Sibling no empaquetado en este bundle |
| tt-animatediff | no disponible | no disponible | Tenstorrent | no disponible | Referencia del patron `tt-dit-server` |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Precision no validada: el autor indica que no se ha medido la precision frente a una referencia; solo se ha verificado que genera video valido y determinista.
- Estado experimental: bring-up comunitario, sin Model CI v0 ejecutado.
- Resolucion fija: solo 480x272; cualquier otra resolucion queda fuera de alcance.
- Duracion limitada: maximo 97 frames (unos 4 s a 24 fps) y restriccion estricta `(N-1) % 4 == 0`.
- Sin image-to-video ni extension autorregresiva de video largo.
- Sin servicio concurrente multiusuario: el pipeline serializa peticiones.
- Hardware restringido: solo mesh 2x2 de cuatro chips Blackhole; el mesh 1x4 no esta validado.
- Licencia: los pesos se rigen por la Skywork Community License, que puede imponer restricciones al uso comercial; hay que revisar el enlace de licencia del modelo base antes de usarlo en produccion. El codigo del servidor es Apache-2.0.
- Idiomas: no disponibles; no se documenta el comportamiento multilingue del prompt.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion: no hay evaluacion publicada de fidelidad al prompt.
- Sesgos: no documentados en la informacion disponible.
- La primera peticion tarda unos 89 s por la compilacion de kernels; conviene precalentar antes de medir latencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/episod/tt-skyreels
- Modelo base: https://huggingface.co/Skywork/SkyReels-V2-DF-1.3B-540P-Diffusers
- Licencia del modelo base: https://huggingface.co/Skywork/SkyReels-V2-DF-1.3B-540P-Diffusers/blob/main/LICENSE
- Codigo y UI Gradio: https://github.com/tsingletaryTT/tt-skyreels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
