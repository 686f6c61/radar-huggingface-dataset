# gong0907/Qwen4-35B-A3B-TableReserve-LoRA

## Resumen

Qwen4-35B-A3B-TableReserve-LoRA es un adaptador LoRA de caracter experimental publicado por el usuario gong0907 sobre el modelo base Qwen/Qwen4-35B-A3B. El adaptador se ha entrenado con un unico objetivo acotado: mejorar el calculo aritmetico exacto en forma de fraccion reducida y las probabilidades hipergeometricas dentro de respuestas JSON. Segun la model card, el backbone Qwen4-35B-A3B en BF16 permanece congelado y solo se actualiza una capa de salida de rango 16 con alpha 32.

El entrenamiento se realizo en una unica GPU MetaX C550 de 64 GB y cubre 101 recalculaciones completas para el adaptador SFT y 35 pares de continuaciones para el adaptador DPO, que se entrenan de forma independiente y no se suman. El autor lo describe explicitamente como un estudio de investigacion con cobertura limitada, sin garantia de mejora en capacidades generales. Su relevancia es acotada: sirve como caso reproducible de ajuste fino de bajo rango sobre un MoE de 35B parametros totales y 3B activos, y como ejemplo de evaluacion local muy pequena (32 prompts) sobre tareas de aritmetica exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el backbone MoE Qwen4-35B-A3B congelado en BF16 |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35B totales) |
| Parametros activos | No disponible (el modelo base es MoE con 3B activos segun su nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, rango 16, alpha 32) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 que actualiza unicamente la capa de salida del modelo base Qwen4-35B-A3B, que se mantiene congelado en BF16. El autor indica que el entrenamiento se ejecuto en una sola GPU MetaX C550 de 64 GB y que el adaptador SFT se entreno con 101 identificadores de tabla adicionales. El adaptador DPO parte de una inicializacion LoRA con cero actualizaciones, usa probabilidades logaritmicas sumadas sobre ambas continuaciones completas, beta 0.1, una epoca y batch de tamano uno, tomando como referencia la cabeza BF16 original congelada.

Los dos adaptadores (SFT y DPO) se entrenaron de forma independiente y sus pesos se guardan por separado, sin apilarse. La carga debe hacerse con PEFT contra la revision fijada del modelo base `c93e56b88723044caa5fb44d752795e41f7a0cc8`, y el autor advierte explicitamente de no fusionar el adaptador antes de realizar pruebas independientes. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en chino sobre el modelo base Qwen4-35B-A3B.
- Calculo aritmetico racional con salida en fraccion reducida exacta (objetivo declarado del adaptador).
- Calculo de probabilidades hipergeometricas en formato JSON con referencia exacta.
- Generacion de objetos JSON planos evaluables mediante extraccion del ultimo objeto de respuesta.
- El adaptador no anade tool calling, function calling, capacidades de agente, vision ni audio; esas capacidades dependerian exclusivamente del modelo base, no documentadas aqui.
- No se documenta modo de razonamiento extendido (thinking) en el adaptador; la evaluacion se realizo con thinking desactivado.

## Casos de uso

- Evaluacion de investigacion sobre ajuste fino de bajo rango: el adaptador sirve para reproducir el estudio Qwen4-RepairLab y comparar SFT frente a DPO sobre la misma tarea de aritmetica exacta.
- Generacion de fracciones reducidas exactas en pipelines de verificacion: puede utilizarse como componente experimental para producir respuestas JSON con fracciones y validarlas contra una referencia computada.
- Calculo de probabilidades de muestreo sin reemplazo: util en prototipos de ejercicios de estadistica donde se exige una fraccion exacta en lugar de un decimal.
- Banco de pruebas de extraccion JSON: el adaptador permite medir la tasa de objetos JSON validos tras parada normal, tal como hace la evaluacion local de 32 prompts.
- Estudio de alineacion DPO en dominios estrechos: los 35 pares de continuaciones permiten analizar el efecto de DPO con beta 0.1 sobre una cabeza congelada.
- Base para experimentos de continuacion de entrenamiento: el repositorio GitHub del autor incluye estudios de continuacion que pueden reutilizar este adaptador como punto de partida.
- Docencia y divulgacion tecnica: ejemplo concreto de LoRA de rango 16 sobre un MoE de gran tamano entrenado en hardware no NVIDIA (MetaX C550).

## Benchmarks y rendimiento

Evaluacion local del autor sobre 32 prompts nuevos (16 de aritmetica racional y 16 de probabilidades hipergeometricas), decodificacion greedy, thinking desactivado, maximo 512 tokens de salida, semilla 731230. Se exige que el objeto JSON coincida con la referencia exacta, incluida la cadena de fraccion reducida.

| Brazo | Exacto / 32 | Extraido / 32 | JSON / 32 | Longitud / 32 |
|---|---:|---:|---:|---:|
| base | 0 | 23 | 3 | 2 |
| reserve | 0 | 22 | 5 | 2 |
| dpo | 0 | 24 | 3 | 1 |

Ninguno de los tres brazos logra respuestas exactas en esta evaluacion. El autor advierte de que se trata de una evaluacion local pequena y que no representa benchmarks publicados de matematicas.

## Requisitos de hardware

- El adaptador se entreno en una unica GPU MetaX C550 de 64 GB; ese es el unico requisito de hardware documentado.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B en BF16 o cuantizado.
- GPU recomendadas: no disponible; el autor solo cita MetaX C550.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria PEFT contra la revision fijada del modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TableReserve-LoRA | Adaptador LoRA sobre base 35B-A3B | No disponible | Apache 2.0 | Hugging Face y ModelScope | Experimental, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Hugging Face | Modelo base congelado sobre el que se aplica el adaptador |
| Otros adaptadores LoRA de la misma serie | No disponible | No disponible | No disponible | GitHub Qwen4-RepairLab | El autor menciona estudios de continuacion; no se detallan cifras |

No se dispone de datos de benchmarks publicos ni de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura muy limitada: el adaptador SFT se entreno con 101 recalculaciones y el DPO con 35 pares; el autor lo declara explicitamente como estudio de investigacion.
- Resultado nulo en la evaluacion local: 0/32 respuestas exactas en los tres brazos; la mejora sobre el modelo base no esta demostrada.
- El autor advierte de que no garantiza mejoras en capacidades generales y recomienda inspeccionar las predicciones por pregunta antes de adoptarlo.
- El adaptador solo actualiza la capa de salida; no modifica las capas del backbone, por lo que no puede corregir errores de razonamiento internos.
- No debe fusionarse con el modelo base antes de pruebas independientes, segun la model card.
- Los datos de entrenamiento tienen interseccion con el archivo ya publicado, por lo que el numero de muestras no debe interpretarse como datos nuevos.
- Idioma declarado unicamente chino; no hay evidencia de comportamiento en castellano.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende tambien de la licencia y condiciones del modelo base Qwen4-35B-A3B, no documentadas aqui.
- Riesgo de alucinacion en aritmetica y probabilidades: la evaluacion muestra que el modelo produce objetos JSON validos (hasta 5/32 en el brazo reserve) sin que el valor sea exacto.
- Repositorio con 0 descargas y 0 likes; sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/gong0907/Qwen4-35B-A3B-TableReserve-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub del estudio: https://github.com/VanGong1999/Qwen4-RepairLab/tree/main/studies/continuation
- ModelScope: https://modelscope.cn/models/gongfan990/Qwen4-35B-A3B-TableReserve-LoRA
