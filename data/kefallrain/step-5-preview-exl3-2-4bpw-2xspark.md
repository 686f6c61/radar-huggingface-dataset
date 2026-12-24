# kefallrain/Step-5-Preview-EXL3-2.4bpw-2xSpark

## Resumen

Step-5-Preview-EXL3-2.4bpw-2xSpark es una cuantizacion comunitaria del modelo Step-5-Preview de StepFun, reencodificado en formato EXL3 (trellis) a 2,4 bits por peso promedio y dimensionado especificamente para ejecutarse en un cluster de dos nodos NVIDIA DGX Spark conectados por sus puertos ConnectX. El autor de la cuantizacion es el usuario de Hugging Face kefallrain y el checkpoint base es stepfun-ai/Step-5-Preview.

El modelo resuelve el problema de servir un checkpoint de gran tamano (escala de miles de millones de parametros, con arquitectura Mixture-of-Experts con expertos enrutados y expertos compartidos) dentro de la memoria agregada de dos DGX Spark, manteniendo una fidelidad cercana al modelo FP8 original: KL 0,0205 y 95,7 % de acuerdo top-1 sobre un panel de 397.006 posiciones, y resultados en HumanEval+ (93,9), MBPP+ (80,7) e IFEval (86,9) a menos de 1,3 puntos de la API oficial.

Es relevante ahora porque demuestra una receta concreta de cuantizacion de muy baja precision (2,4 bpw) con asignacion de bits por capa y por experto, con paralelismo de expertos entre dos nodos, y porque la cuantizacion esta acompanada de scripts de despliegue, verificacion de integridad y benchmark, lo que permite reproducir el despliegue en un entorno de laboratorio con hardware de sobremesa dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos enrutados por capa y expertos compartidos; capas atencion y FFN denso reencodificadas en EXL3 |
| Parametros totales | 6.543.227.904 (según metadatos del Hub, parametros de pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens por peticion |
| Tipos de cuantizacion | EXL3 trellis a 2,4 bpw promedio (presupuesto 2,6 bpw ponderado por decodificacion); K2, K3, K4 y K5 en expertos; K5 en atencion y K6 en FFN denso; resto de tensores en BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | StepFun Community License (licencia "other", con texto en `LICENSE.txt` y `LICENSE-CN.txt`) |
| Formato de pesos | Safetensors (EXL3 en `exl3/experts/` y `exl3/body/`; 26 shards BF16 `model-NNNNN-of-00026.safetensors`); plan de bits en `exl3_plan.json` |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento (PTQ) sobre el checkpoint oficial FP8 de StepFun, no un modelo entrenado desde cero. Todos los pesos lineales de expertos enrutados y del cuerpo (q/k/v/o, expertos compartidos y proyecciones MLP densas) se reencodificaron como tensores EXL3 trellis; el resto de tensores permanecen en BF16. El checkpoint ocupa 198 GB en disco y cada nodo carga 92,8 GiB mediante paralelismo de expertos (cada rank carga una porcion columnar de cada experto).

La receta de cuantizacion usa un conjunto de calibracion de 651 conversaciones y 1,25 M tokens (prompts del conjunto oficial de calibracion de la receta sudoingx dsv41, respuestas generadas con la API oficial `step-5-preview`, mas un 11 % de textos estandar de exllamav3). Se recopilaron estadisticas de activacion por capa y Hessianos por experto, se midio sensibilidad por capa y error por valor de K en cuatro capas, y se asigno bits a los 30.976 slots de experto con una media de 2,4 bpw y un presupuesto ponderado por decodificacion de 2,6 bpw, con un minimo de K3 en las capas 88-90 y K5 para los 7 expertos mas enrutados. La codificacion se hizo en dos pasadas secuenciales (pass 1) repartiendo cada capa entre las dos maquinas.

Modificaciones declaradas respecto al modelo original (amparadas en la seccion 2(a) de la licencia): reencodificacion de pesos; en `tokenizer_config.json` se indica la clase `PreTrainedTokenizerFast` (el valor oficial `LlamaTokenizerFast` provoca en transformers 5 un tokenizador lento que descarta saltos de linea, espacios y tokens CJK); y en `config.json` se elimina `text_config.sparse_config` porque los kernels oficiales no aplican la escala `ssmax_s`, que permanece en su valor de inicializacion en los pesos liberados. No se ha ajustado ni fusionado nada mas.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de 131.072 tokens.
- Razonamiento siempre activo: el modo "thinking" esta permanentemente habilitado y se devuelve en un campo `reasoning` separado (parser de razonamiento de step3p5); las etiquetas think se gestionan en ese campo.
- Soporte de tool calling y function calling: el servidor parsea las llamadas a herramientas.
- Razonamiento multi-paso y flujos agente, avalados por la evaluacion por dominio del panel (agente, depuracion de codigo, escritura, matematicas, conocimiento, chat, chino).
- Generacion y depuracion de codigo: evaluado en HumanEval+ y MBPP+.
- Seguimiento de instrucciones: evaluado en IFEval.
- Capacidades multilingues limitadas a ingles y chino.
- Servidor compatible con la API de OpenAI en `127.0.0.1:8888` con nombre de modelo `step5` y sin clave de API.

## Casos de uso

- Asistencia de programacion y generacion de codigo: el modelo obtiene 93,9 en HumanEval+ y 80,7 en MBPP+, con KL 0,016 y 96,2 % de acuerdo top-1 en el dominio de codigo (291.575 posiciones), lo que lo hace apto para autocompletado, refactorizacion y generacion de pruebas en un entorno de desarrollo autocontenido.
- Depuracion de codigo asistida: el dominio de depuracion muestra KL 0,022 y 95,2 % top-1, adecuado para pipelines que analizan trazas de error y proponen parches en contexto largo.
- Atencion al cliente automatizada: el servidor OpenAI-compatible y la ventana de 131.072 tokens permiten conversaciones multi-turno con historial extenso y llamada a herramientas para consultar sistemas internos.
- Agentes con tool calling: el parser de herramientas y el modo de razonamiento activo sostienen bucles de razonamiento multi-paso; el dominio agente registra KL 0,021 y 95,4 % top-1.
- Documentacion tecnica y escritura: el dominio de escritura obtiene KL 0,020 y 96,7 % top-1, util para redaccion asistida de documentacion interna en ingles o chino.
- Investigacion y evaluacion de cuantizacion: el paquete incluye `serve/verify.py --sha`, benchmark de decodificacion y smoke test, lo que permite reproducir mediciones de fidelidad (KL, top-1, NLL) frente al modelo FP8 de referencia.
- Laboratorio de inferencia distribuida en dos nodos: los scripts `launch2.sh` gestionan el arranque coordinado de dos ranks con RoCE, util para experimentar con paralelismo de expertos en hardware DGX Spark.

## Benchmarks y rendimiento

Resultados declarados por el autor frente a la API oficial:

| Tarea | Cuantizado | API oficial |
|---|---|---|
| HumanEval+ | 93,9 | 94,5 |
| MBPP+ | 80,7 | 81,0 |
| IFEval | 86,9 | 87,3 |

Fidelidad frente al modelo FP8 (panel retenido de 171 conversaciones, 397.006 posiciones puntuadas):

| Cuerpo K (atencion / compartidos / MLP) | KL media | KL p99 | Top-1 | NLL (profesor 0,4684) |
|---|---|---|---|---|
| 4 / 4 / 4 | 0,0225 | 0,270 | 95,4 % | 0,4866 |
| 5 / 6 / 6 (esta version) | 0,0205 | 0,252 | 95,7 % | 0,4852 |
| 6 / 8 / 8 | 0,0201 | 0,249 | 95,8 % | 0,4849 |

Desglose por dominio con K 5/6/6 (KL / top-1): codigo 0,016 / 96,2 % (291.575 posiciones), agente 0,021 / 95,4 %, depuracion de codigo 0,022 / 95,2 %, escritura 0,020 / 96,7 %, matematicas 0,011 / 96,7 %, conocimiento 0,035 / 92,7 %, chat 0,041 / 93,2 %, chino 0,059 / 93,0 %.

Rendimiento de decodificacion en un solo flujo: 25 tok/s con la imagen tal cual, 41-42 tok/s con los parches de plugin referenciados.

## Requisitos de hardware

- VRAM/memoria: 198 GB en disco y 92,8 GiB cargados por nodo en un cluster de dos DGX Spark; el checkpoint completo se conserva en ambos nodos.
- GPU recomendadas: dos NVIDIA DGX Spark unidos por los puertos ConnectX con enlace RoCE configurado; el autor no documenta otros aceleradores compatibles.
- No cabe en una GPU de consumo convencional: el tamano del checkpoint (198 GB) y el reparto por nodos descartan su ejecucion en una unica RTX 4090, A100 o H100 con 80 GB.
- Despliegue: imagen vLLM de 0xSero (`step5_spark`), lanzador `serve/launch2.sh` con arranque del rank trabajador por ssh y Docker con runtime NVIDIA; primer arranque de 10-13 minutos; servidor OpenAI-compatible en `127.0.0.1:8888`.
- Latencia y throughput: 25 tok/s en un flujo con la imagen por defecto y 41-42 tok/s tras aplicar los parches de plugin del repositorio GitHub del autor.
- Requisitos de red y sistema: ssh sin contrasena desde el nodo cabeza al trabajador, Docker con runtime NVIDIA en ambos nodos y copia del repositorio en la misma ruta bajo el directorio home de ambos nodos.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica referencia interna es el propio checkpoint FP8 oficial (stepfun-ai/Step-5-Preview), frente al que la cuantizacion reporta KL 0,0205 y 95,7 % de acuerdo top-1, con 198 GB de huella y ejecucion en dos DGX Spark. Otros formatos como GGUF o AWQ de este mismo modelo base no aparecen documentados en la informacion disponible.

## Limitaciones y advertencias

- Solo cubre ingles y chino; el resto de idiomas no esta garantizado.
- El chino es el dominio mas degradado en fidelidad (KL 0,059, top-1 93,0 %), seguido de chat (0,041) y conocimiento (0,035): en esos dominios las tasas de alucinacion pueden ser mayores que en el modelo oficial.
- El modo thinking esta permanentemente activo, lo que incrementa el consumo de tokens por respuesta; no se ofrece un modo rapido sin razonamiento.
- La cuantizacion a 2,4 bpw introduce errores medibles (NLL 0,4852 frente a 0,4684 del profesor); no se recomienda como sustituto critico de una ejecucion en FP8/BF16 si se requiere fidelidad maxima.
- El servidor expuesto en `127.0.0.1:8888` no tiene clave de API; el autor recomienda anteponer un proxy con autenticacion antes de exponerlo.
- La licencia StepFun Community License es "other" y no OSS aprobada; las modificaciones se amparan en la seccion 2(a) de dicha licencia. Es necesario revisar `LICENSE.txt` y `LICENSE-CN.txt` antes de cualquier uso comercial.
- Requiere hardware muy especifico (dos DGX Spark con RoCE) y una configuracion de red no trivial; no es un despliegue portable a una sola maquina.
- Los parches de plugin que elevan el rendimiento a 41-42 tok/s no vienen incluidos en el repositorio y deben obtenerse del repositorio GitHub del autor.
- Se han modificado `config.json` y `tokenizer_config.json` respecto al modelo original; entornos que esperen la configuracion oficial pueden comportarse de forma distinta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kefallrain/Step-5-Preview-EXL3-2.4bpw-2xSpark
- Modelo base: https://huggingface.co/stepfun-ai/Step-5-Preview
- Licencia: https://huggingface.co/kefallrain/Step-5-Preview-EXL3-2.4bpw-2xSpark/blob/main/LICENSE.txt
- Imagen vLLM para DGX Spark (0xSero): https://huggingface.co/0xSero/Step-5-Preview-Spark
- Receta de calibracion de referencia (sudoginx dsv41): no disponible como enlace directo en la informacion proporcionada; el autor recomienda consultar el repositorio GitHub del autor para los parches de plugin y la receta.
