# jinzijie-bupt/deixis-pointer-multilingual

## Resumen

Deixis Pointer Multilingual es un modelo de vision-lenguaje especializado en localizacion visual (visual grounding) para robótica, publicado por el usuario jinzijie-bupt. Es un ajuste fino completo (full fine-tune) del modelo base Qwen3-VL-4B-Instruct, de arquitectura Qwen3-VL (transformer multimodal), con 4.437.815.808 parametros. Su tarea es concreta: dada una imagen RGB frontal de una escena de manipulacion robótica tipo LIBERO y una instruccion en ingles, chino, espanol o aleman, devuelve un punto (x, y) en coordenadas normalizadas 0-1000 que indica donde coger o donde colocar un objeto.

El modelo resuelve el problema de seguir instrucciones contrafactuales y multilingues en robótica: no ejecuta acciones directamente, sino que actua como "pointer" que localiza el objetivo, y una politica LIBERO separada (X-VLA, pi0.5 u otras) traduce ese punto en acciones del robot. Es relevante porque mejora sustancialmente la precision de localizacion en chino y aleman frente a la version anterior solo en ingles (hasta 24,6 y 24,0 puntos porcentuales en configuraciones concretas), lo que permite instrucciones multilingues en entornos simulados de pick-and-place.

El modelo se publica con licencia Apache 2.0, se distribuye en formato safetensors para Transformers y ocupa 8,9 GB en el repositorio del Hub. Fue creado en diciembre de 2026 y actualizado un dia despues; su articulo asociado es arXiv:2612.46275.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados en la model card; disponible safetensors a 16 bits y cuantizacion estandar de Transformers no documentada |
| Idiomas soportados | ingles (en), chino (zh), espanol (es), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct y aplica un ajuste fino completo de los 4,4 B parametros durante 3.659 pasos con AdamW (beta 0,9 y 0,95), tamano de lote 32, computo en bf16 con pesos maestros en fp32. El learning rate hace warmup durante 100 pasos hasta 1e-5 y sigue un schedule coseno hasta cero; el encoder de vision usa 0,2 veces ese learning rate. El procesador recibe una imagen de 512 x 512 antes del texto en un unico mensaje de usuario, y la inferencia usa decodificacion greedy con un limite de 24 tokens nuevos por rol.

El conjunto de entrenamiento contiene 572.157 consultas etiquetadas. El 82 % de la mezcla se asigna a ejemplos en ingles, incluidos ejemplos con negacion antes de reformular, y un 6 % a cada una de las traducciones automaticas a chino, espanol y aleman; cada traduccion conserva imagen, rol (pick o place) y punto. Las etiquetas de LIBERO se obtienen de centroides de mascaras del simulador, desplazadas sobre la mascara si es necesario. No se documentan etapas de RLHF ni DPO en la informacion disponible.

## Capacidades

- Localizacion visual de puntos para acciones de pick y place en escenas de manipulacion: devuelve un par de enteros (x, y) en la rejilla 0-1000, con x creciente a la derecha e y creciente hacia abajo.
- Comprension de instrucciones en cuatro idiomas (ingles, chino, espanol, aleman), con la pregunta de formato siempre en ingles y la instruccion en su idioma original.
- Manejo de instrucciones con negacion en ingles (se menciona explicitamente el entrenamiento con "negation before rewording").
- Salida conversacional en formato de texto para el pipeline image-text-to-text.
- Coordinacion con politicas robóticas LIBERO: el punto generado se pasa a una politica separada (X-VLA, pi0.5) que produce las acciones del robot.
- No es un modelo de accion robótica: no posee capacidades de tool calling, agentes ni ejecucion de acciones documentadas en la informacion disponible.
- El punto pair no describe angulo de agarre ni secuencia de movimiento (limitacion explicita del autor).

## Casos de uso

- Localizacion de objetivos en entornos roboticos simulados LIBERO: dada una imagen de camara y una instruccion en ingles, chino, espanol o aleman, el modelo devuelve el punto de pick sobre el objeto indicado, que se pasa a una politica LIBERO para ejecutar la accion.
- Automatizacion de pick-and-place con instrucciones multilingues: el modelo permite que un mismo pipeline roboticamente entienda ordenes en espanol o aleman (con traduccion automatica durante el entrenamiento) y localice el objeto, reduciendo la necesidad de entrenar por idioma.
- Evaluacion de politicas roboticas (X-VLA, pi0.5) con interfaces de localizacion: el pointer se fija como modulo de localizacion y se comparan politicas bajo distintos seeds y escenarios CF-Spatial, como en los experimentos reportados (600 episodios por idioma).
- Prototipado de interfaces de voz/vision en robotica: transcribir una orden hablada en un idioma soportado, traducirla, y usar el pointer para obtener coordenadas sobre la imagen antes de invocar una politica.
- Investigacion sobre grounding multilingue: el modelo sirve como base para estudiar como se comporta el grounding visual de un Qwen3-VL-4B frente a instrucciones traducidas y con negacion.
- Generacion de overlays de depuracion: con `--overlay points.png` en el script de ejemplo, se puede inspeccionar visualmente el punto predicho antes de pasarlo a la politica, util en validacion manual.
- Dataset y benchmarking: junto al dataset jinzijie-bupt/Deixis, permite reproducir las cifras de validacion CF-Spatial y las comparativas con X-VLA y pi0.5.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre los primeros fotogramas de 600 episodios de validacion CF-Spatial por idioma:

| Prueba | Precision pick | Notas |
|---|---:|---|
| Pick, ingles | 100,0 % | sobre 600 episodios |
| Pick, espanol | 100,0 % | sobre 600 episodios |
| Pick, chino | 93,3 % | sobre 600 episodios |
| Pick, aleman | 93,7 % | sobre 600 episodios |

Rendimiento en bucle cerrado con politicas robóticas (ambos seeds, y pool combinado):

| Test | Seed emparejado con policy seed 0 | Pooled |
|---|---:|---:|
| X-VLA, chino | 289/600 (48,2 %) | 567/1.200 (47,3 %) |
| X-VLA, aleman | 313/600 (52,2 %) | 606/1.200 (50,5 %) |
| pi0.5, chino | 356/600 (59,3 %) | 692/1.200 (57,7 %) |
| pi0.5, aleman | 364/600 (60,7 %) | 730/1.200 (60,8 %) |

Segun la model card, frente al pointer en ingles con negacion se obtienen ganancias de 24,6 y 17,3 puntos porcentuales en chino, y de 24,0 y 15,4 puntos en aleman, para X-VLA y pi0.5 respectivamente. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,4 B parametros en bf16, aproximadamente 9-10 GB de VRAM (pesos) mas el coste de activaciones y del encoder de vision; no hay cifras oficiales en la model card.
- GPU recomendadas: no disponibles; por tamano, una GPU de 24 GB como la RTX 4090 permite ejecutar el modelo a 16 bits con margen, y una A100/H100 de 40 u 80 GB permite mayor batch y throughput.
- Cabe en GPU consumer: si, en GPUs de 24 GB o superiores (RTX 4090, RTX 3090) a bf16; con cuantizacion de 8 bits el requisito baja a unos 5-6 GB, aunque la model card no documenta cuantizaciones especificas.
- Opciones de despliegue: Transformers con CUDA (el script oficial `scripts/point.py` instala `requirements/pointer.txt`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles. El ejemplo oficial usa decodificacion greedy con limite de 24 tokens nuevos, lo que indica respuestas muy cortas (un par de enteros) y, por tanto, baja carga de generacion, pero no se publican medidas.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la misma categoria (pointers de grounding robótico multilingues) mas alla de las referencias a X-VLA y pi0.5 como politicas consumidoras del punto, no como modelos equivalentes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis Pointer Multilingual | 4,4 B | no disponible | 93,3-100 % pick en 4 idiomas (CF-Spatial) | Apache 2.0 | Hugging Face, Transformers |
| Base: Qwen3-VL-4B-Instruct | 4,4 B | no disponible en esta ficha | no evaluado como pointer | no disponible en esta ficha | Hugging Face |
| X-VLA (politica) | no disponible | no disponible | 47,3-52,2 % pooled en chino/aleman | no disponible | no disponible |
| pi0.5 (politica) | no disponible | no disponible | 57,7-60,8 % pooled en chino/aleman | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluacion usa traducciones de plantilla; segun el autor, unas pocas instrucciones concentran gran parte de la ganancia, por lo que la generalizacion a instrucciones libres en chino, espanol o aleman no esta garantizada.
- La precision puede caer con nombres de productos de supermercado en ingles (limitacion explicita).
- Los experimentos se realizan sobre escenas simuladas de pick-and-place LIBERO; no se ha validado en robots fisicos segun la informacion disponible.
- El punto devuelto no describe angulo de agarre ni secuencia de movimiento; es solo un par (x, y).
- Requiere preprocesado especifico: rotar la imagen cruda del simulador 180 grados en LIBERO y mantener la pregunta en ingles con la instruccion en su idioma original.
- Riesgo de alucinacion de coordenadas en imagenes fuera de distribucion no cuantificado; el autor recomienda inspeccionar el overlay antes de pasar el punto a una politica.
- Sesgos no documentados en la model card; el entrenamiento esta desbalanceado (82 % ingles, 6 % por cada otro idioma), lo que puede penalizar la cobertura en chino, espanol y aleman.
- Licencia Apache 2.0: permite uso comercial, pero los assets del simulador y las demostraciones roboticas originales se distribuyen por separado y pueden tener sus propias condiciones.
- El modelo es un componente de un sistema mayor (pointer + politica); no ejecuta acciones roboticas por si mismo.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio GitHub: https://github.com/jinzijie-bupt/Deixis
- Articulo: https://arxiv.org/abs/2612.46275
- Imagen de ejemplo del script: https://github.com/jinzijie-bupt/Deixis/blob/main/docs/static/images/ramekin.webp
