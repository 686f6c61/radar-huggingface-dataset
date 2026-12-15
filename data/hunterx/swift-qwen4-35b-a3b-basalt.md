# Hunterx/Swift-Qwen4-35B-A3B-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Basalt es una conversion no oficial del modelo Swift-Qwen4-35B-A3B (de ukisai) a un unico fichero de pesos en formato `.basalt`, pensado para el motor de inferencia Basalt. El modelo base es un transformer MoE de Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, con capacidad multimodal de entrada imagen-texto y decodificacion especulativa integrada mediante un drafter Dflash2.

El repositorio solo cambia el formato de fichero: empaqueta los expertos en NVFP4, las capas densas y la cabeza en int8, incluye el encoder de vision y anade un drafter para decodificacion especulativa. La conversion se hizo con Basalt v0.7.2 a partir de los pesos BF16 originales, saltando el paso de calibracion de estadisticas de expertos, por lo que las escalas de los expertos son ajustes por minimos cuadrados y no calibradas.

Es relevante porque permite ejecutar un MoE de 35B en una sola GPU de consumo (RTX 5090 de 32 GB) con velocidades de decodificacion muy altas (550-950 tok/s), algo que con pesos BF16 seria inviable en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | No disponible (se menciona una prompt de 250K tokens en pruebas) |
| Tipos de cuantizacion | NVFP4 (expertos), int8 (capas densas y cabeza), fp8 (hc) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (unico fichero, 34,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de Qwen4 con 35B parametros totales y 3B activos, con pipeline multimodal `image-text-to-text` (encoder de vision incluido en el pack). No se proporcionan detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica principal de esta conversion es el empaquetado para Basalt: expertos en NVFP4, capas densas y cabeza en int8, y un drafter incorporado (RadixArk/Qwen4-35B-A3B-Dflash2, Apache-2.0) para decodificacion especulativa. La conversion se realizo con Basalt v0.7.2 `convert.py` sobre la revision 18f70199 de los pesos BF16 de Swift, siguiendo la receta de Qwen4 de Basalt. El paso de calibracion de estadisticas de expertos se omitio: segun la documentacion de Basalt, esto produce una calidad ligeramente inferior a un pack calibrado (KLD ~0,104 frente a ~0,097; acuerdo top-1 del 91,4 % frente al 91,9 %).

## Capacidades

- Generacion de texto y razonamiento (modelo base Qwen4).
- Capacidad multimodal image-text-to-text: procesa imagenes junto con texto.
- Decodificacion especulativa integrada mediante drafter Dflash2, que acelera la generacion.
- Soporte de contextos muy largos (se reporta lectura de una prompt de 250K tokens en menos de 10 s).
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el pack de 34,4 GB cabe en una RTX 5090 de 32 GB (con cuantizacion NVFP4/int8) y ofrece 550-950 tok/s, lo que permite usar un MoE de 35B en estaciones de trabajo sin GPUs de datacenter.
- Analisis de documentos e imagenes: el pipeline image-text-to-text con encoder de vision incluido permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto en una sola pasada.
- Procesamiento de prompts muy largos: la capacidad de leer una prompt de 250K tokens en menos de 10 s lo hace adecuado para resumen y analisis de repositorios de codigo, libros o expedientes extensos.
- Servicio de chat de baja latencia: la decodificacion especulativa con el drafter Dflash2 integrado reduce la latencia por token frente a decodificacion autoregresiva estandar.
- Despliegue en entornos con restricciones de licencia: la licencia Apache-2.0 permite uso comercial sin restricciones copyleft, adecuado para productos derivados.
- Investigacion en cuantizacion: el pack sirve como referencia para comparar packs calibrados frente a no calibrados (KLD ~0,104 vs ~0,097) en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos de rendimiento reportados: en una RTX 5090 (32 GB), ~550-950 tok/s en decodificacion y lectura de una prompt de 250K tokens en menos de 10 s. Ajustes de muestreo probados: temperatura 0,1, top-k 20, top-p 0,95 (Swift recomienda temperatura 1,0, top-k 20, top-p 0,95).

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 34,4 GB; en una RTX 5090 de 32 GB se ha probado con exito (el pack NVFP4/int8 comprime lo suficiente, aunque el margen es ajustado).
- GPU recomendadas: RTX 5090 (32 GB) verificada; GPUs con 32 GB o mas de VRAM en general; no se reportan pruebas en A100, H100 u otras.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) segun las pruebas del autor.
- Opciones de despliegue: motor Basalt (`basalt serve --model Swift-Qwen4-35B-A3B-NVFP4.basalt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~550-950 tok/s de decodificacion en RTX 5090; lectura de prompt de 250K tokens en menos de 10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt (este) | 35B totales / 3B activos | No disponible (250K tokens probados) | Apache-2.0 | HF, formato .basalt |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | HF, pesos BF16 |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | No disponible | No disponible | Apache-2.0 | HF |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes. La diferencia principal entre este pack y el modelo base es el formato (`.basalt` frente a safetensors BF16) y la cuantizacion (NVFP4/int8 frente a BF16), que reduce el tamano a 34,4 GB y habilita la ejecucion en una RTX 5090.

## Limitaciones y advertencias

- Conversion no calibrada: el paso de estadisticas de expertos se omitio, con KLD ~0,104 frente a ~0,097 de un pack calibrado y acuerdo top-1 del 91,4 % frente al 91,9 %; hay una perdida de calidad medible.
- Conversion no oficial: el autor del repo solo cambia el formato; todo el credito del modelo es de ukisai y el equipo de Qwen.
- Formato propietario: `.basalt` solo es compatible con el motor Basalt; no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- Dependencia de un drafter externo: la decodificacion especulativa usa RadixArk/Qwen4-35B-A3B-Dflash2, con su propia licencia Apache-2.0.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud maxima de contexto oficial.
- Restricciones de licencia: Apache-2.0, permite uso comercial; no se identifican restricciones adicionales.
- Caveat de conversion: el repositorio Swift original divide el shard 11 en dos ficheros (`model-00011-of-00033.safetensors` y `model-00011-weights.safetensors`) que deben fusionarse antes de reconvertir, porque el conversor de Basalt solo lee shards con el patron `model-NNNNN-of-NNNNN`.
- Uso en produccion: el modelo tiene 46 descargas y 0 likes en el momento de la ficha; no hay evidencia de validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hunterx/Swift-Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
