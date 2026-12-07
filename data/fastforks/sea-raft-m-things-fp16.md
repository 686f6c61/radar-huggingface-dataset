# fastforks/sea-raft-m-things-fp16

## Resumen

sea-raft-m-things-fp16 es una conversion a float16 de los pesos del modelo SEA-RAFT (Simple, Efficient, Accurate RAFT for Optical Flow), publicado originalmente por Wang, Lipson y Deng en el Princeton Vision & Learning Lab y presentado en ECCV 2024. No se trata de un modelo de lenguaje: es una red neuronal especializada en estimacion de flujo optico denso, es decir, el calculo del campo de movimiento aparente entre dos imagenes consecutivas. La conversion la ha realizado el proyecto fastforks, que redistribuye los pesos en formato reducido sin reentrenamiento.

El modelo base, MemorySlices/Tartan-C-T432x960-M, es una variante de tamano medio (M) del backbone Tartan-C con resolucion de entrenamiento 432x960. Los pesos originales en float32 ocupan 78,8 MB y esta version float16 ocupa 39,5 MB, aproximadamente la mitad. La reduccion de precision afecta solo a 78 de las 394 matrices de punto flotante; el resto se mantiene en float32 por criterios de estabilidad numerica (estadisticas de normalizacion, embeddings y tensores de rango bajo).

La relevancia de esta ficha es acotada: es un artefacto de infraestructura para pipelines de vision por computador, no un modelo generativo. Resulta util para quien quiera ejecutar SEA-RAFT con menor huella de memoria o mayor ancho de banda efectivo en GPU, siempre que acepte la validacion numerica publicada por el conversor. El contexto, los idiomas y la generacion de texto no aplican a este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT: red convolucional con backbone ResNet y modulo de refinamiento iterativo de flujo optico (basada en RAFT) |
| Parametros totales | no disponible (el autor no publica el recuento; el fichero de pesos ocupa 39,5 MB en float16) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float16 (conversion desde float32; 78 de 394 tensores flotantes en float16, el resto en float32) |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause (Copyright (c) 2024, Princeton Vision & Learning Lab) |
| Formato de pesos | safetensors (`Tartan-C-T432x960-M-fp16.safetensors`, 39.526.280 bytes, SHA-256 `d773600b2982d89510072b2e1f89df7d3b164b8064391b047596af30e7164288`) |

## Arquitectura y entrenamiento

SEA-RAFT sigue la estirpe de RAFT: extrae caracteristicas de un par de imagenes con un backbone convolucional (aqui ResNet con inicializacion ImageNet de torchvision), construye un volumen de correlacion entre ambas y refina iterativamente el campo de flujo mediante un modulo recurrente. La variante "M" corresponde al tamano medio del backbone Tartan-C y opera a resolucion de entrenamiento 432x960. La innovacion principal de SEA-RAFT frente a RAFT es un diseno mas simple y eficiente que reduce el coste computacional manteniendo la precision, con una funcion de perdida y un esquema de refinamiento revisados.

Los datos de entrenamiento declarados en la model card son TartanAir, FlyingChairs y FlyingThings3D en la etapa C+T, y anadidos Sintel, KITTI y HD1K en la etapa TSKH, con ajustes finos posteriores en Spring y KITTI. El backbone parte de pesos ImageNet. La conversion a float16 no implica reentrenamiento: cada valor float16 es el redondeo del float32 original, con nombres de claves, formas y tensores enteros inalterados. El script de conversion (`convert_fp16.py`, en el commit `f1afffdf1` de fastforks) es determinista.

## Capacidades

- Estimacion de flujo optico denso entre pares de imagenes, devolviendo un campo de desplazamiento en pixeles por pixel.
- Refinamiento iterativo del flujo, lo que permite intercambiar precision por latencia ajustando el numero de iteraciones.
- Ejecucion en dos modos dentro de fastforks: `portable` y `kernels` (con kernels optimizados).
- Carga directa como safetensors estandar con `load_state_dict`, que convierte los tensores float16 al dtype del modelo original.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No soporta vision multimodal en sentido amplio: solo procesa pares de imagenes para flujo optico.

## Casos de uso

- Estimacion de movimiento en video: calcular el flujo optico entre fotogramas consecutivos para tareas de seguimiento, estabilizacion o interpolacion de movimiento, aprovechando la reduccion de memoria del float16 en secuencias largas.
- Vision por computador en robotica: estimar desplazamiento aparente entre lecturas de camara para odometria visual o evitacion de obstaculos, donde el modelo cabe holgadamente en GPU de consumo.
- Postproduccion y VFX: generar mapas de flujo para retiming, interpolacion de fotogramas o motion blur, con la ventaja de un fichero de pesos de menos de 40 MB que se puede distribuir junto al pipeline.
- Preprocesado para modelos de video: producir campos de flujo que alimenten etapas posteriores de segmentacion o prediccion temporal, reduciendo el coste de almacenamiento del modelo auxiliar.
- Investigacion en flujo optico: servir como referencia float16 para comparar precision numerica frente al float32 original en experimentos de cuantizacion.
- Despliegue en hardware con memoria limitada: ejecutar SEA-RAFT en GPUs de gama media o en entornos con restricciones de VRAM, donde el ahorro de memoria del float16 es relevante.
- Validacion de pipelines de conversion: usar el par float32/float16 publicado para verificar que una cadena de herramientas de cuantizacion preserva la salida dentro de tolerancia.

## Benchmarks y rendimiento

La model card no incluye benchmarks de precision sobre datasets de flujo optico (Sintel, KITTI). Lo que si publica es una verificacion numerica de la conversion, con la media y el maximo del error absoluto del flujo optico en pixeles frente a la salida de referencia almacenada, ejecutada en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07:

| Modo | Este fichero (media / max) | Original float32 (media / max) | Cota | Este fichero vs original | Resultado |
|---|---|---|---|---|---|
| portable | 0.000499 / 0.00237 | 0.000499 / 0.00237 | 0.002 / 0.014 | identico | PASS |
| kernels | 0.000863 / 0.00391 | 0.000859 / 0.00378 | 0.0041 / 0.024 | 0.000618 / 0.0101 | PASS |

No se han publicado resultados de benchmarks estandar (EPE en Sintel, KITTI) en la informacion disponible para esta variante float16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero de pesos ocupa 39,5 MB, por lo que el modelo cabe en cualquier GPU con al menos unos pocos cientos de MB libres, incluidas GPUs integradas.
- GPU recomendadas: el autor valido en una RTX 5060 Ti; por tamano, cualquier GPU consumer moderna (RTX 30xx/40xx/50xx) es suficiente. Para lotes grandes o alta resolucion, A100 o H100 aportan margen.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: el camino soportado es fastforks (`fastforks.flow.load("sea-raft-m-things", weights=path)`), con modos `portable` y `kernels`. Tambien se puede cargar como safetensors plano con `load_state_dict` en el codigo de los autores (SEA-RAFT, repositorio princeton-vl). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sea-raft-m-things-fp16 (este) | Flujo optico (SEA-RAFT M, Tartan-C) | no disponible (39,5 MB en fp16) | no aplica | float16 mixto | BSD-3-Clause | Hugging Face (fastforks) |
| MemorySlices/Tartan-C-T432x960-M | Flujo optico (SEA-RAFT M) | no disponible (78,8 MB en fp32) | no aplica | float32 | BSD-3-Clause | Hugging Face |
| RAFT original (princeton-vl) | Flujo optico | no disponible | no aplica | float32 | BSD-3-Clause | GitHub / pesos publicados |
| Modelos de lenguaje de ~40 MB (p. ej. variantes TinyLlama cuantizadas) | Generacion de texto | ~1B o menos | miles de tokens | int4/int8 | variable | Hugging Face |

La comparacion con modelos de lenguaje solo procede por tamano de artefacto, no por funcionalidad: este modelo no genera texto. Frente a RAFT original, SEA-RAFT busca mayor eficiencia con precision comparable segun el paper de ECCV 2024, aunque no se dispone de numeros comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- La validacion numerica se limita a una unica GPU (RTX 5060 Ti) y a la entrada de test almacenada del modelo; no cubre todos los dominios de imagen.
- La conversion float16 puede introducir diferencias en escenarios fuera de la distribucion de entrenamiento; el autor mantiene en float32 los tensores sensibles, pero no garantiza equivalencia exacta en todos los casos.
- fastforks no usa este repositorio por defecto: la model card de `sea-raft-m-things` sigue apuntando al fichero float32 original, por lo que hay que pasar la ruta de pesos explicitamente.
- El autor de la conversion (fastforks) no esta afiliado a los autores originales; los derechos de autor y la licencia BSD-3-Clause pertenecen al Princeton Vision & Learning Lab.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero conviene revisar los terminos de los datos de entrenamiento (TartanAir, Sintel, KITTI, HD1K, Spring) si se redistribuye el modelo en productos.
- Riesgo de sesgo y alucinacion: no aplica en el sentido de los modelos generativos, pero el flujo optico puede fallar en regiones ocluidas, texturas repetitivas o movimientos grandes.
- No se dispone de informacion sobre idiomas, contexto ni cuantizaciones adicionales (int8, GGUF) para este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/sea-raft-m-things-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T432x960-M/tree/0ab5da9ac5e6b9c174f420b876ae3d85449c07dd
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificacion: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Codigo de SEA-RAFT (autores): https://github.com/princeton-vl/SEA-RAFT
- Licencia upstream: https://github.com/princeton-vl/SEA-RAFT/blob/main/LICENSE
