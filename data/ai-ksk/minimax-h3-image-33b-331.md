# AI-KSK/minimax-h3-image-33b-331

## Resumen

AI-KSK/minimax-h3-image-33b-331 es un repositorio de flujos de trabajo (workflows) para ComfyUI, publicado por el usuario AI-KSK dentro de su serie "Episode 331". No contiene pesos de modelo: su tamano de repositorio es de 0.0 GB y los ficheros incluidos son grafos JSON y notas. Los grafos estan construidos para MiniMax H3, un modelo de generacion de imagen/video de terceros que el autor del repositorio no ha entrenado ni redistribuye. El nombre "33b" apunta a los 33.000 millones de parametros que se atribuyen al modelo objetivo.

El contenido util del repositorio son tres grafos ComfyUI (un total de 102 nodos) orientados a tres tareas: generacion texto-a-imagen en 6 pasos, edicion con 16 imagenes de referencia y edicion con una sola imagen. El grafo principal incluye repintado con mascara y carga selectiva de pesos (HIGH/LOW) mediante `CLIPLoader`, `LoadImage`, `ResizeImageMaskNode` y nodos de conmutacion (`ComfySwitchNode`).

Su relevancia es documental: fija configuraciones concretas y reproduce las elecciones de parametros empleadas en una ejecucion real, lo que resulta util para quien ya disponga de los pesos de MiniMax H3. No es un artefacto autosuficiente: sin los ficheros de pesos referenciados, los grafos no se pueden ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. El repositorio no documenta la arquitectura del modelo objetivo; los grafos emplean cargadores de CLIP (`CLIPLoader`), un VAE en fp16 y modelos de lenguaje Qwen como codificador, lo que sugiere un pipeline difusion con encoder de texto, sin confirmacion |
| Parametros totales | 33B segun el identificador del modelo objetivo (MiniMax H3 Image 33B); no disponible para el repositorio, que no contiene pesos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Denominaciones de fichero referenciadas: `int8_convrot` (pesos de imagen y de encoder VL), `fp16` (VAE), `w4a8_gptq` (Qwen 3.5 9B) y version "pruned" del modelo de imagen |
| Idiomas soportados | Ingles (en) y chino (zh) segun las etiquetas de la model card |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas). Los pesos referenciados son distribuciones de terceros bajo sus propias condiciones |
| Formato de pesos | No se adjuntan pesos. Los grafos referencian ficheros `.safetensors`: `minimax_h3_image_pruned_int8_convrot.safetensors`, `minimax_h3_image_vae_fp16.safetensors`, `qwen3.5_9b_w4a8_gptq.safetensors`, `qwen3vl_32b_minimax_h3_int8_convrot.safetensors` |

## Arquitectura y entrenamiento

El repositorio no aporta informacion sobre la arquitectura interna del modelo objetivo ni sobre su entrenamiento: no detalla numero de tokens, composicion del corpus, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica evidencia estructural procede de los nodos de ComfyUI empleados: cuatro `CLIPLoader` y el uso de ficheros Qwen 3.5 9B y Qwen3-VL 32B como codificadores, compatibles con un pipeline de difusion condicionada por texto e imagen.

La contribucion tecnica verificable es la orquestacion. Los tres grafos se conservan tal como se exportaron, sin reconstruccion posterior, e incluyen los parametros que el autor aplico realmente, incluso los ajustes poco habituales. El grafo `01_h3_image_6step_t2i.json` consta de 6 nodos y plantea una ruta de generacion texto-a-imagen en 6 pasos; los grafos `02_h3_image_16ref_edit.json` y `03_h3_image_single_edit.json` tienen 48 nodos cada uno y cubren edicion con multiples referencias (hasta 16 imagenes de entrada) y con una sola imagen respectivamente. La composicion agregada incluye `LoadImage` (32), `MarkdownNote` (15), `PrimitiveStringMultiline` (6), `ComfySwitchNode` (6), `CLIPLoader` (4) y `ResizeImageMaskNode` (4). El repintado con mascara figura como caracteristica principal.

## Capacidades

- Generacion de imagen a partir de texto, mediante una ruta de 6 pasos (`01_h3_image_6step_t2i.json`).
- Edicion de imagen a partir de una unica imagen de referencia.
- Edicion con hasta 16 imagenes de referencia simultaneas mediante el grafo dedicado.
- Repintado enmascarado (masked repaint) sobre regiones seleccionadas de la imagen.
- Salida en PNG, con nodos intermedios de vista previa que permiten inspeccionar el resultado antes de completar un render largo.
- Reejecucion por etapas: los grafos estan encadenados y permiten repetir solo la fase fallida.
- Conmutacion condicional de ramas del grafo (`ComfySwitchNode`) y carga diferenciada de pesos HIGH/LOW.
- Procesado previo de la imagen de entrada: redimensionado y generacion de mascaras (`ResizeImageMaskNode`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento. Las etiquetas think no aparecen mencionadas.

## Casos de uso

- Edicion fotografica local sobre una sola imagen: el grafo `03_h3_image_single_edit.json` recibe una imagen de entrada, aplica redimensionado y devuelve un PNG editado. Adecuado para retoque rapido en escritorio con ComfyUI.
- Composicion con multiples referencias: el grafo `02_h3_image_16ref_edit.json` admite hasta 16 imagenes, util para mantener coherencia de personaje, producto o estilo entre varias referencias antes de generar la salida.
- Generacion rapida de imagenes de concepto: la ruta texto-a-imagen en 6 pasos rebaja el coste frente a muestreos largos, apropiada para explorar variantes y descartar ideas antes de un render definitivo.
- Repintado de regiones concretas: con repintado enmascarado se pueden corregir caras, manos o fondos sin regenerar la totalidad de la imagen, porque la mascara restringe la zona modificada.
- Reproduccion de resultados: el autor indica fijar la semilla y que los tres PNG de portada son fotogramas de la ejecucion registrada, de modo que el repositorio sirve como referencia reproducible cuando se dispone de los mismos pesos y version de ComfyUI.
- Depuracion de pipelines en produccion: al encadenar los grafos y dejar visibles los nodos de vista previa, se puede localizar la etapa que falla y relanzar solo esa fase, evitando el coste de repetir el render completo.
- Reaprovechamiento en plataformas gestionadas: los enlaces a RunningHub permiten ejecutar los mismos grafos sin montar un entorno local, util para pruebas puntuales desde navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor senala explicitamente que no publica mediciones de tiempo de reloj: el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, y cualquier cifra sin esos parametros seria inutil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se publican cifras. El repositorio referencia un modelo de imagen de 33B en `int8` podado, un VAE en `fp16`, un Qwen 3.5 9B en `w4a8_gptq` y un Qwen3-VL 32B en `int8`, pero no indica si se cargan simultaneamente ni si se usa descarga a CPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos de VRAM que permitan determinarlo.
- Opciones de despliegue: ComfyUI (build reciente) como entorno principal, con nodos ComfyMath / JSON extract como dependencias. Los grafos tambien estan publicados en RunningHub como copias ejecutables en la nube. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a modelos comparables en la misma categoria, ni datos de rendimiento que permitan comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/minimax-h3-image-33b-331 | No aplica (repositorio de grafos sin pesos) | No disponible | No disponible | Apache-2.0 (solo grafos y notas) | Hugging Face, espejo en ModelScope, RunningHub |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin los ficheros `.safetensors` referenciados los grafos no se pueden ejecutar. El tamano del repositorio es de 0.0 GB.
- Los nodos resuelven los pesos por nombre de fichero exacto. Renombrar los ficheros o ubicarlos en otra subcarpeta provoca fallos de carga, silenciosos o visibles segun el nodo. Es la causa mas frecuente de error segun el autor.
- La reproduccion depende de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- En los pares HIGH/LOW, los dos miembros deben cargarse de forma emparejada; no se especifica el procedimiento de verificacion.
- Indicaciones de uso: ejecutar una sola pasada e inspeccionar los nodos de vista previa antes de lanzar un render largo; relanzar solo la etapa fallida.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado ni detallado en la informacion disponible.
- Limitaciones de contexto o idioma: la model card declara ingles y chino; no hay datos sobre longitud de contexto ni cobertura de otros idiomas.
- Restricciones de licencia: el contenido del repositorio (grafos y notas) esta bajo Apache-2.0, pero los pesos referenciados son distribuciones de terceros con sus propias condiciones, que hay que verificar antes de cualquier uso comercial.
- El repositorio afirma no haber entrenado los modelos ni redistribuir sus pesos; no formulacion de autoria sobre ellos.
- Los enlaces a la plataforma 88API incluyen un enlace de afiliado con comision, declarado en la propia model card.
- No se publican benchmarks ni mediciones de tiempo de ejecucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-image-33b-331
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-image-33b-331
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1JaWm6FEiC/
- Tutorial en YouTube: https://www.youtube.com/watch?v=xz45b-opMHU
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2120808831056293890?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2120808834377023490?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2120808839725920258?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Plataforma 88API (enlace de afiliado declarado en la model card): https://88api.ai/sign-up?aff=usx3
