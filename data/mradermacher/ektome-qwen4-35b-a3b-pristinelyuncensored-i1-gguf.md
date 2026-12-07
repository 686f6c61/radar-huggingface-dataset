# mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-i1-GGUF

## Resumen

Ektome-Qwen4-35B-A3B-PristinelyUncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Ektome-Qwen4-35B-A3B-PristinelyUncensored, publicado por el usuario Zynerji. El trabajo de cuantizacion lo firma mradermacher, un perfil habitual en la comunidad de pesos comprimidos para llama.cpp. El nombre sugiere una base Qwen4 con arquitectura de mezcla de expertos de 35.000 millones de parametros totales y 3.000 millones activos, ademas de un ajuste orientado a eliminar los rechazos de contenido (uncensored).

La relevancia de esta ficha es limitada y conviene ser explicito: la informacion disponible es escasisima. La model card solo documenta metadatos de la propia cuantizacion (version de quantize, tipo de conversion y lista de variantes generadas), sin describir el modelo base, los datos de entrenamiento ni los benchmarks. Ademas, el repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo (0,4 GB) resulta incompatible con un modelo de 35.000 millones de parametros incluso en cuantizaciones agresivas, lo que apunta a que la subida esta incompleta o mal etiquetada.

Por tanto, esta ficha debe leerse como una evaluacion de disponibilidad y no como una recomendacion de uso. Los datos de arquitectura, contexto y licencia del modelo base no estan confirmados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE, sin confirmar) |
| Parametros totales | 35B segun el nombre del modelo; el campo de parametros del repo indica 97.310.637, dato inconsistente |
| Parametros activos | 3B segun el nombre del modelo (A3B), sin confirmar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del modelo base en la documentacion proporcionada. El identificador del modelo (Qwen4-35B-A3B) sugiere una mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, pero este dato no esta verificado en la model card ni en los metadatos del repositorio. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de ajuste fino supervisado, RLHF o DPO.

Lo unico verificable es el proceso de cuantizacion: se han generado variantes GGUF ponderadas mediante imatrix (quantize_version 2), con conversion desde pesos Hugging Face (convert_type: hf) y un conjunto amplio de niveles de cuantizacion que abarca desde IQ1_S hasta Q6_K. El ajuste "PristinelyUncensored" del nombre indica una modificacion orientada a reducir los rechazos del modelo, pero no se detalla la metodologia ni el volumen de datos empleados en ese ajuste.

## Capacidades

- Generacion de texto: capacidad esperable en cualquier modelo de la familia Qwen, pero no documentada en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ajuste orientado a contenido sin restricciones: indicado por el nombre del modelo, sin detalles metodologicos.

## Casos de uso

No es posible recomendar casos de uso concretos con garantias, dado que no hay informacion verificable sobre el modelo base ni sobre el estado real del repositorio. Los escenarios que se enumeran a continuacion son hipoteticos y dependen de que el modelo base resulte ser lo que su nombre sugiere:

- Prototipado local en equipos con VRAM limitada: una arquitectura MoE de 3B activos permitiria, en teoria, ejecutar el modelo en GPU de consumo, aunque el repositorio actual (0,4 GB) no contiene pesos suficientes para ello.
- Experimentacion con cuantizaciones agresivas: las variantes IQ1 e IQ2 permitirian probar el modelo en hardware muy justo, a costa de una perdida de calidad significativa.
- Investigacion sobre alineacion y rechazos: el ajuste "uncensored" lo hace util como objeto de estudio para medir como cambia el comportamiento del modelo tras eliminar filtros, siempre que se disponga de los pesos completos.
- Evaluacion de robustez en entornos controlados: util para medir tasas de alucinacion y sesgos en modelos sin salvaguardas.
- Fine-tuning posterior: el formato GGUF no es adecuado para reentrenamiento; habria que recurrir a los pesos originales en safetensors del repositorio base.
- Despliegue en produccion: no recomendable con el estado actual del repositorio, sin licencia declarada y sin benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con fiabilidad. Como referencia teorica para un MoE de 35B totales y 3B activos, una cuantizacion Q4_K_M rondaria los 20-22 GB de VRAM, y una IQ2_M alrededor de 12-13 GB; son estimaciones por tamano, no medidas.
- GPU recomendadas: no disponibles. Para el escenario teorico anterior, una RTX 4090 (24 GB) o una A100 40 GB serian suficientes en Q4; una RTX 3090 (24 GB) quedaria al limite.
- GPU de consumo: probablemente viable en Q4 o inferior si el modelo base es realmente MoE de 3B activos, pero sin confirmar.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este tipo de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,4 GB incompatible con un modelo de 35B: es muy probable que la subida este incompleta o que los metadatos sean erroneos.
- El campo de parametros del repositorio (97.310.637) no coincide con el nombre del modelo (35B), lo que impide fiarse de ninguna cifra de tamano.
- No hay licencia declarada, por lo que no puede asumirse ningun derecho de uso comercial.
- El ajuste "uncensored" implica un riesgo elevado de generar contenido danino, sesgado o inexacto sin salvaguardas; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo alto de alucinacion y de comportamiento impredecible al no haber benchmarks ni evaluaciones publicadas.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide planificar despliegues multi-turno o multilingues.
- La fecha de creacion del repositorio (2026-12-07) es posterior a la fecha de esta ficha, lo que anade incertidumbre sobre la validez de los metadatos.
- No debe usarse en produccion sin una evaluacion previa completa sobre los pesos originales en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-i1-GGUF
- Modelo base citado en la model card: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored
