# MaximusAILabs/Max-1-phantasma

## Resumen

Max-1 Phantasma es un ajuste fino del modelo LiquidAI/LFM3-1.7B orientado especificamente a la generacion de texto con estilo humano, es decir, a reducir el tono artificial y los cliches propios de los modelos de lenguaje. Lo desarrolla MaximusAILabs y se distribuye en Hugging Face con la licencia LFM Open License v1.0 heredada del modelo base. El modelo resuelve un problema concreto: la mayoria de los LLM producen texto reconocible como generado por IA, con muletillas y estructuras repetitivas; Phantasma se entrena para escribir de forma mas natural y especifica.

Tecnicamente es un transformer denso de 1.728.801.536 parametros (aproximadamente 1,7 mil millones), derivado directamente de LFM3-1.7B. El entrenamiento combina preentrenamiento continuado sobre texto humano, SFT sobre respuestas escritas por personas, DPO con pares de respuesta humana frente a respuesta generada por IA, y finalmente GRPO con recompensas especificas de escritura (puntuacion de estilo por n-gramas, penalizacion de lexico de cliches, relevancia, formato y repeticion).

Su relevancia actual radica en que ataca una de las criticas mas repetidas al texto generado por IA: la uniformidad y el "tono corporativo". El autor publica metricas de estilo humano y de densidad de cliches sobre 86 prompts reservados, lo que permite evaluar el efecto del post-entrenamiento de forma cuantitativa, aunque conviene leer tambien las muestras cualitativas incluidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LFM3, familia Liquid Foundation Models) |
| Parametros totales | 1.728.801.536 (~1,7 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (repo de 14,5 GB); se menciona tambien joblib en los tags |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer denso de la familia LFM3 de Liquid AI. No se especifica en la informacion disponible si incorpora innovaciones propias de la familia LFM (como capas convolucionales o mecanismos hibridos); los datos proporcionados solo confirman que se carga con una version reciente de transformers con soporte nativo de LFM3, sin necesidad de `trust_remote_code`.

El pipeline de post-entrenamiento es el elemento diferencial y consta de cuatro fases: preentrenamiento continuado sobre texto humano, SFT sobre respuestas escritas por personas, DPO con respuestas humanas como elegidas y respuestas de otros LLM como rechazadas, y GRPO con recompensas de escritura. Estas recompensas combinan una puntuacion de estilo humano basada en n-gramas, una penalizacion por lexico de cliches de IA, relevancia, formato y repeticion. El autor reporta resultados sobre 86 prompts reservados repartidos en tweet (20), relato (20), copy (20), argumentacion (6) y respuesta (20). No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto con estilo humano: tweets, relatos, copy publicitario, argumentacion y respuestas.
- Reduccion de cliches y muletillas propias de IA, medida como frases-cliche por cada 100 palabras.
- Escritura en formato especifico segun la peticion (el modelo se entrena con recompensa de formato).
- Conversacion multi-turno mediante plantilla de chat de LFM3 con `enable_thinking=False`.
- Uso de un system prompt de persona ("Phantasma") que define la voz de escritor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de contenido para redes sociales: el modelo esta entrenado y evaluado especificamente con prompts de tweet, por lo que es adecuado para redactar publicaciones breves con tono natural y sin cliches.
- Redaccion de copy publicitario: la recompensa de formato y la penalizacion de lexico corporativo lo hacen util para textos de marketing que deben sonar humanos y no a plantilla.
- Escritura creativa breve: la evaluacion incluye relatos de unas 200 palabras de media, un escenario realista para ficcion corta o narrativa de marca.
- Redaccion de respuestas y correos: con el system prompt de escritor, sirve para borradores de correo o respuestas que deban evitar el tono generico de asistente.
- Argumentacion y opinion: el conjunto de evaluacion incluye prompts de argumentacion, por lo que puede emplearse para redactar parrafos persuasivos con voz propia.
- Humanizacion de borradores existentes: dado su enfoque en estilo, puede usarse como paso de reescritura sobre texto generado por otros modelos para reducir densidad de cliches.
- Prototipado de personajes de escritura: el uso de un system prompt de persona permite fijar una voz concreta en aplicaciones de contenido editorial.

## Benchmarks y rendimiento

La model card publica metricas de estilo sobre 86 prompts reservados. "human style" es una puntuacion de estilo por n-gramas de 0 a 1 (mas alto = mas parecido a las referencias humanas); "slop" es el numero de frases-cliche de IA por cada 100 palabras (mas bajo es mejor).

| Modelo | Human style | Slop / 100 palabras | Distinct-2 | Palabras medias |
|---|---|---|---|---|
| Referencia humana | 0,862 | 1,71 | 0,7 | 214,5 |
| Referencia IA (otros LLM) | 0,165 | 13,77 | 0,613 | 247,3 |
| Base LFM3-1.7B | 0,355 | 4,96 | 0,665 | 173,9 |
| SFT | 0,792 | 2,99 | 0,655 | 171,7 |
| DPO | 0,884 | 2,58 | 0,628 | 177,3 |
| GRPO | 0,919 | 2,06 | 0,598 | 195,2 |
| GRPO + sesgo anti-slop | 0,931 | 1,27 | 0,611 | 200,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que las recompensas de RL optimizan directamente estas metricas, por lo que recomienda leer tambien las muestras cualitativas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB. Los tipos de cuantizacion concretos soportados no estan documentados en la informacion disponible.
- GPU recomendadas: cabe con holgura en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamano y resultan adecuadas solo por concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas en precision completa y en GPU integradas o de gama baja con cuantizacion.
- Opciones de despliegue: transformers reciente con soporte nativo de LFM3 (sin `trust_remote_code`). El soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible; conviene verificar la compatibilidad de LFM3 en cada runtime antes de desplegar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Max-1 Phantasma | ~1,7 B | no disponible | Escritura con estilo humano (post-entrenamiento con DPO + GRPO) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B | ~1,7 B | no disponible | Modelo base generalista | LFM Open License v1.0 | Hugging Face |
| Modelos de ~1-2 B generalistas (p. ej. Qwen, Llama de gama pequena) | 1-2 B | variable | Proposito general | variable | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque no se dispone de datos de benchmarks estandar del modelo ni de los competidores en la informacion proporcionada. La comparacion mas directa y documentada es frente a su modelo base LFM3-1.7B, donde Phantasma mejora la puntuacion de estilo humano de 0,355 a 0,931 y reduce los cliches de 4,96 a 1,27 por 100 palabras en la variante GRPO con sesgo anti-slop.

## Limitaciones y advertencias

- Las metricas de estilo son el objetivo directo del RL, por lo que pueden estar sobreajustadas; el propio autor recomienda evaluar las muestras cualitativas y no solo los numeros.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de factualidad; el foco del entrenamiento es el estilo, no la correccion de hechos.
- Las muestras incluidas en la model card muestran casos con errores factuales o de coherencia (por ejemplo, confusiones sobre el contenido del prompt), lo que sugiere que el ajuste de estilo puede degradar la fidelidad al input.
- El modelo esta pensado para escritura; su rendimiento en tareas de codigo, matematicas o razonamiento logico no esta documentado y probablemente sea inferior al de modelos generalistas del mismo tamano.
- Idiomas soportados no documentados; el entrenamiento y la evaluacion parecen centrados en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: se hereda la LFM Open License v1.0 del modelo base, con condiciones especificas para uso comercial que deben revisarse antes de produccion.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificarla en el modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes de calidad.
- El repositorio ocupa 14,5 GB, muy por encima de lo esperable para 1,7 B en safetensors, lo que sugiere pesos duplicados o artefactos adicionales; conviene revisar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaximusAILabs/Max-1-phantasma
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: disponible en la pagina del modelo base
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
