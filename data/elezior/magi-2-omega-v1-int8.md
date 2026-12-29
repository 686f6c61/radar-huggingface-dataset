# ELEZIOR/MAGI-2-Omega-V1-INT8

## Resumen

MAGI-2 Omega V1 (INT8) es una distribucion no oficial del modelo audiovisual MAGI-2 de sand-ai, empaquetada como programa de inferencia distribuida para cuatro unidades NVIDIA DGX Spark. El objetivo es ejecutar el modelo completo de 482.000 millones de parametros en local (sin nube) repartiendo los expertos entre cuatro nodos, de modo que ningun Spark necesite alojar el modelo entero. El autor, ELEZIOR, no esta vinculado a los creadores de MAGI-2.

Tecnicamente, el repositorio no contiene los pesos en si (486 GB), sino el codigo de orquestacion y un script `get_files.py` que descarga desde sus paginas originales los pesos INT8 de `mesmertech/MAGI-2-INT8-ConvRot` y las capas 0, 1, 38 y 39 en BF16 de `sand-ai/MAGI-2`. El modelo combina generacion de video y audio a partir de texto o de una imagen inicial, con una ventana de contexto no especificada y sin datos de idiomas publicados.

Su relevancia practica es acotada pero concreta: demuestra que un modelo audiovisual MoE de casi medio billon de parametros puede correr en hardware de escritorio distribuido con cuantizacion INT8 a nivel de pesos y computo en BF16, con dos modos de muestreo (Quality de 16 pasos y Fast de 10 pasos con metodo de segundo orden) que producen videos de 5 segundos a 540p y 25 fps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma completa; el modelo base MAGI-2 emplea MoE con expertos, capas de atencion y decodificadores separados de texto y VAE |
| Parametros totales | 482B (segun la model card del autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 en los pesos (0,7-0,8 % de desviacion en expertos frente a BF16), con capas 0, 1, 38 y 39 en BF16 y todos los calculos en BF16 |
| Idiomas soportados | No disponibles (menciona lectura de texto mediante Qwen3.5-27B, sin lista de idiomas) |
| Licencia | MAGI Model Community License Agreement (magi-model-community-license), uso solo no comercial |
| Formato de pesos | Pesos INT8 y safetensors/BF16 descargados por separado por `get_files.py`; el repositorio en si no contiene pesos (0.0 GB) |

## Arquitectura y entrenamiento

El modelo base MAGI-2 es un sistema de generacion audiovisual multimodal con modulo de lectura de texto (Qwen3.5-27B), decodificadores turbo (MAGI-2 TurboVAED) y dos VAE de audio y video (EAR VAE y Wan2.2 VAE). La modificacion Omega V1 introduce dos modos de inferencia: Quality, con los 16 pasos originales de los creadores, y Fast, con 10 pasos mediante un metodo de segundo orden, ademas del modo `int8` puro sin capas BF16 adicionales. No se detalla la composicion del dataset de entrenamiento ni si hubo etapas de RLHF o DPO.

La innovacion tecnica principal es la distribucion en anillo sobre cuatro DGX Spark: cada nodo guarda un cuarto de los expertos (117 GB) mas una parte compartida, mantiene 40 GB en memoria y lee el resto desde SSD mientras la GPU trabaja. Los nodos intercambian datos directamente por cables de 200 Gb/s sin switch. El autor reporta que, en una prueba con un modelo pequeno, el reparto entre cuatro nodos produjo el mismo resultado que sin reparto, y que los errores medidos frente a los pesos BF16 oficiales son de 0,7-0,8 % en expertos y 0,9-1,75 % en el resto (por lo que las dos primeras y las dos ultimas capas se mantienen en BF16).

## Capacidades

- Generacion de video a partir de texto (text-to-video) con salida de 5 segundos a 540p y 25 fps, con audio sincronizado.
- Generacion de video a partir de una imagen inicial (image-to-video) con `--image`, probado a 12,5 fps.
- Generacion de audio conjunta al video.
- Dos modos de muestreo: Quality (16 pasos) y Fast (10 pasos, segundo orden).
- Control de aspecto (`--aspect 16:9` listado como opcion, aunque solo probado en 9:16) y de fps (`--fps 12.5`).
- Inferencia distribuida en anillo entre cuatro nodos sin necesidad de switch.
- Integracion con planificacion de recursos: `busy_ports` y `busy_programs` para ceder los Spark a otros trabajos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Generacion de clips audiovisuales cortos para prototipado creativo: sirve para producir videos de 5 segundos con sonido a partir de un caption detallado, si se dispone de los cuatro DGX Spark en anillo.
- Probar variantes de prompt y semilla en local sin enviar texto a servicios externos, ya que el programa no transmite el prompt a terceros.
- Investigacion sobre cuantizacion INT8 de modelos MoE de gran escala: el repositorio documenta la desviacion medida por tipo de capa (0,7-0,8 % en expertos, 11-12 % en 4 bits) como referencia reproducible.
- Estudio de inferencia distribuida en anillo sobre interconexion de 200 Gb/s: util para evaluar el diseno de pipelines de expertos sharded sin switch.
- Generacion de imagen a video para animar una primera imagen fija (`--image`) en tareas de storyboard o animatic a 12,5 fps.
- Evaluacion de metodos de muestreo de segundo orden (modo Fast) frente a los pasos originales (modo Quality) comparando ambos con el mismo caption y semilla.
- Integracion en flujos compartidos de investigacion donde la GPU se cede a ComfyUI u otros programas mediante `busy_ports` y `busy_programs`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta medidas operativas propias:

| Medicion | Valor |
|---|---|
| Tiempo por paso (540p, 25 fps, 4 DGX Spark) | 50 a 56 s |
| Tiempo por paso a 12,5 fps | Aproximadamente 24 s |
| Tiempo total, modo Quality (16 pasos, 5 s de video) | Aproximadamente 15 min |
| Tiempo total, modo Fast (10 pasos, 5 s de video) | Aproximadamente 10 min |
| Memoria GPU usada a 25 fps | Aproximadamente 83 GB por Spark |
| Desviacion INT8 en expertos frente a BF16 | 0,7-0,8 % |
| Desviacion INT8 en atencion (capas intermedias) | 0,9 % |
| Desviacion INT8 en primera capa | 1,75 % (se usa BF16) |
| Desviacion comparativa en 4 bits | 11-12 % en expertos, 12 % en atencion, 24 % en primera capa |

## Requisitos de hardware

- 4x NVIDIA DGX Spark conectados en anillo (1-2-3-4-1) con 4 cables de 200 Gb/s; no hace falta switch.
- Aproximadamente 147 GB de disco libre por Spark y 60 GB adicionales en el primero.
- Cerca del total de memoria de cada Spark durante la ejecucion, con unos 83 GB en el lado GPU a 25 fps; se recomienda cerrar otros modelos antes.
- Python 3.12 en cada Spark y `build-essential` + `python3-dev` + `python3-venv` para compilar los kernels una vez con Triton.
- Acceso SSH sin contraseña desde el primer Spark a los otros tres.
- No cabe en GPU de consumo: ni el modelo completo (482B) ni la cuarta parte de expertos (117 GB) son viables en RTX 4090, A100 80 GB o H100 con este diseno.
- Opciones de despliegue: programa propio (`omega.py`) con orquestacion por SSH y anillo; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: un paso tarda 50-56 s a 25 fps y unos 24 s a 12,5 fps; un video de 5 s tarda unos 15 min en Quality y unos 10 min en Fast, incluyendo aproximadamente un minuto de carga de modelo y lectura de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 Omega V1 (INT8) | 482B (INT8 en pesos) | No disponible | Sin benchmarks; 15 min/video en Quality | MAGI Model Community License (no comercial) | Repo de programa, pesos por descarga separada |
| sand-ai/MAGI-2 (modelo base original) | 482B | No disponible | No disponible en la informacion | MAGI Model Community License (no comercial) | Hugging Face |
| mesmertech/MAGI-2-INT8-ConvRot | No disponible | No disponible | No disponible | No disponible | Hugging Face (fuente de los pesos INT8) |
| Alternativas de la misma categoria (text-to-video de cientos de B) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion consultada |

## Limitaciones y advertencias

- Es una modificacion no oficial: el autor declara que Omega no esta hecho ni aprobado por los creadores de MAGI-2.
- Licencia no comercial: la MAGI Model Community License permite solo uso no comercial; las categorias con fines de lucro estan excluidas.
- El repositorio no contiene los pesos (0.0 GB); requiere ejecutar `get_files.py` y depende de que las paginas de origen sigan disponibles en las versiones fijadas.
- Alcance probado limitado: solo videos de 5 segundos en 540p y 9:16, desde caption a 12,5 y 25 fps, desde texto a 25 fps y desde imagen a 12,5 fps. No se han probado 16:9, 1:1, 10 segundos o mas, 720p, ni imagenes o videos de referencia.
- 25 fps es el maximo que produce el modelo.
- Probado en un unico conjunto de cuatro Spark; otras configuraciones pueden requerir cambiar `port_cards` en `ring.json`.
- Consumo de memoria casi total por Spark durante la ejecucion; puede requerir cesion de recursos a otros trabajos.
- MAGI-2 se entreno con captions largos y estructurados; captions poor o cortos pueden degradar la calidad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados no documentados, aunque el modulo de texto es Qwen3.5-27B.
- Los resultados de calidad Fast frente a Quality son cualitativos ("no vimos perdida") y no han sido validados con metricas objetivas.

## Enlaces

- Repositorio principal: https://huggingface.co/ELEZIOR/MAGI-2-Omega-V1-INT8
- Modelo base original: https://huggingface.co/sand-ai/MAGI-2
- Pesos INT8: https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot
- Ejemplo de caption estructurado: https://huggingface.co/ELEZIOR/MAGI-2-Omega-V1-INT8/blob/main/app/code/assets/sample_enhanced_t2v.json
- Licencia y avisos: `LICENSE` y `NOTICE` dentro del repositorio
- Ejemplos de video (Quality y Fast): `examples/courier-quality.mp4` y `examples/courier-fast.mp4` en el repositorio
