# endefur/Muse-Glimmer-1.5-30B-Unbound-NVFP4-Vision-capy-flash

## Resumen
Muse-Glimmer-1.5-30B-Unbound-NVFP4-Vision-capy-flash es una conversion de terceros del modelo multimodal Muse-Glimmer 1.5 30B Unbound, publicada por el usuario endefur y empaquetada para el runtime capy-flash en formato NInfer v3. Se trata de un artefacto de 21,41 GB que combina los pesos de texto cuantizados en NVFP4 (procedentes de la release Basalt del autor original), el asistente DFlash2 y una torre de vision en BF16 anadida sin cuantizar.

El modelo resuelve la necesidad de ejecutar un modelo multimodal de 30B en dos GPU Blackwell de 16 GB, usando cuantizacion de 4 bits por defecto (NVFP4) y decodificacion especulativa con el asistente DFlash2. La ventana de contexto es de 786.432 tokens, lo que lo hace adecuado para tareas de imagen-texto con contexto muy largo.

Es relevante ahora porque muestra el ecosistema de runtimes especializados (capy-flash) y recetas de cuantizacion NVFP4 aplicadas a modelos multimodales, aunque el autor advierte explicitamente de que no se han realizado evaluaciones de calidad, benchmarks ni pruebas de inferencia en escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer 1.5 30B; texto + torre de vision) |
| Parametros totales | 30B (segun nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 786.432 tokens |
| Tipos de cuantizacion | NVFP4 para el modelo de texto; torre de vision en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 para capy-flash (arquivo `.ninfer`), no GGUF ni Transformers |

## Arquitectura y entrenamiento
No se dispone de detalles de arquitectura interna del modelo base en la informacion proporcionada. El artefacto es un empaquetado que reutiliza la receta `muse_glimmer_nvfp4` de capy-flash para el texto y anade la torre de vision BF16 de Meta mediante `tools/capy_flash/add_vision.py` en capy-flash v0.20.0. El asistente DFlash2 se incluye para decodificacion especulativa.

No se realizo cuantizacion nueva, fine-tuning ni fusion de modelos: el texto es un reempaquetado de los pesos NVFP4 existentes de la release Basalt y la torre de vision es la del modelo base, sin modificar. El tokenizador, la plantilla de chat y la configuracion de generacion de Unbound se incrustan sin cambios. No se indica el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Entrada multimodal imagen-texto mediante torre de vision BF16.
- Contexto de 786.432 tokens para conversaciones o documentos muy largos.
- Decodificacion especulativa con asistente DFlash2.
- No se indica soporte de tool calling, function calling ni agentes.
- No se indica soporte multilingue ni modo de razonamiento o thinking.
- No se soporta video (segun la model card).

## Casos de uso
- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 786.432 tokens de contexto, lo que permite incluir transcripciones, informes y capturas en una misma sesion sin truncar.
- Extraccion de informacion de capturas y diagramas: la torre de vision BF16 permite describir o transcribir imagenes tecnicas, aunque el autor advierte de que la comprension de imagenes no se ha probado.
- Despliegue en laboratorio sobre dos GPU Blackwell de 16 GB: el perfil `muse-glimmer` de capy-flash esta disenado para ese hardware, lo que facilita pruebas de inferencia local con un artefacto unico.
- Prototipado de asistentes imagen-texto con contexto largo: util para evaluar arquitecturas multimodales antes de pasar a un servidor de produccion.
- Investigacion sobre cuantizacion NVFP4: sirve como referencia de como capy-flash convierte y anade componentes de vision a un modelo cuantizado.
- Integracion en pipelines internos de capy-flash: el comando de servicio permite separar la codificacion de imagenes en una segunda GPU (`--vision-device 1`), util para balancear carga.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se realizaron evaluaciones de KLD, perplejidad, calidad de generacion ni rendimiento, y que la inferencia en escritorio y la comprension de imagenes no se han probado. Las unicas verificaciones son de integridad de conversion: 709 parametros logicos verificados sin discrepancias, 1.261 objetos con SHA-256 verificado y 809 tensores de vision comparados byte a byte con el modelo base de Meta.

## Requisitos de hardware
- VRAM estimada: el artefacto ocupa 21,41 GB en disco; el autor indica que el perfil objetivo son dos GPU Blackwell de 16 GB, con la torre de vision ubicada en la segunda GPU.
- GPU recomendadas: dos GPU Blackwell de 16 GB (unico objetivo soportado indicado).
- No se indica compatibilidad con GPU consumer de otra familia ni con A100, H100 o RTX 4090.
- Opciones de despliegue: runtime capy-flash v0.20.0 o superior mediante `serve-muse-glimmer.sh`; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser GGUF ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-NVFP4-Vision-capy-flash (este) | 30B | 786.432 | NInfer v3 (capy-flash) | Apache-2.0 | Hugging Face |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt | 30B | no disponible | NVFP4 (Basalt) | no disponible | Hugging Face |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B | no disponible | no disponible | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | BF16 | no disponible | Hugging Face |

## Limitaciones y advertencias
- No se han realizado evaluaciones de calidad, benchmarks, KLD ni perplejidad para este artefacto.
- La inferencia en escritorio y la comprension de imagenes no han sido probadas por el autor.
- No es un GGUF, checkpoint de Transformers, archivo Basalt ni NInfer-all v4; requiere capy-flash v0.20.0 o superior.
- No soporta video.
- La torre de vision esta en BF16 sin cuantizar, lo que incrementa el uso de memoria frente a la variante solo texto.
- Licencia Apache-2.0: al redistribuir deben conservarse LICENSE y NOTICE.
- Es un empaquetado independiente, no una release oficial de nokeep labs, Meta ni capy-flash.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El modelo base puede presentar sesgos y alucinaciones; consulte la model card original para advertencias y guia de muestreo.

## Enlaces
- Hugging Face: https://huggingface.co/endefur/Muse-Glimmer-1.5-30B-Unbound-NVFP4-Vision-capy-flash
- Modelo base Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Release Basalt NVFP4: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
