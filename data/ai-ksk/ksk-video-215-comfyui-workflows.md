# AI-KSK/ksk-video-215-comfyui-workflows

## Resumen

AI-KSK/ksk-video-215-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como apuntes del episodio 215 de la serie AI-KSK. Su contenido principal es un grafo JSON de 81 nodos que implementa una transición entre varias imágenes fijas (multi-imagen, primer y último fotograma) sobre el stack de vídeo LTX-2 2.3, añadiendo un LoRA de mejora de transiciones para que los empalmes entre imágenes se lean como movimiento y no como cortes.

El repositorio no entrena ni redistribuye pesos: los grafos hacen referencia por nombre exacto a ficheros de terceros como `ltx-2.3-22b-dev.safetensors`, `gemma_3_12B_it.safetensors` (codificador de texto Gemma-3 de 12B), un LoRA destilado de 384 pasos y un upscaler espacial x2. Lo relevante para quien evalúa modelos es que documenta una configuración concreta y reproducible de un pipeline de generación de vídeo de ~22B parámetros con codificador de texto de 12B, además de registrar los ajustes que fallaron.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, tamaño 0.0 GB (solo texto y 3 imágenes de portada extraídas de la ejecución grabada) y licencia `other` a nivel de repositorio, con los grafos y notas bajo Apache-2.0 según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows ComfyUI; los grafos se construyen sobre LTX-2 2.3 (stack de vídeo de ~22B con codificador de texto Gemma-3 12B) |
| Parametros totales | No disponible para el repositorio. Los pesos referenciados incluyen `ltx-2.3-22b-dev.safetensors` (22B) y `gemma_3_12B_it.safetensors` (12B) |
| Parametros activos | No disponible (no se indica que LTX-2 2.3 sea MoE en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos cargan safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | `en` (etiqueta del repositorio); la documentación de tutoriales está en chino e inglés |
| Licencia | `other` en el repositorio; grafos y notas bajo Apache-2.0 según la model card; los pesos referenciados son de terceros con sus propias condiciones |
| Formato de pesos | El repositorio no contiene pesos (0.0 GB). Los grafos referencian ficheros `.safetensors` de terceros: `LTX2.3_Reasoning_V1.safetensors`, `gemma_3_12B_it.safetensors`, `ltx-2.3-22b-dev.safetensors`, `ltx-2.3-22b-distilled-lora-384.safetensors`, `ltx-2.3-spatial-upscaler-x2-1.1.safetensors`, `ltx2.3-transition.safetensors` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Lo que aporta es cableado (wiring), ajustes de nodos y el registro de configuraciones fallidas para un grafo de ComfyUI de 81 nodos que genera vídeo a partir de varias imágenes fijas y prompts de texto sobre LTX-2 2.3, un stack de vídeo de 22B parámetros que utiliza Gemma-3 12B (versión instruct) como codificador de texto.

La composición de nodos del grafo parseado es: `PrimitiveFloat` ×5, `LTXVPreprocess` ×4, `PrimitiveNode` ×4, `LoraLoaderModelOnly` ×4, `LoadImage` ×4 y `CFGGuider` ×3. Los cuatro cargadores de LoRA permiten intercambiar adaptadores sin recablear el grafo, y el grafo conserva el diseño de nodos original del export en lugar de una reconstrucción limpia. El repo incluye 1 fichero de workflow (`LTX 2.3 多图首尾帧高一致性丝滑过渡工作流.json`, 81 nodos) y 3 imágenes de portada que son fotogramas de la ejecución grabada, no material de stock.

## Capacidades

- Generación de vídeo condicionada por varias imágenes fijas (primer y último fotograma) y por prompt de texto.
- Transiciones entre imágenes mediante LoRA de mejora de transición (`ltx2.3-transition.safetensors`), aplicable a grafos de cuatro imágenes.
- Sincronización labial guiada por audio (audio-driven lip sync), según las características declaradas.
- Etapa dedicada de upscale y restauración con `ltx-2.3-spatial-upscaler-x2-1.1.safetensors`.
- Repintado con máscara (masked repaint).
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`) y salida de imágenes PNG.
- Cuatro cargadores de LoRA para intercambiar adaptadores sin recablear.
- Estrategia de re-ejecución por etapas: los grafos están encadenados y se recomienda re-renderizar solo la etapa que falla.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad adicional al margen del propio pipeline de vídeo.

## Casos de uso

- Prototipado de transiciones entre fotogramas clave: cargar cuatro imágenes fijas y el LoRA de transición en el grafo de 81 nodos para obtener un MP4 donde los empalmes se perciben como movimiento; útil para equipos que prueban gramáticas de edición sin partir de un pipeline propio.
- Edición de vídeo generativo con control de principio y fin: sustituir las imágenes de entrada por fotogramas de planos consecutivos y generar el intermedio, con el upscaler x2 como etapa de restauración.
- Repintado con máscara sobre metraje existente: reutilizar la etapa masked repaint del grafo para corregir zonas concretas sin regenerar el plano completo.
- Doblaje o locución sobre vídeo generado: usar la sincronización labial por audio para ajustar el habla de un personaje a una pista de voz.
- Base de comparación de ajustes (ablations): el repositorio conserva los ajustes originales y los fallos documentados, lo que permite reproducir un resultado y variar un solo parámetro antes de comprometerse con un render largo.
- Integración en ComfyUI como referencia de grafo: sirve de plantilla para montar un nodo de carga de modelos con `LoraLoaderModelOnly` ×4 y pares HIGH/LOW bien emparejados en otros proyectos.
- Reproducción de una ejecución grabada: fijar la semilla y las entradas declaradas para regenerar los fotogramas de portada incluidos en el repositorio.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible." La model card indica explícitamente que no publica benchmark de tiempo de reloj y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Los grafos referencian pesos de 22B (`ltx-2.3-22b-dev.safetensors`), un codificador de texto de 12B (`gemma_3_12B_it.safetensors`), un LoRA destilado y un upscaler espacial x2; la model card no da cifras de VRAM ni de offload.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Despliegue: ComfyUI (build reciente) con los nodos nativos de LTX-2, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y ComfyUI-Easy-Use. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card evita dar cifras sin los parámetros de resolución, pasos y offload.

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo y no publica comparativas frente a otros modelos o stacks de vídeo. A título de referencia estructural, los pesos que referencia pertenecen al stack LTX-2 2.3 y al codificador Gemma-3 12B, ambos de terceros, pero no se ofrecen datos comparativos de rendimiento en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: quien quiera ejecutarlo debe obtener los safetensors de terceros por su cuenta y bajo sus propias licencias.
- Los grafos resuelven los pesos por nombre exacto de fichero; renombrar o mover los ficheros de subcarpeta rompe los cargadores, de forma silenciosa o ruidosa según el nodo. Es la causa más común de fallo documentada.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la recomendación del autor es cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la versión: un grafo que funciona en un build de ComfyUI puede fallar en otro sin cambiar el JSON.
- La licencia del repositorio es `other` y los grafos y notas se declaran Apache-2.0; los modelos referenciados son de terceros y no se redistribuyen. No se aclaran restricciones de uso comercial de los pesos de LTX-2 2.3 en la información disponible.
- El idioma declarado del repositorio es inglés, aunque los tutoriales y el nombre del fichero de workflow están en chino; no hay traducción oficial al castellano.
- Riesgo de alucinación: no aplica como tal al repositorio, pero sí a la salida del pipeline de vídeo, que puede generar contenido inconsistente con las imágenes de entrada; no se documenta ninguna evaluación de fidelidad.
- Repositorio sin tracción: 0 descargas y 0 likes, con última actualización el 18 de diciembre de 2026 y creación el 9 de noviembre de 2026; no hay evidencia de mantenimiento ni de comunidad.
- Los enlaces de afiliado de 88API y los recursos alojados en servicios externos (Quark, Bilibili, YouTube) pueden caducar o cambiar de condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-215-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV18B9gB1Eni/
- Tutorial en YouTube: https://www.youtube.com/watch?v=SreDG4JbT9U
- Paquete en Quark: https://pan.quark.cn/s/211fdd2355a7
- Espejo del workflow en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-215-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/3066061
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
