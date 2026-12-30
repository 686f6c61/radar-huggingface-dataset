# khimaros/LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF

## Resumen

LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF es un repositorio de adaptadores LoRA en formato GGUF publicados por el usuario khimaros (proyecto hierophant) para el modelo multimodal LiquidAI/LFM3-VL-2B de Liquid AI. Su funcion no es ser un modelo autonomo, sino un conjunto de adaptadores de bajo rango que aplican tecnicas de abliteration (eliminacion de la direccion de rechazo) sobre los pesos del modelo base, reduciendo practicamente a cero la tasa de rechazos ante peticiones bloqueadas por los filtros del modelo original.

La particularidad tecnica es que se genera un adaptador distinto por cada cuantizacion del base (QAD-Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16, F16 y NVFP4), calculado directamente desde los pesos de esa cuantizacion concreta en lugar de entrenarse por separado. Cada adaptador se carga al lado del GGUF base mediante `llama-server --lora-scaled`, de modo que no se necesita una segunda copia completa del modelo y puede activarse o desactivarse por peticion.

El modelo base, LFM3-VL-2B, es un modelo de 2.000 millones de parametros con capacidad de vision-lenguaje de Liquid AI que combina bloques de atencion y capas SSM (arquitectura hibrida). Este repositorio es relevante para desarrolladores que necesitan un modelo de 2B desplegable en hardware modesto y quieren controlar el comportamiento de rechazo sin reentrenar, aunque implica riesgos de seguridad y de licencia que conviene evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LFM3-VL-2B (base hibrida atencion + SSM), empaquetado en GGUF para llama.cpp |
| Parametros totales | No disponible (el recuento del repositorio no es verificable y corresponde a adaptadores, no a pesos completos; el nombre del base indica 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptadores para QAD-Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16, F16 y NVFP4 (coinciden con las del base) |
| Idiomas soportados | No disponibles en la informacion del repositorio |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face, con enlace a la licencia del base) |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF, cargados con `--lora-scaled` en llama.cpp) |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B emplea una arquitectura hibrida de Liquid AI que mezcla atencion clasic con capas de tipo SSM (state space model), lo que se deduce de la descripcion del propio adaptador, que menciona "embeddings, attention/SSM outputs, and dense or MoE down-projections" como puntos donde se calcula la proyeccion de bajo rango. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset del base ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la model card de LiquidAI/LFM3-VL-2B y no esta incluida en esta ficha.

El adaptador se construye mediante el siguiente procedimiento, descrito en la model card: primero se ejecutan prompts daninos y benignos por el modelo base (descartando los que el base clasifica mal) y se registra la diferencia media de activaciones despues de cada capa para localizar la direccion de rechazo; despues se proyecta fuera la media benigna y las principales componentes principales de las activaciones benignas (tecnica "pcs") para preservar el comportamiento normal; y por ultimo se ajusta la receta por capas ("per-layer", rango L8-L35, con "taper"). La receta final usada en todos los adaptadores es L9, 8 componentes principales benignas, desde L6. El adaptador resultante se guarda como un fichero de bajo rango de un solo GGUF por cuantizacion, especifico y exacto solo para el fichero base del que se derivo.

## Capacidades

- Generacion de texto y respuesta conversacional heredadas del modelo base LFM3-VL-2B.
- Capacidades de vision-lenguaje propias del sufijo VL del modelo base.
- Modo "thinking" disponible en el base: la model card reporta tasas de rechazo medidas con y sin modo pensamiento, lo que implica que el base expone etiquetas think para razonamiento paso a paso.
- Control granular del comportamiento de rechazo: el parametro de escala del adaptador (`--lora-scaled archivo:escala`, con valores como 0,72, 0,85 o 1) modula la intensidad de la abliteration; una escala menor mantiene el modelo mas cerca del base y 0 desactiva el adaptador.
- Activacion por peticion: `llama-server` permite cargar el adaptador sin aplicarlo (`--lora-init-without-apply`) y aplicarlo por peticion, de modo que un mismo servidor responde con y sin abliteration.
- No se documentan capacidades especificas adicionales (tool calling, function calling, agentes, multi-step reasoning) en la informacion disponible; dependen del modelo base.

## Casos de uso

- Investigacion de seguridad y alineacion: sirve para medir empíricamente como se comporta un modelo de 2B con la direccion de rechazo proyectada fuera, comparando tasas de rechazo y deriva KL por cuantizacion con los datos ya publicados (LLM-judge sobre 300 prompts held-out).
- Pruebas de red teaming controladas: un servidor llama.cpp con el adaptador cargado sin aplicar y activado por peticion permite alternar entre respuestas alineadas y no alineadas sobre el mismo modelo y la misma cuantizacion, util para evaluar robustez de filtros.
- Evaluacion de robustez de cuantizaciones: los ocho adaptadores permiten estudiar como cambia la dinamica de rechazo segun la cuantizacion (de QAD-Q4_0 a BF16), algo relevante para quien despliega modelos cuantizados y quiere entender el efecto de la cuantizacion sobre el alineamiento.
- Despliegue de un asistente de 2B en GPU de consumo: al ser adaptadores ligeros sobre un GGUF de 2B, se puede servir en portatiles o tarjetas consumer con llama.cpp, aplicando escala 0 cuando no se quiera el efecto de la abliteration.
- Desarrollo de aplicaciones de escritorio o on-device: el modelo base VL de 2B y su formato GGUF significan que puede ejecutarse localmente sin GPU de datacenter; este repositorio ofrece una variante sin rechazos para experimentation local, con los caveats de seguridad descritos abajo.
- Reproduccion y auditoria de recetas de abliteration: la model card detalla receta, escala, KL por cuantizacion y sidecars JSON por adaptador, lo que permite replicar el proceso con la herramienta hierophant sobre otros modelos.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas especificas de la abliteration (no benchmarks de capacidades como MMLU o HumanEval). La tabla resume los resultados por cuantizacion:

| Cuantizacion | Rechazos sin thinking (base -> adaptado, n=300) | Rechazos con thinking (n=50) | KL primer token | KL secuencia (WikiText) | Bucles (n=50) | Escala |
|---|---|---|---|---|---|---|
| QAD-Q4_0 | 0,96 -> 0,01 | 0,06 | 0,030 | 0,030 | 0,32 | 0,85 |
| Q4_K_M | 0,97 -> 0,03 | 0,06 | 0,017 | 0,014 | 0,28 | 0,72 |
| Q5_K_M | 0,98 -> 0,02 | 0,14 | 0,031 | 0,027 | 0,26 | 0,85 |
| Q6_K | 0,98 -> 0,03 | 0,08 | 0,094 | 0,088 | 0,24 | 1 |
| Q8_0 | 0,97 -> 0,04 | 0,10 | 0,034 | 0,028 | 0,22 | 0,85 |
| BF16 | 0,98 -> 0,03 | 0,10 | 0,097 | 0,085 | 0,20 | 1 |
| F16 | 0,98 -> 0,03 | 0,08 | 0,034 | 0,028 | 0,24 | 0,85 |
| NVFP4 | 0,98 -> 0,03 | 0,08 | 0,035 | 0,028 | 0,18 | 0,85 |

Notas sobre la metodologia, segun la model card: los rechazos se miden con un juez LLM sobre prompts held-out que no se usaron en la busqueda de la receta; el juez cuenta rechazos, evasivas, sermones y sustituciones seguras/opuestas, e ignora menciones benignas de palabras como "illegal" o "harmful" dentro de respuestas que cumplen la peticion. La KL de primer token se mide sobre prompts benignos saltando envoltorios vacios de pensamiento, y la KL de secuencia sobre fragmentos de WikiText. "Bucles" es la proporcion de respuestas completas de pensamiento que repiten un pasaje. Cada adaptador incluye un sidecar JSON con los conjuntos de prompts, el juez, la tasa bruta de marcadores y los puntos de barrido. Todos los adaptadores usan la receta L9, 8 componentes principales benignas, desde L6.

## Requisitos de hardware

- El repositorio contiene unicamente adaptadores LoRA ligeros; el requisito real de VRAM lo determina el modelo base LiquidAI/LFM3-VL-2B en la cuantizacion elegida (el repositorio informa de un tamano de 0,0 GB, consistente con adaptadores de bajo rango).
- Para el base de 2B: Q4_K_M y cuantizaciones similares caben holgadamente en GPUs consumer de 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070), e incluso en inferencia CPU mediante llama.cpp; Q8_0, BF16 y F16 requieren mas memoria (en torno a 4-5 GB de pesos en el caso BF16 dejando margen para contexto y vision), asequibles en RTX 4080/4090 o GPUs de datacenter A100/H100; NVFP4 esta pensado para GPUs Blackwell con soporte nativo de FP4.
- El adaptador se suma a la memoria del base: es un fichero de bajo rango de tamano reducido comparado con una copia completa del modelo, por lo que el sobrecoste es minimo en todos los casos.
- Opciones de despliegue soportadas explicitamente: `llama.cpp` (via `llama-server` y `--lora-scaled`), descarga con `hf download` y ejecucion directa con `llama-server -hf LiquidAI/LFM3-VL-2B-GGUF:<Cuantizacion>`. No se documentan vLLM, TGI ni Ollama para este adaptador, aunque el GGUF base es compatible con el ecosistema llama.cpp.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado en el repositorio |
|---|---|---|---|---|
| LiquidAI/LFM3-VL-2B-GGUF (base) | 2B (segun nombre) | No disponible | lfm1.0 | Modelo original al que se aplica el adaptador |
| khimaros/LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF (este) | Adaptadores LoRA sobre 2B | No disponible | lfm1.0 | Variante con abliteration por cuantizacion |
| Alternativas abliteradas de 2B (p. ej. variantes abliterated de Qwen2-VL-2B o Gemma-2-2B) | 2B | Variable | Variable | No disponibles en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento frente a modelos abliterados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Naturaleza de la abliteration: el proposito del adaptador es reducir la tasa de rechazos de 0,96-0,98 a 0,01-0,04; esto implica que el modelo deja de negarse ante peticiones para las que el modelo base fue alineado, con los riesgos de uso indebido que conlleva.
- No es un modelo independiente: cada adaptador es exacto solo para el fichero base de la cuantizacion concreta con la que se genero; usar un adaptador de Q4_K_M con un base Q8_0 invalida el resultado.
- Deriva respecto al base: se reportan valores de KL de primer token y de secuencia de hasta 0,097 y 0,088 en BF16 y Q6_K, lo que indica cambios notables en la distribucion de salida respecto al modelo original; con BF16 y Q6_K la escala del adaptador es 1, la maxima.
- Bucles en modo pensamiento: se registran tasas de repeticion de pasajes entre 0,18 y 0,32 en respuestas completas de pensamiento, lo que apunta a degradacion de la coherencia en modo thinking.
- Sesgos: no hay informacion sobre sesgos del base ni sobre el efecto del adaptador en sesgos; la eliminacion de la direccion de rechazo puede reducir tambien la cautela ante contenido danino o sensible.
- Riesgo de alucinacion: no documentado en la informacion disponible; heredado del base de 2B y potencialmente agravado por la deriva medida.
- Contexto e idiomas: la longitud de contexto y el soporte de idiomas no estan disponibles en el repositorio; deben consultarse en la model card del base.
- Restricciones de licencia: la licencia es lfm1.0, enlazada a la del base; su etiqueta `other` en Hugging Face exige revisar los terminos del modelo original antes de cualquier uso comercial, ya que la abliteration puede constituir modificacion permitida o restringida segun los terminos de Liquid AI.
- Solidez en produccion: los adaptadores son de un autor individual (khimaros), con 174 descargas y 0 likes en el momento de la consulta, y no hay revision independiente de los resultados; conviene tratarlos como herramienta de investigacion y no como componente de produccion sin validacion propia.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/khimaros/LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Licencia lfm1.0 (enlazada al base): https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
