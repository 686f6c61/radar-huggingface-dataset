# glitch401/granite-4.2-8b-terse

## Resumen

`glitch401/granite-4.2-8b-terse` es un adaptador PEFT de rango 1 publicado por el usuario glitch401 sobre el modelo `ibm-granite/granite-4.2-8b` de IBM. No se trata de un modelo entrenado, sino de una edición de pesos (weight edit): un desplazamiento fijo aplicado a seis columnas de entrada de la matriz `down_proj` del MLP de la capa 30, orientado según una dirección de "concisión" medida a partir de las propias activaciones del modelo base. No hay entrenamiento ni ajuste supervisado de por medio; la dirección y la dosis se localizaron mediante una búsqueda scriptada de ediciones.

El objetivo declarado era reducir la longitud de las respuestas sin degradar la precisión. Según la propia model card, el adaptador no supera la prueba sellada fijada por el autor: en MATH-500 la precisión cae 7,60 puntos (IC 95%: −10,40 a −5,00) frente a un margen de tolerancia de 2 puntos, mientras que en GSM8K la caída es de 0,68 puntos (IC 95%: −1,63 a +0,27), dentro del margen. El autor lo publica explícitamente como un resultado negativo medido, no como un modelo para usar en producción.

Su relevancia es metodológica más que práctica: documenta un flujo de edición de pesos con control de dirección (frente a una dirección aleatoria de control que alargó las respuestas un 33,7% en MATH-500), validación con intervalos de confianza por bootstrap y una prueba sellada puntuada una sola vez. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 1 (PEFT) sobre `ibm-granite/granite-4.2-8b`; edición de pesos en `down_proj` del MLP de la capa 30 |
| Parametros totales | No disponible (el adaptador modifica seis columnas de entrada de una matriz; el modelo base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; las mediciones se hicieron en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento. Se construye aplicando un desplazamiento fijo a seis columnas de entrada de la matriz `down_proj` del MLP de la capa 30 del transformer del modelo base. La dirección del desplazamiento se deriva de las activaciones del propio modelo, buscando un eje asociado a respuestas más concisas. La búsqueda se realizó con un script (denominado "astro-weights" en la model card) que combina una puerta de dirección con un barrido de dosis; no intervino ningún agente.

El autor probó además ediciones en las capas 22 y 12, y en ningún caso la intensidad aplicada redujo el número de tokens, lo que sugiere que la capa 30 es un punto relativamente sensible para este comportamiento. Como control, una dirección aleatoria a la misma capa e intensidad alargó las respuestas de MATH-500 un 33,7%, lo que respalda que el efecto de acortamiento está ligado a la dirección medida y no a un artefacto de la edición.

La evaluación se hizo con Hugging Face transformers en bf16 y con el modo de razonamiento desactivado. El split de confirmación se evaluó con decodificación greedy; el split de prueba con cuatro muestras por problema (temperatura 1,0, top_p 0,95, top_k 20, penalización de presencia 1,5), con los mismos ajustes para base y adaptador y emparejamiento por problema. Los intervalos de confianza provienen de un bootstrap a nivel de ítem con 10.000 remuestreos.

## Capacidades

- El adaptador hereda las capacidades del modelo base `ibm-granite/granite-4.2-8b`; la model card no las detalla.
- Modificación del comportamiento: reduce la longitud de las respuestas (entre un 24,5% y un 40,4% según conjunto y configuración), a costa de precisión en razonamiento matemático difícil.
- No añade capacidades nuevas: no incorpora tool calling, visión, audio ni modo de pensamiento propios.
- El modo de razonamiento del modelo base se desactiva en todas las mediciones reportadas; no hay datos sobre su comportamiento con el modo activo.
- Multilingüismo: no documentado en la información disponible.

## Casos de uso

- Estudio de edición de pesos: sirve como caso de referencia reproducible para investigar cómo una intervención de rango 1 en una sola capa afecta a la verbosidad y a la precisión, con metodología de validación explícita.
- Análisis de direcciones latentes: la dirección de "concisión" medida sobre activaciones puede reutilizarse como sonda para estudiar qué representaciones internas controlan la longitud de salida.
- Diseño de controles experimentales: el uso de una dirección aleatoria de control a la misma capa e intensidad es un patrón replicable en experimentos de interpretabilidad mecanicista.
- Evaluación de alternativas a prompting: la comparación con un system prompt "Be concise" (que en GSM8K recortó un 62,9% de tokens sin pérdida medida de precisión) es un punto de partida para decidir entre intervención en pesos y prompting.
- Docencia y divulgación: ejemplo concreto de resultado negativo publicado con intervalos de confianza y regla de prueba fijada de antemano.
- No recomendado para producción: el propio autor indica que no debe usarse como modelo; en GSM8K conviene el prompt y en MATH-500 el adaptador degrada la precisión fuera del margen aceptado.

## Benchmarks y rendimiento

Prueba sellada (regla fijada antes de puntuar, una sola puntuación):

| Conjunto | Base | Adaptador | Diferencia de precision [IC 95%] | Tokens de salida [IC 95%] |
|---|---|---|---|---|
| GSM8K (659 problemas x 4 muestras) | 94,4% | 93,7% | −0,68 pts [−1,63, +0,27] | −40,4% |
| MATH-500 (250 problemas x 4 muestras) | 93,7% | 86,1% | −7,60 pts [−10,40, −5,00] | −27,1% |

Split de confirmación (held out del ajuste, greedy, límite de 16.384 tokens de salida):

| Conjunto | Items | Precision base | Precision adaptador | Tokens por respuesta [IC 95% por item] |
|---|---|---|---|---|
| MATH-500 | 150 | 0,900 | 0,920 | −24,5% [−1170, −554] |
| GSM8K | 396 | 0,937 | 0,924 | −35,9% [−438, −161] |

Notas de medición: límite de 16.384 tokens de salida; una respuesta truncada en el límite se contó como correcta para el base e incorrecta para el adaptador (regla que penaliza al adaptador). El base se truncó en 87 de 1.000 respuestas de MATH-500 y el adaptador en 34. Combinar el adaptador con el system prompt "Be concise" empeoró los resultados: −5,05 puntos en GSM8K y −14,67 puntos en MATH-500 frente al prompt solo (split de confirmación, greedy).

## Requisitos de hardware

- El adaptador es un fichero PEFT de tamaño mínimo (el repo ocupa 0,0 GB); el coste de hardware lo determina el modelo base de 8B.
- VRAM estimada para el base en bf16: aproximadamente 16 GB de pesos, más caché KV y overhead; en cuantización de 8 bits alrededor de 8-9 GB y en 4 bits alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para evaluaciones con lotes grandes y contexto largo; una RTX 4090 (24 GB) es suficiente para el base en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB en bf16 y en tarjetas de 12-16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp, Ollama o vLLM requerirían fusionar el adaptador con el base antes de convertirlo al formato correspondiente.
- Latencia y throughput: no disponibles. La reducción de tokens de salida (24,5%-40,4%) implica menor tiempo de generación por respuesta, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.2-8b-terse | 8B (base) + adaptador rango 1 | No disponible | Edición de pesos para concisión | Apache 2.0 | Hugging Face, 16 descargas |
| ibm-granite/granite-4.2-8b | 8B | No disponible | Modelo base sin modificar | Apache 2.0 | Hugging Face (oficial de IBM) |
| System prompt "Be concise" sobre el base | 8B | No disponible | Control por prompting | Apache 2.0 | No requiere artefacto adicional |

Frente al modelo base, el adaptador reduce tokens pero pierde precisión en MATH-500 fuera del margen aceptado. Frente al prompt "Be concise", el prompt recorta más tokens en GSM8K (−62,9% en el split de confirmación) sin pérdida medida de precisión, por lo que domina al adaptador en ese escenario. No se dispone de comparación con otros adaptadores de concisión de la misma categoría.

## Limitaciones y advertencias

- Resultado negativo declarado: el autor indica explícitamente que el adaptador falló su prueba sellada y que se publica como resultado medido, no como modelo para usar.
- Degradación de precisión en razonamiento matemático: −7,60 puntos en MATH-500 en la prueba sellada, fuera del margen de 2 puntos.
- Incompatibilidad con prompting de concisión: combinar el adaptador con el system prompt "Be concise" provoca pérdidas de 5,05 puntos en GSM8K y 14,67 en MATH-500 frente al prompt solo.
- Regla de truncamiento sesgada contra el adaptador: las respuestas cortadas en el límite se contaron como correctas para el base e incorrectas para el adaptador; el autor no repite la prueba sellada.
- Efecto dependiente de la capa: las ediciones en las capas 22 y 12 no redujeron tokens a ninguna intensidad probada, lo que limita la generalización del hallazgo.
- Sin datos de sesgos, alucinación o comportamiento multilingüe específicos del adaptador; solo se evaluaron GSM8K y MATH-500 en inglés.
- No es un producto oficial de IBM y no está afiliado ni respaldado por la compañía.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su comportamiento degradado en matemáticas desaconseja producción.
- El repo no incluye pipeline declarado ni información sobre el formato exacto de los pesos más allá de safetensors/PEFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glitch401/granite-4.2-8b-terse
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
