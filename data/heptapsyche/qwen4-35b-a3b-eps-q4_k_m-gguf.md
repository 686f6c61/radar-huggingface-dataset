# HeptaPsyche/Qwen4-35B-A3B-EPS-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-EPS-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por HeptaPsyche (Every Possible Service) bajo licencia Apache 2.0. Se trata de una conversion derivada del release original en BF16: los pesos, la arquitectura y la licencia pertenecen a Qwen, mientras que la conversion a GGUF, la calibracion mediante importance matrix y las mediciones publicadas son del autor de la cuantizacion.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con una anatomia poco habitual: unos 35B de parametros en el tronco principal, con 256 expertos por capa de los cuales 8 enrutados y 1 compartido se activan por token (unos 3,8B activos por token), repartidos en 40 capas con atencion hibrida Gated DeltaNet mas atencion dispersa. A esto se suman unos 20,5B de parametros en una tabla de embeddings n-gram por capa (`per_layer_token_embd`, 10M entradas) que el runtime puede transmitir desde disco o RAM en lugar de mantenerla en VRAM, y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El contexto nativo es de 1.048.576 tokens y el modelo base es nativamente multimodal, aunque este GGUF solo contiene el modelo de lenguaje.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion Q4_K_M concreta (33,59 GiB, 5,118 bits por peso) pensada para servir un MoE de 35B en hardware modesto; por otro, expone con transparencia las condiciones de la bateria de pruebas del autor (una RTX 4070 Laptop de 8 GB con paginacion desde disco), lo que contextualiza las cifras de velocidad y evita interpretarlas como techos de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + atencion dispersa, 40 capas, 256 expertos por capa (8 enrutados + 1 compartido) |
| Parametros totales | ~35B en el tronco principal + ~20,5B en tabla PLE de embeddings n-gram por capa |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | 1.048.576 tokens (nativo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (archivo publicado); mezcla de tensores Q4_K x468, Q6_K x85, F32 x335, F16 x23, Q5_0 x1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, b12977) |

Datos adicionales del archivo: 36.078.192.128 bytes (33,59 GiB), 5,118 bits por peso, generado con `llama-quantize` de llama.cpp b12977 a partir de un GGUF F16 convertido desde el maestro BF16 archivado (Qwen/Qwen4-35B-A3B @ rev `849378c8`). La tabla PLE se mantiene en Q5_0 (~14 GB del archivo) por decision explicita del autor.

## Arquitectura y entrenamiento

El modelo base combina atencion hibrida Gated DeltaNet con atencion dispersa en una pila de 40 capas, y una capa MoE con 256 expertos por capa de los que se activan 8 enrutados mas 1 compartido por token, lo que resulta en aproximadamente 3,8B de parametros activos sobre un tronco de ~35B. La innovacion estructural mas destacable es la tabla `per_layer_token_embd`: un unico lookup de n-gram de 10M entradas y ~20,5B de parametros que el runtime puede transmitir desde disco o RAM en lugar de residir en VRAM, lo que reduce drasticamente el requisito de memoria de la GPU a costa de ancho de banda de almacenamiento. El modelo incluye ademas una cabeza MTP para decodificacion especulativa y es nativamente multimodal en su release original; este GGUF contiene unicamente el modelo de lenguaje y servir la parte de vision requiere el proyector correspondiente del repositorio base.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se proporciona informacion en la documentacion disponible. Respecto a la cuantizacion, el autor calibro con una importance matrix calculada sobre el corpus House Blend v1: unos 68 KB de extractos de Wikipedia (Steam engine, Ocean, Photosynthesis, Roman Empire, Jazz, Coffee, Bridge, Textile; 68.401 caracteres) ejecutados como 26 chunks sobre un quant bootstrap del mismo modelo, con perplejidad de corpus de 7,3646 ± 0,220. La imatrix cubre 633 de los 912 tensores del modelo.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con canal de razonamiento separado en el template original del modelo.
- Generacion de codigo verificada por ejecucion: la prueba P2 del autor extrajo y ejecuto una funcion `filter_viable_offers` generada por el modelo contra un grader, con resultado correcto (devolvio 2 ofertas con tipos [25,95, 29,43]).
- Recuperacion de informacion en contexto largo: la prueba needle-in-list localizo correctamente un codigo oculto entre 175 lineas de log.
- Resumen de pasajes (~150 palabras) con fidelidad y completitud en la prueba P1.
- Decodificacion especulativa mediante cabeza MTP (`--spec-type draft-mtp`), con 46,9% de aceptacion de borradores medida (1.518 de 3.240).
- Capacidades multimodales nativas en el modelo base (vision), no incluidas en este GGUF sin el proyector correspondiente.
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo verificable en pipelines: el modelo supera una prueba de ejecucion real generando funciones que se extraen y ejecutan contra un grader; encaja en flujos donde la salida se valida automaticamente (tests unitarios, CI) en lugar de revisarse a ojo.
- Analisis de logs y recuperacion de datos en contexto largo: con 1.048.576 tokens de contexto nativo y capacidad demostrada de needle-in-list sobre 175 lineas, es adecuado para localizar valores, codigos de error o fragmentos concretos en volcados extensos sin trocear.
- Resumen documental: la prueba P1 confirma resumenes fieles de ~150 palabras; util para condensar articulos, actas o documentacion tecnica, asumiendo que hay que separar el preambulo de razonamiento de la respuesta.
- Servicio en hardware de gama media mediante paginacion: al poder transmitir la tabla PLE desde disco o RAM, permite desplegar un MoE de 35B en equipos con 8 GB de VRAM como la RTX 4070 Laptop del banco de pruebas, a costa de throughput bajo (2,70 t/s en tg128).
- Experimentacion e investigacion de cuantizaciones: la publicacion incluye imatrix, mezcla de tensores, perplejidad y metodologia reproducible, lo que la hace util como referencia para estudiar el efecto de Q4_K_M sobre un MoE con tabla de embeddings no guiada por imatrix.
- Prototipado de decodificacion especulativa: la cabeza MTP integrada permite probar flujos de draft-verify en llama.cpp; en el banco del autor no dio ganancia neta por la paginacion, pero queda disponible en maquinas con el modelo residente.
- Evaluacion comparativa de plantillas y servidores: sirve para estudiar el impacto de configuraciones de serving (por ejemplo, plantilla chatml frente a la plantilla embebida) sobre la calidad percibida de las respuestas.

## Benchmarks y rendimiento

Mediciones del autor sobre Dell G16 (i9-13900HX, 32 GB RAM, RTX 4070 Laptop 8 GB VRAM, llama.cpp b12977 con CUDA). El autor advierte que el archivo de 33,6 GiB se pagina desde disco duro a traves de una GPU de 8 GB, por lo que las velocidades estan limitadas por la ruta de disco y no por el techo de computo del quant.

| Prueba | Resultado |
|---|---|
| Perplejidad (texto fijo de casa, llama-perplexity) | 5,9525 ± 0,644 |
| P2 tarea de codigo verificada por ejecucion (puerta de release) | PASS — funcion `filter_viable_offers` correcta: 2 ofertas, tipos [25,95, 29,43] |
| Test de instruccion de linea exacta | No limpio tal cual se sirvio (artefacto de plantilla) |
| P1 resumen de pasaje (~150 palabras) | Resumen fiel y completo; la respuesta incluyo un preambulo de razonamiento |
| Needle-in-list (codigo oculto en 175 lineas de log) | Recuperacion correcta (linea y codigo 668); la respuesta no fue el numero desnudo |
| Decodificacion especulativa MTP (`--spec-type draft-mtp`) | Borrador activo; 46,9% de aceptacion (1.518 de 3.240); sin ganancia neta de velocidad en el banco |
| llama-bench (limitado por paginacion) | pp512 6,42 ± 2,83 t/s; tg128 2,70 ± 0,01 t/s |

Nota de serving: en llama.cpp b12977 la plantilla de chat embebida del GGUF falla en el parser; el autor recomienda servir con `--chat-template chatml`, lo que mezcla el canal de razonamiento con el de respuesta y explica los preambulos observados en los tests P1 y needle. La prueba P2 no depende de la plantilla porque se evalúa ejecutando el codigo.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 33,59 GiB; con la tabla PLE paginada desde disco o RAM, la parte residente en VRAM es considerablemente menor, aunque el autor no publica una cifra exacta de residencia en la informacion disponible.
- GPU del banco de pruebas: RTX 4070 Laptop con 8 GB de VRAM, funcionando con paginacion desde disco duro; el modelo arranca y responde, pero a 2,70 t/s en generacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, un despliegue comodo requiere VRAM suficiente para el tronco cuantizado o una estrategia de offload agresiva.
- Cabe en GPU de consumo: si, al menos en una RTX 4070 Laptop de 8 GB con paginacion, segun la medicion del autor; el rendimiento queda limitado por el almacenamiento.
- Opciones de despliegue: llama.cpp (b12977 o posterior), `llama-server` y `llama-bench`; el autor no documenta otros runtimes.
- Latencia y throughput: pp512 6,42 ± 2,83 t/s y tg128 2,70 ± 0,01 t/s en el banco con paginacion; no son techos del quant sino medidas de una maquina pequena.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EPS-Q4_K_M-GGUF | ~35B tronco + ~20,5B PLE | ~3,8B | 1.048.576 | Apache 2.0 | GGUF Q4_K_M | Cuantizacion de terceros con bateria de pruebas publicada |
| Qwen/Qwen4-35B-A3B (base) | ~35B tronco + ~20,5B PLE | ~3,8B | 1.048.576 | Apache 2.0 | BF16 (safetensors) | Release original, multimodal nativo, incluye proyector de vision |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | GGUF | No se dispone de datos de comparacion en la informacion proporcionada |

No se dispone de resultados de benchmarks de terceros ni de modelos alternativos de la misma categoria en la informacion proporcionada para establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- La plantilla de chat embebida falla en el parser de llama.cpp b12977; es necesario servir con `--chat-template chatml`, lo que provoca que el texto de razonamiento aparezca al principio de las respuestas y contamina pruebas de formato estricto.
- Las cifras de velocidad (2,70 t/s en tg128, 6,42 t/s en pp512) estan limitadas por la paginacion desde disco duro en una GPU de 8 GB; no representan el rendimiento en maquinas con el modelo residente.
- La tabla PLE se mantiene en Q5_0 sin guia de imatrix porque carece de estadisticas de activacion previas; el autor lo declara como decision consciente que eleva el tamano del archivo a 36 GB.
- La decodificacion especulativa MTP no aporto ganancia neta de velocidad en el banco del autor bajo condiciones de paginacion.
- El GGUF contiene solo el modelo de lenguaje; las capacidades de vision del modelo base requieren el proyector correspondiente del repositorio original.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion en la documentacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue publicado el 4 de diciembre de 2026; se trata de un artefacto reciente sin validacion independiente por parte de la comunidad.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene verificar los terminos del repositorio original de Qwen para el modelo base.
- El uso en produccion de un MoE con tabla de embeddings paginada exige evaluar el ancho de banda de almacenamiento, que puede convertirse en el cuello de botella dominante.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/HeptaPsyche/Qwen4-35B-A3B-EPS-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del maestro BF16 citada: Qwen/Qwen4-35B-A3B @ rev `849378c8`
- llama.cpp (runtime y herramientas `llama-quantize`, `llama-server`, `llama-bench`, b12977): no se proporciona enlace en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
