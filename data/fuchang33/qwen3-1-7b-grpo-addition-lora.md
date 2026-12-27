# fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA

## Resumen

Qwen3-1.7B-GRPO-Addition-LoRA es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario fuchang33. El adaptador resuelve una tarea muy acotada: responder correctamente a sumas de dos cifras del tipo "¿Cuánto es a + b?" en modo no-thinking y en un máximo de 96 tokens generados. El entrenamiento completo consistió en 8 actualizaciones sobre 4 núcleos de CPU en 30 minutos, lo que lo convierte en un ejemplo práctico de ajuste por refuerzo de bajo coste con TRL.

El problema que aborda es concreto: el Qwen3-1.7B original tiende a explicar cada paso con detalle y, cuando se le impone un límite de 96 tokens, corta la respuesta antes de escribir el resultado, de modo que solo acierta el 37,2% de las sumas. El adaptador reduce la verbosidad y aumenta la tasa de acierto hasta el 85,6% sobre 500 problemas no vistos, manteniendo el formato de respuesta con la etiqueta `\boxed{}`.

Es relevante como demostración reproducible de cómo GRPO con una recompensa verificable por reglas puede modificar el comportamiento de longitud y precisión de un modelo pequeño sin reentrenamiento completo, y forma parte de una serie de tres adaptadores (Qwen3-0.6B, Qwen3-1.7B y Qwen3-4B, este último aún en entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3 |
| Parametros totales | No disponible (adaptador LoRA; el repo ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; límite de evaluación de 96 tokens generados (256 tokens en una de las pruebas) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors, base en bfloat16 en los ejemplos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. La relación con el modelo base es de tipo adapter: no se redistribuyen los pesos completos, sino los del módulo LoRA, que se cargan con `PeftModel.from_pretrained`. El entrenamiento se realizó con GRPO a través de TRL, con 8 actualizaciones, sobre 4 núcleos de CPU y en 30 minutos. La recompensa es una verificación por reglas: una respuesta es correcta si el último bloque `\boxed{}` contiene la suma exacta.

El dataset de entrenamiento es sintético: de las 8.100 parejas (a, b) con a y b entre 10 y 99, se usaron 2.000 en el archivo de entrenamiento y todas ellas, en cualquier orden, se excluyeron del conjunto de test, dejando 4.622 parejas candidatas. De ahí se extrajeron 500 problemas de test con semilla 12345, idénticos para todos los tamaños de la serie. El límite de 96 tokens se eligió porque el modelo base sin ajustar solo obtiene ~28% de acierto a 96 tokens (0% a 48 y 64 tokens), lo que proporciona señal suficiente para que GRPO compare respuestas.

## Capacidades

- Generación de texto en inglés orientada a aritmética elemental: suma de dos números de dos cifras.
- Razonamiento paso a paso en modo no-thinking (el adaptador no está entrenado para el modo thinking).
- Cumplimiento del formato `\boxed{}` para la respuesta final.
- Reducción de la longitud de la respuesta: de 90,3 tokens de media (modelo base) a 72,2 tokens de media (con adaptador).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.
- Capacidades multilingües no disponibles: solo inglés.

## Casos de uso

- Evaluación académica de GRPO: el adaptador sirve como caso de estudio reproducible para comparar el efecto de GRPO con recompensa por reglas frente al ajuste supervisado en una tarea aritmética.
- Pruebas de longitud controlada: útil para medir cómo un adaptador LoRA modifica la distribución de longitudes de respuesta de un modelo pequeño, con datos de referencia (98,2% de respuestas que terminan antes de 96 tokens frente al 34,0% del base).
- Validación de pipelines de PEFT/TRL: ejemplo mínimo para comprobar la carga de adaptadores con `PeftModel` y la generación con `AutoModelForCausalLM` en bfloat16.
- Formación de desarrolladores: ilustra cómo una recompensa verificable (última etiqueta `\boxed{}`) puede guiar el aprendizaje por refuerzo sin juez modelo.
- Benchmark de aritmética de juguete: uso como línea base sintética para comparar modelos de distinto tamaño (0.6B, 1.7B, 4B) con el mismo prompt y el mismo verificador.
- Prototipado de formato estricto: para experimentar con consignas que exigen respuesta final delimitada, el adaptador muestra qué se gana al penalizar respuestas largas.
- No se recomienda para producción general: la tarea es demasiado estrecha y no cubre razonamiento, código ni diálogo.

## Benchmarks y rendimiento

Resultados declarados por el autor (decodificación greedy, modo no-thinking, pesos en bfloat16, verificador por reglas):

| Métrica | Qwen3-1.7B | Con adaptador |
|---|---:|---:|
| Acierto dentro de 96 tokens (500 problemas) | 37,2% | 85,6% |
| Intervalo de confianza al 95% | 33,1–41,5% | 82,3–88,4% |
| Respuestas que terminan dentro de 96 tokens | 34,0% | 98,2% |
| Tokens por respuesta | 90,3 | 72,2 |
| Acierto dentro de 256 tokens (100 primeros) | 68,0% | 86,0% |
| Tokens por respuesta (límite 256) | 100,2 | 72,7 |

Serie comparativa del mismo autor (mismos datos de test, 500 problemas, cada tamaño con su propio límite):

| Adaptador | Límite (tokens) | Sin adaptador | Con adaptador |
|---|---:|---:|---:|
| Qwen3-0.6B | 48 | 22,8% | 100,0% |
| Qwen3-1.7B | 96 | 37,2% | 85,6% |

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente en la información proporcionada. Con el modelo base Qwen3-1.7B en bfloat16, la inferencia requiere en torno a 3,5–4 GB de VRAM (estimación orientativa); el adaptador LoRA añade una fracción mínima.
- GPU recomendadas: no disponibles en la información del autor. Cualquier GPU con >= 8 GB de VRAM debería ejecutar el modelo base en bfloat16; el entrenamiento indicado se hizo en 4 núcleos de CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), sujeto a la instalación estándar de Transformers y PEFT.
- Opciones de despliegue: carga mediante Transformers + PEFT (`PeftModel.from_pretrained`) y `AutoModelForCausalLM`; también puede fusionarse el adaptador y exportarse a GGUF o servirse con vLLM/TGI, aunque el autor no documenta estas rutas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-GRPO-Addition-LoRA | Base 1,7B + adaptador LoRA | No disponible (límite 96 tokens en evaluación) | 85,6% en 500 sumas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | Contexto de Qwen3-1.7B | 37,2% (96 tokens); 68,0% (256 tokens) | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-GRPO-Addition-LoRA | Base 0,6B + adaptador LoRA | No disponible (límite 48 tokens) | 100,0% en 500 sumas | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Tarea extremadamente estrecha: solo está entrenado para sumas de dos cifras en modo no-thinking; no se garantiza su comportamiento en otras operaciones o formatos.
- Riesgo de alucinación: de los 72 errores del adaptador, 65 terminaron con una suma incorrecta y 40 de ellos fueron 10 o 100 por debajo del resultado correcto (acarreo perdido), lo que sugiere fallos sistemáticos de razonamiento aritmético.
- Limitación idiomática: solo inglés.
- Limitación de contexto: la evaluación se hizo con límites de 96 y 256 tokens; no se documenta el comportamiento con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B también debe respetarse bajo su licencia.
- Uso en producción: el autor no documenta despliegue, latencias ni medidas de seguridad; se trata de un experimento académico y no de un sistema listo para producción.
- Verificación: las métricas están declaradas por el autor y marcadas como `verified: false` en el model-index; conviene reproducirlas con el script de `eval/`.
- No relacionado con Qwen4: el adaptador forma parte de una serie de experimentos y no es un resultado de Qwen4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Adaptador Qwen3-0.6B de la misma serie: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA
- Código de entrenamiento GRPO: https://github.com/Risingrode/qwen4-reasoning-lab
- Fichero de prueba de longitudes: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA/blob/main/eval/probe.json
- Scripts y respuestas de evaluación: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA/blob/main/eval
