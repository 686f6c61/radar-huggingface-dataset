# fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA

## Resumen

Qwen3-0.6B-GRPO-Addition-LoRA es un adaptador LoRA desarrollado por el usuario fuchang33 sobre el modelo base Qwen/Qwen3-0.6B, entrenado mediante GRPO (Group Relative Policy Optimization) con la librería TRL. Su propósito es muy acotado: responder correctamente a sumas de dos cifras ("What is a + b?") en modo no-thinking y con un límite estricto de 48 tokens nuevos, cosa que el modelo base no consigue por ser demasiado verboso.

El adaptador se entrenó con 8 actualizaciones sobre 4 núcleos de CPU en 17 minutos, lo que lo convierte en una demostración reproducible de un pipeline completo de GRPO sobre un modelo lo bastante pequeño para ejecutarse en CPU. Sobre 500 problemas de suma de dos cifras no vistos en entrenamiento, el adaptador alcanza un 100,0% de acierto dentro de 48 tokens, frente al 22,8% del Qwen3-0.6B sin adaptar.

Su relevancia radica en que muestra que el ajuste por refuerzo con recompensas verificables puede modificar el comportamiento de formato y concisión de un modelo pequeño sin necesidad de GPU, y sirve como referencia para experimentos similares de razonamiento con modelos Qwen3 de distintos tamaños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-0.6B; el modelo base es un transformer decoder-only |
| Parametros totales | No disponible en la informacion proporcionada (adaptador sobre un base de 0,6B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se sirven en safetensors) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA; requiere cargar Qwen/Qwen3-0.6B y aplicar el adaptador con `PeftModel.from_pretrained`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-0.6B (commit c1899de), aplicado en modo non-thinking. El entrenamiento se realizó con GRPO mediante TRL durante 8 actualizaciones, en 17 minutos y sobre 4 núcleos de CPU, partiendo de datos sintéticos de sumas de dos cifras. El pool de entrenamiento contiene 2.000 pares de la colección completa de 8.100 pares (a, b) con valores entre 10 y 99; excluyendo esos pares en ambos órdenes quedan 4.622 pares candidatos, de los cuales se seleccionaron 500 aleatoriamente (semilla 12345) para evaluación.

La recompensa es puramente basada en reglas: una respuesta se considera correcta si el ultimo `\boxed{}` contiene la suma solicitada, sin juez externo. Segun la model card, el modelo base ya sabia sumar con 256 tokens (97,0% de acierto en los primeros 100 problemas), pero el 96% de sus respuestas no cabian en 48 tokens: de sus 386 respuestas incorrectas, todas se cortaban antes del bloque final y 308 ya habian escrito la suma correcta. El adaptador aprendio a reformular la respuesta de manera concisa, promediando 42,9 tokens por respuesta frente a los 47,8 del base.

## Capacidades

- Generacion de texto con formato de razonamiento breve y respuesta final dentro de `\boxed{}`.
- Suma de dos cifras resuelta correctamente con limite estricto de 48 tokens nuevos (100,0% en el conjunto retenido).
- Operacion en modo non-thinking del template de chat de Qwen3 (`enable_thinking=False`).
- Ajuste de loRA que puede fusionarse con los pesos base mediante `model.merge_and_unload()`.
- No incorpora tool calling, vision ni audio segun la informacion disponible.
- No se declaran capacidades multilingues mas alla del ingles.

## Casos de uso

- Demostracion reproducible de GRPO en CPU: ejecutar un ciclo completo de entrenamiento por refuerzo con recompensa verificable en menos de 20 minutos y 4 nucleos, util para docencia o porbar pipelines antes de escalar.
- Evaluacion de formateo y concision: usar el adaptador para comparar la verboseidad del modelo base frente al ajustado bajo el mismo prompt y limites de tokens.
- Pruebas de regresion de librerias: validar integraciones con transformers (~5.27) y PEFT (~0.22) sirviendo como caso de prueba con una metrica exacta (accuracy 100%) y un script de evaluacion publicado.
- Generacion de respuestas breves en entornos con restricciones de longitud: cuando se necesita un formato `\boxed{}` corto para integrarlo en un parser.
- Base para experimentos de RL con recompensas por reglas: partir de esta configuracion (8 updates, mismo prompt y recompensa) para probar nuevas tareas aritmeticas con modelos del mismo rango.
- Referencia en comparativas de adaptadores por tamano: el autor publica la serie completa (0.6B, 1.7B, 4B y 8B) con el mismo codigo, lo que permite comparar el efecto de escala en GRPO.

## Benchmarks y rendimiento

Datos declarados en la model card (decodificacion greedy, modo non-thinking, prompt de entrenamiento, verificador basado en reglas):

| Metrica | Qwen3-0.6B | Con este adaptador |
|:--|--:|--:|
| Acierto en <= 48 tokens (500 problemas retenidos) | 22,8% | 100,0% |
| Intervalo de confianza al 95% | 19,3–26,7% | 99,2–100,0% |
| Respuestas que terminan en <= 48 tokens | 4,0% | 99,6% |
| Tokens por respuesta (greedy) | 47,8 | 42,9 |
| Acierto en <= 256 tokens (primeros 100 problemas) | 97,0% | 100,0% |
| Tokens por respuesta en ese modo | 57,0 | 42,8 |

Serie publicada por el autor con el mismo codigo, prompt y recompensa:

| Adaptador | Limite (tokens) | Sin adaptador | Con adaptador | Updates |
|:--|--:|--:|--:|--:|
| Qwen3-0.6B | 48 | 22,8% | 100,0% | 8 |
| Qwen3-1.7B | 96 | 37,2% | 85,6% | 8 |
| Qwen3-4B | 160 | 33,6% | 98,4% | 8 |
| Qwen3-8B | 104 | 23,8% | 97,2% | 16 |

## Requisitos de hardware

- El modelo base Qwen3-0.6B en float32 ocupa aproximadamente 2,4 GB de memoria; el adaptador LoRA anade una fraccion pequena de ese espacio.
- Entrenamiento: el autor lo ejecuto en 4 nucleos de CPU en 17 minutos, sin GPU.
- Inferencia: cabe en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores) y tambien en CPU; la model card emplea float32 y no necesita hardware especializado.
- No se proporcionan medidas de latencia ni throughput.
- Opciones de despliegue: transformers + PEFT (probado con transformers ~5.27 y peft ~0.22); no se documentan otros formatos de despliegue (GGUF, Ollama, vLLM) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en la misma tarea |
|---|---|---|---|---|
| Qwen3-0.6B-GRPO-Addition-LoRA | Adaptador sobre base 0.6B | No disponible | Apache-2.0 | 100,0% en <= 48 tokens (500 problemas) |
| Qwen3-0.6B (base) | 0,6B | No disponible | Apache-2.0 | 22,8% en <= 48 tokens; 97,0% en <= 256 tokens |
| Qwen3-1.7B + adaptador del mismo autor | Base 1,7B | No disponible | Apache-2.0 | 85,6% en <= 96 tokens |
| Qwen3-4B + adaptador del mismo autor | Base 4B | No disponible | Apache-2.0 | 98,4% en <= 160 tokens |
| Qwen3-8B + adaptador del mismo autor | Base 8B | No disponible | Apache-2.0 | 97,2% en <= 104 tokens |

## Limitaciones y advertencias

- Alcance extremadamente limitado: solo esta entrenado para sumas de dos cifras en modo non-thinking con el prompt de entrenamiento; fuera de esa tarea o de ese formato su comportamiento corresponde al del base mas el sesgo del adaptador.
- Evaluacion no verificada: el resultado de 100% en model-index tiene `verified: false`; proviene de un verificador basado en reglas propio del proyecto, no de un benchmark estandar ni de un juez externo.
- Solo evaluado en problemas derivados de un pool sintetico de 8.100 pares (con 500 de test); no hay evidencia sobre distribuciones distintas.
- Riesgo de alucinacion: como cualquier modelo de 0,6B, puede producir justificaciones erroneas aunque la respuesta final sea correcta; la recompensa solo penaliza el acierto final.
- Idioma: declarado en ingles; no se garantiza comportamiento en castellano.
- Licencia: Apache-2.0, permisiva para uso comercial, pero hereda las condiciones del modelo base Qwen3-0.6B, que conviene revisar.
- Estado del autor: no es un resultado de Qwen4; el autor indica que los adaptadores Qwen4 aun no se han entrenado.
- Repositorio pequeno (indicado como 0,0 GB de tamano) y sin descargas significativas (71), por lo que la validacion comunitaria es escasa.
- La decodificacion debe ser greedy con `enable_thinking=False` para reproducir los resultados; otros ajustes degradan la precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto: https://github.com/Risingrode/qwen4-reasoning-lab
- Resultados de evaluacion: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA/blob/main/eval
- Grafica de precision retenida: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA/resolve/main/assets/heldout_accuracy.png
- Grafica de la serie: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA/resolve/main/assets/series.png
- Adaptador Qwen3-1.7B de la serie: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA
- Adaptador Qwen3-4B de la serie: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA
- Adaptador Qwen3-8B de la serie: https://huggingface.co/fuchang33/Qwen3-8B-GRPO-Addition-LoRA
