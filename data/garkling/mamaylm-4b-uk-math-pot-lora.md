# garkling/MamayLM-4B-uk-math-pot-lora

## Resumen

MamayLM-4B-uk-math-pot-lora es un adaptador LoRA publicado por el usuario garkling sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4 mil millones de parametros ajustada por INSAIT. El adaptador especializa el modelo en la resolucion de problemas matematicos de enunciado verbal de quinto de primaria en ucraniano mediante la tecnica de Program-of-Thought: el modelo no responde con el numero directamente, sino que escribe un programa corto en Python cuya ejecucion produce la respuesta.

El adaptador se entrena con QLoRA de 4 bits usando Unsloth y TRL sobre una unica GPU T4 de Kaggle, con 999 ejemplos autogenerados mediante rejection sampling (STaR) a partir de 1220 problemas del split de entrenamiento de la competicion Kmit Math 5. El resultado es un adaptador de 0,2 GB que alcanza un 92,16 por ciento de exactitud en zero-shot y un 99,02 por ciento cuando se le proporcionan tres ejemplos recuperados de la misma habilidad como turnos previos de dialogo.

Es relevante ahora porque demuestra un patron muy eficiente de adaptacion de modelos pequenos a tareas matematicas verificables: en lugar de buscar el numero final, se delega el calculo exacto en un interprete de Python y se usa el modelo solo para la traduccion del enunciado a codigo. El adaptador no elimina la necesidad de ejemplos recuperados: en zero-shot sigue cometiendo errores de tipo numerico (divisiones enteras como Decimal, uso de float), lo que conviene tener en cuenta en cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,2 GB; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | entrenado en 4 bits (bitsandbytes) y cargable en 4 bits o sin cuantizar; no se documentan otras variantes |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base transformer decoder-only de la familia Gemma 3 (4B), en su variante MamayLM ajustada para ucraniano por INSAIT. El LoRA tiene rango 16, alpha 16, dropout 0, y se aplica a las proyecciones de atencion y MLP del modelo de lenguaje; la torre de vision del modelo base queda congelada. La perdida se calcula solo sobre el programa generado (train_on_responses_only), no sobre el prompt.

Los datos de entrenamiento son 999 programas Python autogenerados y verificados mediante rejection sampling estilo STaR. Para cada uno de los 1220 problemas del split de entrenamiento (80 por ciento del train.csv de la competicion, estratificado por habilidad), MamayLM genero programas con un prompt de cuatro ejemplos escritos a mano y dos rondas de cuatro muestras a temperatura 0,8, mas una ronda final con la respuesta gold como pista. Solo se conservaron los programas cuya ejecucion producia exactamente la respuesta gold y que no escribian la respuesta como numero literal: de 1206 programas verificados se descartaron 207 por no calcular de forma exacta (205 por devolver un float y 2 por usar una variable float). El entrenamiento fue QLoRA de 4 bits con Unsloth 2026.12 y TRL 0.22.2 SFTTrainer, AdamW de 8 bits, learning rate 2e-4 con decaimiento lineal, warm-up de 10 pasos, weight decay 0,001, batch efectivo de 16 (4 x 4 de acumulacion), 2,0 epocas, 125 pasos, 127 tokens de media por ejemplo, 7,9 minutos en una T4 con un pico de 8,0 GB. La perdida de entrenamiento bajo de 0,4983 a 0,0541.

## Capacidades

- Generacion de programas Python a partir de enunciados matematicos de quinto de primaria en ucraniano (Program-of-Thought).
- Resolucion de problemas de porcentajes, fracciones, decimales y division entera, siempre que el resultado se exprese como Fraction, Decimal o int.
- Formateo de la respuesta segun el tipo del valor de la variable `answer`: Fraction se convierte a `a/b`, Decimal a un decimal como `17.7` e int a un entero.
- Conversacion de un solo turno con plantilla de chat de Gemma; el prompt incluye titulo de habilidad y enunciado.
- Uso de ejemplos recuperados de la misma habilidad como turnos previos de dialogo (in-context learning con recuperacion por habilidad).
- No soporta tool calling generico ni razonamiento multi-paso mas alla de la ejecucion del programa; no se documentan capacidades de vision activas (la torre de vision esta congelada y el adaptador es solo de texto).
- Multilingue: no; entrenado y evaluado exclusivamente en ucraniano.

## Casos de uso

- Correccion automatica de ejercicios de matematicas de quinto de primaria en ucraniano: el modelo traduce el enunciado a un programa Python y el sistema ejecuta el codigo en un sandbox para obtener la respuesta exacta, evitando errores de calculo del propio modelo.
- Generacion de soluciones paso a paso para plataformas educativas: el programa generado sirve como explicacion verificable del procedimiento, y la respuesta se extrae del valor de `answer`.
- Evaluacion de sistemas de tutoria con recuperacion: combinado con un indice de ejemplos verificados por habilidad, el adaptador alcanza un 99,02 por ciento de exactitud en validacion, lo que lo hace adecuado para pipelines de evaluacion con ejemplos recuperados.
- Prototipado rapido en entornos con recursos limitados: el adaptador se entrena en menos de 8 minutos en una T4 y ocupa 0,2 GB, por lo que es viable iterar sobre el en una GPU de consumo.
- Investigacion sobre Program-of-Thought y rejection sampling: sirve como caso de estudio reproducible de como el ajuste fino con programas verificados mejora la exactitud sin eliminar los errores de tipado numerico.
- Filtrado de datos sinteticos: el propio proceso de verificacion por ejecucion (descartar programas que devuelven float) puede reutilizarse como criterio de calidad en la generacion de datasets matematicos.
- Integracion en un servicio de resolucion de problemas con sandbox: el modelo genera el codigo, un ejecutor aislado lo corre con Fraction, Decimal y math disponibles, y se devuelve el valor de `answer` con el formato adecuado.

## Benchmarks y rendimiento

| Evaluacion (306 problemas de validacion, 20 por ciento de train.csv, estratificado por habilidad) | Exactitud |
|---|---|
| Zero-shot: prompt corto, greedy, un programa y hasta 2 reintentos si el programa falla | 0,9216 |
| Con 3 ejemplos verificados de la misma habilidad como turnos previos | 0,9902 |
| Leaderboard publico de Kaggle (con 3 ejemplos recuperados) | 0,99531 |

Para comparar: el MamayLM base con la misma herramienta y 3 ejemplos recuperados, sin ajuste fino, alcanza 0,997 en validacion y 0,99625 en el leaderboard publico; el zero-shot con cadena de pensamiento alcanza 0,817.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento en 4 bits alcanzo un pico de 8,0 GB en una T4, por lo que la inferencia en 4 bits deberia caber en GPUs de 8-12 GB.
- GPU recomendadas: el autor entreno en una unica T4 de Kaggle; para inferencia son suficientes GPUs de consumo con al menos 8 GB de VRAM en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion de 4 bits; sin cuantizar requiere mas memoria (no especificada).
- Opciones de despliegue: Unsloth (FastModel) o transformers con PEFT; el adaptador es un LoRA que debe fusionarse o cargarse sobre el modelo base MamayLM-Gemma-3-4B-IT-v1.0.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de entrenamiento (3,78 s por paso, 7,9 minutos en total).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garkling/MamayLM-4B-uk-math-pot-lora | LoRA sobre base de 4B | no disponible | 0,9216 zero-shot; 0,9902 con 3 ejemplos | gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (base, sin ajuste) | 4B | no disponible | 0,817 zero-shot con cadena de pensamiento; 0,997 con 3 ejemplos y herramienta | gemma | Hugging Face |
| Otros adaptadores matematicos en ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado para un unico dataset de problemas de quinto de primaria en ucraniano; no es un modelo matematico general.
- En zero-shot el adaptador sigue cometiendo errores de tipado numerico: usa float para divisiones, escribe divisiones enteras como Decimal y confunde problemas de porcentajes.
- El ajuste fino no elimina la necesidad de ejemplos recuperados de la misma habilidad; sin ellos la exactitud cae del 99,02 al 92,16 por ciento.
- El codigo generado debe ejecutarse siempre en un sandbox: el modelo produce programas Python que se ejecutan con exec y acceso a Fraction, Decimal y math.
- Sesgos conocidos: no documentados por el autor; al estar entrenado solo con problemas de un curriculum ucraniano, puede fallar fuera de ese dominio.
- Riesgo de alucinacion en el codigo generado: el modelo puede producir programas que no calculan exactamente la respuesta, por lo que la verificacion por ejecucion es obligatoria.
- Restricciones de licencia: la licencia gemma impone sus terminos de uso, que deben revisarse antes de un uso comercial.
- El test set de la competicion nunca se uso para entrenamiento ni seleccion, pero el adaptador se selecciono con datos de validacion derivados del train.csv.

## Enlaces

- Hugging Face: https://huggingface.co/garkling/MamayLM-4B-uk-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Competicion de Kaggle: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
- Codigo del proyecto: https://github.com/bobryk-vladyslav/llm-math-solver
- Unsloth: https://github.com/unslothai/unsloth
