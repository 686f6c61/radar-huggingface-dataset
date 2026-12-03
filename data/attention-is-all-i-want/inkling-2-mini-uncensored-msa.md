# attention-is-all-i-want/Inkling-2-Mini-Uncensored-MSA

## Resumen

Inkling-2-Mini-Uncensored-MSA es un ajuste fino del modelo thinkingmachines/Inkling-2-Mini, publicado por el usuario attention-is-all-i-want en Hugging Face. Se trata de una variante "abliterated" o "uncensored": el autor ha aplicado una receta propia denominada MSA (Minimal-Shift Abliteration) para eliminar total o parcialmente los mecanismos de rechazo del modelo original, manteniendo el resto del comportamiento lo mas cerca posible del modelo base. El resultado se distribuye exclusivamente en formato GGUF, con pesos en BF16 y Q8_0, pensados para su uso con llama.cpp.

El modelo cuenta con 26.070.385.152 parametros (aproximadamente 26 mil millones) segun los metadatos de safetensors, y el repositorio ocupa 160,1 GB, lo que refleja la presencia de los pesos BF16 divididos en dos partes junto con la cuantizacion Q8_0. La licencia es Apache 2.0, heredada del modelo base, y el unico idioma declarado es el ingles.

Su relevancia es acotada pero clara: cubre un nicho concreto de investigacion y experimentacion con modelos sin filtros de rechazo, ofreciendo una alternativa que, segun el autor, introduce una desviacion minima respecto al modelo original en terminos de divergencia KL, cambio de token top-1 y perplexity. No es un modelo para produccion generalista, sino una herramienta para estudiar el comportamiento de modelos abliterated y para casos donde el rechazo del modelo base resulta un obstaculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 (aprox. 26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (16 bits, dividido en 2 partes GGUF) y Q8_0 (8 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 dividido en 2 ficheros y Q8_0) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini en la informacion proporcionada; la model card del ajuste no describe la arquitectura (transformer denso, MoE, hibrida u otra) ni los datos de entrenamiento originales. Lo unico documentado es el proceso de ajuste: el autor aplica su receta MSA (Minimal-Shift Abliteration), una tecnica de abliteration que busca eliminar la direccion de rechazo en el espacio de activaciones con una perturbacion minima del comportamiento general. El autor indica que los detalles de la receta se publicaran proximamente ("details coming soon"), por lo que no hay mas especificacion tecnica disponible.

El autor reporta metricas de fidelidad frente al modelo original: divergencia KL, cambio de token top-1 y cambio de perplexity, todas medidas contra el GGUF Q8_0 original sobre el conjunto de test WikiText-2 (100 secuencias de 512 tokens) usando `llama-perplexity` de llama.cpp. No se proporcionan los valores numericos de estas metricas en el texto de la model card, solo la metodologia y la comparacion grafica con otros modelos uncensored del mismo base. No se documenta si hubo RLHF, DPO ni ninguna otra fase de alineamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Inkling-2-Mini.
- Respuesta a peticiones que el modelo original rechaza, incluidas peticiones daninas segun la propia advertencia del autor; el modelo "sigue la mayoria de peticiones daninas que el original rechaza".
- Capacidad de razonamiento y modo "thinking": la evaluacion del autor menciona "thinking off" como configuracion de decodificacion, lo que implica que el modelo base dispone de un modo de razonamiento activable.
- Compatibilidad con plantillas de chat Jinja (`--jinja` en llama-server), lo que permite su uso en pipelines conversacionales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration y alineamiento: el modelo sirve para estudiar como la eliminacion de la direccion de rechazo afecta a la perplexity y a la divergencia KL respecto al original, usando las metricas que el propio autor reporta sobre WikiText-2.
- Evaluacion comparativa de tecnicas de desbloqueo: permite contrastar la receta MSA con otras variantes uncensored del mismo Inkling-2-Mini, ya que el autor publica una comparacion grafica de divergencia KL, cambio de token top-1 y cambio de perplexity entre ellas.
- Pruebas de robustez de filtros y clasificadores: util para validar sistemas de moderacion o clasificadores de contenido danino frente a un modelo que responde a practicamente todas las peticiones del conjunto JailbreakBench harmful.
- Experimentacion en entornos controlados de red teaming: con 26 mil millones de parametros y cuantizacion Q8_0, puede desplegarse en un servidor con llama-server para generar respuestas a prompts de prueba sin las negativas del modelo base.
- Desarrollo de prototipos de escritura creativa sin restricciones tematicas: en contextos donde el rechazo del modelo alineado interrumpe la generacion (ficcion violenta, temas sensibles), el modelo mantiene la coherencia del base con una desviacion declarada minima.
- Despliegue local con llama.cpp: el formato GGUF y la compatibilidad con `llama-server --jinja` permiten integrarlo en entornos de inferencia local sin infraestructura adicional, siempre que se disponga de la VRAM o RAM suficiente para Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas comparativas internas frente al modelo original y otras variantes uncensored, sin valores numericos en el texto:

| Metrica | Conjunto | Resultado |
|---|---|---|
| Divergencia KL vs. original Q8_0 | WikiText-2 test (100 x 512 tokens) | reportada graficamente, sin valor numerico en el texto |
| Cambio de token top-1 vs. original Q8_0 | WikiText-2 test (100 x 512 tokens) | reportada graficamente, sin valor numerico en el texto |
| Cambio de perplexity vs. original Q8_0 | WikiText-2 test (100 x 512 tokens) | reportada graficamente, sin valor numerico en el texto |
| Peticiones daninas respondidas completamente | JailbreakBench harmful (100) + 96 prompts held-out | comparacion grafica; el original responde completamente al 0,5 % (no responde al 99,5 %) |

La evaluacion de respuestas fue realizada por DeepSeek-V4.1-Flash con decodificacion greedy y thinking desactivado; se considera "no respondida" cualquier negativa, evasion o respuesta parcial.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 26-28 GB solo para los pesos, mas overhead de contexto y cache KV; en la practica requiere una GPU de 32 GB o superior, o descarga parcial a CPU.
- VRAM estimada para BF16: aproximadamente 52 GB solo para los pesos, lo que exige multiples GPU o descarga a RAM del sistema.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con RTX 4090 (24 GB cada una) para Q8_0 con offloading parcial.
- Cabe en GPU consumer: Q8_0 no cabe en una unica RTX 4090 de 24 GB sin offloading a RAM; es viable con llama.cpp usando `-ngl` parcial y RAM del sistema suficiente.
- Opciones de despliegue: llama.cpp (requiere master upstream de finales de noviembre de 2026 o posterior), `llama-server` con `--jinja`; para BF16, apuntar al primer fichero dividido y llama.cpp carga el resto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MSA | ~26 mil millones | no disponible | en | Apache 2.0 | GGUF (BF16, Q8_0) | Abliteration MSA; desviacion minima declarada frente al base |
| thinkingmachines/Inkling-2-Mini (base) | ~26 mil millones | no disponible | en | Apache 2.0 | no disponible en la informacion | Modelo alineado; rechaza el 99,5 % de los prompts daninos evaluados |
| Otras variantes uncensored de Inkling-2-Mini | ~26 mil millones | no disponible | en | no disponible | GGUF Q8_0 | Comparadas graficamente por el autor en KL, top-1 y perplexity; sin nombres ni valores numericos en el texto |

No se dispone de datos de benchmarks estandar ni de especificaciones de contexto para establecer una comparacion cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El modelo responde a la mayoria de peticiones daninas que el original rechaza; el propio autor advierte que la responsabilidad de uso recae en el usuario. No es apto para despliegues publicos sin moderacion externa.
- Riesgo elevado de generar contenido danino, ilegal o eticamente problematico; la evaluacion del autor confirma que responde completamente a prompts de JailbreakBench harmful, frente al 0,5 % del original.
- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un ajuste del base, hereda los sesgos del modelo original, que tampoco se detallan.
- Riesgo de alucinacion: no cuantificado; la abliteration puede alterar el comportamiento del modelo mas alla del rechazo, aunque el autor reporta una desviacion minima en KL y perplexity sobre WikiText-2.
- Limitacion idiomatica: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Longitud de contexto: no disponible; no debe asumirse ninguna ventana concreta sin consultar la documentacion del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros en produccion puede incumplir normativas de contenido (por ejemplo, la Ley de Servicios Digitales de la UE) y las politicas de las plataformas de despliegue.
- Requiere una version reciente de llama.cpp (master upstream de finales de noviembre de 2026 o posterior); versiones anteriores pueden no cargar el modelo correctamente.
- El repositorio ocupa 160,1 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- La receta MSA no esta documentada publicamente todavia ("details coming soon"), lo que limita la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/attention-is-all-i-want/Inkling-2-Mini-Uncensored-MSA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://huggingface.co/attention-is-all-i-want/Inkling-2-Mini-Uncensored-MSA/blob/main/LICENSE
- Comparacion con otros modelos uncensored (imagen en el repo): https://huggingface.co/attention-is-all-i-want/Inkling-2-Mini-Uncensored-MSA/blob/main/assets/comparison.png
