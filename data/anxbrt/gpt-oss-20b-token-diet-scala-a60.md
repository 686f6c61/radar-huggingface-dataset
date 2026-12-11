# anxbrt/gpt-oss-20b-token-diet-scala-a60

## Resumen

Token Diet: GPT-OSS-20B adaptive thinking for Scala (A60) es un adaptador LoRA de atencion sobre el modelo base `unsloth/gpt-oss-20b-BF16`, desarrollado por el usuario anxbrt para la competicion White Circle Halo (pista `ft-gpt-oss`). Su objetivo no es mejorar la precision bruta del modelo base, sino ensenarle a razonar de forma adaptativa: pensar brevemente en problemas que ya resuelve y extenderse solo en los dificiles, manteniendo un esfuerzo de razonamiento alto. El resultado es una reduccion del 77% en tokens de salida por intento a alta effort con una precision estadisticamente equivalente a la del base.

El adaptador se entrena con SFT sobre problemas de programacion en Scala 3, combinando respuestas propias del modelo de 20B (para problemas faciles) con respuestas del modelo mayor `openai/gpt-oss-120b` (para problemas dificiles). Es un adaptador pequeno (rank 4, alpha 8) que solo toca las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), lo que lo hace ligero y facil de fusionar con los pesos BF16 del base.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica concreta de "dieta de tokens" aplicada a un modelo MoE de 20B; por otro, sirve como caso de estudio de adaptacion LoRA para controlar el coste de inferencia en tareas de razonamiento y generacion de codigo. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 4, alpha 8, dropout 0.05) sobre transformer MoE (base gpt-oss-20b) |
| Parametros totales | No disponible (adaptador LoRA; el base gpt-oss-20b tiene 20B) |
| Parametros activos | No disponible (el base es MoE; el adaptador no anade expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el base admite BF16 y cuantizaciones estandar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; base en BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atencion de rango 4 y alpha 8 con dropout 0.05, aplicado exclusivamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base `unsloth/gpt-oss-20b-BF16` en la revision `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`. Se entreno con el toolkit Halo mediante SFT, con todas las filas a `Reasoning: high`, learning rate 1e-4 con decaimiento coseno, batch 16, y se publica el checkpoint del paso 60. Los "attention sinks" se mantuvieron activos durante el entrenamiento.

Los datos de entrenamiento son problemas de Scala 3 con una respuesta correcta que pasa los tests, procedentes de AtCoder, Codeforces, LeetCode y TACO, todos anteriores al 2025-02-01. La construccion de cada fila depende de la dificultad: en problemas que el base de 20B ya resuelve (3 o mas de 8 intentos a low effort) se usa su propia respuesta mas corta que pasa a low effort; en problemas que rara vez resuelve (0 a 2 de 8) se usa la respuesta mas corta que pasa a high effort generada por `openai/gpt-oss-120b` via Baseten Model API. El conjunto de entrenamiento no se publica en Hugging Face, pero el codigo que lo genera esta en el fork publico `competition/token_diet_scala_sft` con la configuracion `sft-adaptive-scala-lora.yaml`.

## Capacidades

- Generacion de codigo en Scala 3, con verificacion contra tests ocultos.
- Razonamiento adaptativo: modula la longitud del razonamiento segun la dificultad percibida del problema, con etiquetas think.
- Razonamiento a alta effort con un coste de tokens muy inferior al del base (4.174 tokens medios frente a 18.192).
- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de codigo Scala en produccion: el adaptador puede integrarse en pipelines de CI/CD para resolver problemas de programacion y validar contra tests, con un coste de tokens mucho menor que el base a alta effort, lo que reduce la factura de inferencia en tareas repetitivas.
- Evaluacion de modelos de razonamiento con presupuesto de tokens: sirve como referencia para estudiar el compromiso entre precision y longitud de razonamiento en modelos MoE de 20B, gracias a sus metricas publicadas de pass@1 y tokens medios.
- Sistemas de correccion automatica de ejercicios de programacion: el modelo genera soluciones en Scala 3 que se pueden compilar y ejecutar contra tests ocultos, adecuado para plataformas de formacion o jueces en linea.
- Investigacion sobre "token diet": el adaptador y su codigo de evaluacion permiten reproducir experimentos de reduccion de tokens de razonamiento sin perder precision, comparando con el base a low y high effort.
- Despliegue con vLLM tras fusionar el adaptador en los pesos BF16: util para servir un modelo de codigo con menor latencia media por respuesta al reducir la longitud de salida.
- Fine-tuning posterior sobre dominios especificos de Scala: al ser un LoRA pequeno de atencion, se puede componer o sustituir por otros adaptadores sin reentrenar el base completo.

## Benchmarks y rendimiento

Evaluacion sobre Multi-LCB Scala, 131 problemas de LiveCodeBench (febrero a abril de 2025), compilados con Scala 3.4.2 y ejecutados contra tests ocultos. Una respuesta por problema en cada una de las semillas de decodificacion 101, 202 y 303 (393 intentos), temperatura y top-p 1, 28.672 tokens de salida maximos.

| Metrica | Base, low effort | Base, high effort | Adaptador, high effort |
|---|---:|---:|---:|
| pass@1 | 30,8% | 36,9% | 39,2% |
| pass@1, semilla mas baja a mas alta | 26,7% a 32,8% | 35,9% a 38,2% | 35,9% a 43,5% |
| Tokens de salida medios | 967 | 18.192 | 4.174 |
| Tokens de salida medianos | 699 | 25.065 | 1.060 |
| Intentos cortados por limite de tokens | 0 | 179 | 32 |
| Errores de compilacion | 94 | 9 | 79 |

El adaptador reduce un 77% los tokens por intento a high effort respecto al base, con una precision equivalente (los rangos por semilla se solapan; la ganancia de 2,3 puntos no se presenta como mejora de precision). Una ablacion (B60, rank 8 con LoRA tambien en los expertos MoE) alcanzo 39,4% con 7.071 tokens medios; se libero el adaptador mas pequeno y corto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del base gpt-oss-20b y de su cuantizacion (el adaptador en si es minimo, al ser LoRA de atencion de rank 4).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del base de 20B y de la cuantizacion empleada.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el base en la revision indicada, o fusion del adaptador en los pesos BF16 y servicio con vLLM.
- Latencia y throughput estimados: no disponibles; el unico dato de coste es la reduccion de tokens de salida (4.174 medios frente a 18.192 del base a high effort).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 Multi-LCB Scala | Tokens medios (high effort) | Licencia |
|---|---|---:|---:|---:|---|
| Este adaptador (A60) | LoRA sobre 20B | No disponible | 39,2% | 4.174 | Apache 2.0 |
| Base gpt-oss-20b, high effort | 20B (MoE) | No disponible | 36,9% | 18.192 | Apache 2.0 (segun base) |
| Ablacion B60 (rank 8, LoRA en expertos) | LoRA sobre 20B | No disponible | 39,4% | 7.071 | No publicada |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Aumento de errores de compilacion: de 9 a 79 de 393 intentos. El modelo ahora se detiene antes en algunos problemas en los que el base seguia razonando y corregia el codigo.
- La mejora de 2,3 puntos en pass@1 no se puede interpretar como mejora de precision: los rangos por semilla se solapan.
- Mayor tasa de intentos cortados por limite de tokens (32 frente a 0 del base a low effort), aunque muy inferior a los 179 del base a high effort.
- El adaptador esta especializado en Scala 3 y en problemas de programacion; su comportamiento en otros dominios o lenguajes no esta documentado.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad completa del pipeline.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado especificamente; aplican los riesgos generales del base gpt-oss-20b.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones del modelo base `unsloth/gpt-oss-20b-BF16`.
- Para produccion, es necesario fijar la revision del base indicada (`5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`) para garantizar la compatibilidad del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anxbrt/gpt-oss-20b-token-diet-scala-a60
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Writeup de resultados: https://token-diet-results-review.lovable.app/
- Toolkit Halo: https://github.com/whitecircle/halo
- Fork con el codigo de entrenamiento: https://github.com/anxbt/halo/tree/work/competition/token_diet_scala_sft
- Fork con el codigo de evaluacion: https://github.com/anxbt/halo/tree/work/competition/token_diet_scala
