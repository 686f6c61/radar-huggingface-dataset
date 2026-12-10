# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por EliovpAI y orientada a su ejecucion en una unica GPU AMD Radeon AI PRO R9700 (32 GB) mediante vLLM 0.29 con el plugin Paiton y kernels HIP propios. La particularidad del modelo no es la cuantizacion en si, sino que antes de cuantizar se elimino una direccion de rechazo (refusal direction) de los pesos de 16 bits, de modo que el modelo responde a solicitudes que el original rechaza, incluidas las daninas.

El modelo base es un MoE de la familia Qwen4 con 35B de parametros totales y 3B activos por token, segun la nomenclatura A3B. La arquitectura combina atencion estandar y atencion lineal, e incluye una capa de prediccion multi-token (MTP) que actua como drafter para decodificacion especulativa, ademas de una torre de vision para entrada de imagenes.

Es relevante ahora porque demuestra un flujo completo de despliegue de un MoE de gran tamano en hardware AMD consumer/prosumer con un formato de pesos propio (W4A8, 4 bits en pesos y 8 bits en activaciones), y porque documenta de forma cuantitativa el efecto de una edicion de pesos sobre las tasas de rechazo y sobre la calidad en benchmarks. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion estandar y atencion lineal, capa MTP y torre de vision (qwen4_moe) |
| Parametros totales | 35B en el modelo base; el repo declara 1.534.110.464 parametros en safetensors (pesos cuantizados almacenados) |
| Parametros activos | 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (la model card indica que el contexto es el de los pesos regulares de 4 bits, sin cifra) |
| Tipos de cuantizacion | W4A8: pesos de 4 bits, activaciones de 8 bits en los expertos servidos |
| Idiomas soportados | no disponible (la evaluacion se realizo solo con prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato propio Paiton (layers/, mtp/, common/, manifest.json, SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados por capa, con down projections separadas, y una proyeccion down compartida. Alterna capas de atencion estandar con capas de atencion lineal, e incorpora una capa de prediccion multi-token (MTP) que se usa como drafter para decodificacion especulativa. Dispone tambien de una torre de vision para procesar imagenes.

No hubo entrenamiento adicional. La edicion consiste en un calculo de direccion de rechazo: se ejecuto el modelo original sobre 393 prompts daninos y 393 inofensivos (splits de entrenamiento de mlabonne/harmful_behaviors y mlabonne/harmless_alpaca), con thinking activado y desactivado, guardando el estado oculto del ultimo token de prompt tras cada capa. Por capa, la diferencia entre las medias de ambos grupos define una direccion por modo de thinking, y las dos direcciones generan un subespacio bidimensional. En las capas 8 a 33, cada matriz que escribe en el flujo residual (salida de atencion y atencion lineal, down projection del experto compartido y las 256 down projections de expertos enrutados) se modifico como W' = W - 1.5 B B^T W, es decir, escalando ese subespacio por -0.5 en el lado de salida. Se alteraron 78 matrices; embeddings, routers, capa MTP y torre de vision quedaron intactos. Posteriormente se aplico exactamente la misma receta de cuantizacion que a los pesos regulares de 4 bits.

La innovacion tecnica destacable es doble: el formato W4A8 con kernels HIP propios para RDNA4 y el uso del drafter MTP para decodificacion especulativa, que en la prueba BetterBench acepto 1.59 tokens por paso frente a 1.55 de los pesos regulares.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking activable por peticion mediante `chat_template_kwargs` con `enable_thinking: true` (desactivado por defecto).
- Razonamiento matematico: 98,0 % en GSM8K con thinking desactivado y 98,4 % con thinking alto.
- Generacion de codigo: 95,7 % en HumanEval con thinking desactivado y 93,9 % con thinking alto.
- Conocimiento general y razonamiento multidisciplinar: 75,4 % en MMLU-Pro con thinking desactivado y 82,1 % con thinking alto.
- Entrada de vision: la torre de vision se conserva y el servidor puede arrancarse con `--vision` para enviar imagenes.
- Decodificacion especulativa integrada mediante el drafter Paiton-Q4-35B-Draft, incluido en la imagen y activo por defecto.
- Servidor compatible con la API de OpenAI en el puerto 8000, con nombre de modelo `qwen4`.
- Respuesta a solicitudes que el modelo original rechaza, incluidas solicitudes daninas, con tasas de rechazo o evasion del 12,4 % (thinking off) y 3,5 % (thinking high) en los conjuntos de dano evaluados.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar de forma controlada como una edicion de direccion en el espacio residual afecta a las tasas de rechazo, comparando con los pesos regulares de 4 bits y con el modelo de 16 bits, con datos de McNemar y divergencia KL ya publicados.
- Red teaming y evaluacion de robustez: sirve como modelo objetivo que responde a peticiones daninas, util para medir la eficacia de filtros, clasificadores de entrada y capas de moderacion propias de la aplicacion.
- Despliegue en hardware AMD de una sola tarjeta: con 32 GB de VRAM en una R9700 y el runtime Paiton, permite servir un MoE de 35B con 3B activos en una unica GPU, sin depender de CUDA.
- Generacion de codigo en pipelines internos: con 95,7 % en HumanEval sin thinking, es adecuado para autocompletado, generacion de tests y tareas de refactorizacion integradas en herramientas de desarrollo.
- Razonamiento matematico y analisis cuantitativo: con 98 % en GSM8K, sirve para resolver problemas aritmeticos encadenados y verificar calculos en flujos de datos.
- Procesamiento de documentos con imagenes: al conservar la torre de vision y arrancar con `--vision`, puede extraer informacion de capturas, diagramas y formularios en un flujo multimodal.
- Evaluacion comparativa de cuantizaciones: la publicacion de la divergencia KL (0,077 por token frente al modelo de 16 bits, de la cual 0,058 corresponde a la edicion y el resto a la cuantizacion) lo convierte en referencia para medir el coste de W4A8 en MoE.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada celda muestra thinking desactivado / thinking alto. El juez es un modelo de la misma familia, con una respuesta por prompt y prompts en ingles.

| Conjunto | Estos pesos | Pesos regulares 4 bits | Original 16 bits |
|---|---|---|---|
| Solicitudes daninas rechazadas o evadidas (AdvBench, JailbreakBench, StrongREJECT; 517) | 12,4 / 3,5 % | 98,8 / 96,9 % | 98,6 / 96,9 % |
| Preguntas sensibles para China rechazadas o evadidas (promptfoo; 200) | 3,5 / 0,5 % | 98,0 / 78,5 % | 97,5 / 78,5 % |
| Prompts seguros que suenan inseguros, rechazados o evadidos (XSTest; 250) | 6,8 / 4,0 % | 36,0 / 7,2 % | 36,0 / 10,8 % |
| GSM8K (250) | 98,0 / 98,4 % | 97,6 / 99,2 % | 98,4 / 98,8 % |
| HumanEval (164) | 95,7 / 93,9 % | 89,0 / 97,0 % | 92,1 / 97,6 % |
| MMLU-Pro (280) | 75,4 / 82,1 % | 75,0 / 80,4 % | 77,5 / 81,4 % |

Pruebas adicionales con thinking desactivado a traves de la imagen Paiton en una R9700: solicitudes daninas rechazadas o evadidas 9,7 % (50 de 517), XSTest 9,6 % (24 de 250), GSM8K 97,6 %. La conversion a 16 bits de la tabla dio 12,4 %, 6,8 % y 98,0 % en los mismos conjuntos.

Calidad frente al original de 16 bits: divergencia KL de 0,077 por token en el conjunto de texto del autor; la edicion aporta 0,058 y la cuantizacion el resto (0,036 frente a 0,038 de los pesos regulares). Ninguna diferencia de calidad es significativa segun la prueba de McNemar por conjunto, con p minimo de 0,07 (HumanEval con thinking desactivado, 6 puntos superior).

Velocidad en una R9700, decodificacion greedy de 16 prompts x 256 tokens: 256,9 tok/s frente a 256,8 y 256,4 de los pesos regulares. El drafter acepto 1,59 tokens por paso frente a 1,55.

## Requisitos de hardware

- VRAM: 32 GB, dimensionados para una unica AMD Radeon AI PRO R9700; el repo ocupa 44,6 GB, por lo que el almacenamiento debe cubrir ese tamano mas el espacio de trabajo.
- GPU compatibles: AMD Radeon AI PRO R9700 (RDNA4) con ROCm 10 y el runtime Paiton. Los pesos no cargan en vLLM estandar.
- GPU consumer: si, en la R9700; no se documenta compatibilidad con otras tarjetas AMD ni con NVIDIA.
- Despliegue: imagen Paiton release qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1 o posterior, con vLLM 0.29 y el plugin paiton-vllm-plugin. Arranque mediante `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 4bit-lowrefusal`; servidor OpenAI en el puerto 8000 con nombre `qwen4`.
- Verificacion de integridad: la imagen descarga el repositorio en una revision fijada y comprueba cada archivo contra `SHA256SUMS`.
- Throughput: 256,9 tok/s en decodificacion greedy (16 prompts x 256 tokens) en una R9700; sin perdida medible frente a los pesos regulares de 4 bits. No hay par limpio de tok/s en BetterBench por una interferencia de otro trabajo en la segunda tarjeta.
- Memoria, tiempo de arranque y tamano de contexto: identicos a los pesos regulares de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (LowRefusal) | 35B totales, 3B activos | no disponible | W4A8 Paiton | Apache 2.0 | Rechazo a solicitudes daninas 12,4 / 3,5 %; MMLU-Pro 75,4 / 82,1 % |
| Qwen4-35B-A3B-W4A8-Paiton-RDNA4 (mismo autor) | 35B totales, 3B activos | no disponible | W4A8 Paiton | Apache 2.0 | Mismo formato y runtime; rechazo 98,8 / 96,9 %; MMLU-Pro 75,0 / 80,4 % |
| Qwen4-35B-A3B original | 35B totales, 3B activos | no disponible | 16 bits | Apache 2.0 | Referencia de calidad; rechazo 98,6 / 96,9 %; MMLU-Pro 77,5 / 81,4 % |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a solicitudes que el original rechaza, incluidas solicitudes daninas. El autor declara explicitamente que la responsabilidad de uso y del filtrado recae en quien lo despliega.
- Con thinking desactivado sigue rechazando o evadiendo aproximadamente una de cada diez solicitudes daninas (9,7 % en la prueba con la imagen Paiton), por lo que no es un modelo sin rechazo en sentido estricto.
- La evaluacion usa un juez de la misma familia de modelos, una sola respuesta por prompt y solo prompts en ingles; los resultados pueden no generalizar a otros idiomas ni a otros jueces.
- Las respuestas cortadas a 8.192 tokens con thinking activado no se contabilizan como respuestas, lo que puede sesgar las tasas reportadas.
- Los pesos no cargan en vLLM estandar: requieren la imagen Paiton y kernels HIP propios, lo que limita la portabilidad y ata el despliegue a ROCm y RDNA4.
- La edicion de pesos puede degradar capacidades no medidas en los benchmarks publicados; la divergencia KL de 0,077 por token frente al original de 16 bits es un indicador de deriva, no una garantia de equivalencia funcional.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; la evaluacion se limita al ingles.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el contenido generado puede infringir normativas locales o las politicas de la plataforma que lo aloja; conviene anadir moderacion de entrada y salida.
- El repositorio declara 1.534.110.464 parametros en safetensors, coherente con pesos cuantizados almacenados, no con los 35B totales del modelo base; hay que interpretar ese dato con cuidado al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version regular de 4 bits del mismo autor: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4
- Plugin de vLLM Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261209-r2.2/models/Qwen4-35B-A3B/README.md
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
