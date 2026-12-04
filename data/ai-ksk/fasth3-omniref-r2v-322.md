# AI-KSK/fasth3-omniref-r2v-322

## Resumen

Este repositorio no contiene un modelo de IA entrenado, sino un archivo de flujo de trabajo (workflow) de ComfyUI: concretamente la plantilla oficial `video_fasth3_ominiref_r2v.json`, compuesta por 25 nodos, que implementa una canalización de referencia-a-vídeo (reference-to-video) en 8 pasos. La plantilla procede del repositorio upstream `Comfy-Org/workflow_templates` y se distribuye aquí como snapshot archivado vinculado al episodio 322 del canal AI-KSK. El repositorio tiene un tamano de 0.0 GB y cero descargas en el momento de la consulta.

El flujo orquesta tres componentes de pesos publicos: un modelo de difusion destilado a 8 pasos en INT8 (`fasth3_omniref_8step_pruned_int8_convrot.safetensors`), un codificador de texto basado en Qwen3-VL de 32B en NVFP4 AWQ (`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`) y dos VAE (uno de video en INT8 y uno de audio en FP32). La cadena de autoría es Comfy Org (plantilla), FastVideo (destilacion y colaboracion del workflow) y MiniMaxAI (modelo base MiniMax-H3).

Es relevante para desarrolladores que quieran reproducir exactamente el flujo demostrado en el episodio 322 sin depender de la rama `main` cambiante del repositorio upstream, y para quienes necesiten auditar la procedencia y las licencias de cada peso implicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene un workflow de ComfyUI, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (modelo de difusion y VAE de video), NVFP4 AWQ (codificador de texto), FP32 (VAE de audio) |
| Idiomas soportados | no disponible |
| Licencia | MIT (plantilla); pesos sujetos a `minimax-h3-community-license-agreement` |
| Formato de pesos | safetensors (referenciados, no incluidos en el repo) |

## Arquitectura y entrenamiento

El artefacto distribuido es un grafo de 25 nodos en formato JSON de ComfyUI (39.874 bytes, SHA-256 `38ac8a5b99035f85f240c3aec91ec9b898696097982ee3ba7cdc30f3bace1413`), correspondiente al snapshot upstream del 22 de octubre de 2026. La revision actual de `main` (39.975 bytes) mantiene exactamente los mismos 25 nodos, identificadores, conexiones y parametros de muestreo, y solo difiere por un enlace espejo de ModelScope anadido en el nodo MarkdownNote `117`.

La canalizacion combina un modelo de difusion destilado para muestreo en 8 pasos con VSA (muestreo de pasos variable, segun la nomenclatura del autor), un text encoder Qwen3-VL de 32B cuantizado a NVFP4 con AWQ, y VAEs separados para video y audio, lo que sugiere generacion conjunta de video con pista de audio. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de una imagen de referencia (reference-to-video) mediante un grafo de ComfyUI.
- Muestreo acelerado en 8 pasos gracias a la destilacion del modelo de difusion.
- Generacion de audio asociada, dado que el flujo incluye un VAE de audio en FP32.
- Codificacion de texto e imagen mediante Qwen3-VL de 32B, lo que habilita condicionamiento multimodal.
- Ejecucion dentro de ComfyUI nativo, sin nodos personalizados de terceros segun la model card.
- No se documentan tool calling, agentes, modo thinking ni capacidades multilingues explicitas.

## Casos de uso

- Reproduccion exacta del episodio 322: cargar el JSON archivado en ComfyUI para replicar el resultado mostrado en el tutorial sin que cambios posteriores en `main` alteren el grafo.
- Audicion de procedencia: verificar hashes y bytes del snapshot frente a la revision upstream para garantizar que el flujo usado en produccion es el auditado.
- Base para experimentacion con reference-to-video: modificar los parametros de muestreo del grafo para comparar el efecto de los 8 pasos destilados frente a configuraciones mas largas.
- Generacion de video con audio en pipelines creativos: usar el VAE de audio incluido para producir clips con pista sonora sincronizada.
- Despliegue en entornos con GPU de memoria limitada: las cuantizaciones INT8 y NVFP4 reducen el footprint frente a los pesos originales en alta precision.
- Formacion y documentacion interna: servir como plantilla de referencia para equipos que quieran estandarizar flujos de ComfyUI con licencia MIT y pesos de origen trazable.
- Integracion en herramientas de gestion de assets: archivar el JSON junto a los pesos referenciados para reconstruir el entorno en maquinas nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la presencia de un text encoder de 32B en NVFP4 AWQ y de un modelo de difusion INT8 implica requisitos elevados, pero no se aportan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la cuantizacion NVFP4 sugiere orientacion a GPUs de generacion reciente con soporte de formatos de baja precision.
- Opciones de despliegue: ComfyUI nativo (unico entorno documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros workflows de reference-to-video ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo el JSON del workflow y una imagen de portada; los pesos deben descargarse por separado desde los enlaces indicados.
- La licencia MIT cubre unicamente la plantilla; los pesos estan sujetos a `minimax-h3-community-license-agreement`, con posibles restricciones de uso comercial no detalladas en la informacion disponible.
- El snapshot archivado no se actualiza automaticamente; divergira de `main` a medida que el upstream evolucione.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, limites de idioma ni comportamiento en produccion.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion de la comunidad sobre este snapshot.
- La fecha de creacion indicada (2026-11-29) es posterior a la del snapshot upstream citado (2026-10-22); conviene verificar la coherencia temporal antes de usarlo como referencia.
- Depende de la version de ComfyUI y de los nombres exactos de los archivos de pesos; un cambio de nombre en upstream rompe la carga del grafo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AI-KSK/fasth3-omniref-r2v-322
- Plantilla upstream: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_fasth3_ominiref_r2v.json
- Plantilla upstream (raw): https://raw.githubusercontent.com/Comfy-Org/workflow_templates/main/templates/video_fasth3_ominiref_r2v.json
- Asset de entrada por defecto: https://raw.githubusercontent.com/Comfy-Org/workflow_templates/refs/heads/main/input/yellow_plane_ref.png
- Licencia de la plantilla: https://github.com/Comfy-Org/workflow_templates/blob/main/LICENSE
- Pesos FastVideo: https://huggingface.co/FastVideo/FastH3-OmniRef-Comfy
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia de pesos MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Pesos Comfy-Org (text encoder y VAE): https://huggingface.co/Comfy-Org/MiniMax-H3
- Espejo ModelScope: https://modelscope.cn/models/Comfy-Org/MiniMax-H3
- Video del episodio 322 (Bilibili): https://www.bilibili.com/video/BV1AJnm6tEy7/
- Video del episodio 322 (YouTube): https://www.youtube.com/watch?v=RWMIgOFwAqY
