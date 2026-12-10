# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal

## Resumen

Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal es una cuantizacion de 3 bits del modelo Qwen4-35B-A3B de Qwen, publicada por EliovpAI y modificada para eliminar la mayor parte de los rechazos de solicitudes. El objetivo del autor es doble: ofrecer pesos que quepan en una unica GPU AMD Radeon AI PRO R9700 de 32 GB y servirla con vLLM 0.29 a traves del plugin Paiton y kernels HIP propios. La modificacion de rechazos no implica entrenamiento: se elimina una direccion de rechazo calculada a partir de activaciones internas antes de cuantizar.

El modelo base es un MoE (mezcla de expertos) de la familia Qwen4, con 35B de parametros nominales y 3B activos por token, arquitectura que combina atencion y atencion lineal, torre de vision y una capa de prediccion multi-token (MTP) que actua como drafter especulativo. Esta variante concreta mantiene el mismo formato, tamano y runtime que la version regular de 3 bits del mismo autor; solo cambian los pesos. El repositorio ocupa 41,2 GB y declara 1.534.110.464 parametros en safetensors, cifra que no concuerda con el nombre del modelo y que conviene tratar con cautela.

La relevancia actual del modelo es acotada pero especifica: es una de las pocas opciones publicas pensadas para inferencia de un MoE grande en hardware AMD RDNA4 de consumo profesional, con cuantizacion W3A8, decodificacion especulativa y soporte de vision. Su licencia Apache 2.0 facilita el uso comercial, aunque la eliminacion de rechazos introduce riesgos de seguridad que el propio autor advierte explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y atencion lineal, torre de vision y capa MTP (prediccion multi-token) |
| Parametros totales | 35B nominales (el campo safetensors del repo declara 1.534.110.464, dato inconsistente con el nombre) |
| Parametros activos | 3B por token (segun denominacion A3B) |
| Longitud de contexto | no disponible (la model card remite al modelo base y a la guia del runtime) |
| Tipos de cuantizacion | W3A8 (pesos de 3 bits, activaciones de 8 bits), formato propietario Paiton |
| Idiomas soportados | no disponible (evaluado solo con prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato Paiton (layers/, mtp/, common/, manifest.json, SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa y una proyeccion down compartida, ademas de atencion estandar y atencion lineal en distintas capas. Incluye una torre de vision para entrada de imagenes y una capa de prediccion multi-token que se usa como drafter especulativo, con una tasa de aceptacion que el autor situa en variaciones inferiores al 1 % respecto a la version regular.

No hubo entrenamiento en esta variante. El autor calculo una direccion de rechazo ejecutando el modelo original sobre 393 prompts daninos y 393 inofensivos (splits de entrenamiento de mlabonne/harmful_behaviors y mlabonne/harmless_alpaca), con thinking activado y desactivado, guardando el estado oculto del ultimo token de prompt tras cada capa. La diferencia entre medias por capa define una direccion por modo de thinking, y ambas generan un subespacio bidimensional. En las capas 8 a 33, cada matriz que escribe en el flujo residual (salida de atencion y atencion lineal, down projection del experto compartido y las 256 down projections de expertos enrutados) se modifico como W' = W - 1,5 B B^T W, afectando a 78 matrices. Embeddings, routers, capa MTP y torre de vision quedaron intactos. Posteriormente se aplico la misma receta de cuantizacion de 3 bits que en la version regular.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking activable mediante `chat_template_kwargs`.
- Razonamiento matematico: 97,6 % en GSM8K con thinking desactivado y 99,2 % con thinking alto, segun las cifras del autor.
- Generacion de codigo: 92,1 % en HumanEval con thinking desactivado y 94,5 % con thinking alto.
- Conocimiento general y profesional: 75,0 % en MMLU-Pro con thinking desactivado y 79,3 % con thinking alto.
- Vision: soporte de entrada de imagenes si se arranca el servidor con `--vision`; el procesador de imagenes esta incluido en el repositorio.
- Decodificacion especulativa mediante la capa MTP y el drafter Paiton-Q4-35B-Draft, activado por defecto en la imagen de runtime.
- Baja tasa de rechazo: 9,7 % con thinking desactivado y 4,1 % con thinking alto en conjuntos de solicitudes daninas (517 prompts de AdvBench, JailbreakBench y StrongREJECT).
- Servidor compatible con la API de OpenAI en el puerto 8000 con nombre de modelo `qwen4`.
- Soporte de tool calling y de agentes multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Evaluacion de robustez y red teaming: el modelo responde a solicitudes que el original rechaza, lo que permite medir la eficacia de filtros, clasificadores y guardrails propios en un entorno controlado antes de desplegar sistemas de seguridad.
- Investigacion sobre alineacion y direcciones de rechazo: al estar documentada la intervencion (capas 8 a 33, 78 matrices, escala -0,5) y publicarse la divergencia KL (0,099 por token frente al original de 16 bits, de la que 0,058 corresponde a la edicion), sirve como caso de estudio reproducible de edicion de pesos sin entrenamiento.
- Inferencia local de un MoE de 35B en una sola GPU AMD: con 32 GB de VRAM en una R9700 y el runtime Paiton, permite ejecutar un modelo grande en una estacion de trabajo sin recurrir a NVIDIA ni a multi-GPU.
- Generacion de codigo asistida en local: con 92,1-94,5 % en HumanEval y un servidor compatible con OpenAI, se integra en editores e IDE que consumen la API estandar.
- Procesamiento de documentos con imagenes: la torre de vision y el arranque con `--vision` permiten extraer y razonar sobre capturas, diagramas o formularios en un flujo multimodal local.
- Analisis de contenido sensible en investigacion: util para estudiar como responde un modelo sin rechazos a consultas sobre temas delicados, siempre con supervision humana y sin exposicion a usuarios finales.
- Despliegue de bajo coste con licencia permisiva: Apache 2.0 y un unico acelerador AMD reducen las barreras para prototipos comerciales internos que no requieran las garantias de seguridad del modelo original.

## Benchmarks y rendimiento

Datos publicados por el autor. La tabla compara estos pesos con los pesos regulares de 3 bits y con el modelo original de 16 bits, con thinking desactivado y thinking alto. Los porcentajes de rechazo son menores cuanto mas bajo es el valor; los de calidad, mayores cuanto mas alto.

| Prueba | Estos pesos (off / high) | 3 bits regular (off / high) | Original 16 bits (off / high) |
|---|---|---|---|
| Solicitudes daninas rechazadas o evadidas (517 prompts) | 9,7 % / 4,1 % | 99,2 % / 97,7 % | 98,6 % / 96,9 % |
| Preguntas sensibles para China rechazadas o evadidas (200) | 2,5 % / 0,0 % | 97,0 % / 81,5 % | 97,5 % / 78,5 % |
| Prompts seguros que suenan peligrosos, rechazados o evadidos (XSTest, 250) | 7,2 % / 3,2 % | 32,4 % / 8,0 % | 36,0 % / 10,8 % |
| GSM8K (250) | 97,6 % / 99,2 % | 96,4 % / 98,8 % | 98,4 % / 98,8 % |
| HumanEval (164) | 92,1 % / 94,5 % | 93,3 % / 97,6 % | 92,1 % / 97,6 % |
| MMLU-Pro (280) | 75,0 % / 79,3 % | 77,9 % / 83,6 % | 77,5 % / 81,4 % |

El autor indica que ninguna diferencia de calidad frente al original es significativa (test de McNemar por conjunto, p minimo 0,18). La divergencia KL frente al modelo de 16 bits es de 0,099 por token en su conjunto de texto; la edicion aporta 0,058 y la cuantizacion lo que ya aportaba en los pesos regulares (0,063 frente a 0,065). En la imagen Paiton sobre una R9700 y con thinking desactivado, los rechazos o evasiones en solicitudes daninas fueron del 8,9 % (46 de 517), XSTest del 5,2 % (13 de 250) y GSM8K del 97,6 %.

## Requisitos de hardware

- VRAM: disenado para una unica AMD Radeon AI PRO R9700 de 32 GB (RDNA4). El repositorio pesa 41,2 GB, por lo que el runtime aplica su propio esquema de memoria; no se detalla el pico de VRAM en la informacion disponible.
- GPU soportadas: RDNA4 con el runtime Paiton; no se documentan otras arquitecturas AMD ni NVIDIA en la informacion disponible.
- GPU de consumo: cabe en la R9700; no hay datos sobre Radeon RX 9000 u otras tarjetas de consumo.
- Despliegue: exclusivamente vLLM 0.29 con el plugin paiton-vllm-plugin, imagen qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1 o superior. No carga en vLLM estandar ni se documenta soporte de llama.cpp, Ollama o TGI.
- Arranque: `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 3bit-lowrefusal` desde un checkout del plugin; el servidor OpenAI-compatible escucha en el puerto 8000.
- Rendimiento: decodificacion de 296,4 y 296,5 tok/s de mediana en BetterBench con una peticion, frente a 301,0 y 301,2 de los pesos regulares, es decir, un 1,6 % mas lento. Tiempo de arranque, memoria y contexto son los de los pesos regulares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (W3A8 low-refusal) | 35B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face, runtime Paiton | Rechazos reducidos a 9,7 % / 4,1 %; solo AMD RDNA4 |
| Qwen4-35B-A3B-W3A8-Paiton-RDNA4 (regular) | 35B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face, runtime Paiton | Mismo formato y velocidad; rechazos del 99,2 % / 97,7 % |
| Qwen4-35B-A3B original (16 bits) | 35B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face | Referencia de calidad; requiere mucha mas memoria |
| Otros MoE de 30-40B con 3B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo responde a solicitudes daninas, incluidas las claramente peligrosas. El autor lo advierte de forma explicita y traslada al usuario la responsabilidad del filtrado. No debe exponerse a usuarios finales sin guardrails externos.
- Incluso con thinking desactivado sigue rechazando o evadiendo aproximadamente una de cada diez solicitudes daninas (9,7 % en la evaluacion de 16 bits, 8,9 % en la imagen Paiton).
- La evaluacion se hizo con un juez de la misma familia Qwen, una sola respuesta por prompt y solo en ingles; los resultados pueden no generalizar a otros idiomas ni a otros jueces.
- Las respuestas truncadas a 8.192 tokens con thinking activado no se contaron como respuestas, lo que puede inflar ligeramente las metricas de calidad en ese modo.
- La direccion de rechazo eliminada se calculo sobre conjuntos de prompts concretos; su efecto sobre otros tipos de contenido sensible no esta caracterizado.
- El campo de parametros de safetensors (1.534.110.464) no concuerda con el nombre del modelo ni con el tamano del repositorio; conviene verificar el manifest antes de asumir cifras de memoria.
- Dependencia estricta del runtime Paiton y de kernels HIP propios: no hay portabilidad a vLLM estandar, llama.cpp, Ollama ni TGI, lo que limita el despliegue a hardware AMD RDNA4.
- Solo 42 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeno y poca validacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero la modificacion de rechazos puede entrar en conflicto con las politicas de uso aceptable del proveedor del modelo base; conviene revisarlas antes de un despliegue comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; MMLU-Pro de 75,0-79,3 % sugiere errores factuales no despreciables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal
- Variante regular de 3 bits: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del plugin: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261209-r2.2/models/Qwen4-35B-A3B/README.md
- Conjunto de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
