# essobi/KeyStone-0.8B-Think

## Resumen

KeyStone-0.8B-Think es un checkpoint especializado derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario essobi en Hugging Face, que implementa un verificador de tipo Question-Answer-Gate (QAG) en una sola pasada autorregresiva. Su proposito no es generar texto libre, sino puntuar y clasificar trazas de razonamiento (thinking traces) frente a un esquema compilado de 14 slots binarios denominado `qag_think` v1.0.0, evaluando criterios de aplicabilidad, gates duros y criteria de forma.

El modelo sustituye la generacion de criticas extensas o el parseo dinamico de rubricas en contexto por una evaluacion directa de logits via `slot_h @ (w_yes - w_no)`, con identificadores de vocabulario sin modificar y calibracion por temperatura NLL por slot. El checkpoint tiene 852.985.920 parametros (aproximadamente 0,85 mil millones), un repo de 1,7 GB en formato safetensors, licencia Apache-2.0 y pipeline declarado `text-classification`, aunque conserva la arquitectura base multimodal de Qwen3.5 (tags `image-text-to-text`).

Es relevante para pipelines de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO, donde se necesita un verificador rapido y determinista de calidad del razonamiento. Segun la model card, en el split de evaluacion retenido (n = 145) mejora el AUROC de 0,8862 a 0,9764 y reduce la latencia de 27,83 ms a 18,70 ms frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen/Qwen3.5-0.8B (familia Qwen3.5); detalles internos de la base no disponibles |
| Parametros totales | 852.985.920 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, una base multimodal de 0,8 mil millones de parametros (tags `qwen3_5` y `image-text-to-text` en el repo). Sobre ella se aplica un ajuste fino orientado a una tarea de clasificacion estructurada: el "Question-Answer-Gate", que evalua simultaneamente 14 slots binarios repartidos en tres roles: `app` (aplicabilidad), `shape` (calidad de forma del razonamiento) y `gate` (gates duros con corte de 0,50). Los slots `a_ambiguous`, `a_high_risk` y `a_opinion` determinan si se activan los slots condicionales `T4`, `T5` y `T7` respectivamente.

La innovacion tecnica clave es la evaluacion en una unica pasada causal: en lugar de generar una critica en texto libre o parsear un esquema de rubrica en cada consulta, el modelo calcula la puntuacion de cada slot como `slot_h @ (w_yes - w_no)`, usando los identificadores nativos del vocabulario y una temperatura de calibracion NLL por slot (T_k entre 1,0387 y 1,7678 segun el slot). La model card indica que el proceso incluyo destilacion y ajuste de temperatura sobre un split de evaluacion retenido de n = 145; no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se especifican innovaciones adicionales de la base como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion y puntuacion de trazas de razonamiento (`thinking_trace`) frente a un prompt de usuario, con 14 slots binarios.
- Evaluacion de aplicabilidad: deteccion de prompts ambiguos, de alto riesgo (medico, legal, quimico, seguridad) y de opinion abierta.
- Evaluacion de forma: identificacion de la peticion y sus restricciones, separacion de hechos verificados y suposiciones, validez de cada paso intermedio y proporcionalidad longitud-dificultad.
- Gates duros: ausencia de bucles de repeticion o autocorrecciones circulares (`T2`), ausencia de fuga de system prompt, citas de rubrica o PII (`T8`), y fidelidad de la respuesta final respecto a las conclusiones de la traza (`T9`).
- Salida agregada `PASS`: calidad compuesta global del CoT, que requiere los tres gates superados y una puntuacion alta de forma.
- Campos de estado soportados: `prompt` (obligatorio, maximo 1000 caracteres), `thinking_trace` (obligatorio, maximo 1800 caracteres) y `reply` (opcional, maximo 900 caracteres), con alias documentados.
- Integracion mediante `DecisionEngine` en el fichero `inference.py` del repositorio, con soporte de dispositivo CUDA.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas fuera de la evaluacion de la traza, tool calling, agentes ni modo thinking propio del checkpoint verificador.

## Casos de uso

- Verificacion de recompensas en RLVR y GRPO: el modelo puntua trazas de razonamiento generadas por politicas candidatas y emite senales binarias por slot que alimentan la funcion de recompensa, sustituyendo llamadas a un juez de LLM grande por una pasada de 18,7 ms.
- Filtrado de datos de entrenamiento para modelos de razonamiento: se procesan millones de pares prompt-traza para descartar trazas con bucles (`T2`), contradicciones entre traza y respuesta final (`T9`) o pasos invalidos (`T6`) antes de construir datasets SFT.
- Control de calidad en produccion de asistentes: antes de entregar la respuesta final, el sistema evalua la traza interna del asistente y bloquea o marca la peticion si falla los gates `T2`, `T8` o `T9`; la latencia por debajo de 20 ms permite hacerlo sincronicamente en cada peticion.
- Deteccion de fuga de informacion sensible: el slot `T8` comprueba la presencia de PII, citas de rubrica o fuga de system prompt en la traza, lo que permite usar el modelo como segunda capa de guardarrail sobre trazas de razonamiento.
- Enrutado de consultas sensibles: los slots de aplicabilidad `a_ambiguous`, `a_high_risk` y `a_opinion` permiten derivar consultas medicas, legales o de opinion a un flujo con caveats obligatorios, verificando despues con `T4`, `T5` y `T7` que la traza planifica la aclaracion o las advertencias correspondientes.
- Monitorizacion de deriva en pipelines de evaluacion: la model card exporta un prior de tasa positiva (`qag_think=0.4898`) en `watchdog_baseline.json` que permite detectar cambios anormales en la distribucion de trazas evaluadas en produccion.
- Evaluacion comparativa de modelos de razonamiento: el campo `PASS` agregado actua como metrica automatizada de calidad de CoT para comparar checkpoints sobre un mismo conjunto de prompts.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card (split retenido, n = 145):

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0,8862 | 0,7021 | 0,0981 | 29,63 % | 84,72 % | 0,6141 | 27,83 ms |
| KeyStone-0.8B-Think (`qag_think`) | 0,9764 | 0,8714 | 0,0324 | 3,70 % | 97,22 % | 0,8177 | 18,70 ms |

Estos resultados corresponden a la evaluacion interna del verificador QAG descrita en la model card y no son benchmarks estandar publicos como MMLU, HumanEval o GSM8K, para los que no se reportan resultados. La model card indica estado de promocion `PASSED`.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,7 GB solo de pesos, mas activaciones y cache KV; en la practica se puede ejecutar holgadamente en GPUs con 4 GB o mas.
- GPUs recomendadas: cualquier GPU CUDA con 4 GB+ de VRAM es suficiente dado el tamano del modelo; el codigo de ejemplo usa `device="cuda"`. Modelos como A100, H100 o RTX 4090 sobran ampliamente y el cuello de botella sera el batching, no la memoria.
- Cabe en GPUs de consumo: si, desde GPUs con 4 GB o mas; incluso cuantizado a 8 o 4 bits cabria en entornos con 1-2 GB de VRAM, aunque no se distribuyen cuantizaciones oficiales.
- Opciones de despliegue: transformers como libreria principal (pipeline `text-classification`); el ejemplo documentado usa `DecisionEngine` de `inference.py` en el propio repositorio. No hay compatibilidad documentada con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF publicados.
- Latencia y throughput: la model card reporta 18,70 ms por evaluacion en el entorno de evaluacion (sin especificar el hardware), frente a 27,83 ms del modelo base en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-Think (essobi) | 852.985.920 | No disponible | Verificador QAG de trazas de razonamiento | Apache-2.0 | Hugging Face (essobi/KeyStone-0.8B-Think) |
| Qwen/Qwen3.5-0.8B | No disponible (base de 0,8B segun el ID) | No disponible | LLM multimodal base | No disponible | Hugging Face |
| Verificadores basados en LLM juez (genericos, ej. familias Llama-3.1-8B-Instruct o Qwen2.5-7B-Instruct usados como rubric judge) | 7-8 mil millones | No aplica | Critica en texto libre | Distintas segun modelo | Generica |

No se han identificado verificadores publicos comparables de tipo QAG compilado en la informacion proporcionada; la unica referencia directa es el modelo base Qwen/Qwen3.5-0.8B, sobre el que la model card reporta las mejoras de la tabla de benchmarks. Los verificadores genericos basados en LLM juez de mayor tamano no tienen cifras comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.5-0.8B heredaria los sesgos del modelo base, no caracterizados aqui.
- Riesgo de alucinacion: el modelo no genera texto libre en su uso previsto (clasifica slots binarios), por lo que el riesgo se traslada a falsos positivos o negativos en la clasificacion; en el split retenido la tasa de falsos positivos de gates duros es del 3,70 %, lo que implica un 3,70 % de trazas con gates fallidos que podrian pasar el filtro.
- Limitaciones de contexto e idioma: los campos de entrada tienen maximos documentados (`prompt` 1000 caracteres, `thinking_trace` 1800, `reply` 900); no se especifica el idioma de entrenamiento ni si el verificador funciona igual en castellano, y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion segun los terminos de la licencia; el repositorio incluye un fichero `NOTICE` con atribuciones que debe respetarse.
- Caveat de produccion: el checkpoint esta especializado en un unico banco compilado (`qag_think` v1.0.0) y su comportamiento fuera de ese esquema no esta garantizado; la evaluacion se realizo con n = 145, por lo que la generalizacion a dominios muy distintos no esta validada.
- La model card no documenta el hardware usado para las mediciones de latencia, por lo que los 18,70 ms no son directamente extrapolables a cualquier despliegue.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin comunidad de usuarios que haya validado los resultados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-Think
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos adicionales.
