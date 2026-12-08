# Gen4536/Glistening-Gem-31B-v2.2-exl3

## Resumen

Glistening-Gem-31B-v2.2-exl3 es una coleccion de cuantizaciones en formato EXL3 (ExLlamaV3) del modelo Glistening-Gem-31B-v2.2, un merge de modelos orientado a roleplay desarrollado por sophosympatheia. La publica el usuario Gen4536 en Hugging Face y su proposito es poner a disposicion de los usuarios de ExLlamaV3 una version ejecutable del modelo base, que no contaba con cuantizaciones EXL3 ni con cuantizaciones oficiales del autor original. El modelo base esta construido sobre la familia Gemma (la model card lo etiqueta como "gemma4") y tiene aproximadamente 31 mil millones de parametros.

El repositorio incluye tres artefactos de cuantizacion (2.00 bpw, 3.00 bpw y 5.00 bpw) calibrados especificamente con un conjunto de datos de roleplay, con el objetivo de preservar la calidad del modelo original en GPUs de consumo con VRAM limitada (12 GB, 16 GB y 24+ GB respectivamente). El autor del quant documenta un estudio comparativo de divergencia KL frente a cuantizaciones por defecto y frente a GGUFs de terceros (mradermacher), lo que aporta datos concretos sobre la perdida de calidad introducida por cada nivel de cuantizacion.

Es relevante ahora porque cubre un hueco practico: los usuarios de ExLlamaV3 que querian ejecutar Glistening Gem v2.2 no tenian artefactos disponibles, y las tarjetas de 12 GB solo podian recurrir a GGUFs de 2 bits de terceros. La licencia Apache-2.0 del modelo base se mantiene en estas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma; etiquetada como "gemma4" en la model card) |
| Parametros totales | ~31B (modelo base Glistening-Gem-31B-v2.2) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40K con cache de 4 bits o 20K con cache de 8 bits (quant 2.00 bpw); 32K con cache de 8 bits o 64K con cache de 4 bits (quant 3.00 bpw); no especificado para 5.00 bpw |
| Tipos de cuantizacion | EXL3 a 2.00 bpw (H4), 3.00 bpw (H4) y 5.00 bpw (H6), auto-calibrados sobre datos de roleplay |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (ExLlamaV3) |
| Tamano del repositorio | 51.8 GB |
| Biblioteca | exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un merge de modelos (merge) construido con mergekit, cuya receta esta publicada en el repositorio de sophosympatheia (`mergekit_config.yml`). La model card del quant no detalla la composicion exacta del merge ni los datos de entrenamiento originales; solo indica que se trata de un modelo de la familia Gemma orientado a roleplay. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este repositorio reside en el proceso de cuantizacion. El autor uso un conjunto de calibracion propio de datos de roleplay y una receta personalizada de asignacion de bits. Para los quants de 2.00 y 3.00 bpw, la cabeza de salida (output head) se reduce de 6 a 4 bits y los 2 bits ahorrados se reasignan al resto del modelo, manteniendo el tamano de archivo de una conversion estandar. El autor documenta que la calibracion RP por si sola reduce la KL a 0.535x respecto a la conversion por defecto en texto de roleplay, y que la combinacion de receta y calibracion la reduce a 0.409x (KL 0.0311 frente a 0.0760). La reasignacion de bits de la cabeza de salida mejora adicionalmente el resultado hasta 0.360x de la KL de la conversion por defecto.

## Capacidades

- Generacion de texto orientada a roleplay y conversacion multi-turno.
- Conversaciones de personaje con contexto largo (hasta 64K tokens en el quant de 3.00 bpw con cache de 4 bits).
- Escritura creativa y narrativa interactiva.
- Compatibilidad con SillyTavern mediante el import JSON publicado por el autor del modelo base.
- Soporte de cuantizacion agresiva para hardware de consumo (12 GB de VRAM con el quant de 2.00 bpw).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo esta disenado especificamente para este escenario, y los quants de 2.00 y 3.00 bpw permiten ejecutarlo en GPUs de 12 y 16 GB respectivamente, con contextos de 20K a 64K tokens segun la cache.
- Personajes con memoria a largo plazo: el quant de 3.00 bpw admite hasta 64K tokens de contexto con cache de 4 bits, suficiente para mantener coherencia en sesiones largas de rol con historial extenso.
- Integracion con SillyTavern: el import JSON del autor base funciona con estos quants, lo que facilita desplegar el modelo en el frontend de rol mas usado sin configuracion adicional.
- Escritura creativa asistida: la calibracion sobre datos de roleplay preserva mejor el estilo narrativo del modelo original, adecuado para generacion de ficcion y dialogos.
- Prototipado en estaciones de trabajo modestas: el quant de 2.00 bpw cabe en 12 GB y permite probar el modelo antes de invertir en hardware mayor.
- Despliegue de alta calidad en 24+ GB: el quant de 5.00 bpw con cabeza de 6 bits esta pensado para preservar al maximo el modelo original en GPUs de gama alta.
- Experimentacion con cuantizacion: el repositorio incluye datos de KL y comparativas entre recetas, util para investigadores que estudien el impacto de la calibracion en modelos de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de divergencia KL especificas para roleplay:

| Comparacion | KL relativa (IC 95%) |
|---|---|
| Calibracion RP sola, layout estandar | 0.535x (0.493-0.582) |
| Calibracion RP sola, texto general | 1.095x (1.049-1.146) |
| Receta sola, texto RP | 0.769x (0.721-0.816) |
| Receta sola, texto general | 0.815x (0.778-0.849) |
| Receta + calibracion RP | 0.409x (0.374-0.447), KL 0.0311 vs 0.0760 |
| Receta con cabeza de 6 bits | 1.135x (1.080-1.202) frente al archivo de 3.00 bpw |
| Release 3.00 bpw final | 0.360x (0.332-0.389) de la KL por defecto |

## Requisitos de hardware

- Quant 2.00 bpw: pensado para GPUs de 12 GB de VRAM; 40K de contexto con cache de 4 bits o 20K con cache de 8 bits.
- Quant 3.00 bpw: pensado para GPUs de 16 GB de VRAM; 32K de contexto con cache de 8 bits o 64K con cache de 4 bits.
- Quant 5.00 bpw: pensado para GPUs de 24+ GB de VRAM; tamano sustancialmente mayor y menor agresividad de cuantizacion.
- GPU recomendadas: no se especifican modelos concretos; por VRAM, el quant de 2.00 bpw encaja en RTX 3060 12 GB, RTX 4070 12 GB o superiores; el de 3.00 bpw en RTX 4060 Ti 16 GB, RTX 4080 o superiores; el de 5.00 bpw en RTX 3090, RTX 4090, A100 o H100.
- Opciones de despliegue: ExLlamaV3 (biblioteca nativa del formato EXL3); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Glistening-Gem-31B-v2.2-exl3 (este) | ~31B | hasta 64K (3.00 bpw, cache 4 bits) | EXL3 | Apache-2.0 | Calibrado en RP, tres niveles de bpw |
| Glistening-Gem-31B-v2.2 (base) | ~31B | no disponible | safetensors | Apache-2.0 | Modelo original sin cuantizar, sin quants oficiales |
| GGUFs de mradermacher (i1) | ~31B | no disponible | GGUF | Apache-2.0 | Cuantizaciones de terceros citadas como referencia en el estudio de KL |
| EXL3 3.00 bpw por defecto | ~31B | no disponible | EXL3 | Apache-2.0 | Conversion estandar de ExLlamaV3 usada como linea base de KL |

## Limitaciones y advertencias

- Contenido NSFW y no apto para todas las audiencias: el modelo esta etiquetado como "not-for-all-audiences" y orientado a roleplay adulto; requiere moderacion si se usa en entornos publicos.
- Riesgo de alucinacion: como todo modelo generativo de su escala, puede producir contenido factualmente incorrecto; no esta verificado para tareas de precision.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue, por lo que el rendimiento en castellano no esta garantizado.
- Cuantizacion agresiva: el quant de 2.00 bpw introduce perdida de calidad medible (aunque el autor documenta la KL); para maxima fidelidad debe usarse el de 5.00 bpw.
- Dependencia de ExLlamaV3: el formato EXL3 solo es compatible con esa biblioteca; no se puede usar directamente en llama.cpp, Ollama o vLLM.
- Sin soporte oficial del autor original: sophosympatheia no publica quants, por lo que estas cuantizaciones son de terceros y no estan validadas por el creador del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero el caracter NSFW del contenido generado puede limitar su despliegue en productos comerciales segun la politica de cada plataforma.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval ni similares, solo metricas de KL orientadas a roleplay.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gen4536/Glistening-Gem-31B-v2.2-exl3
- Modelo base: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2
- Import para SillyTavern: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2/blob/main/Glistening-Gem-v2.2-ST-Import.json
- Receta de merge (mergekit): https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2/blob/main/mergekit_config.yml
