# archmag3/Inkling-2-Mini-DSpark-drafter-selfdistill

## Resumen

Inkling 2 Mini DSpark drafter selfdistill es un modelo auxiliar de decodificacion especulativa (drafter) publicado por el usuario archmag3 sobre el modelo base thinkingmachines/Inkling-2-Mini de Thinking Machines. No es un modelo de lenguaje autonomo: sustituye un unico fichero de pesos, `mtp.safetensors`, del modelo original y sirve para predecir tokens por adelantado durante la inferencia, de modo que el modelo principal valide varios tokens por paso. El objetivo es aumentar la tasa de aceptacion de las predicciones del drafter sin alterar el modelo generador.

La aportacion concreta es un ajuste fino adicional del drafter original sobre respuestas generadas por el propio Inkling 2 Mini, siguiendo el metodo de entrenamiento descrito en el paper DFlash y el diseno DSpark, con prompts extraidos del dataset mlabonne/open-perfectblend. Segun la model card, el numero de tokens aceptados por paso pasa de 2,898 a 3,205 (+10,6%), mientras que la velocidad de generacion apenas cambia: +1,3% en mediana y +4,8% en media con una sola peticion sobre una RTX PRO 6000.

Su relevancia es practica y acotada: es una pieza de optimizacion para despliegues de Inkling 2 Mini con SGLang y el algoritmo especulativo DSPARK, no un modelo para evaluar por sus capacidades cognitivas. El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (multi-token prediction) para Inkling 2 Mini; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible; el ejemplo de despliegue usa bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta ademas a la politica de uso aceptable de Thinking Machines) |
| Formato de pesos | safetensors (fichero unico `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa integrado en el esquema DSPARK de SGLang. Se instala reemplazando el fichero `mtp.safetensors` del repositorio de Inkling 2 Mini por el ajustado, manteniendo el resto de pesos del modelo base. La arquitectura interna del drafter no se describe en la informacion disponible; solo se indica que sigue el diseno DSpark y que el entrenamiento se inspira en el metodo DFlash.

El ajuste se realizo por autodestilacion: se generaron respuestas con el propio Inkling 2 Mini y se uso ese material para entrenar al drafter, de forma que sus predicciones se alineen mejor con la distribucion de salida del modelo generador. Los prompts de entrenamiento provienen del dataset mlabonne/open-perfectblend. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La model card indica que las mediciones se hicieron en sesiones unicas con salida greedy y que los tokens por paso se midieron sobre prompts similares a los de entrenamiento, mientras que las velocidades se midieron sobre otros ocho prompts.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: predice varios tokens por paso para que el modelo principal los valide en paralelo.
- Incremento de la tasa de aceptacion: 3,205 tokens por paso frente a 2,898 del drafter original (+10,6%).
- Integracion con SGLang mediante el algoritmo DSPARK y los parsers `inkling` y `inkling2`.
- Compatibilidad con el pipeline de razonamiento y tool calling del modelo base, ya que se conservan sus parsers.
- No genera texto de forma autonoma: requiere siempre el modelo base Inkling 2 Mini.
- Capacidades multilingues, de vision o de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de Inkling 2 Mini con SGLang: se sustituye `mtp.safetensors` en el directorio del modelo y se arranca con `--speculative-algorithm DSPARK` para obtener una tasa de aceptacion mayor sin cambiar el resto del stack.
- Despliegue en una sola GPU: el ejemplo de la model card usa `--tp 1` con backend de atencion `fa4`, page size 128 y dtype bfloat16, adecuado para entornos con una unica GPU de gama alta.
- Reduccion de coste por token en produccion: al aceptar mas tokens por paso, se reduce el numero de pasos del modelo principal por unidad de texto generado, lo que puede traducirse en menor coste de computo en cargas sostenidas.
- Ajuste de latencia en asistentes interactivos: la mejora de velocidad media (+4,8%) con una sola peticion beneficia a aplicaciones de chat donde la latencia percibida importa.
- Experimentacion con decodificacion especulativa: sirve como referencia para reproducir el flujo de autodestilacion de un drafter descrito en la model card y el repositorio de GitHub asociado.
- Evaluacion comparativa de hardware: la model card reporta mediciones en RTX PRO 6000 y B200, util para estimar el comportamiento en distintos aceleradores antes de desplegar.
- Investigacion sobre parches de precision reducida: el autor menciona que las velocidades en RTX dependen de parches no incluidos que bajan la precision de parte del modelo, lo que abre una linea de analisis sobre su efecto en calidad.

## Benchmarks y rendimiento

| Metrica | Original | Ajustado | Variacion |
|---|---|---|---|
| Tokens por paso | 2,898 | 3,205 | +10,6% |
| Velocidad, una peticion, mediana (RTX PRO 6000) | 239,8 tokens/s | 242,9 tokens/s | +1,3% |
| Velocidad, una peticion, media (RTX PRO 6000) | 243,3 tokens/s | 254,9 tokens/s | +4,8% |
| Velocidad, mediana en B200 | no disponible en valor absoluto | no disponible en valor absoluto | -1,3% |
| Velocidad, media en B200 | no disponible en valor absoluto | no disponible en valor absoluto | +6,3% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que el ruido entre ejecuciones es de aproximadamente el 2%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,6 GB, pero el drafter se ejecuta junto al modelo base Inkling 2 Mini, cuyo peso determina el requisito real.
- GPU recomendadas: RTX PRO 6000 y B200 son las plataformas donde el autor ha medido; el ejemplo de despliegue usa una sola GPU (`--tp 1`).
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; las velocidades en RTX dependen de parches no incluidos que reducen la precision de parte del modelo.
- Opciones de despliegue: SGLang con `--speculative-algorithm DSPARK`, backend de atencion `fa4`, `--page-size 128`, `--dtype bfloat16`, `--reasoning-parser inkling` y `--tool-call-parser inkling2`.
- Latencia y throughput: 242,9 tokens/s de mediana y 254,9 tokens/s de media con una peticion en RTX PRO 6000; en B200 la mediana es un 1,3% inferior y la media un 6,3% superior respecto al drafter original.
- Almacenamiento: 0,6 GB para el repositorio del drafter, mas el espacio del modelo base descargado aparte.

## Comparativa con modelos similares

| Modelo | Tipo | Tokens por paso | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini DSpark drafter selfdistill | Drafter ajustado | 3,205 | +1,3% mediana / +4,8% media (RTX PRO 6000) | Apache-2.0 | Hugging Face |
| Drafter original de Inkling 2 Mini | Drafter base | 2,898 | referencia | Apache-2.0 | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Otros drafters de decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: solo funciona como complemento del modelo base Inkling 2 Mini y no produce texto por si mismo.
- Las mejoras de velocidad son marginales y estan dentro del ruido de ejecucion (aproximadamente un 2%); la ganancia principal esta en la tasa de aceptacion de tokens, no en la velocidad final.
- Las mediciones se hicieron en sesiones unicas con salida greedy y sobre prompts similares a los de entrenamiento, por lo que pueden no extrapolarse a cargas multiturno o de alta concurrencia.
- Las velocidades reportadas en RTX dependen de parches no incluidos que reducen la precision de parte del modelo, y su efecto sobre la calidad no se ha medido.
- El autor asume, pero no ha verificado, que el texto final generado es identico al obtenido sin el drafter ajustado.
- No se han publicado evaluaciones de sesgos, alucinacion ni calidad multilingue para este drafter; cualquier riesgo de ese tipo proviene del modelo base.
- La licencia Apache-2.0 se complementa con la politica de uso aceptable de Thinking Machines, que cubre tambien las versiones modificadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/archmag3/Inkling-2-Mini-DSpark-drafter-selfdistill
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Nota tecnica del autor: https://logitlogic.com/notes/inkling-2-mini-one-gpu/
- Codigo de serving: https://github.com/username85735/inkling2-mini-serving
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Paper DSpark: https://arxiv.org/abs/2607.05147
- Dataset de prompts: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
