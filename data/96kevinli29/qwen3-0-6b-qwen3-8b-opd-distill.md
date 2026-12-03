# 96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill

## Resumen

Qwen3-0.6B-Qwen3-8B-OPD-Distill es un modelo de lenguaje de 596 millones de parametros derivado de Qwen3-0.6B, destilado mediante aprendizaje por destilacion on-policy a partir de Qwen3-8B en modo thinking. Lo publica el autor 96kevinli29 junto con la comunidad Sea-Fill Community, partiendo de su propio checkpoint intermedio Qwen3-0.6B-R1-SFT. El objetivo es trasladar capacidad de razonamiento matematico de un modelo profesor de 8B a un estudiante de 0,6B sin aumentar el numero de parametros.

El modelo esta especializado en matematicas y razonamiento de cadena larga (long chain-of-thought). Genera su traza de razonamiento dentro de etiquetas think y emite la respuesta final en un bloque `\boxed{}`, siguiendo la plantilla de chat de Qwen3. Es relevante porque demuestra que la destilacion on-policy a pequena escala mejora la fiabilidad de intentos individuales en problemas matematicos, aunque con un techo de rendimiento limitado.

La arquitectura subyacente es la de Qwen3-0.6B (transformer decoder-only), con 596.049.920 parametros reales segun los pesos safetensors y un repositorio de 1,2 GB. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura max_model_len=32768 en vLLM |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, sobre el que se aplico un SFT inicial con soluciones de DeepSeek-R1, dando lugar a Qwen3-0.6B-R1-SFT. Sobre ese checkpoint se realizo una destilacion on-policy: el estudiante genera sus propias respuestas y cada token se entrena hacia el profesor Qwen3-8B mediante KL inversa por token, usando las top-64 log-probabilidades del profesor. El entrenamiento consistio en 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, en modo thinking, con respuestas limitadas a 7.168 tokens durante el entrenamiento. Se utilizo el framework verl y la semilla 2.

El formato de conversacion sigue la plantilla de chat de Qwen3: el turno del asistente es una etiqueta think de apertura, la traza de razonamiento, la etiqueta de cierre y despues la solucion final. Se anade al prompt el sufijo "Please reason step by step, and put your final answer within \boxed{}." y el token de fin de secuencia se fija a `<|im_end|>`. No se menciona uso de RLHF ni DPO en la informacion disponible; la innovacion tecnica destacable es la destilacion on-policy con KL inversa por token a escala reducida.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en modo thinking.
- Resolucion de problemas de matematicas con respuesta final en formato `\boxed{}`.
- Razonamiento de cadena larga (long chain-of-thought) con presupuestos de hasta 30.720 tokens en evaluacion.
- Capacidad de seguir instrucciones de formato mediante la plantilla de chat de Qwen3.
- Soporte de tool calling / function calling: no disponible (la model card indica que no esta ajustado para uso de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada especifica.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo thinking con etiquetas think; sin vision ni audio.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado sobre DAPO-Math-17k y evaluado en GSM8K, AMC23 y BBH, por lo que es adecuado para generar soluciones paso a paso con respuesta final en `\boxed{}` en entornos educativos o de investigacion.
- Generacion de cadenas de razonamiento para destilacion posterior: al ser un estudiante destilado, puede usarse como generador de trazas de razonamiento para entrenar modelos aun mas pequenos o para estudiar el efecto de la destilacion on-policy.
- Evaluacion comparativa de tecnicas de destilacion: sirve como punto de referencia reproducible (semilla 2, verl, DAPO-Math-17k) para comparar metodos de destilacion a pequena escala.
- Prototipado en hardware de consumo: con 596 millones de parametros y un repo de 1,2 GB, es viable en GPU de gama media para experimentos de razonamiento matematico sin infraestructura grande.
- Pruebas de robustez de formato: util para validar pipelines que dependen de etiquetas think y del formato `\boxed{}` antes de desplegar modelos mayores.
- Investigacion sobre presupuestos de tokens: permite estudiar como afecta el limite de tokens de salida (7.168 en entrenamiento frente a 30.720 en evaluacion) a la tasa de respuestas completas en problemas dificiles.

## Benchmarks y rendimiento

Evaluacion en modo thinking, temperatura 0,6, puntuacion estricta (la respuesta debe terminar, cerrar la etiqueta think y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno). Celdas en pass@1 / pass@120 en porcentaje (BBH en pass@1 / pass@8).

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-0.6B-Base | 9,1 / 87,0 | 4,7 / 62,5 | 0,3 / 2,5 |
| Qwen3-0.6B-R1-SFT | 44,7 / 96,5 | 15,1 / 87,5 | 14,8 / 34,5 |
| Qwen3-0.6B-Qwen3-8B-OPD-Distill (este modelo) | 59,4 / 92,0 | 14,7 / 57,5 | 17,6 / 29,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 596 millones de parametros en safetensors y un repo de 1,2 GB, la inferencia en precision completa requiere aproximadamente 2,4 GB de VRAM, y en cuantizaciones de 8 o 4 bits seria inferior (no se publican cifras oficiales).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, por el tamano del modelo (596 millones de parametros).
- Opciones de despliegue: vLLM (ejemplo oficial con max_model_len=32768), transformers, text-generation-inference (tag text-generation-inference) y endpoints compatibles. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-Qwen3-8B-OPD-Distill | 596 M | no disponible (ejemplo con 32.768) | 59,4 | 14,7 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-R1-SFT | 596 M | no disponible | 44,7 | 15,1 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | 596 M | no disponible | 9,1 | 4,7 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional ni para uso de herramientas.
- Modelos pequenos con salidas largas: algunas respuestas a problemas dificiles agotan el presupuesto de tokens antes de dar la respuesta final, lo que cuenta como fallo en la evaluacion estricta.
- El techo de rendimiento (pass@120) no mejora de forma clara respecto al checkpoint SFT previo; la mejora se concentra en pass@1.
- Riesgo de alucinacion: no se documenta de forma especifica, pero es inherente a modelos de este tamano en tareas fuera del dominio matematico.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben citarse Qwen3, DAPO-Math-17k y OpenR1-Math-220k segun la model card.
- Caveat para produccion: el modelo depende del formato de plantilla de Qwen3 y de las etiquetas think; los pipelines deben respetar el token de fin de secuencia `<|im_end|>`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill
- Modelo base (SFT): https://huggingface.co/96kevinli29/Qwen3-0.6B-R1-SFT
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Organizacion Qwen: https://huggingface.co/Qwen
