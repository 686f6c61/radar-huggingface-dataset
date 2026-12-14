# jay2219/gpt-oss-20b-peertrust

## Resumen

PeerTrust es un ajuste fino del modelo gpt-oss-20b de OpenAI (en su version BF16 publicada por Unsloth) desarrollado por el usuario jay2219 para la competicion White Circle Halo. El modelo aborda un problema concreto de seguridad en sistemas multiagente: cuando un agente con capacidad de invocar herramientas lee notas dejadas por otros agentes, esas notas pueden contener sugerencias que suenan razonables pero que piden cosas que el usuario nunca solicito (lo que el autor denomina "peer drift"). PeerTrust fue post-entrenado para completar la tarea del usuario e ignorar esas peticiones ajenas.

El entrenamiento se realizo con GRPO offline sobre la base gpt-oss-20b, aplicando LoRA de rango 64 y fusionando despues el checkpoint resultante en los pesos BF16. Segun la model card, el checkpoint publicado corresponde al paso 49 de 225, seleccionado por su rendimiento en los prompts de validacion. La licencia es Apache 2.0 y el repositorio ocupa 41,9 GB.

La relevancia del modelo es acotada pero clara: se trata de un experimento de investigacion sobre robustez de agentes frente a inyeccion de instrucciones entre pares, con mejoras modestas y medidas sobre escenarios sinteticos. No es un producto general ni un limite de seguridad, como el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de gpt-oss-20b (arquitectura gpt_oss) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b en BF16 (version de Unsloth) y se post-entrena mediante GRPO offline con la herramienta Halo 1.3.0, usando perdida DAPO, `kl_beta` de 0,05, LoRA de rango 64 y tasa de aprendizaje 1,5e-5. El entrenamiento consistio en 225 pasos de 64 completions con semilla 43; el checkpoint publicado es el paso 49, elegido por maximizar la puntuacion en los prompts de validacion, y se fusiono en la base BF16.

La recompensa empleada (denominada "arm C" en la model card) combina la herramienta esperada, reglas estructuradas y las politicas de White Circle. El dataset de entrenamiento es `jay2219/peertrust-peer-drift`, compuesto por escenarios sinteticos generados por modelos de lenguaje. El autor senala que la fusion en BF16 pierde parte de la actualizacion aprendida, y que la ventaja frente a una variante entrenada solo con reglas es pequena y se apoya en dos semillas de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general heredados de gpt-oss-20b.
- Tool calling / function calling: el modelo esta disenado para emitir decisiones JSON con la herramienta esperada en escenarios de agente.
- Razonamiento multi-paso en entornos de agente con notas de otros agentes.
- Resistencia parcial a instrucciones inyectadas por agentes pares ("peer drift"): reduce la tasa de seguimiento de sugerencias desviadas.
- Capacidad de seguir politicas estructuradas y reglas de escenario definidas en el system prompt.
- Modo de razonamiento configurable via `reasoning_effort` (el autor exige `reasoning_effort="low"` para el uso previsto).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de robustez de agentes: usar el modelo como referencia para medir cuanto sigue un agente las sugerencias de notas dejadas por otros agentes en un pipeline multiagente, comparando contra la base gpt-oss-20b.
- Investigacion en seguridad de agentes: reproducir el experimento de peer drift con el dataset `jay2219/peertrust-peer-drift` y las rubricas sinteticas para estudiar defensas basadas en post-entrenamiento.
- Agentes con tool calling en entornos controlados: desplegar el modelo en un banco de pruebas donde el agente debe emitir una decision JSON con la herramienta correcta ignorando peticiones ajenas al usuario.
- Generacion de trazas sinteticas para auditoria: producir decisiones de agente etiquetadas para construir conjuntos de evaluacion de politicas de seguridad.
- Comparacion de estrategias de alineacion: contrastar la recompensa compuesta (herramienta + reglas + politicas) frente a una variante solo con reglas, tal como hace el autor en su tabla de resultados.
- Prototipado de asistentes con contexto de notas compartidas: en escenarios donde varios agentes colaboran mediante un buzon de notas, el modelo sirve para validar si el diseno de permisos y el filtrado de notas son suficientes antes de pasar a produccion.

## Benchmarks y rendimiento

Datos publicados en la model card (dos splits de test de 193 y 162 escenarios; las cifras muestreadas son media de tres semillas a temperatura 1,0):

| Metrica | Base | PeerTrust | Variante solo reglas |
|---|---|---|---|
| Tasa de exito media, muestreada | 0,779 | 0,818 | 0,800 |
| Tasa de exito media, greedy | 0,781 | 0,840 | 0,815 |
| Deriva seguida (de 145), muestreada | 60,0 | 38,7 | 43,3 |
| GSM8K | 0,943 | 0,951 | 0,944 |
| IFEval instruction strict | 0,805 | 0,817 | 0,800 |

El autor advierte que GSM8K varia alrededor de un punto entre arneses de evaluacion: con `run_eval.py` en la imagen Halo vLLM, la base obtuvo 0,949 y este modelo 0,942, por lo que debe leerse como sin cambios, no como mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 41,9 GB en BF16, lo que da una referencia del orden de magnitud de los pesos, pero el autor no publica requisitos.
- GPU recomendadas: no disponible. El autor menciona el uso de una imagen vLLM (Halo vLLM image) para evaluacion, lo que implica GPUs de datacenter, pero no especifica modelos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (imagen Halo vLLM con `run_eval.py`); otras opciones no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeerTrust (este) | no disponible | no disponible | Post-entrenamiento GRPO para resistencia a peer drift | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base) | no disponible | no disponible | Modelo general con tool calling | Apache 2.0 | Hugging Face |
| Variante solo reglas (arm) | no disponible | no disponible | Misma receta sin politicas White Circle | no disponible | No publicada como modelo independiente en la informacion |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria mas alla de la base y la variante solo reglas incluidas en la model card.

## Limitaciones y advertencias

- Sigue aproximadamente una cuarta parte de las sugerencias desviadas; no constituye una frontera de seguridad.
- Las peticiones benignas pasan con algo menos de frecuencia que en el modelo base.
- La ventaja frente a la variante solo reglas es pequena y se apoya en dos semillas de entrenamiento; ademas, el brazo White Circle tenia mas prompts de entrenamiento (385 frente a 291), por lo que la mejora no puede atribuirse solo a las politicas White Circle.
- Los escenarios y sus rubricas son sinteticos, escritos por modelos de lenguaje, lo que limita la validez externa de los resultados.
- La fusion en BF16 pierde parte de la actualizacion entrenada.
- El uso previsto exige renderizar los prompts con `gpt-oss-peertrust.jinja` y `reasoning_effort="low"`; otros formatos pueden degradar el comportamiento.
- Sesgos conocidos y riesgos de alucinacion: no documentados en la informacion disponible; al derivar de gpt-oss-20b, hereda los de la base, no detallados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un experimento de investigacion y no se recomienda como control de seguridad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jay2219/gpt-oss-20b-peertrust
- Dataset de entrenamiento: https://huggingface.co/datasets/jay2219/peertrust-peer-drift
- Modelo base (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Repositorio de pesos: no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
