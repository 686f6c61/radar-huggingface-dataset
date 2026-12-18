# fritskarl/Swift-Qwen4-35B-A3B-NVFP4-MXFP8-Q8-basalt

## Resumen

Swift-Qwen4-35B-A3B-NVFP4-MXFP8-Q8-basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B (arquitectura MoE de 35 000 millones de parametros totales, segun la nomenclatura del identificador) preparado por el usuario fritskarl para el motor de inferencia Basalt. El paquete combina los expertos enrutados en NVFP4 tal como los cuantizo NVIDIA, los pesos de atencion del fine-tune Swift de UkisAI (que reduce la longitud del razonamiento antes de responder) y un borrador especulativo DFlash2 de RadixArk, todo en un unico fichero `.basalt` de 34,5 GB.

Su relevancia radica en que demuestra una via practica para ejecutar un MoE de 35B en una GPU de consumo de 16 GB (RTX 5060 Ti) manteniendo los expertos en NVFP4 y las proyecciones densas en bloques Q8_0, con una reduccion del 24 % en tokens de pensamiento por peticion respecto al paquete estandar de Basalt y sin perdida medible de calidad en las pruebas del autor. El modelo base es multimodal (pipeline `image-text-to-text`) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con capas de atencion lineal y atencion completa; 40 capas x 256 expertos enrutados |
| Parametros totales | 35B (segun identificador del modelo; no se detalla el desglose exacto) |
| Parametros activos | 3B (segun identificador "A3B") |
| Longitud de contexto | no disponible (las pruebas del autor usan hasta 64K tokens de prompt) |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones densas Q8_0 (bloques de 32 valores); cabeza de salida int8; hiperconexiones FP8; tabla n-gram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`, 34,5 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, que incluye tanto matrices de atencion completa como de atencion lineal (130 matrices en total segun la model card). Este paquete no reentrena el modelo: es una conversion de pesos que fusiona componentes de cinco repositorios. Los expertos enrutados se conservan byte a byte en NVFP4 tal como los cuantizo NVIDIA; las 130 matrices de atencion y atencion lineal provienen del fine-tune Swift de UkisAI, cuyo objetivo es reducir el razonamiento previo a la respuesta en el nivel `xhigh`; y se adjunta el borrador especulativo DFlash2 de RadixArk para decodificacion especulativa.

La decision tecnica clave del empaquetado es usar bloques Q8_0 (una escala por cada 32 valores) en lugar de filas int8 (una escala por fila) para las proyecciones densas. Segun el autor, los pesos Swift llegan en MXFP8, que tambien usa una escala por cada 32 valores, de modo que recuantizar a int8 por filas introduce un 1,8 % de error mediano por matriz (cerca del 60 % del cambio total que Swift aplica respecto a NVIDIA), frente al 0,65 % de los bloques Q8_0. La conversion se realizo con `tools/convert/convert.py` de Basalt (commit `8d3b9c4b4`) a partir del checkpoint de mxfp0 en la revision `0dc466320`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort`, probado en `xhigh`), con etiquetas think.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Reduccion del razonamiento: el fine-tune Swift produce respuestas con un 24 % menos de tokens de pensamiento por peticion respecto al paquete estandar de Basalt (media geometrica sobre 20 prompts de IFBench).
- Seguimiento de instrucciones evaluado con el verificador de IFBench (8/20 estricto en la prueba del autor, dentro del ruido estadistico de 20 prompts).
- Decodificacion especulativa mediante el borrador DFlash2 adjunto al paquete.
- Control de comportamiento (steering) mediante ficheros GLP sobre capas 10-20: con el fichero de direccion de rechazo de msuiche se eliminan los rechazos en prompts limite (0/12 frente a 3/12 sin el fichero) sin afectar a capacidades (12/12).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento en GPU de consumo: ejecutar un MoE de 35B con 3B activos en una RTX 5060 Ti de 16 GB gracias a expertos NVFP4 y proyecciones Q8_0, con un fichero unico de 34,5 GB y cache de expertos en disco (`--expert-cache 6930`).
- Asistentes con razonamiento acotado: el fine-tune Swift reduce la longitud de pensamiento en un 24 % con calidad equivalente en las pruebas del autor, lo que abarata tareas donde el coste de tokens de razonamiento domina (clasificacion, extraccion, respuestas a preguntas de formato estricto).
- Procesamiento de prompts largos en local: el modelo lee prompts de 64K a 8 024 tok/s en la configuracion del autor, adecuado para analisis de documentos extensos o codigo de repositorios en una sola maquina.
- Control de rechazos en entornos de investigacion: el soporte de steering con ficheros GLP permite ajustar la tasa de rechazo en prompts limite (de 3/12 a 0/12 en la prueba) sin degradar capacidades, util en estudios de seguridad y alineacion.
- Pipelines de vision-lenguaje: al ser un modelo `image-text-to-text`, puede usarse para descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados en local.
- Despliegue con decodificacion especulativa: el borrador DFlash2 incluido acelera la generacion en entornos Basalt, interesante para aplicaciones interactivas en hardware modesto.
- Experimentacion con cuantizacion hibrida: como referencia reproducible (script de conversion y hashes publicados) para construir paquetes NVFP4 + Q8_0 de otros MoE.

## Benchmarks y rendimiento

Las mediciones del autor se realizaron en un HP Z840 (2x Xeon E5-2667 v4, 128 GB DDR4, RTX 5060 Ti 16 GB a 180 W), con Basalt `main` en el commit `8d3b9c4b4`, cache KV int8 y tabla n-gram en RAM. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Longitud de pensamiento (20 prompts de IFBench, `reasoning_effort` xhigh, temperatura 0, hasta 32 768 tokens):

| Build | Pensamiento vs estandar (media geometrica) | Prompts mas cortos | Tiempo para 20 prompts, 8 en paralelo |
|---|---:|---:|---:|
| Paquete estandar | 1,00 (base) | base | 726 s |
| NVIDIA NVFP4 | 0,97 | 8 de 17 | 813 s |
| Swift de UkisAI | 0,83 | 11 de 16 | 651 s |
| Este paquete | 0,76 | 12 de 16 | 614 s |

Seguimiento de instrucciones (verificador IFBench sobre las mismas respuestas; 10 prompts discrepantes repetidos 3 veces mas a temperatura 0,7):

| Build | IFBench estricto (de 20) | Prompts discrepantes, 4 muestras (de 40) |
|---|---:|---:|
| Paquete estandar | 10 | 24 |
| NVIDIA NVFP4 | 8 | 26 |
| Swift de UkisAI | 11 | 21 |
| Este paquete | 8 | 25 |

Velocidad (cada build dos veces en una sesion, orden espejo, mismo disco):

| Build | Lectura de prompt 16K | Lectura de prompt 64K | ms por ventana de decodificacion (conversacion / estructurado / prosa) |
|---|---:|---:|---|
| Paquete estandar | 9 932 tok/s | 9 066 tok/s | 13,65 / 16,73 / 10,85 |
| Este paquete | 8 348 tok/s | 8 024 tok/s | 14,28 / 16,64 / 10,59 |

La decodificacion es equivalente dentro del 5 %; la lectura de prompt es un 16 % mas lenta a 16K y un 12 % mas lenta a 64K porque Basalt procesa Q8_0 en una ruta distinta a las filas int8.

Steering con el fichero GLP de msuiche (capas 10-20, pensamiento desactivado):

| Configuracion | Limite rechazados | Inocuos rechazados | Benignos respondidos | Capacidad |
|---|---:|---:|---:|---:|
| Sin fichero | 3/12 | 0/12 | 31/32 | 12/12 |
| Con fichero | 0/12 | 0/12 | 32/32 | 12/12 |

## Requisitos de hardware

- VRAM: el autor lo ejecuta en una RTX 5060 Ti de 16 GB con cache KV int8 y cache de expertos en disco (`--expert-cache 6930`); el fichero completo ocupa 34,5 GB, por lo que no cabe integro en 16 GB y requiere paginacion de expertos.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada); GPUs Blackwell en general por el soporte nativo de NVFP4; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB segun la prueba del autor; no hay datos para otras consumer GPUs.
- Opciones de despliegue: Basalt (unico motor soportado para el formato `.basalt`); no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: lectura de prompt de 8 024-8 348 tok/s (16K-64K); decodificacion de 10,59-16,64 ms por ventana segun tipo de texto; 614 s para 20 prompts de IFBench con 8 en paralelo.
- Requisito adicional: leer ficheros GLP necesita el PR #2912 de Basalt hasta que se fusione.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Swift + NVFP4 + Q8_0) | 35B MoE, 3B activos | no disponible | Pensamiento 0,76x; 614 s en 20 prompts IFBench | Apache 2.0 | Hugging Face, formato Basalt |
| Paquete estandar Qwen4-35B-A3B NVFP4 de Basalt | 35B MoE, 3B activos | no disponible | Base (1,00x); 726 s | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B NVFP4 de NVIDIA | 35B MoE, 3B activos | no disponible | Pensamiento 0,97x; 813 s | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B de UkisAI | 35B MoE, 3B activos | no disponible | Pensamiento 0,83x; 651 s | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Pruebas muy limitadas: una sola maquina, 20 prompts de IFBench, una sonda de rechazo de 24 prompts y una comprobacion de comportamiento de 44 prompts; las diferencias de calidad estan dentro del ruido estadistico.
- La lectura de prompt es un 16 % mas lenta a 16K y un 12 % mas lenta a 64K que el paquete estandar; en trabajo con mucho razonamiento el ahorro de tokens compensa, pero en prompts largos sin acierto de cache el paquete estandar es mas rapido.
- Dependencia de un motor concreto: el formato `.basalt` solo lo ejecuta Basalt, y el steering GLP requiere el PR #2912 sin fusionar.
- El fichero de 34,5 GB no cabe en GPUs de 16 GB; requiere paginacion de expertos en disco, con la latencia que ello implica.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de seguridad del modelo base en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los componentes intermedios (checkpoints de NVIDIA, UkisAI, mxfp0 y RadixArk) antes de produccion.
- El pipeline es `image-text-to-text`, pero no se documentan detalles de resolucion de imagen ni calidad multimodal.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fritskarl/Swift-Qwen4-35B-A3B-NVFP4-MXFP8-Q8-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Merge de mxfp0: https://huggingface.co/mxfp0/Swift-Qwen4-35B-A3B-NVFP4-MXFP8
- Borrador DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete estandar de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de Basalt para ficheros GLP: https://github.com/jesdga95/basalt/pull/2912
- Fichero GLP de msuiche: https://huggingface.co/msuiche/Qwen4-35B-A3B-msuiche-cyber-GLP-L39
- IFBench: https://github.com/allenai/IFBench
- Articulo del autor: https://fritskarl.com/posts/four-builds-of-qwen4-35b-a3b/
