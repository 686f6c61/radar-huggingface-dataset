# kimjjang869/pickshot-scene-pack

## Resumen

PickShot Scene Pack es un paquete de pesos en formato MLX cuantizados a 4 bits, derivado del modelo multimodal Xiaomi-Lens-0, que a su vez se construye sobre Qwen3.5-4B. Lo publica el usuario kimjjang869 como componente opcional de la aplicacion macOS PickShot, orientada al etiquetado de escenas fotograficas en local (on-device). El modelo resuelve la tarea de image-text-to-text: recibe una imagen y un prompt y devuelve una respuesta textual, sin capacidad de generar mascaras de pixeles.

La relevancia practica es acotada: no se trata de un modelo de proposito general, sino de un artefacto de distribucion para una app concreta. Su interes tecnico esta en mostrar el flujo de conversion a MLX con cuantizacion 4-bit de un modelo vision-lenguaje de unos 4.500 millones de parametros, pensado para ejecutarse en hardware Apple Silicon sin depender de la nube. El repo ocupa 3,1 GB y no registra descargas ni likes en el momento de la consulta.

Al haber eliminado el decodificador de mascaras de pixeles, el modelo solo produce texto: sirve para describir, clasificar o etiquetar imagenes, pero no para segmentacion. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (derivado de Xiaomi-Lens-0, basado en Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.538.646.016 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (pesos MLX); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 3,1 GB |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento. Se sabe que el modelo base, Xiaomi-Lens-0, es un modelo image-text-to-text de Xiaomi Research construido sobre Qwen3.5-4B, y que PickShot Scene Pack es una conversion de ese modelo a MLX con cuantizacion de pesos a 4 bits. Las modificaciones declaradas son tres: la conversion a MLX 4-bit, la eliminacion de los pesos del decodificador de mascaras de pixeles (dejando solo respuestas de texto) y el aplanado del fichero `preprocessor_config.json` para compatibilidad con mlx-swift-lm.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia conversion a MLX para inferencia en Apple Silicon.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text): descripcion de contenido visual y respuesta a prompts sobre la imagen.
- Etiquetado de escenas: el caso de uso declarado por la app PickShot es el scene tagging, es decir, asignar etiquetas o categorias a fotografias.
- Conversacion multimodal: la tag `conversational` sugiere soporte de dialogos multi-turno con imagenes, aunque no se detalla su alcance.
- Inferencia en local sobre Apple Silicon gracias al formato MLX y la cuantizacion 4-bit.
- Sin generacion de mascaras de pixeles: el decodificador correspondiente fue eliminado, por lo que no hay salida de segmentacion.
- Soporte de tool calling, agentes, razonamiento multi-step, vision avanzada o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Etiquetado automatico de fotos en la app PickShot: el modelo recibe cada imagen y devuelve etiquetas de escena que la aplicacion usa para organizar la biblioteca fotografica; es su proposito declarado.
- Descripcion de imagenes para accesibilidad: generar texto alternativo breve de fotografias en local, sin enviar contenido a servidores externos.
- Clasificacion de contenido visual en escritorio: filtrar o agrupar lotes de imagenes por tematica dentro de un flujo de trabajo en macOS.
- Preprocesado de datasets de vision: anotar imagenes con descripciones textuales para construir conjuntos de datos de entrenamiento o evaluacion.
- Busqueda semantica sobre fotos: generar descripciones que se indexen y permitan busquedas por lenguaje natural sobre una biblioteca local.
- Prototipado rapido en Apple Silicon: usar el formato MLX para experimentar con un modelo vision-lenguaje de 4B en un Mac sin GPU dedicada, integrandolo via mlx-swift-lm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 3,1 GB en cuantizacion 4-bit; la inferencia requiere ademas memoria para el procesador de imagenes y el contexto, por lo que conviene reservar un margen por encima de los 3,1 GB (estimacion, no dato oficial).
- GPU recomendadas: no disponible; el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4), no para GPU NVIDIA.
- Cabe en hardware consumer Apple: si, al estar cuantizado a 4 bits y disenado para ejecucion on-device en macOS.
- Opciones de despliegue: libreria MLX y mlx-swift-lm (integracion en apps macOS); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PickShot Scene Pack | 4.538.646.016 | no disponible | MLX 4-bit | Apache-2.0 | Solo texto; decodificador de mascaras eliminado |
| Xiaomi-Lens-0 (base) | no disponible | no disponible | safetensors (original) | Apache-2.0 | Incluye decodificador de mascaras de pixeles |
| Qwen3.5-4B (origen) | ~4B | no disponible | safetensors | no disponible en esta ficha | Modelo de lenguaje base del que deriva |

No se dispone de datos de rendimiento comparativos entre estas variantes.

## Limitaciones y advertencias

- No genera mascaras de pixeles: el decodificador correspondiente fue eliminado, asi que no sirve para segmentacion.
- Es un artefacto especifico de una aplicacion (PickShot para macOS); su uso fuera de ese contexto no esta documentado ni validado.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de las respuestas; se desconoce su comportamiento fuera del etiquetado de escenas.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- La cuantizacion 4-bit puede degradar la calidad respecto al modelo base original; no se documenta la perdida.
- Dependencia de la libreria MLX y del ecosistema Apple Silicon: no es portable a GPU NVIDIA sin reconversion.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado ni respaldado por Xiaomi ni por Qwen; conviene revisar las condiciones del modelo base.
- Repo sin descargas ni likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/kimjjang869/pickshot-scene-pack
- Modelo base Xiaomi-Lens-0: https://huggingface.co/xiaomi-research/Xiaomi-Lens-0
- Modelo de origen Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
