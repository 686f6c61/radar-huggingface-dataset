# Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Nemotron-Labs Cascade-3 30B-A3B de NVIDIA, publicada por el usuario Me-Daniel. No se trata de un lanzamiento oficial de NVIDIA, sino de un archivo de 18,8 GB preparado para llama.cpp y orientado a equipos con 24 GB de VRAM o Macs con memoria unificada, que conserva la arquitectura hibrida del original: 23 capas Mamba-2, 23 capas de mezcla de expertos (MoE) y 6 capas de atencion.

El modelo base es un transformer hibrido de tipo MoE con 31.577.940.288 parametros totales (unos 30B) y aproximadamente 3B activos por token, entrenado para programacion agentica, uso de herramientas y razonamiento. La cuantizacion aplica 8 bits a las proyecciones de entrada y salida de las 23 capas Mamba-2 (46 tensores, cerca del 3% de los pesos) y mantiene los expertos en IQ4_NL con compensacion de error, lo que reduce la divergencia frente al modelo BF16 en un 12% de media respecto al archivo Q4_NL del que parte y en un 39% respecto a un Q4_K_M estandar de 24,5 GB.

Su relevancia actual radica en que permite ejecutar un modelo de 30B con contexto largo en hardware de consumo: solo las 6 capas de atencion almacenan el contexto completo (unos 6 MB por cada 1.000 tokens) y el estado Mamba-2 ocupa un fijo de 48 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 23 capas Mamba-2, 23 capas MoE y 6 capas de atencion (familia Nemotron-H) |
| Parametros totales | 31.577.940.288 (aproximadamente 30B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 32.768 tokens verificados en la configuracion de ejemplo; capacidad maxima no disponible |
| Tipos de cuantizacion | IQ4_NL (expertos, con compensacion de error) y Q8_0 (proyecciones de entrada y salida de las capas Mamba-2) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Cascade-3 combina capas de espacio de estado Mamba-2 con capas MoE y un pequeno numero de capas de atencion clasica. Esta mezcla reduce el coste de memoria en contextos largos: el estado Mamba-2 es fijo (48 MB) y solo las 6 capas de atencion escalan con la longitud del contexto. El modelo esta disenado especificamente para tareas de programacion agentica, llamadas a herramientas y razonamiento, e incluye un modo de pensamiento activado por defecto que puede desactivarse mediante el parametro `enable_thinking` en la plantilla de chat.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se construyo a partir del archivo FiskQ Q4_NL de 0xref, cuyos expertos ya estaban en IQ4_NL con compensacion de error; los tensores se mantuvieron sin cambios salvo las 46 proyecciones de las capas Mamba-2, recuantizadas a Q8_0 directamente desde los pesos BF16 de NVIDIA. Segun el autor, esa mejora reduce la KL media un 15% adicional por solo 0,26 GB extra.

## Capacidades

- Generacion de texto conversacional con plantilla de chat incluida en el archivo.
- Razonamiento con modo de pensamiento (etiquetas think) activado por defecto y desactivable por peticion.
- Programacion agentica y generacion de codigo.
- Llamadas a herramientas y function calling, con soporte de esquemas mediante `--jinja` en llama.cpp.
- Razonamiento en varios pasos para flujos de agentes.
- Contexto largo eficiente en memoria (32K tokens verificados).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo con tool calling activo, integrándose en editores o terminales que invoquen llama-server con `--jinja` para ejecutar funciones y consultar archivos del repositorio.
- Agente de automatizacion de tareas con herramientas: gracias al soporte de function calling y al razonamiento multi-paso, puede encadenar llamadas a APIs, busquedas o scripts dentro de un flujo agentico controlado.
- Analisis de documentos largos en equipos de consumo: con 32K tokens de contexto y solo 6 MB por cada 1.000 tokens en las capas de atencion, es viable resumir o responder preguntas sobre libros, informes o codigo extenso en una GPU de 24 GB.
- Atencion al cliente automatizada: la plantilla de chat y el modo conversacional permiten gestionar dialogos multi-turno con contexto largo sin requerir infraestructura de servidor dedicada.
- Prototipado de agentes en Mac: el archivo cabe en Macs de 24 GB y 32 GB con memoria unificada, lo que facilita desarrollar y depurar flujos agenticos localmente antes de desplegarlos.
- Evaluacion de cuantizaciones y pipelines de llama.cpp: el propio autor documenta un metodo de comparacion por KL frente a BF16 que sirve como referencia para validar otras cuantizaciones del mismo modelo.
- Generacion de codigo en pipelines de CI/CD: puede invocarse como servidor local en runners con GPU para tareas de revision, generacion de tests o documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica una comparacion de fidelidad frente al modelo BF16 medida como KL media sobre texto reservado:

| Texto | Este archivo (18,8 GB) | Q4_NL FiskQ (18,5 GB) | Q4_K_M Jpluethe (24,5 GB) | vs Q4_NL | vs Q4_K_M |
|---|---|---|---|---|---|
| Chat y matematicas, 36 respuestas | 0,0407 | 0,0459 | 0,0723 | −11% | −44% |
| Codigo, 36 respuestas | 0,0389 | 0,0440 | 0,0581 | −12% | −33% |
| Llamadas a herramientas, 36 respuestas | 0,0109 | 0,0137 | 0,0227 | −20% | −52% |
| Todas las 108 respuestas | 0,0341 | 0,0388 | 0,0564 | −12% | −39% |
| Contexto largo (12.000 tokens) | 0,0543 | 0,0690 | 0,1227 | −21% | −56% |
| Mismo token top que BF16, 108 respuestas | 86,9% | 86,7% | 86,2% | | |

En una comprobacion de tareas sobre las mismas 108 peticiones (limite de 2.048 tokens, muestreo de NVIDIA), este archivo produjo una respuesta o llamada a herramienta bien formada en 81 peticiones frente a 82 del archivo Q4_NL, con los mismos tipos de fallo.

## Requisitos de hardware

- VRAM estimada: 17,5 GiB de memoria GPU con 32K de contexto (medido en un Mac con llama.cpp `08c00f2be`, un slot y flash attention activado); 17,4 GiB con 16K de contexto.
- GPU recomendadas: cualquier GPU de 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, A5000); en GPUs NVIDIA los calculos se derivan de los mismos buffers, con memoria adicional para el driver y la pantalla.
- Macs: cabe en Macs de 24 GB y 32 GB de memoria unificada; en algunos modelos de 24 GB puede ser necesario ejecutar `sudo sysctl iogpu.wired_limit_mb=20480`.
- Memoria adicional: los embeddings de tokens ocupan unos 0,35 GiB de memoria normal.
- Opciones de despliegue: llama.cpp (llama-server con `-c 32768 -fa on --jinja`), compatible con endpoints; requiere una compilacion con soporte Nemotron-H.
- Muestreo recomendado: `--temp 1.0 --top-p 0.95 --top-k 0 --min-p 0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (Me-Daniel, Cascade-3 30B-A3B) | 31,6B totales, ~3B activos | 32K verificado | GGUF, 18,8 GB | OpenMDW-1.1 | KL media 0,0341 frente a BF16 |
| Q4_NL FiskQ (Cascade-3 30B-A3B) | 31,6B totales, ~3B activos | No disponible | GGUF, 18,5 GB | OpenMDW-1.1 | KL media 0,0388; base de este archivo |
| Q4_K_M Jpluethe (Cascade-3 30B-A3B) | 31,6B totales, ~3B activos | No disponible | GGUF, 24,5 GB | OpenMDW-1.1 | KL media 0,0564; 5,7 GB mayor |
| Nemotron-Labs Cascade-3 30B-A3B (NVIDIA) | 31,6B totales, ~3B activos | No disponible | BF16 | OpenMDW-1.1 | Referencia oficial |

No se dispone de datos de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica KL mide cercania a las salidas del modelo BF16, no precision en tareas; la comprobacion de tareas es pequena (108 peticiones) y no permite separar este archivo del Q4_NL.
- Las puntuaciones usan los pesos BF16 de NVIDIA convertidos a GGUF como referencia, en una unica revision del modelo (`69f8b672`).
- Es una cuantizacion comunitaria, no un lanzamiento de NVIDIA; no hay garantia de soporte oficial.
- Licencia OpenMDW-1.1: es necesario revisar los terminos completos antes de uso comercial, ya que la licencia figura como "other" con nombre openmdw-1.1.
- Riesgo de alucinacion y sesgos: no hay informacion especifica publicada en la ficha.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- En la comprobacion de tareas se observaron fallos por pensamiento demasiado largo que supera el limite de tokens y por respuestas de texto donde se esperaba una llamada a herramienta.
- Requiere una compilacion de llama.cpp con soporte Nemotron-H (probada con `08c00f2be`, 15 de diciembre de 2026); versiones anteriores no cargaran el modelo.
- El modo de pensamiento esta activado por defecto y consume tokens adicionales; debe desactivarse explicitamente si no se necesita.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Cuantizador FiskQ: https://github.com/daboisadasd/fiskq
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- SHA-256 del archivo: `45ebd052ae2045d6cc02a967cd92d26bf7d02f283024bcbb3f69f29d11d3332a`
