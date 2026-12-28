# CCmTim/Cobijada_H3_Hybrid_Uncensored_Tela_INT8

## Resumen

Cobijada H3 Hybrid Uncensored Tela INT8 es un repack de compatibilidad no oficial del modelo de generacion de video Cobijada Minimax-H3 Hybrid Pruned, publicado por el usuario CCmTim el 25 de diciembre de 2026. No es un modelo nuevo: se trata del mismo archivo de pesos del merge original de Winnougan (construido sobre los checkpoints oficiales FL y REF de MiniMax H3) al que se le han anadido 200 tensores `.comfy_quant` de 72 bytes cada uno para que la version estable 0.5.26 de Tela (runtime de Sfumato AI) pueda cargarlo sin errores.

El problema que resuelve es puramente de formato: el archivo INT8 original de Winnougan describe sus 200 capas cuantizadas en `__metadata__._quantization_metadata`, pero Tela 0.5.26 exige marcadores por capa y falla con un error de tensor ausente (`missing model.diffusion_model.blocks.0.attn.qkv_proj.comfy_quant`). El repack anade esos marcadores sin descomprimir, recuantizar, reentrenar ni alterar un solo byte de los pesos originales; el area de datos posterior a la cabecera es identica byte a byte al archivo de origen.

Es relevante para cualquiera que quiera ejecutar el merge Cobijada H3 Hybrid en Tela 0.5.26 o en Ccc Studio sin recompilar el binario, y particularmente para usuarios con GPU de consumo: el autor verifico generacion de video con audio a 1152x640, 192 fotogramas y 8 segundos en una RTX 4080 de 16 GB. El repo ocupa 21,0 GB y el safetensors principal pesa 20.970.421.568 bytes (~19,53 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 50 bloques H3, con mezcla de tensores INT8 ConvRot y BF16/F32 |
| Parametros totales | no disponible (el archivo contiene 932 tensores; el conteo de parametros no se publica) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de difusion de video; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | INT8 tensorwise con ConvRot (group size 256) en 200 capas lineales; tensores BF16/F32 conservados |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (la licencia del repo base figura como Apache-2.0, pero la capa base MiniMax H3 impone su propia licencia comunitaria) |
| Formato de pesos | safetensors (archivo unico `Cobijada_H3_Hybrid_Uncensored_pruned_hybrid_int8_convrot_pruned_tela.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es un DiT de 50 bloques denominado H3, del que este repack conserva la estructura completa. Cada bloque contiene cuatro capas lineales cuantizadas a INT8 (`attn.qkv_proj`, `attn.out_proj`, `mlp.fc1` y `mlp.fc2`), lo que suma las 200 capas INT8 mencionadas. La cuantizacion emplea el esquema ConvRot con `convrot_groupsize: 256`, descrito en los metadatos originales como `format: int8_tensorwise`. El resto de tensores mantiene precision BF16/F32.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO. El modelo tampoco se entrena en este repack: el cambio exacto consiste en preservar los 732 tensores originales (dtype, forma, offset y bytes) y anadir 200 tensores U8 `.comfy_quant` con el valor JSON canonico de 72 bytes `{"format": "int8_tensorwise", "convrot": true, "convrot_groupsize": 256}`. Los metadatos `_quantization_metadata` originales se mantienen intactos. La suma de tensores da 932, coherente con la documentacion del autor.

El modelo base lo forman los checkpoints oficiales MiniMax H3 en sus variantes FL y REF, fusionados y podados por Winnougan. El repack no aporta ninguna innovacion arquitectonica propia; su unico proposito es desbloquear la carga en Tela 0.5.26, ya que el soporte de `_quantization_metadata` se incorporo despues en la rama principal de Tela (PR #498) pero sin release etiquetada en el momento de la prueba.

## Capacidades

- Generacion de video a partir de texto (text-to-video), segun los tags del repositorio.
- Generacion de video a partir de imagen de referencia (image-to-video), pipeline declarado del repo.
- Rutas hibridas FL/REF: el autor indica soporte de mezcla de rutas first-last frame y frame de referencia.
- Generacion de audio junto con el video: el flujo verificado usa `--audio generate` y produce un MP4 con audio.
- Salida a resolucion 1152x640 con 192 fotogramas y 8 segundos de duracion verificados en RTX 4080 de 16 GB.
- Muestreo acelerado mediante `spark` (top-k 0.2 por defecto) y planificador de sigma progresivo de 16 nodos.
- No disponible: soporte de tool calling, uso como agente, razonamiento multi-paso o capacidades conversacionales. Es un modelo generativo de video, no un LLM.
- No disponible: cobertura multilingue de prompts; no se documentan idiomas.

## Casos de uso

- Generacion de video a partir de una imagen de producto: usar la ruta image-to-video con una fotografia de referencia y un prompt de movimiento para obtener clips de 8 segundos a 1152x640 con audio. Es adecuado porque el pipeline declarado es precisamente image-to-video y el repack esta verificado en este escenario.
- Prototipado de animaciones con audio sincronizado: la opcion `--audio generate` genera pista de sonido en la misma pasada, evitando un pipeline de audio posterior en pruebas conceptuales de anuncios cortos.
- Control de encuadres first-last frame: la compatibilidad FL/REF permite fijar el fotograma inicial y final, util para transiciones entre dos planos conocidos en edicion de video.
- Renderizado local en estaciones de trabajo modestas: con una RTX 4080 de 16 GB y 32 GB de RAM es posible obtener video de 8 segundos, lo que permite a estudios pequenos iterar sin GPU de centro de datos.
- Integracion en Ccc Studio mediante el preset H3 progresivo V2 Cobijada: el repack existe para que instalaciones existentes de Tela 0.5.26 funcionen sin tocar el binario, encajando en flujos de trabajo basados en nodos.
- Automatizacion por linea de comandos en scripts de produccion: el ejemplo CLI del autor (`tela render` con checkpoint, cuantizacion, text encoder, seed y knots) es directamente invocable desde un script o CI para generar variantes con semillas distintas.
- Evaluacion y comparativa de muestreo: los ajustes verificados (er_sde, 15 pasos, CFG 1,0, sigma de 16 nodos, spark activado) permiten reproducir un baseline fijo sobre el que experimentar con LoRAs de aceleracion o estilo sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la configuracion de inferencia verificada (Tela 0.5.26, er_sde, 15 pasos, CFG 1,0, 16 nodos de sigma, spark activado, sin LoRA de aceleracion) y el resultado de una ejecucion en RTX 4080 de 16 GB a 1152x640, 192 fotogramas y 8 segundos con audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra formal; el archivo de pesos ocupa ~19,53 GiB en disco, pero la ejecucion verificada cabe en 16 GB de VRAM con el DiT en INT8 y el text encoder en NVFP4.
- GPU recomendadas: el autor verifico una RTX 4080 de 16 GB junto con 32 GB de RAM de sistema. No se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, la RTX 4080 de 16 GB es el caso verificado. No hay datos sobre modelos de 12 GB u 8 GB.
- Text encoder necesario: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` en NVFP4, segun el ejemplo del autor.
- Opciones de despliegue: Tela 0.5.26 (runtime de Sfumato AI) y Ccc Studio con el preset H3 progresivo V2 Cobijada. No se mencionan soporte con vLLM, llama.cpp, Ollama ni TGI, logicos al tratarse de un DiT de difusion de video.
- Latencia y throughput: no disponibles. Solo se conoce que la generacion de 8 segundos a 1152x640 con 15 pasos se completa en la configuracion mencionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Compatibilidad Tela 0.5.26 |
|---|---|---|---|---|---|
| Cobijada H3 Hybrid Uncensored Tela INT8 (este) | no disponible (932 tensores) | INT8 ConvRot + BF16/F32 | safetensors | minimax-h3-community-license | Si (anade 200 tensores `.comfy_quant`) |
| Cobijada H3 Hybrid Uncensored INT8 upstream (Winnougan) | no disponible (732 tensores) | INT8 ConvRot + BF16/F32 | safetensors | Apache-2.0 en el repo, H3 Community License en la base | No en 0.5.26 sin fallback de metadatos |
| MiniMax H3 oficial FL / REF | no disponible | n/a (checkpoints oficiales) | no disponible | MiniMax H3 Community License | no disponible |
| Otros modelos de video abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks ni de parametros para establecer una comparativa de rendimiento numerica frente a alternativas.

## Limitaciones y advertencias

- Repack no oficial: no esta respaldado por Winnougan, MiniMax ni Sfumato AI (Tela). No anade ni elimina comportamientos de seguridad.
- El modelo de origen esta etiquetado como "Uncensored": no se garantiza ningun filtro de contenido, lo que exige controles propios en cualquier despliegue publico.
- Licencia: aunque el repo del merge figura como Apache-2.0, la capa base MiniMax H3 esta sujeta a la MiniMax H3 Community License Agreement, con condiciones de territorio, uso y redistribucion. Hay que leerla antes de usarlo comercialmente.
- El repo es publico y no tiene aprobacion (not gated), por lo que la descarga no implica aceptacion automatica de la licencia.
- Riesgo de alucinacion y artefactos: no hay evaluaciones publicadas de calidad; los ajustes de muestreo son recomendaciones, no garantia de calidad en cada prompt.
- Dependencia de version: futuras releases de Tela que lean `_quantization_metadata` deberian permitir usar el archivo upstream original sin este repack.
- Sin informacion sobre sesgos, idiomas ni cobertura de prompts multilingues.
- Consumo de almacenamiento: 21,0 GB de repo y ~19,53 GiB para el safetensors principal, ademas del text encoder de 32B en NVFP4.
- La integridad se puede verificar con SHA-256: `52291b1a16c4afef87dffadf0c27b74013d89fb0ad231d36d6d15b22729e0880` para este archivo y `85a4573a861810bfb250b3cc38f492870b6a3b01048feaa02a85bc7c511b7ca1` para el upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CCmTim/Cobijada_H3_Hybrid_Uncensored_Tela_INT8
- Modelo base (merge y poda de Winnougan): https://huggingface.co/Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI
- Licencia MiniMax H3 Community License: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Ilustracion upstream H3 Hybrid: https://huggingface.co/Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI/resolve/main/H3_Hybrid.png
- Repositorio MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
