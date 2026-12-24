# AI-KSK/ksk-video-335-comfyui-workflows

## Resumen

AI-KSK/ksk-video-335-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicado por el creador AI-KSK como parte del episodio 335 de su serie. Contiene un unico grafo JSON, `H3_VBVR_V2_video_reasoning_engine.json`, con 19 nodos, disenado para orquestar un pipeline de generacion y razonamiento de video sobre MiniMax H3 (variante reference-to-video) combinado con un LoRA VBVR V2.

El interes practico del repositorio es que documenta el cableado real de nodos, los nombres exactos de los pesos de terceros que deben cargarse y las decisiones de configuracion que se usaron en una ejecucion efectiva, incluyendo los ajustes problematicos. No redistribuye pesos ni entrena modelos: hace referencia por nombre de fichero a modelos externos de MiniMax y de Qwen3-VL que el usuario debe obtener por su cuenta.

Relevante para desarrolladores que ya trabajan con ComfyUI y buscan una referencia reproducible para montar un pipeline de video razonado con LoRA; el tamano del repositorio es de 0,0 GB, lo que confirma que solo contiene grafos y notas, no artefactos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; se trata de un grafo ComfyUI de 19 nodos sobre MiniMax H3 (referencia a video) con LoRA VBVR V2 |
| Parametros totales | No disponible (los pesos referenciados son de terceros y no se redistribuyen; entre ellos aparece `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`, etiquetado como 32B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como especificacion del modelo; los nombres de fichero referenciados sugieren int8 (`MiniMax-H3-FL2VA-int8-convrot.safetensors`, `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`), fp16 (`minimax_h3_video_vae_fp16.safetensors`) y fp32 (`minimax_h3_audio_vae_fp32.safetensors`) |
| Idiomas soportados | en, zh |
| Licencia | No disponible. El repositorio no incluye fichero de licencia propio; los modelos referenciados son de terceros y se rigen por sus propios terminos |
| Formato de pesos | No aplica al repositorio (contiene JSON de workflow); los ficheros referenciados son `.safetensors` |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo. Los grafos se construyen sobre MiniMax H3, referenciado como "MiniMax H3 reference-to-video", y emplean el LoRA VBVR V2 (`H3-Licon-VBVR-I2V-V2.safetensors`). La composicion de nodos detectada en el grafo parseado es: `LoraLoaderModelOnly` x2, `VAELoader` x2, `VAEDecodeAudio` x1, `RandomNoise` x1, `BasicGuider` x1 y `KSamplerSelect` x1, sumando 19 nodos en total.

Los pesos que el grafo espera cargar por nombre exacto de fichero son `H3-Licon-VBVR-I2V-V2.safetensors`, `MiniMax-H3-FL2VA-int8-convrot.safetensors`, `lightx2v_8step_minimax_h3_fl2v.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`. El nombre de este ultimo sugiere el uso de Qwen3-VL 32B cuantizado a int8 como componente de codificacion multimodal, aunque el repositorio no detalla su rol dentro del grafo.

No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre tecnicas de RLHF o DPO. La autoria del entrenamiento corresponde a terceros: AI-KSK declara explicitamente no haber entrenado los modelos ni redistribuir sus pesos.

## Capacidades

- Generacion de video a partir de una o varias imagenes fijas (entrada declarada: one or more still images; la salida la determinan los nodos terminales del grafo).
- Empleo de adaptadores LoRA, con dos cargadores `LoraLoaderModelOnly` que permiten intercambiar adaptadores sin recablear el grafo.
- Razonamiento sobre video en un esquema de 9 escenarios, segun el titulo del episodio ("9-Scenario Video Reasoning Benchmark").
- Ruta de audio: nodo `VAEDecodeAudio` con VAE de audio en fp32.
- Ruta de video: VAE de video en fp16.
- Muestreo configurable: `KSamplerSelect`, `BasicGuider` y `RandomNoise` para fijar semilla y reproducir la ejecucion registrada.
- Soporte multilingue en la documentacion y en los materiales asociados: ingles y chino.
- No se documenta soporte de tool calling, function calling ni agentes. No se documenta un modo de razonamiento con etiquetas think.

## Casos de uso

- Reproduccion de pipeline de video razonado sobre imagenes fijas: cargando el grafo `H3_VBVR_V2_video_reasoning_engine.json` en ComfyUI, apuntando los cargadores a los pesos exactos y fijando la semilla, se puede reproducir la ejecucion registrada en el walkthrough asociado.
- Prototipado de inferencia image-to-video con LoRA: los dos nodos `LoraLoaderModelOnly` permiten cambiar el adaptador VBVR V2 por otra variante sin tocar el resto del grafo, util para comparar adaptadores en la misma topologia.
- Evaluacion de un benchmark de 9 escenarios de razonamiento sobre video: el repositorio se presenta como soporte de ese benchmark, de modo que el flujo se usaria como base experimental repetible para comparar configuraciones.
- Depuracion por etapas de un pipeline encadenado: la recomendacion del autor es reejecutar solo la etapa que falla en lugar de renderizar todo, algo aplicable a pipelines de generacion largos que se rompen en un nodo intermedio.
- Integracion en flujos de produccion audiovisual que ya usen ComfyUI como orquestador, aprovechando que el grafo conserva la disposicion original de nodos en lugar de una reconstruccion limpiada.
- Sincronizacion de video con audio en un flujo ComfyUI: la presencia de `VAEDecodeAudio` junto a los VAE de video indica una ruta de salida que genera y decodifica audio dentro del mismo grafo.
- Estudio de configuraciones fallidas: el repositorio conserva "los ajustes problematicos" de la ejecucion real, lo que resulta util para documentar errores de carga de pesos y de version de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona un "9-Scenario Video Reasoning Benchmark" en su titulo, pero no incluye puntuaciones ni metricas. El autor indica explicitamente que no publica benchmark de wall-clock y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload, de modo que cualquier cifra sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Depende de los pesos de terceros referenciados y de los ajustes de offload; el grafo incluye un componente etiquetado `qwen3vl_32b` en int8 y un VAE de audio en fp32, ambos con requisitos elevados si se cargan completos en memoria.
- GPU recomendadas: no disponible. El autor no especifica modelos de GPU.
- Viabilidad en GPU de consumo: no disponible. No hay datos sobre si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: ComfyUI (compilacion reciente) con los nodos personalizados nombrados dentro del propio grafo; ComfyUI lista las clases que falten al cargar. Tambien existe una copia ejecutable en RunningHub.
- Latencia y throughput: no disponible. El autor descarta publicar tiempos de ejecucion sin contexto de hardware y configuracion.
- Dependencias de pesos: es obligatorio disponer de los seis ficheros `.safetensors` listados, con los nombres exactos y en la ruta esperada por los cargadores.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, por lo que no hay comparativa directa con modelos de la misma categoria. Como referencia, exponemos la relacion con los componentes que referencia y con otros repositorios de workflows:

| Elemento | Tipo | Dependencia de pesos | Redistribuye pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-335-comfyui-workflows | Repositorio de workflow ComfyUI (19 nodos) | Si, seis ficheros externos | No | No disponible (sin fichero de licencia propio) | Hugging Face; copia en RunningHub; mirror en Civitai |
| MiniMax H3 (reference-to-video) | Modelo de terceros referenciado | N/A | No (en este repo) | Regida por MiniMax | No disponible en este repositorio |
| VBVR V2 LoRA (`H3-Licon-VBVR-I2V-V2.safetensors`) | Adaptador LoRA de terceros | N/A | No | No disponible | No disponible en este repositorio |
| Qwen3-VL 32B (`qwen3vl_32b_minimax_h3_int8_convrot.safetensors`) | Componente multimodal de terceros | N/A | No | No disponible | No disponible en este repositorio |

## Limitaciones y advertencias

- Riesgo de carga fallida por nombres de fichero: los grafos resuelven los pesos por nombre exacto. Si los ficheros locales se renombran o se colocan en otra subcarpeta, los cargadores fallan, de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun el propio autor.
- Dependencia de la version de ComfyUI: los resultados dependen del hardware y de la version; un grafo que funciona en una compilacion puede fallar en otra sin cambiar el JSON.
- No es un modelo: no debe citarse como modelo propio de AI-KSK ni asumirse que el repositorio redistribuye pesos. AI-KSK no reclama autoria sobre los modelos subyacentes.
- Licencia del repositorio no disponible: no hay fichero de licencia separado, por lo que no se puede afirmar que su uso comercial o redistribucion esten permitidos.
- Licencias de los modelos de terceros: MiniMax H3, el LoRA VBVR V2 y los componentes Qwen3-VL se rigen por sus propios terminos; deben revisarse antes de cualquier uso en produccion.
- Idiomas: la documentacion y los materiales asociados estan en ingles y chino; no se indica soporte de otros idiomas.
- Sin datos de rendimiento ni de VRAM: no hay benchmark publicado ni estimacion de memoria, por lo que no se puede planificar un despliegue en produccion solo con la informacion del repositorio.
- Enlaces promocionales: la model card incluye enlaces de afiliado (RunningHub, 88API, Quark) y advierte de que el creador puede recibir una contraprestacion; no son canales oficiales del modelo subyacente.
- Contenido derivado de la model card: la propia card advierte que los ajustes "problematicos" se conservan tal cual, de modo que el grafo puede requerir revision antes de reutilizarse.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-335-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1Bk1czaEu7/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=OO9yf4yLgng
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2125173042782498818?inviteCode=rh-v1111
- Bundle en Quark drive: https://pan.quark.cn/s/66f06f86fdeb
- Mirror del workflow en Civitai: https://civitai.com/models/3066008
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
