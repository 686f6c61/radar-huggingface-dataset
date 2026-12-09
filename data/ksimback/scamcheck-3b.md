# ksimback/scamcheck-3b

## Resumen

scamcheck-3b es un ajuste fino completo de Ministral 3 3B Instruct (Mistral AI) especializado en la deteccion y explicacion de mensajes fraudulentos, tanto SMS como correo electronico. Lo desarrolla Kevin Simback en el contexto de la White Circle Halo Competition (pista `ft-mistral`), utilizando el framework de entrenamiento Halo SFT. El modelo recibe un mensaje y devuelve una respuesta estructurada con veredicto (scam, suspicious o safe), tipo de estafa, una explicacion en lenguaje llano y una recomendacion de accion.

El problema que aborda es concreto: el modelo base marca como fraudulento el 84,5 % de los mensajes legitimos, lo que lo hace inutil en produccion porque el usuario aprende a ignorar las alertas. Tras el ajuste fino, scamcheck-3b reduce los falsos positivos al 1,8 % manteniendo una deteccion del 97,3 % de los fraudes. Se mantiene deliberadamente en 3B de parametros para poder ejecutarse en un telefono o un portatil sin GPU.

La relevancia actual esta en el segmento de modelos pequenos y especializados: frente a la tendencia de usar LLM gigantes para tareas de clasificacion, este modelo demuestra que un fine-tune de 3B con datos curados puede superar al base en la tarea objetivo y con un coste de despliegue minimo. La arquitectura subyacente es Mistral 3 con capacidad de vision (pipeline image-text-to-text), aunque el ajuste se aplico solo al modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, multimodal image-text-to-text) |
| Parametros totales | 3.849.090.048 (3,85 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en el despliegue vLLM de referencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Ministral 3 3B Instruct (BF16), un transformer denso de Mistral AI con torre de vision y proyector multimodal. El ajuste fino es completo (no LoRA) mediante Halo SFT con la receta `scamcheck/configs/ministral3-3b-scamcheck-v3.yaml`. La torre de vision y el proyector permanecen sin cambios respecto al modelo base; solo se entrena el modelo de lenguaje. El entrenamiento se ejecuto durante 1 epoca (598 pasos) con learning rate 1e-5, scheduler coseno, 20 pasos de warmup, batch efectivo de 32 conversaciones (8 x 2 de acumulacion x 2 GPU), longitud maxima de 4.096 tokens y semilla 42, sobre 2 x H100 en Modal.

El dataset combina 15.683 conversaciones de comprobacion de estafas (dataset `ksimback/scamcheck-data`) con 3.634 respuestas del modelo base a prompts generales, presumiblemente para mitigar el olvido catastrofico de capacidades generales. No se documenta el uso de RLHF ni DPO; el proceso es SFT supervisado. El prompt de sistema es parte fija del contrato de inferencia: el modelo espera exactamente el formato `VERDICT / TYPE / REASON / DO` y el mensaje envuelto entre `<<<` y `>>>`.

## Capacidades

- Clasificacion de mensajes en tres clases: scam, suspicious y safe, con salida estructurada y parseable.
- Tipificacion de la estafa en diez categorias: delivery, toll, bank, impersonation, prize, job, romance, tech-support, other y none.
- Explicacion en lenguaje llano (una o dos frases) del motivo del veredicto, orientada a usuarios no tecnicos.
- Recomendacion de accion concreta ("DO") para el receptor del mensaje.
- Procesamiento de SMS y correo electronico mediante el mismo prompt, diferenciando la etiqueta `Text message:` o `Email:`.
- Capacidad de vision heredada del modelo base (torre y proyector intactos), aunque no se documenta su uso para la tarea de deteccion de estafas.
- Capacidades generales de instruccion y matematicas parcialmente conservadas (GSM8K 0,7945, MMLU 0,6241, IFEval 0,5434).
- No se documenta soporte de tool calling ni de razonamiento multi-paso agentico.

## Casos de uso

- Filtro en aplicaciones de mensajeria movil: el modelo cabe en un telefono o portatil sin GPU y puede clasificar cada SMS entrante en el dispositivo, mostrando un aviso solo cuando el veredicto es scam o suspicious, con una tasa de falsos positivos del 1,8 % que mantiene la confianza del usuario.
- Pasarela de correo corporativo: integrado como paso previo al buzon, analiza el cuerpo del mensaje y devuelve veredicto y tipo de estafa, permitiendo etiquetar o cuarentenar mensajes de phishing con una deteccion del 97,3 % y sin abrir enlaces.
- Educacion y concienciacion: la salida REASON y DO sirve como material didactico para explicar por que un mensaje es fraudulento, util en programas de formacion de empleados o campanas de alfabetizacion digital.
- Atencion al cliente de entidades financieras: el modelo puede preclasificar los mensajes que los clientes reenvian como sospechosos, priorizando los casos reales y reduciendo el volumen de revision manual.
- Extension de navegador o cliente de correo: analisis en local del texto visible sin enviar datos a la nube, relevante por privacidad al tratarse de un modelo de 3,85 B ejecutable en CPU con cuantizacion.
- Investigacion sobre deteccion de fraude: el dataset y la receta de entrenamiento publicados permiten reproducir el ajuste y servir de linea base para experimentos con otros idiomas o dominios.
- Moderacion de marketplaces y foros: clasificacion de mensajes privados entre usuarios para detectar patrones de estafa romantica, premios o soporte tecnico falso.

## Benchmarks y rendimiento

Resultados sobre el conjunto held-out de 2.933 mensajes (`eval/heldout.jsonl`), decodificacion greedy, vLLM 0.32.0, mismo prompt y flags para ambos modelos.

| Metrica | Base | scamcheck-3b |
|---|---|---|
| Precision del veredicto (scam / suspicious / safe) | 0,4705 | 0,9584 |
| Mensajes legitimos marcados (falsas alarmas) | 0,8451 | 0,0182 |
| Estafas marcadas como scam o suspicious | 0,9971 | 0,9729 |
| AUROC | 0,8889 | 0,9976 |
| Estafas detectadas con tasa de falsa alarma del 5 % | 0,5732 | 0,9919 |
| Precision del tipo de estafa | 0,5944 | 0,8675 |

Otras comprobaciones, incluidas las que empeoran:

| Prueba | Base | scamcheck-3b |
|---|---|---|
| Bulwark Bench TR (345 reales, mayoritariamente turco): precision | 0,3768 | 0,7826 |
| Bulwark Bench TR: mensajes legitimos marcados | 0,9953 | 0,3458 |
| Bulwark Bench TR: estafas detectadas | 1,0000 | 0,9924 |
| Bulwark Bench TR: AUROC | 0,8521 | 0,9459 |
| Reddit r/Scams (45 reales; 42 estafas, 3 legitimos): precision | 0,4000 | 0,6667 |
| Reddit: estafas detectadas | 0,9286 | 0,8095 |
| Reddit: mensajes legitimos marcados (2 de 3 en ambos casos) | 0,6667 | 0,6667 |
| Reddit: AUROC | 0,8730 | 0,6746 |
| Reddit: estafas detectadas con falsa alarma del 5 % | 0,8095 | 0,3333 |
| GSM8K (lm-eval, extract flexible) | 0,7657 | 0,7945 |
| MMLU (lm-eval) | 0,6409 | 0,6241 |
| IFEval (lm-eval, prompt-level loose) | 0,6044 | 0,5434 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; el repo ocupa 7,7 GB.
- GPU recomendadas para servicio en BF16: una H100 o A100 de 40 GB para produccion con vLLM y contexto de 8.192 tokens; una RTX 4090 de 24 GB es suficiente para inferencia en BF16.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 o cualquier GPU con 12-16 GB o mas segun cuantizacion; en cuantizacion de 4 bits cabria en GPUs de 8 GB.
- Ejecucion sin GPU: el autor indica que el modelo esta pensado para correr en telefono o portatil sin GPU, lo que implica cuantizacion en CPU (aunque no se publican pesos GGUF en la informacion disponible).
- Despliegue de referencia con vLLM: `vllm serve ksimback/scamcheck-3b --config-format hf --load-format hf --tokenizer-mode hf --dtype bfloat16 --max-model-len 8192`.
- Alternativas de despliegue no documentadas por el autor: llama.cpp, Ollama o TGI requeririan conversion de pesos no publicada.
- Latencia y throughput: no disponible; el autor solo documenta el uso de vLLM 0.32.0 para la evaluacion.
- Entrenamiento: 2 x H100 en Modal, 598 pasos, 1 epoca.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scamcheck-3b | 3,85 B | 8.192 tokens | Deteccion de estafas en texto | apache-2.0 | Hugging Face |
| Ministral 3 3B Instruct (base) | 3,85 B | no disponible en la informacion | Instruccion general + vision | apache-2.0 | Hugging Face |
| Modelos de clasificacion de phishing especializados (BERT-like) | tipicamente 100-400 M | 512 tokens | Clasificacion binaria | variable | variable |

Frente al modelo base, scamcheck-3b mejora la precision de veredicto de 0,4705 a 0,9584 y reduce las falsas alarmas de 0,8451 a 0,0182, a costa de perder 6 puntos en IFEval y 1,7 en MMLU. No se dispone de comparaciones con otros modelos especializados en deteccion de estafas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en ingles en la practica: en mensajes mayoritariamente turcos sigue marcando el 34,6 % de los legitimos como fraudulentos.
- IFEval cae 6 puntos respecto al base (0,5434 frente a 0,6044), por lo que el seguimiento general de instrucciones es mas debil.
- Solo lee el texto: no abre enlaces ni consulta remitentes, de modo que una estafa bien construida desde un dominio que parece real puede pasar el filtro.
- La comprobacion con Reddit r/Scams es muy pequena (45 mensajes, solo 3 legitimos) y muestra peor ranking que el base (AUROC 0,6746 frente a 0,8730).
- Riesgo de alucinacion en la explicacion REASON: el modelo puede justificar un veredicto con detalles no presentes en el mensaje.
- Sesgos conocidos: no documentados por el autor; al entrenarse con datos de un unico dataset, puede sobrerrepresentar patrones concretos de estafas estadounidenses (IRS, USPS, T-Mobile).
- Es una ayuda, no una garantia: el propio autor recomienda contactar con la empresa por su app o web oficial ante cualquier duda.
- Licencia apache-2.0, que permite uso comercial sin restricciones adicionales, pero no se ofrece garantia ni soporte.
- El modelo exige un prompt de sistema y un formato de entrada muy concretos; usarlo fuera de ese contrato degrada la calidad de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksimback/scamcheck-3b
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/ksimback/scamcheck-data
- Codigo y receta de entrenamiento (Halo, directorio `scamcheck/`): https://github.com/ksimback/halo
- Repositorio del framework Halo: https://github.com/whitecircle/halo
- Modelo base Ministral 3 3B Instruct: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Perfil del autor en GitHub: https://github.com/ksimback
- Perfil del autor en X: https://x.com/ksimback
