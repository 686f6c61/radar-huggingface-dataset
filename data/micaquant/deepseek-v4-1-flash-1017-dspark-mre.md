# MicaQuant/DeepSeek-V4.1-Flash-1017-DSpark-MRE

## Resumen

DeepSeek-V4.1-Flash-1017-DSpark-MRE es un modulo drafter de decodificacion especulativa, no un modelo de lenguaje completo. Lo publica MicaQuant y deriva del modelo base DeepSeek-V4.1-Flash-1017 de DeepSeek. Concretamente, es una cuantizacion selectiva del drafter DSpark (arquitectura `dflash`) de tres bloques que acompana al modelo principal: predice varios tokens candidatos que el modelo troncal verifica despues, acelerando la generacion sin alterar la distribucion de salida del modelo verificado.

La innovacion reside en el metodo Mica Routed-Expert (MRE): en lugar de cuantizar uniformemente todos los tensores del drafter a 2 bits, solo comprime los 9 tensores de expertos enrutados del MoE (95,53 % de los parametros) a IQ2_XXS (2,0625 bpw), mientras que los 69 tensores restantes (atencion, expertos compartidos, cabezas Markov, routers, normas) se mantienen en Q8_0, BF16 o F32. El resultado es un fichero GGUF de 4,26 GB con una precision efectiva de 2,393 bpw, frente a los aproximadamente 15 GB de la version Q8_0.

El modulo tiene 14.225 millones de parametros y esta pensado para usarse junto a cualquier troncal GGUF de DeepSeek-V4.1-Flash-1017 en el runtime Project Maya. Su relevancia practica es que reduce drasticamente el coste de memoria del drafter en GPUs de consumo (16-32 GB de VRAM), manteniendo la calidad de aceptacion de borradores gracias a la preservacion de las capas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (`dflash`), drafter de decodificacion especulativa con 3 bloques, 128 expertos enrutados por bloque y cabeza Markov |
| Parametros totales | 14.225.362.146 (14,225 B) |
| Parametros activos | no disponible (el dato de expertos activos por token no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), Q8_0 (atencion y expertos compartidos), BF16 (cabezas Markov), F32 (routers, HC, confidence, normas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`DSpark-MRE-IQ2_XXS.gguf`) |

## Arquitectura y entrenamiento

El modulo es un drafter de decodificacion especulativa de tres bloques con arquitectura `dflash`, compuesto por 128 expertos enrutados por bloque y una cabeza de prediccion Markov. No es un modelo entrenado desde cero por MicaQuant: es una recuantizacion del drafter DSpark original publicado por DeepSeek como parte de DeepSeek-V4.1-Flash-1017. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La contribucion tecnica del repositorio es el esquema de cuantizacion hibrida MRE. Los 9 tensores `ffn_{gate,up,down}_exps.weight` de los bloques 0 a 2 (13.590 millones de parametros, 95,53 % del total) se comprimen a IQ2_XXS con 2,0625 bpw y ocupan 3.503,55 MB (82,33 % del fichero). Los 24 tensores de atencion (0,381 B) se mantienen en Q8_0 con normas y sinks en F32; los 9 tensores de expertos compartidos (0,106 B) en Q8_0; las 2 cabezas Markov (0,066 B) en BF16; y los 34 tensores de routers, hyper-connections, confidence heads, normas y `fc` (0,082 B) en F32 o Q8_0. En total, 78 tensores que suman 4.255,75 MB. El coste de mantener el backbone sin cuantizar agresivamente es de solo +0,33 bpw (unos 750 MB), lo que preserva la tasa de aceptacion de borradores.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa: propone secuencias cortas (sufijos de hasta 3 tokens con `--suffix-draft 3`) que el modelo troncal verifica.
- Aceleracion de inferencia del modelo principal DeepSeek-V4.1-Flash-1017 sin modificar su distribucion de salida verificada.
- Compatibilidad independiente del troncal: funciona con cualquier GGUF de DeepSeek-V4.1-Flash-1017 (UD-IQ1_S, UD-IQ1_M, UD-Q2_K_XL, UD-Q4_K_XL, UD-Q8_K_XL, etc.).
- Prediccion Markov de tokens mediante cabezas dedicadas en BF16.
- Soporte de configuracion de confianza de borrador (`--dspark-conf`) y de reparto de expertos entre VRAM y CPU (`DS4_DRAFT_VRAM`).
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, no soporta tool calling ni agentes por si solo, y sus capacidades multilingues dependen del troncal, no del drafter.
- No dispone de vision, audio ni modo de razonamiento extendido propio.

## Casos de uso

- Aceleracion de inferencia local en GPU de consumo: con 4,26 GB, el drafter cabe junto a troncales cuantizados en GPUs de 16-32 GB, permitiendo decodificacion especulativa alli donde el drafter Q8_0 de ~15 GB no cabria. Se configura con `DS4_DRAFT_VRAM=32,24,16` para ajustar el reparto de expertos.
- Servicio de chatbot de baja latencia: al reducir el tiempo por token verificado, mejora el throughput percibido en conversaciones multi-turno con el troncal DeepSeek-V4.1-Flash-1017.
- Generacion de codigo interactiva: en asistentes de autocompletado o pair programming, la decodificacion especulativa reduce la latencia de emision de bloques de codigo, manteniendo la verificacion estricta del troncal.
- Despliegue en estaciones de trabajo con una sola GPU: el reparto hibrido VRAM/CPU (`DS4_MARKOV_Q8=1`, `DS4_DRAFT_VRAM`) permite ejecutar el drafter en equipos modestos sin renunciar a la aceleracion.
- Investigacion sobre decodificacion especulativa: sirve como referencia reproducible de cuantizacion selectiva por expertos enrutados, comparando tasas de aceptacion frente al drafter original.
- Pipelines de evaluacion y benchmarking: al no alterar la distribucion verificada, permite medir el impacto de la compresion del drafter en latencia y tasa de aceptacion de forma aislada.
- Integracion en entornos Project Maya: cualquier pack `maya-ds4` puede incorporar este fichero como drafter con `--dspark on`, sin reempaquetar el troncal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion de borradores, speedups medidos ni comparaciones cuantitativas con el drafter Q8_0 original.

## Requisitos de hardware

- VRAM estimada para el drafter: 4,26 GB en disco; en VRAM depende del reparto configurado. La model card sugiere `DS4_DRAFT_VRAM=32,24,16` para GPUs de 16-32 GB, manteniendo los expertos mas calientes en VRAM y el resto en CPU.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB) y GPUs profesionales A100/H100 si se comparte espacio con el troncal.
- Cabe en GPU de consumo: si, en el rango de 16-32 GB de VRAM, siempre que el troncal cuantizado quepa en el espacio restante.
- Opciones de despliegue: runtime Project Maya (`maya-ds4`) con `--dspark on`; motores compatibles con `dflash`. No se indica soporte de vLLM, llama.cpp u Ollama para este modulo especifico.
- Latencia y throughput: no disponibles. El autor afirma que la compresion afecta solo a la tasa de aceptacion y a la latencia, no a la distribucion de salida verificada, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Precision efectiva | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DSpark-MRE-IQ2_XXS (este) | Drafter DSpark cuantizado | 14,225 B | 2,393 bpw | 4,26 GB | MIT | Hugging Face |
| DSpark Q8_0 (Unsloth) | Drafter DSpark original | 14,225 B | ~8 bpw | ~15 GB | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (troncal) | Modelo MoE completo | no disponible | variable segun cuantizacion | no disponible | MIT | Hugging Face |

No se dispone de informacion sobre otros drafters comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un troncal DeepSeek-V4.1-Flash-1017 y un runtime compatible (Project Maya o motores `dflash`); no puede usarse de forma aislada.
- La cuantizacion a IQ2_XXS de los expertos enrutados puede reducir la tasa de aceptacion de borradores frente al drafter Q8_0, lo que se traduce en menor speedup, aunque no degrada la salida verificada del troncal.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas propias; estos dependen del modelo troncal.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su calidad o estabilidad.
- La licencia MIT del modulo no exime de cumplir la licencia del modelo base DeepSeek-V4.1-Flash-1017 (tambien MIT segun la model card); conviene verificar los terminos del troncal para uso comercial en produccion.
- El ajuste de reparto VRAM/CPU (`DS4_DRAFT_VRAM`, `DS4_MARKOV_Q8`) es manual y especifico del runtime; una configuracion incorrecta puede provocar desbordamiento de memoria o perdida de aceleracion.
- No hay datos publicados de latencia, throughput ni benchmarks que permitan garantizar un speedup concreto en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MicaQuant/DeepSeek-V4.1-Flash-1017-DSpark-MRE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Troncal GGUF de referencia (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Runtime Project Maya: https://github.com/mw00/project-maya
