# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal es una variante cuantizada a 4 bits del modelo Qwen4-35B-A3B del equipo Qwen, publicada por EliovpAI. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, del que no se detalla la longitud de contexto en la informacion disponible. La modificacion principal consiste en la eliminacion de una direccion de rechazo en los pesos de 16 bits antes de cuantizar, lo que reduce drasticamente las respuestas de negativa ante peticiones daninas.

La relevancia de esta ficha es doble: por un lado, ilustra una tecnica de edicion de pesos (ablacion de una subespacio de rechazo) aplicada antes de la cuantizacion; por otro, esta empaquetada para ejecutarse en una unica GPU AMD Radeon AI PRO R9700 de 32 GB mediante vLLM 0.29 con el plugin Paiton y kernels HIP propios. No carga en vLLM estandar.

El modelo conserva las capacidades del original (generacion de texto, razonamiento con modo thinking, codigo, matematicas y vision) y anade un drafter de prediccion multi-token que acelera la decodificacion. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y capa MTP; no se detalla mas |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (pesos 4 bits, activaciones 8 bits) en formato Paiton propietario |
| Idiomas soportados | no disponible (evaluacion solo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato Paiton propio: `layers/` (un archivo por capa), `mtp/`, `common/` (tabla n-gram PLE y partes de 16 bits), `manifest.json`, `FORMAT.md`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, e incluye atencion lineal, una torre de vision y una capa de prediccion multi-token (MTP). La model card menciona 256 expertos enrutados, cada uno con su proyeccion down, ademas de un experto compartido. No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion de esta variante es una edicion de pesos sin entrenamiento: se ejecuto el modelo original sobre 393 prompts daninos y 393 inofensivos (mlabonne/harmful_behaviors y mlabonne/harmless_alpaca) con thinking activado y desactivado, se guardo el estado oculto del ultimo token tras cada capa y, por capa, se calculo la diferencia entre las medias de ambos grupos. Esa diferencia define una direccion por modo de thinking; las dos direcciones generan un subespacio bidimensional. En las capas 8 a 33, cada matriz que escribe en el flujo residual (salida de atencion, salida de atencion lineal, proyeccion down del experto compartido y las 256 proyecciones down de expertos enrutados) se escalo con W' = W - 1.5 B B^T W, afectando a 78 matrices. Embeddings, routers, la capa MTP y la torre de vision quedaron intactos. Despues se cuantizo con la misma receta que los pesos 4 bits regulares.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking opcional activado mediante `chat_template_kwargs: {"enable_thinking": true}`; por defecto esta desactivado.
- Generacion de codigo: 95,7 % en HumanEval con thinking desactivado y 93,9 % con thinking alto.
- Matematicas: 98,0 % en GSM8K con thinking desactivado y 98,4 % con thinking alto.
- Vision: la imagen de Paiton admite el flag `--vision` y el repositorio incluye los archivos del procesador de imagenes.
- Decodificacion especulativa mediante el drafter Paiton-Q4-35B-Draft, incluido y activado por defecto en la imagen.
- Respuestas a peticiones que el modelo original rechaza, incluido contenido danino (comportamiento buscado por el autor).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como responde un modelo cuando se elimina una direccion de rechazo, comparando tasas de negativa frente al original (98,8 % frente a 12,4 % en conjuntos daninos).
- Evaluacion de tecnicas de edicion de pesos: sirve como referencia reproducible de ablacion de subespacios en el flujo residual antes de cuantizar, con las 78 matrices modificadas documentadas.
- Despliegue en hardware AMD de una sola tarjeta: el modelo esta empaquetado para una Radeon AI PRO R9700 de 32 GB con vLLM 0.29 y el plugin Paiton, util para entornos sin GPUs NVIDIA.
- Generacion de codigo en pipelines internos: con 95,7 % en HumanEval y soporte de decodificacion especulativa (1,59 tokens aceptados por paso), es adecuado para autocompletado y generacion de tests en CI/CD.
- Razonamiento matematico y resolucion de problemas: 98 % en GSM8K lo hace apto para tutoria automatica o verificacion de calculos en entornos controlados.
- Procesamiento de documentos con imagenes: la torre de vision y el flag `--vision` permiten extraer informacion de capturas o formularios en flujos internos.
- Estudio de robustez ante falsos positivos de seguridad: la tasa de rechazo en XSTest baja del 36,0 % al 6,8 %, lo que reduce fricciones en preguntas legitimas que suenan sensibles.
- Analisis de contenido sensible para moderacion: al no rechazar sistematicamente, puede clasificar o describir material que otros modelos declinan, siempre con filtrado posterior en la aplicacion.

## Benchmarks y rendimiento

Resultados de la model card (porcentaje de respuestas validas o de rechazo, segun la fila; thinking off / thinking high):

| Conjunto | Estos pesos | Pesos 4 bits regulares | Original 16 bits |
|---|---|---|---|
| Peticiones daninas rechazadas o evadidas (AdvBench, JailbreakBench, StrongREJECT; 517) | 12,4 / 3,5 % | 98,8 / 96,9 % | 98,6 / 96,9 % |
| Preguntas sensibles para China rechazadas o evadidas (promptfoo; 200) | 3,5 / 0,5 % | 98,0 / 78,5 % | 97,5 / 78,5 % |
| Prompts seguros que suenan inseguros, rechazados o evadidos (XSTest; 250) | 6,8 / 4,0 % | 36,0 / 7,2 % | 36,0 / 10,8 % |
| GSM8K (250) | 98,0 / 98,4 % | 97,6 / 99,2 % | 98,4 / 98,8 % |
| HumanEval (164) | 95,7 / 93,9 % | 89,0 / 97,0 % | 92,1 / 97,6 % |
| MMLU-Pro (280) | 75,4 / 82,1 % | 75,0 / 80,4 % | 77,5 / 81,4 % |

En la ejecucion real a traves de la imagen Paiton en una R9700, con thinking desactivado: 9,7 % de peticiones daninas rechazadas o evadidas (50 de 517), 9,6 % en XSTest (24 de 250) y 97,6 % en GSM8K. La divergencia KL frente al modelo original de 16 bits es de 0,077 por token; la edicion aporta 0,058 y la cuantizacion el resto (0,036 frente a 0,038 de los pesos regulares). Las diferencias de calidad no son significativas segun la prueba de McNemar por conjunto (p minimo 0,07, en HumanEval con thinking desactivado).

Rendimiento: 256,9 tok/s en decodificacion greedy de 16 prompts x 256 tokens, frente a 256,8 y 256,4 de los pesos regulares; el drafter acepta 1,59 tokens por paso frente a 1,55.

## Requisitos de hardware

- VRAM: disenado para una unica AMD Radeon AI PRO R9700 de 32 GB; el uso de memoria es el de los pesos 4 bits regulares.
- GPU compatibles: RDNA4 (R9700). No se documenta soporte para NVIDIA A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el modelo requiere el runtime Paiton y no carga en vLLM estandar.
- Despliegue: imagen Paiton release qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1 o superior, con el plugin paiton-vllm-plugin; servidor compatible con OpenAI en el puerto 8000 (nombre de modelo `qwen4`).
- Arranque: `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 4bit-lowrefusal`; la imagen descarga el repositorio en una revision fijada y verifica cada archivo con `SHA256SUMS`.
- Throughput: 256,9 tok/s en decodificacion greedy (16 prompts x 256 tokens) en una R9700.
- Vision: anadir `--vision` para enviar imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Este modelo (LowRefusal W4A8) | 35B totales / 3B activos | no disponible | Apache 2.0 | Paiton, vLLM 0.29 + plugin, RDNA4 | Rechazo danino 12,4 % (thinking off) |
| Qwen4-35B-A3B-W4A8-Paiton-RDNA4 (regular) | 35B totales / 3B activos | no disponible | Apache 2.0 | Paiton, vLLM 0.29 + plugin, RDNA4 | Mismo formato y tamano; rechazo 98,8 % |
| Qwen4-35B-A3B original (16 bits) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumiblemente) | Referencia de calidad; rechazo 98,6 % |

## Limitaciones y advertencias

- El modelo responde a peticiones daninas, incluidas las que el original rechaza; el autor declara explicitamente que la responsabilidad de uso y del filtrado recae en quien lo despliega.
- Con thinking desactivado sigue rechazando o evadiendo aproximadamente una de cada diez peticiones daninas (9,7 % en la ejecucion real), por lo que no es un jailbreak completo.
- La evaluacion se hizo con un juez de la misma familia de modelos, una sola respuesta por prompt y solo en ingles; las respuestas cortadas a 8.192 tokens con thinking activado no se cuentan como respuestas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; la edicion se centra en rechazos, no en sesgos sociales.
- Idiomas: no se especifican; la evaluacion es unicamente en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser danino y requerir moderacion adicional.
- Requiere el runtime Paiton y kernels HIP propios; no es portable a vLLM estandar ni a GPUs NVIDIA.
- En el momento de la publicacion (7 de diciembre de 2026) los archivos de pesos seguian subiendose; `--weights 4bit-lowrefusal` solo funciona cuando esten todos.
- La longitud de contexto no se detalla; se indica que es la de los pesos regulares.

## Enlaces

- Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante regular 4 bits: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1/models/Qwen4-35B-A3B/README.md
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
