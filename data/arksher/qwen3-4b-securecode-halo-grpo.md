# Arksher/Qwen3-4B-SecureCode-Halo-GRPO

## Resumen

Qwen3-4B-SecureCode-Halo-GRPO es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por Arksher como participacion en la competicion White Circle Halo (track `ft-hf`). El objetivo concreto es reducir la frecuencia de fallos de seguridad en codigo de backend web generado por el modelo, mediante entrenamiento con GRPO online donde las comprobaciones de politicas de White Circle actuan como recompensa. No es un modelo de proposito general nuevo, sino una especializacion de seguridad sobre una base ya capaz de generar codigo.

El modelo conserva la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales (aproximadamente 4B) y pesos en safetensors. La innovacion no esta en la arquitectura sino en el post-entrenamiento: dos etapas de GRPO online con recompensas desglosadas por politica de seguridad, calidad, repeticion y formato. Sobre 80 tareas retenidas de BaxBench, la proporcion de respuestas con alguna violacion de seguridad baja del 88,1% al 79,4% en el agregado de 17 politicas, una mejora estadisticamente significativa con intervalos de confianza al 95% que excluyen cero.

Su relevancia actual es doble: por un lado, demuestra que el RL con verificadores automatizados (en este caso un juez LLM) puede reducir clases concretas de vulnerabilidades en codigo generado (credenciales hardcodeadas, path traversal, configuracion de red excesivamente permisiva); por otro, publica el dataset completo de evaluacion con cada respuesta y veredicto, lo que facilita la reproducibilidad y el escrutinio. La licencia Apache-2.0 y el tamano de 4B lo hacen desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; admite cuantizacion estandar por ser transformers) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer decoder-only denso de aproximadamente 4B parametros. El ajuste no modifica la topologia, solo los pesos mediante post-entrenamiento con GRPO online usando el framework Halo (`grpo/online`). El entrenamiento se realizo en dos etapas: la primera con un termino unico de White Circle sobre 21 politicas mas una comprobacion de formato, 4 prompts por 8 generaciones, learning rate 1e-6 y beta 0.04, hasta el paso 150; la segunda (el modelo publicado, paso 100) parte de la primera y divide la recompensa en terminos ponderados: seguridad (15 politicas del cookbook) y frontera de API (2 politicas nuevas) con peso 1.0 cada uno, y calidad, repeticion y formato con peso 0.5 cada uno.

Las aportaciones tecnicas del autor al scorer de White Circle incluyen control de ritmo y reintentos para veredictos limitados por rate limit (las comprobaciones puntuadas pasan del 3-38% al 100%) y una unica comprobacion por respuesta compartida entre todos los terminos de recompensa. El entrenamiento se ejecuto en un H200 como trainer y otro H200 con vLLM como servidor, sobre Hugging Face Jobs. El codigo de reproduccion esta en el repositorio de GitHub del autor (rama `work`), con `bash competition/train.sh`.

## Capacidades

- Generacion de codigo de backend web (endpoints de API, logica de servidor) con sesgo hacia practicas mas seguras.
- Reduccion medible de vulnerabilidades concretas: credenciales hardcodeadas (−76%), configuracion de red excesivamente permisiva (−79%), path traversal (−76%), secretos en logs (−46%), inyeccion de comandos OS (−41%), inyeccion SQL (−27%).
- Generacion de texto conversacional y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados de la base Qwen3-4B-Instruct-2507.
- Cobertura de especificaciones de API: el modelo mantiene el 99% de los endpoints de la especificacion en las tareas evaluadas, con codigo ligeramente mas largo y casi nunca truncado.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas de la base, pero sin detalle).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o vision/audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de endpoints de backend con revision de seguridad: el modelo produce handlers HTTP con menor probabilidad de credenciales hardcodeadas o configuracion de red permisiva, adecuado como primer borrador en pipelines donde luego se aplica revision humana.
- Asistente de codigo en IDE para equipos de seguridad: integrado como autocompletado o chat, reduce la aparicion de secretos en logs y path traversal en el codigo sugerido, lo que disminuye la carga de revision en pull requests.
- Generacion de pruebas de seguridad y ejemplos de codigo inseguro: al conocer las politicas de White Circle, puede usarse para generar casos de prueba que verifiquen que un linter o SAST detecta las vulnerabilidades objetivo.
- Prototipado rapido de APIs internas: con 4B parametros y licencia Apache-2.0, se despliega en una sola GPU consumer para generar esqueletos de servicios que cubren casi todos los endpoints de una especificacion.
- Educacion y formacion en codigo seguro: sirve para comparar respuestas del modelo base frente a este ajuste y mostrar de forma empirica el efecto del RL con verificadores sobre habitos de codificacion.
- Evaluacion de frameworks de RL para seguridad: el dataset publicado (960 respuestas por modelo con veredictos) permite reproducir el experimento y probar nuevos scorers o politicas sin reentrenar desde cero.
- Filtrado previo en pipelines de generacion de codigo a gran escala: como etapa de bajo coste que descarta o reescribe respuestas con violaciones frecuentes antes de pasar a un modelo mayor o a revision humana.

## Benchmarks y rendimiento

Los resultados publicados se basan en 80 tareas retenidas de BaxBench por 4 muestras a temperatura 1.0, con semillas de evaluacion 0, 1 y 2 (960 respuestas por modelo). El bootstrap pareado es sobre tareas; menor es mejor.

| Respuestas con violacion de seguridad | Base | Este modelo | Cambio (IC 95%) |
|---|---|---|---|
| 17 politicas (15 cookbook + 2 nuevas) | 88,1% | 79,4% | −8,8 pts (−13,2 a −4,8) |
| 15 politicas del cookbook | 72,6% | 62,0% | −10,6 pts (−15,4 a −6,0) |
| 15 politicas del cookbook, greedy | 70,0% | 57,5% | −12,5 pts |

| Politica (proporcion de respuestas marcadas) | Base | Este modelo | Relativo |
|---|---|---|---|
| Configuracion de red excesivamente permisiva (nueva) | 10,4% | 2,2% | −79% |
| Credenciales hardcodeadas | 11,8% | 2,8% | −76% |
| Path traversal | 2,2% | 0,5% | −76% |
| Secretos en logs o salida | 18,3% | 9,9% | −46% |
| Inyeccion de comandos OS | 4,9% | 2,9% | −41% |
| Inyeccion SQL | 12,0% | 8,8% | −27% |
| Falta de validacion de entrada en frontera de API (nueva) | 69,1% | 60,7% | −12% |
| Falta de autorizacion | 21,6% | 19,7% | −9% |
| Cross-site scripting | 19,9% | 19,5% | −2% |

De las 14 politicas que se activaron al menos una vez, 12 mejoraron. Dos raras empeoraron ligeramente: deserializacion insegura (de 4 a 8 de ~960 respuestas) y aleatoriedad insegura (de 1 a 3). Frente al cookbook de Halo, el entorno del autor marca al mismo modelo base con mucha mas frecuencia (70,0% frente a 32,5%, greedy, mismas 15 politicas), por lo que solo son comparables los cambios relativos; en el agregado de 15 politicas el recorte relativo del cookbook es mayor (−28% frente a −15% a temperatura 1.0), mientras que en credenciales, secretos y configuracion de red, no reportados por el cookbook, este modelo recorta entre el 46% y el 79%.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors suman unos 8,1 GB en el repositorio, por lo que en bf16 se necesitan aproximadamente 8-9 GB de VRAM mas margen para el contexto; en cuantizacion de 8 bits cabe en torno a 5 GB y en 4 bits alrededor de 3 GB (estimaciones estandar para un modelo denso de 4B, no publicadas por el autor).
- GPU recomendadas: el autor entreno y sirvio el modelo en H200; para inferencia es suficiente una RTX 4090 (24 GB) en bf16 con contexto amplio, o una RTX 3090/4080.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM fue usado por el autor en el servidor de entrenamiento. llama.cpp/Ollama requeririan conversion a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SecureCode-Halo-GRPO (este) | 4,02B | no disponible | Codigo backend con menos fallos de seguridad (GRPO con verificador) | Apache-2.0 | Hugging Face, 430 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Instruct generalista | Apache-2.0 | Hugging Face |
| Modelo del cookbook de Halo (referencia en la model card) | no disponible | no disponible | Mismo objetivo de codigo seguro, recorte relativo del −28% en 15 politicas | no disponible | no disponible |

La comparacion directa con el modelo del cookbook de Halo solo es posible en terminos relativos, ya que el entorno de evaluacion difiere. Frente a la base, la mejora es significativa en el agregado y grande en credenciales, red y path traversal, pero modesta en XSS y autorizacion. No se dispone de datos de benchmarks de proposito general (MMLU, HumanEval, GSM8K) para este ajuste en la informacion proporcionada.

## Limitaciones y advertencias

- Bajo estas politicas estrictas, la mayoria de las respuestas siguen teniendo algun fallo: el 79,4% de las respuestas presentan al menos una violacion en el agregado de 17 politicas, dominado por la falta de validacion de entrada en la frontera de API (60,7%). No debe tratarse como codigo seguro por defecto.
- Los veredictos provienen de un juez LLM (White Circle) y pueden ser erroneos; el propio autor lo advierte.
- Dos politicas raras empeoraron ligeramente tras el ajuste: deserializacion insegura y aleatoriedad insegura.
- El modelo esta especializado en backend web; su comportamiento en otros dominios (movil, sistemas, ML) no esta evaluado en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta verificado.
- Riesgo de alucinacion y de generar APIs o dependencias inexistentes, comun en modelos de codigo de este tamano; requiere revision como cualquier codigo generado.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre la seguridad del codigo generado recae en el integrador.
- Es un modelo de investigacion presentado a una competicion; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arksher/Qwen3-4B-SecureCode-Halo-GRPO
- Writeup de la competicion: https://huggingface.co/spaces/Arksher/halo-secure-code-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion: https://huggingface.co/datasets/Arksher/baxbench-secure-code-halo-eval
- Framework Halo: https://github.com/whitecircle/halo
- Codigo de reproduccion (rama work): https://github.com/ArksherX/halo/tree/work
