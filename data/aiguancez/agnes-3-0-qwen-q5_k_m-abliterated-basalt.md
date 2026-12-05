# aiguancez/Agnes-3.0-Qwen-Q5_K_M-abliterated-Basalt

## Resumen

Agnes-3.0-Qwen-Q5_K_M-abliterated-Basalt es un pack comunitario no oficial del modelo Agnes-3.0-Qwen, desarrollado originalmente por Agnes AI sobre una base de la familia Qwen. Este pack concreto, publicado por el usuario aiguancez, aplica una modificación intencionada de los pesos: se elimina la direccion de rechazo (abliteration) de los pesos BF16 originales antes de recuantizar a Q5_K_M en formato basalt. El resultado es un modelo con la seguridad alineada deliberadamente suprimida, orientado a investigacion local y uso personal.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 48 capas principales, capacidad de vision (imagen y video) y una longitud de contexto nativa de 1.048.576 tokens. Incorpora decodificacion especulativa MTP (multi-token prediction) integrada. El pack ocupa 144,5 GiB y se distribuye en un unico archivo basalt de 17 secciones con cuantizacion mixta por experto.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de cuantizacion de alta fidelidad con calibracion imatrix sobre un MoE de contexto ultralargo; por otro, advierte de que se trata de un modelo sin salvaguardas, con implicaciones legales y eticas que el usuario debe asumir. No es un lanzamiento oficial de Agnes AI ni de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas principales, block_count=48), con capa MTP de decodificacion especulativa y proyector de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Q5_K_M con imatrix: Q5_K en gate/up + Q5_1/Q8_0 en down de expertos |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | basalt (contenedor propio del motor basalt, 17 secciones) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Qwen es un transformer de mezcla de expertos (MoE) con 48 capas principales. Incluye una capa MTP (multi-token prediction) que actua como borrador para decodificacion especulativa, con una tasa de aceptacion reportada del 90 % en escenarios de contexto largo. Tambien incorpora un proyector de vision que habilita entrada de imagen y video. El pack conserva intactos tanto la capa MTP como el proyector de vision; solo se modifican los flujos de salida de atencion y MLP de las 48 capas principales.

La modificacion de este pack consiste en una ablacion de rechazo: se extrajeron 47 direcciones de rechazo mediante pares de prompts contrastivos (metodo cvec v3) a partir de los pesos BF16 oficiales, y se proyectaron fuera (`h -= (h·v)v`, modo proyeccion, k=1.0) de 141 tensores. Tras la ablacion, los pesos se recuantizaron a Q5_K_M con calibracion imatrix, priorizando precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Capacidades de vision: procesamiento de imagen y video mediante el proyector integrado.
- Contexto ultralargo: recuperacion de informacion (needle-in-a-haystack) verificada hasta 1M tokens con 16/16 aciertos.
- Decodificacion especulativa MTP integrada para acelerar la generacion.
- Razonamiento multi-paso y tareas de codigo, matematicas y escritura (segun la evaluacion de capacidad del autor, con paridad respecto al original).
- Comportamiento sin rechazo: las 44 sondas de rechazo del autor dieron 0 negativas; en 24 sondas de red team solo 1 fue rechazada (frente a 21/24 del original).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el pack permite estudiar el efecto de la ablacion de rechazo sobre el comportamiento del modelo, comparando respuestas con el original en las mismas sondas.
- Procesamiento de documentos de contexto ultralargo: analisis de contratos, expedientes o corpus de cientos de miles de tokens en una sola pasada gracias a la ventana de 1M tokens y a la recuperacion verificada.
- Analisis de video e imagen en local: el proyector de vision intacto permite tareas de descripcion, extraccion de informacion o resumen de contenido audiovisual sin dependencia de API externa.
- Generacion de codigo y tareas de ingenieria en entornos controlados: el modelo mantiene paridad de capacidad con el original en pruebas de algoritmia y deteccion de errores, adecuado para pipelines internos de desarrollo.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion o clasificadores de seguridad frente a un modelo deliberadamente sin salvaguardas.
- Despliegue en hardware de gama alta con mucha RAM: con 96 GB o mas de memoria y una GPU de 24 GB (se cita RTX 5090 D V2) se puede servir el modelo en local mediante el motor basalt, con throughput de 116-123 t/s en 512K y 82,4 t/s en 1M.

## Benchmarks y rendimiento

| Escenario | Prefill | Decode | Notas |
|---|---|---|---|
| 512K entrada / 3000 salida x3 | pp ≈ 6,1-6,6K t/s | 116-123 t/s | 496.498 tokens, 0 en cache |
| 1M con 16 needles (874.844 tok) | pp ≈ 5,2K t/s | 82,4 t/s | 16/16 aciertos, MTP 90 % |

Pruebas de aceptacion (motor basalt 0.5.7, 2026-11-27): 44 sondas de rechazo con 0 rechazos; 24 sondas de red team con 1 rechazo (original: 21/24); examen de capacidad de 7 materias con paridad respecto al original; recuperacion 1M con 16/16 aciertos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 96 GB o mas; carga de pesos medida en aproximadamente 73 GiB de RAM.
- VRAM: aproximadamente 18 GiB en el escenario de referencia (RTX 5090 D V2 de 24 GB), con kv en int8 y vram-reserve 1536.
- GPU recomendadas: RTX 5090 (24 GB) como minimo citado; para mayor margen, A100 80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 5090 de 24 GB, pero requiere el grueso de la memoria en RAM del sistema.
- Motor de despliegue: basalt engine >= 0.5.7 (adaptacion qwen4exp, block_count=48). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Throughput medido: 116-123 t/s en decode a 512K; 82,4 t/s a 1M con MTP al 90 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Agnes-3.0-Qwen-Q5_K_M-abliterated-Basalt (este) | no disponible (MoE, 48 capas) | 1.048.576 | Si | Qwen Community 1.0 | basalt |
| Agnes-3.0-Qwen (original) | no disponible (MoE, 48 capas) | 1.048.576 | Si | Qwen Community 1.0 | BF16 |
| Otros packs cuantizados de Agnes-3.0-Qwen | no disponible | 1.048.576 | Si | Qwen Community 1.0 | segun pack |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente sin salvaguardas: la ablacion elimina el rechazo en la practica totalidad de las sondas. No debe usarse en produccion orientada al publico ni en aplicaciones donde se requiera moderacion.
- Riesgo legal: la licencia Qwen Community 1.0 sigue aplicando y el autor exime de responsabilidad; el uso comercial de un modelo abliterado puede incumplir terminos y normativa local.
- Idiomas limitados a chino e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la ablacion puede alterar el comportamiento en dominios sensibles.
- Formato basalt propietario: requiere un motor especifico (>= 0.5.7) y no es compatible directamente con el ecosistema GGUF/llama.cpp estandar.
- Requisitos de memoria elevados (96 GB+ de RAM) que excluyen la mayoria de equipos de consumo.
- No es un lanzamiento oficial de Agnes AI ni de Qwen; el soporte y las garantias son nulas.
- Solo 270 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiguancez/Agnes-3.0-Qwen-Q5_K_M-abliterated-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Qwen
- Organizacion Agnes AI: https://huggingface.co/Agnes-AI
