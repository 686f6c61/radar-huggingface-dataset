# AI-KSK/ksk-video-232-comfyui-workflows

## Resumen

AI-KSK/ksk-video-232-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que acompañan al episodio 232 de la serie AI-KSK. Concretamente, incluye un grafo JSON de 66 nodos orientado a la eliminacion de "contaminacion de texto" (text-pollution removal) en video mediante LTX 2.3, una tecnica de reparacion que regenera la region enmascarada en lugar de taparla, condicionada por un fotograma de referencia limpio.

El grafo se construye sobre la pila de video LTX-2 (según la model card, 19B en el stack de video con codificador de texto Gemma-3) y se distribuye con un archivo de workflow JSON cuantizado a GGUF para 8 pasos. El repositorio no redistribuye pesos: los grafos hacen referencia a modelos de terceros por nombre de archivo exacto (VAE de audio y video LTX23, encoder Gemma 3 12B en fp8, el modelo LTX 2.3 de 22B destilado en GGUF UD-Q4_K_M y dos LoRA de edicion/inpainting).

Su relevancia actual radica en que documenta una tecnica concreta de repintado por máscara (masked repaint) con LoRA intercambiables y ensamblaje de video MP4 via VideoHelperSuite. El propio autor aclara que no ha entrenado los modelos, no reclama autoria sobre ellos y que lo que aporta es el cableado, los ajustes y el registro de lo que fallo. El contenido del repositorio (grafos y notas) se publica bajo Apache-2.0, mientras que los modelos referenciados se rigen por sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: es un repositorio de workflows de ComfyUI sobre la pila de video LTX-2 (transformer de video LTX 2.3 + codificador de texto Gemma-3) |
| Parametros totales | No disponible (no se distribuyen pesos; el modelo referenciado es LTX 2.3 22B destilado en GGUF UD-Q4_K_M según el nombre de archivo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo `ltx-2.3-22b-distilled-UD-Q4_K_M.gguf`) y fp8_e4m3fn para el encoder de texto (`gemma_3_12B_it_fp8_e4m3fn.safetensors`); bf16 para VAE y proyeccion de texto |
| Idiomas soportados | Ingles (etiqueta `language: [en]` en la model card) |
| Licencia | Repositorio (grafos y notas): Apache-2.0 según la model card; campo de licencia en Hub: `other`. Los modelos referenciados por terceros bajo sus propios terminos |
| Formato de pesos | No se distribuyen pesos (tamano del repo: 0.0 GB). El repo contiene 1 workflow JSON + 1 imagen de portada. Los pesos referenciados son safetensors y GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por AI-KSK. Según la model card, los grafos se construyen sobre LTX-2, descrito como el stack de video LTX-2 de 19B con un codificador de texto Gemma-3; el modelo de video referenciado en los loaders es, no obstante, `ltx-2.3-22b-distilled-UD-Q4_K_M.gguf`, es decir, una version destilada cuantizada a GGUF Q4_K_M. Junto a el se referencian dos LoRA: `ltx23_edit_anything_global_rank128_v1_9000steps_adamw.safetensors` y `ltx23_inpaint_masked_r2v_rank32_v1_3000steps.safetensors`, esta ultima de rango 32 y 3000 pasos para inpainting enmascarado (r2v).

Las innovaciones técnicas que aporta el repositorio son de flujo de trabajo, no de arquitectura: un grafo de reparacion que regenera la region enmascarada en lugar de cubrirla, condicionado a un fotograma de referencia limpio, con decodificacion de video a 8 pasos, dos nodos cargadores de LoRA para intercambiar adaptadores sin recablear el grafo, sincronizacion labial guiada por audio (audio-driven lip sync) y ensamblaje MP4 mediante VideoHelperSuite. La composicion de nodos parseados es: `Note` x5, `SetNode` x2, `easy showAnything` x2, `VAELoaderKJ` x2, `CLIPTextEncode` x2 y `easy cleanGpuUsed` x2, sobre un total de 66 nodos en el archivo `LTX 2.3 乱码消除术｜AI视频文字污染修复工作流（参考）.json`.

## Capacidades

- Eliminacion de contaminacion de texto en video mediante repintado enmascarado (masked repaint): regenera la zona enmascarada en lugar de taparla.
- Condicionamiento por fotograma de referencia limpio para reconstruir la region afectada.
- Edicion de video generica a traves del LoRA `edit_anything` (rango 128).
- Inpainting de video (r2v, imagen/region a video) a traves del LoRA `inpaint_masked_r2v` (rango 32).
- Sincronizacion labial guiada por audio (audio-driven lip sync).
- Ensamblaje y exportacion de video MP4 con VideoHelperSuite (`VHS_VideoCombine`) y salida de imagenes PNG.
- Carga intercambiable de adaptadores LoRA sin recablear el grafo (2 nodos cargadores de LoRA).
- Ejecucion cuantizada en GGUF (Q4_K_M) con 8 pasos, pensada para reducir requisitos de memoria frente a la inferencia en precision completa.
- Entrada de imagenes fijas, un video fuente y prompts de texto; salida en video MP4 y PNG.

## Casos de uso

- Limpieza de marcas de agua o texto quemado en videos propios: el grafo enmascara la zona con contaminacion y la regenera condicionado por un fotograma limpio de referencia, obteniendo un video final sin necesidad de recortar la escena.
- Reconstruccion de carteles, logos o rotulos accidentales en material de archivo: se aplica inpainting enmascarado sobre los fotogramas afectados usando el LoRA `inpaint_masked_r2v` y se recompone el MP4 con VideoHelperSuite.
- Sincronizacion labial en doblaje: el nodo de lip sync guiado por audio permite reajustar el movimiento de la boca a una pista de voz nueva sin regenerar toda la escena.
- Postproduccion en ComfyUI dentro de un pipeline de video: el grafo se integra con nodos nativos de LTX-2 y extensiones (VideoHelperSuite, KJNodes, Easy-Use) y permite reejecutar solo la etapa que falla en lugar de re-renderizar todo.
- Evaluacion de flujos de inpainting de video en investigacion aplicada: el JSON conserva la disposicion original de nodos y ajustes "tal cual se ejecutaron", lo que sirve como referencia reproducible para comparar variantes de LoRA (rango 128 frente a rango 32).
- Prototipado rapido en estaciones de trabajo de gama alta: con la cuantizacion GGUF Q4_K_M y 8 pasos, el grafo reduce el coste por iteracion frente a modelos en bf16 completo, facilitando pruebas de prompt y semilla antes de renders largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ninguna medida de tiempo de ejecucion (wall-clock), y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. El modelo de video referenciado es de 22B destilado en GGUF Q4_K_M; la model card no da estimaciones de VRAM y advierte que el tiempo de ejecucion depende de GPU, resolucion, pasos y offload.
- GPU recomendadas: no disponible. El repositorio no indica modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no disponible. Solo se puede afirmar que se ofrece una variante cuantizada GGUF Q4_K_M, diseñada para reducir la huella de memoria frente a precision completa.
- Opciones de despliegue: ComfyUI (build reciente) con nodos nativos de LTX-2 y las extensiones ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y ComfyUI-Easy-Use. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se han publicado mediciones.
- Almacenamiento: el repo de Hugging Face ocupa 0.0 GB (solo workflow JSON e imagen de portada); los pesos han de descargarse por separado de sus fuentes originales.

## Comparativa con modelos similares

| Aspecto | AI-KSK/ksk-video-232-comfyui-workflows | Alternativas comparables |
|---|---|---|
| Tipo de artefacto | Workflow JSON de ComfyUI (66 nodos) + portada | Otros repositorios de workflows ComfyUI para LTX-2 (no identificados en la informacion disponible) |
| Modelo base | LTX-2 / LTX 2.3 (22B destilado, GGUF Q4_K_M) + Gemma-3 12B como encoder | LTX 2.3 sin cuantizar (bf16/fp8) y otras variantes de edicion de video disponibles en el ecosistema LTX |
| Contexto y parametros propios | No disponible (no distribuye pesos) | No disponible |
| Rendimiento | Sin benchmarks publicados | No disponible |
| Licencia | Grafos: Apache-2.0 (según model card); campo del Hub: `other`. Modelos de terceros: sus propios terminos | No disponible |
| Disponibilidad | Hugging Face, ModelScope, Civitai y copia ejecutable en RunningHub | No disponible |

No se han identificado en la informacion proporcionada modelos o repositorios comparables concretos con los que establecer una comparativa numerica; por tanto, los campos de rendimiento y disponibilidad de alternativas se marcan como no disponibles.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos entrenados por el autor; la model card declara que AI-KSK no entreno los modelos base ni distribuye sus pesos y no reclama autoria sobre ellos.
- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se ubican en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa según el nodo). Es la causa mas comun de fallo documentada.
- Dependencia fuerte de version y hardware: un grafo que funciona en un build de ComfyUI puede fallar en otro sin cambios en el JSON.
- Licencia: el repositorio figura con `license: other` en el Hub, aunque la model card indica Apache-2.0 para grafos y notas; conviene verificar los terminos concretos antes de uso comercial. Los modelos de terceros tienen sus propios terminos, no detallados.
- Los LoRA referenciados (edit_anything rank 128 y inpaint_masked_r2v rank 32) proceden de terceros; su licencia y condicion de uso comercial no se especifica en la informacion disponible.
- Idioma: la etiqueta de idioma es `en`; no hay soporte multilingue documentado en el repositorio.
- Riesgo de artefactos y alucinacion visual en la region regenerada: el repintado enmascarado puede introducir incoherencias temporales o detalles inventados en la zona reconstruida; la model card no ofrece garantias de fidelidad.
- Sin datos de rendimiento, VRAM ni latencia publicados; cualquier planificacion de produccion requiere medicion propia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un lanzamiento reciente con validacion comunitaria practicamente nula.
- El contenido del enlace 88API es una afiliacion; se recomienda tratarlo como material promocional y no como aval tecnico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-232-comfyui-workflows
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-232-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/3066082
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999037634387968?inviteCode=rh-v1111
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1uMRFBJEPu/
- Tutorial en YouTube: https://www.youtube.com/watch?v=7URLfs-Jgu4
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma opcional 88API (enlace de afiliacion): https://88api.ai/sign-up?aff=usx3
