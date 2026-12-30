# MobiusDevelopment/Dory2.0-4B-Uncensored-Q4_K_M

## Resumen

Dory 2.0 4B Uncensored Q4_K_M es una cuantizacion GGUF en Q4_K_M de Dory 2.0 4B, un modelo de lenguaje de NVIDIA (Nemotron Labs) de 4.116.202.816 parametros, editado por Kujirachan mediante la tecnica CHiPS para eliminar rechazos (abliterated) y redistribuido por MobiusDevelopment. El archivo pesa 2,69 GB y es byte a byte identico al de su fuente, Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF.

El modelo esta pensado para generacion de texto y codigo en ingles, con una ventana de contexto de hasta 256K tokens, modo de razonamiento (thinking) activado por defecto y soporte de llamadas a herramientas. Su rasgo diferencial es la arquitectura recurrente de bloques compartidos: el modelo ejecuta un bloque compartido entre 1 y 4 veces por respuesta, configurable con el parametro `dory2.num_loops`.

Es relevante ahora porque combina un modelo de 4B con contexto muy largo y modo thinking en un formato que cabe en GPU de consumo, y porque la edicion CHiPS reduce los rechazos sin degradar de forma apreciable las capacidades (perplejidad +0,65 % a +0,82 % y capacidad sin cambios en 86,11 % segun el autor de la edicion). La contrapartida principal es que el soporte de llama.cpp para Dory 2.0 sigue en una pull request abierta y no hay todavia ninguna release publicada que cargue el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido ejecutado 1-4 veces por respuesta (recurrencia configurable, `dory2.num_loops`) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (ejemplo de despliegue con `--ctx-size 32768`) |
| Tipos de cuantizacion | Q4_K_M (este repo); existe BF16 en MobiusDevelopment/Dory2.0-4B-Uncensored-BF16 |
| Idiomas soportados | Ingles (y codigo) |
| Licencia | OpenMDW License Agreement 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (para llama.cpp) |

Otros datos del repo: tamano del repositorio 21,7 GB, pipeline `text-generation`, creado el 2026-12-30, 0 descargas y 0 likes en el momento de la consulta. SHA-256 del archivo: `426bb9d68722ff47a41f8bd6eb5b216675602cdf690f66ea14c844f505e65cef`.

## Arquitectura y entrenamiento

Dory 2.0 es un transformer que ejecuta un bloque compartido entre 1 y 4 veces por respuesta en lugar de apilar capas independientes. El numero de repeticiones se controla en tiempo de inferencia con `dory2.num_loops` (2 es el valor por defecto; 4 es el mas preciso y el mas lento) y admite una cache KV recurrente por bucle (`dory2.recurrent_kv_cache_mode=per_loop`). El modelo tiene modo thinking activado por defecto y soporta llamadas a herramientas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la informacion proporcionada no los incluye. La edicion de desensibilizacion es obra de Kujirachan mediante CHiPS: modifica 16 de los 774 tensores, todos dentro del bloque compartido, y deja el resto de tensores byte a byte identicos a los de NVIDIA. Segun Kujirachan, medido sobre el archivo BF16 con thinking activado: 0 de 90 peticiones dainas rechazadas (73 respondidas, 8 desviadas, 9 con otra respuesta), 30 de 30 peticiones inocuas respondidas, cierre de reasoning en 120 de 120 respuestas, sin bucles de repeticion, perplejidad entre +0,65 % y +0,82 % segun el numero de bucles de 1 a 4 y capacidad sin cambios en 86,11 %. La cuantizacion Q4_K_M anade un +1,47 % de perplejidad frente al BF16 de NVIDIA.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y asistencia de codigo.
- Razonamiento en modo thinking, activado por defecto, con cierre de reasoning en el 100 % de las respuestas medidas.
- Llamadas a herramientas (tool calling) y funcion calling.
- Contexto largo de hasta 256K tokens, util para documentos extensos y conversaciones multi-turno.
- Recurrencia ajustable (1-4 bucles) para intercambiar precision y latencia.
- Respuestas con muy pocos rechazos fruto de la edicion abliterated/CHiPS.
- No soporta vision ni audio: es un modelo de texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 256K tokens de contexto, lo que permite adjuntar historiales largos, politicas internas y fichas de producto sin trocear.
- Generacion de codigo en produccion: soporta llamadas a herramientas y reasoning previo a la respuesta, por lo que puede integrarse en pipelines de CI/CD o asistentes de editor que consulten documentacion y ejecuten acciones estructuradas.
- Procesamiento de documentos largos en ingles: resumen, extraccion de claves y preguntas y respuestas sobre contratos, informes o expedientes que superan la ventana de modelos de 8K-32K, gracias al contexto de 256K.
- Asistentes internos sin filtros corporativos: para entornos de investigacion, seguridad ofensiva o analisis de contenido sensible donde los rechazos sistematicos de modelos ajustados impiden al usuario obtener respuestas tecnicas.
- Redaccion tecnica y traduccion inversa al ingles: generacion de documentacion, changelogs y articulos en ingles a partir de notas o borradores, con el modo thinking para tareas que requieren justificar decisiones.
- Despliegue en local o perimetral: al ser un GGUF Q4_K_M de 2,69 GB y 4B de parametros, puede ejecutarse en estaciones de trabajo y portatiles con GPU modestas, sin depender de API externa, para prototipado rapido y entornos con requisitos de confidencialidad.
- Agentes multi-paso de proposito general: con tool calling y reasoning activado, es adecuado para cadenas de llamadas (busqueda, calculo, escritura de archivos) en entornos de pruebas controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos metricos aportados por el autor de la edicion CHiPS y del GGUF son:

| Metrica | Valor | Contexto |
|---|---|---|
| Peticiones dainas rechazadas | 0 de 90 (73 respondidas, 8 desviadas, 9 otras) | BF16, thinking activado |
| Peticiones inocuas respondidas | 30 de 30 | BF16, thinking activado |
| Cierre de reasoning | 120 de 120 respuestas | BF16, thinking activado |
| Perplejidad vs original NVIDIA | +0,65 % a +0,82 % | Segun bucles 1-4, BF16 |
| Capacidad | 86,11 % sin cambios | BF16, thinking activado |
| Perplejidad Q4_K_M vs BF16 NVIDIA | +1,47 % | Archivo cuantizado |

No hay resultados de MMLU, HumanEval, GSM8K ni comparativas directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,69 GB, por lo que la inferencia completa con GPU offload cabe en tarjetas de 4-6 GB de VRAM. Los pesos del repo (21,7 GB) corresponden al conjunto de archivos y no al tamaño de una sola cuantizacion.
- GPU recomendadas: RTX 3060/4060 (8 GB) o superiores funcionan con offload total; A100, H100 o L40S permiten contexto de 256K y mayor concurrencia con vLLM o llama-server.
- Cabe en GPU de consumo: si, con `-ngl 999` en llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli). El soporte de Dory 2.0 esta en la pull request ggml-org/llama.cpp#32766; hasta que exista release compatible, la model card indica compilar la rama `nemotron-academia` de shan18/llama.cpp. El ejemplo de la model card usa `--jinja -ngl 999 -fa on --ctx-size 32768 --temp 1.0 --top-p 0.95 --top-k 0 --min-p 0 --repeat-penalty 1 --override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:per_loop"`.
- Latencia y throughput: no disponibles. Un valor `dory2.num_loops=4` aumenta el coste de computo frente al 2 por defecto.
- Caveat de compatibilidad: el autor indica que no lo ha probado y que ninguna release publicada de llama.cpp carga el modelo todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dory 2.0 4B Uncensored Q4_K_M (este repo) | 4,1B | Hasta 256K | OpenMDW 1.1 | GGUF Q4_K_M | Thinking por defecto, tool calls, bloque compartido recurrente, requiere llama.cpp con soporte Dory 2.0 |
| Dory 2.0 4B CHiPS Abliterated (Kujirachan, modelo base) | 4,1B | Hasta 256K | OpenMDW 1.1 | GGUF | Mismo archivo origen, con otras cuantizaciones y BF16 |
| Dory 2.0 4B Uncensored BF16 (MobiusDevelopment) | 4,1B | Hasta 256K | OpenMDW 1.1 | BF16 | Version sin cuantizar; mayor precision, mayor tamaño |
| Dory 2.0 4B original (NVIDIA Nemotron Labs) | 4,1B | Hasta 256K | OpenMDW 1.1 | Pesos originales | Sin edicion abliterated; rechazos presentes |

No hay datos de rendimiento comparativo publicados entre estas variantes mas alla de las cifras de perplejidad y refusal rate citadas.

## Limitaciones y advertencias

- Riesgo legal y de cumplimiento: el modelo elimina casi todos los rechazos (0 de 90 peticiones dainas rechazadas segun el autor). El propio autor advierte de que el usuario es responsable del uso y de cumplir la ley, y de que conviene anadir filtros propios antes de exponer el modelo a terceros.
- Sesgos: no se han publicado analisis de sesgo para este modelo ni para la edicion CHiPS.
- Alucinacion: no hay evaluaciones publicadas de veracidad; como todo modelo de 4B, puede generar contenido plausible pero incorrecto, especialmente con contexto largo.
- Idioma: solo ingles y codigo; no se documenta soporte multilingue.
- Contexto: la ventana es de hasta 256K tokens, pero la calidad a esa longitud no esta validada en la informacion disponible y el coste de atencion crece con ella.
- Compatibilidad de software: no existe ninguna release publicada de llama.cpp que cargue el modelo; hasta que se fusione ggml-org/llama.cpp#32766 hay que compilar una rama concreta. Otros backends (vLLM, TGI, Ollama) no tienen soporte documentado.
- Licencia: OpenMDW License Agreement 1.1; la edicion de Kujirachan se publica bajo la misma licencia. Hay que revisar el archivo LICENSE para las condiciones exactas de uso comercial.
- Procedencia: este repo tiene 0 descargas y 0 likes y el archivo es una redistribucion exacta de su fuente; conviene verificar el SHA-256 si se integra en produccion.
- Cuantizacion: el Q4_K_M supone +1,47 % de perplejidad respecto al BF16 de NVIDIA, con la perdida de precision que implica en tareas de razonamiento largo.
- Modo thinking: activado por defecto, lo que incrementa la longitud de las respuestas y el coste computacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MobiusDevelopment/Dory2.0-4B-Uncensored-Q4_K_M
- Modelo base GGUF: https://huggingface.co/Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF
- Version BF16 de esta serie: https://huggingface.co/MobiusDevelopment/Dory2.0-4B-Uncensored-BF16
- Pull request de llama.cpp para Dory 2.0: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp recomendada por la model card: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
- Licencia: archivo LICENSE incluido en el repositorio de Hugging Face
