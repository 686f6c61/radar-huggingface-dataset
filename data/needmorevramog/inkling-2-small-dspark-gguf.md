# needmorevramog/Inkling-2-Small-DSpark-GGUF

## Resumen

Inkling-2-Small DSpark es un modelo borrador (*draft model*) para decodificación especulativa, derivado del cabezal MTP/DSpark de 5 capas que acompaña a thinkingmachines/Inkling-2-Small. No es un modelo conversacional autónomo: su función es proponer tokens candidatos que el modelo objetivo Inkling-2-Small verifica, de modo que la salida final es idéntica a la que se obtendría sin él y solo cambia la velocidad de generación. Lo publica el usuario needmorevramog en formato GGUF con cuantización Q8_0, pensado para el motor llama.cpp en su variante `dflash`.

El interés práctico está en el ahorro de memoria y el ligero incremento de velocidad frente al borrador BF16 original: ocupa 1,99 GiB de VRAM en lugar de 3,43 GiB y cada paso de borrado resulta aproximadamente un 3 % más rápido, manteniendo una tasa de aceptación prácticamente idéntica (diferencias de un punto porcentual). Con 1.711.710.384 parámetros reales según safetensors y un repositorio de 1,9 GB, es una pieza de infraestructura de inferencia, no un modelo de propósito general.

Su relevancia actual es acotada pero clara: permite desplegar decodificación especulativa con Inkling-2-Small en configuraciones donde la VRAM es escasa, como el montaje multi-GPU documentado por el autor (una RTX 3090 y siete RTX 5060 Ti en paralelo de tensores). La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque su utilidad está condicionada a disponer del modelo objetivo y de un motor compatible con el formato `dflash`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP/DSpark de 5 capas (borrador de decodificacion especulativa) sobre transformer; layout GGUF `dflash` de llama.cpp |
| Parametros totales | 1.711.710.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; validado con contexto de 32K en el modelo objetivo |
| Tipos de cuantizacion | Q8_0 (matrices de capa), BF16 (cabezal Markov), F32 (normalizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`dspark-Inkling-2-Small-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es el cabezal de predicción multi-token (MTP, *multi-token prediction*) de 5 capas que acompaña a Inkling-2-Small, también denominado DSpark. Se ha convertido al layout GGUF `dflash` que emplea llama.cpp para borradores de decodificación especulativa y se ha cuantizado a Q8_0 en las matrices de capa, manteniendo el cabezal Markov en BF16 y las normalizaciones en F32. No se trata de un transformer completo entrenado de forma independiente, sino de un componente entrenado junto al modelo base para anticipar varios tokens futuros.

El autor no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos no están disponibles. La innovación técnica relevante es el propio mecanismo de decodificación especulativa: el borrador propone tokens que el modelo objetivo verifica uno a uno, garantizando que la respuesta final sea la misma con o sin borrador. El autor reporta además que combinó el borrador con *prompt lookup* durante las mediciones.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa junto a Inkling-2-Small; no genera respuestas por sí mismo.
- Verificación garantizada por el modelo objetivo: la salida es idéntica con o sin el borrador, solo cambia la velocidad.
- Aceleración medida en cuatro tipos de prompt: código, prosa, edición y llamada a herramienta.
- Compatibilidad con el motor Maya (`maya-ik2`) mediante el flag `--draft` y el modo `--drafting on`.
- Integración con *prompt lookup* para mejorar la tasa de aceptación.
- No dispone de tool calling, razonamiento multi-step, visión, audio ni capacidades multilingües propias; esas funciones residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia de Inkling-2-Small en producción: se coloca junto al modelo objetivo en Maya y se activa el borrado, reduciendo el coste por token generado sin alterar las respuestas.
- Despliegue en entornos con VRAM limitada: al ocupar 1,99 GiB frente a 3,43 GiB del borrador BF16, libera aproximadamente 1,4 GiB que pueden destinarse a mayor contexto o a más capas del modelo objetivo.
- Servidores multi-GPU de gama consumer: el montaje documentado con una RTX 3090 y siete RTX 5060 Ti en paralelo de tensores se beneficia del menor peso del borrador y del 3 % adicional de velocidad por paso.
- Generación de código asistida: con una tasa de aceptación del 73 % en prompts de código, es adecuado para pipelines de autocompletado donde la latencia importa.
- Edición de texto y refactorización: la tasa de aceptación del 79 % en prompts de edición lo hace idóneo para herramientas de reescritura y parcheo de documentos.
- Agentes con llamadas a herramientas: la aceptación del 75 % en prompts de tool call permite acelerar bucles de agente que encadenan invocaciones.
- Evaluación comparativa de borradores: sirve para medir el impacto de cuantizar el borrador a Q8_0 frente a BF16 en un despliegue concreto antes de adoptarlo.

## Benchmarks y rendimiento

Mediciones del autor con Inkling-2-Small IQ1_S-mix en 8 GPUs (RTX 3090 + 7x RTX 5060 Ti, paralelo de tensores), contexto de 32K, decodificación greedy, borrador junto con prompt lookup:

| Prompt | Borrador BF16 (tok/s) | Borrador Q8_0 (tok/s) | Aceptados BF16 / Q8_0 |
|---|---|---|---|
| Código | 55,0 | 54,8 | 74 % / 73 % |
| Prosa | 44,0 | 44,7 | 58 % / 57 % |
| Edición | 60,1 | 61,2 | 79 % / 79 % |
| Tool call | 62,0 | 63,3 | 74 % / 75 % |

Consumo de VRAM: 1,99 GiB (Q8_0) frente a 3,43 GiB (BF16). Los tokens de salida fueron idénticos en todas las ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con la naturaleza del modelo: no es evaluable como modelo de lenguaje autónomo.

## Requisitos de hardware

- VRAM para el borrador: 1,99 GiB en Q8_0 (3,43 GiB en la variante BF16 equivalente).
- VRAM total: la del modelo objetivo Inkling-2-Small más 1,99 GiB para el borrador; el autor empleó una configuración de 8 GPUs con paralelo de tensores para el modelo objetivo en IQ1_S-mix.
- GPU recomendadas: el montaje medido usa RTX 3090 y RTX 5060 Ti; no se documentan pruebas con A100, H100 ni RTX 4090.
- GPU consumer: sí cabe el borrador en cualquier GPU con al menos 2 GiB libres, pero el requisito real lo impone el modelo objetivo.
- Opciones de despliegue: motor Maya (`maya-ik2`) con `--draft` y `--drafting on`; formato GGUF `dflash` de llama.cpp. No se documenta compatibilidad con vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 54,8 a 63,3 tok/s según tipo de prompt en la configuración medida; cada paso de borrado aproximadamente un 3 % más rápido que con BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | VRAM | Aceptación (código) | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Small DSpark Q8_0 (este) | 1,71 B | GGUF `dflash` Q8_0 | 1,99 GiB | 73 % | Apache 2.0 |
| Inkling-2-Small MTP BF16 | no disponible | GGUF BF16 | 3,43 GiB | 74 % | Apache 2.0 |

No se dispone de información sobre otros borradores de decodificación especulativa comparables para Inkling-2-Small ni sobre alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de propósito general: sin el modelo objetivo Inkling-2-Small no produce respuestas útiles.
- Requiere un motor compatible con el layout GGUF `dflash`; el autor solo documenta Maya. Otros motores como llama.cpp estándar, vLLM u Ollama pueden no cargarlo.
- Las tasas de aceptación dependen del dominio: la prosa ronda el 57-58 %, bastante por debajo del código, la edición y las tool calls (73-79 %), por lo que la ganancia de velocidad es menor en texto libre.
- Las mediciones proceden de una única configuración de hardware (8 GPUs consumer, IQ1_S-mix del modelo objetivo, contexto 32K); el rendimiento en otros montajes puede diferir.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del borrador; al heredar del modelo base, cualquier sesgo de este se refleja en la salida verificada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Small antes de desplegar en producción.
- El repositorio tiene un mantenimiento mínimo (0 likes, 133 descargas, actualizado un minuto después de su creación), sin garantías de soporte ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/needmorevramog/Inkling-2-Small-DSpark-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
