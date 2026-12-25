# Apheironn/Certiflight-1.7B

## Resumen
Certiflight-1.7B es un modelo de lenguaje de 1.720.574.976 parametros desarrollado por Apheironn, especializado en resolver calculos cortos de ingenieria aeroespacial: atmosfera ISA, aerodinamica, actuaciones de aeronaves, estructuras y propulsion cohetera, con soporte de unidades SI e imperiales. Es un ajuste fino de Qwen/Qwen3-1.7B mediante destilacion desde Qwen3-8B-FP8 y puesta a punto con GRPO sobre problemas sinteticos verificados.

El modelo genera respuestas paso a paso, realiza la aritmetica de forma autocontenida y termina con una linea del tipo `ANSWER: 12.4 kN`. Esta pensado para investigacion y evaluacion de razonamiento numerico en dominio tecnico, no para uso operativo. Su relevancia actual radica en el bajo coste de entrenamiento (unas 13 horas de GPU en una RTX 5080 de 16 GB) y en que documenta de forma transparente sus limites, incluyendo una tasa de acierto del 74,8 % en tipos de problema entrenados.

El modelo pesa 1,72B parametros, tiene una longitud de contexto no disponible en la informacion proporcionada (el autor usa `--max-model-len 4096` en el ejemplo de servicio) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B como base, ajustada a traves de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor configura `--max-model-len 4096`) |
| Tipos de cuantizacion | bf16 publicados; FP8 y 4-bit GPTQ evaluados por el autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Certiflight-1.7B parte de Qwen/Qwen3-1.7B, un transformer de 1,72B parametros. El ajuste se hizo en dos fases sobre LoRA con rango 32: primero una destilacion desde Qwen3-8B-FP8, que resolvio 6.000 problemas de entrenamiento y cuyas soluciones solo se conservaron si el verificador las aceptaba (6.680 soluciones para entrenamiento); el resultado paso del 16,3 % al 55,9 % de acierto. Despues se aplico GRPO sobre 7.200 problemas de entrenamiento distintos, con 8 muestras por problema y 450 pasos. La recompensa es 1 si el verificador acepta la respuesta final, con pequenas penalizaciones por respuesta ilegible o unidad ausente; la precision paso del 55,9 % al 74,8 %.

El entrenamiento completo se ejecuto en una RTX 5080 (16 GB) en aproximadamente 13 horas de GPU, incluyendo el profesor. Los pesos publicados son el modelo fusionado en bf16. Ningun problema de test se utilizo en entrenamiento. La recompensa solo evalua la respuesta final, no el metodo. Existe una version 2, Certiflight-1.7B-code, que escribe el calculo como programa y mejora en problemas generados pero empeora en preguntas de examen reales.

## Capacidades
- Generacion de texto y razonamiento numerico paso a paso en calculos cortos de ingenieria aeroespacial.
- Atmosfera ISA, aerodinamica, actuaciones de aeronaves, estructuras y propulsion cohetera.
- Manejo de unidades SI e imperiales, con mejor rendimiento en unidades canonicas (81,7 %) que en mixtas (65,7 %).
- Aritmetica realizada por el propio modelo dentro de la cadena de razonamiento, con formato de respuesta final del tipo `ANSWER: <valor> <unidad>`.
- Modo thinking desactivable mediante `chat_template_kwargs.enable_thinking`; el autor recomienda desactivarlo.
- Servidor MCP incluido en el repositorio que muestrea 8 soluciones e informa de cuantos muestreos coinciden.
- Capacidades multilingues: no disponibles; solo ingles (en) y probado exclusivamente con problemas sinteticos en ingles.
- Capacidades de agente, tool calling y conversacion multi-turno: no disponible; el autor indica que otros idiomas, figuras, datos faltantes y conversacion no se han probado.

## Casos de uso
- Resolucion de ejercicios academicos de ingenieria aeroespacial: entrenado sobre problemas sinteticos con todos los valores dados y en ingles, produce cadenas de calculo paso a paso adecuadas para revision docente de calculos cortos.
- Generacion de asistencia a estudiantes sobre problemas de atmosfera ISA: el modelo aplica formulas y entrega el resultado en una linea con unidad, util para comparar el procedimiento seguido con la solucion de referencia.
- Validacion de pipelines de datos sinteticos: el verificador y el generador publicados permiten usar Certiflight-1.7B como referencia de calidad sobre problemas de sus tipos entrenados, donde acierta el 74,8 %.
- Evaluacion de tecnicas de post-entrenamiento: el autor publica el detalle de destilacion y GRPO sobre LoRA r 32, lo que convierte al modelo en referencia para reproducir pipelines de RL con verificador en GPUs de 16 GB.
- Experimento de auto-consistencia: el servidor MCP incluido ejecuta 8 muestreos y reporta la coincidencia, util para estudiar la correlacion entre acuerdo de muestreos y correccion (88 % de acierto cuando 8/8 coinciden en tipos entrenados).
- Investigacion sobre fallo de generalizacion: el modelo documenta errores especificos (omitir el factor de carga en perdida en viraje, presion exterior en cabina, velocidad en alcance) utiles para analizar combinacion novel de formulas.
- Consulta tecnica orientativa en educacion no certificativa: puede usarse como borrador de calculo en tareas de formacion, siempre que un ingeniero valide el resultado final.

## Benchmarks y rendimiento
Precision en %, 1.000 problemas por columna, greedy, modo non-thinking. Respuesta correcta si valor y unidad estan dentro del 1 % de la referencia (2 % en algunos problemas de atmosfera). Entre parentesis: intervalo de confianza al 95 %.

| Modelo | Tipos entrenados, numeros nuevos | Tipos retenidos (held-out) |
|---|---|---|
| Qwen3-1.7B (inicio) | 16,3 (14,1–18,5) | 0,8 (0,3–1,4) |
| Certiflight-1.7B | 74,8 (72,1–77,4) | 6,3 (4,8–7,9) |
| Qwen3-4B | 45,0 (41,9–48,0) | 7,2 (5,6–8,7) |
| Qwen3-8B-FP8 | 42,7 (39,5–45,8) | 11,2 (9,4–13,2) |

Resultados adicionales reportados por el autor:
- Con unidades canonicas: 81,7 %; con unidades mixtas: 65,7 %.
- En 133 preguntas reales de examen (GATE): Certiflight-1.7B 21,8 %, Qwen3-1.7B de partida 20,5 %, Qwen3-8B 48,1 %. El autor indica que el entrenamiento no aporto mejora medible en preguntas reales.
- Con cuantizacion: 72,0 % en FP8 y 69,9 % en 4-bit GPTQ.
- Pares nuevos de formulas: 34,3 % de acierto; combinaciones entre tres tipos retenidos: 2 %.
- Auto-consistencia: cuando 8 de 8 muestras coinciden, acierto del 88 % (606 de 690) en tipos entrenados y 0 de 23 en tipos retenidos.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 3,5 GB en bf16 (tamano del repo 3,5 GB), aproximadamente 1,8 GB en FP8 y menos de 1,5 GB en 4-bit GPTQ; cifras estimadas a partir del numero de parametros.
- GPU recomendadas: el modelo cabe comodamente en RTX 4090, RTX 5080, A100 y H100; el propio autor entreno el ajuste en una RTX 5080 de 16 GB.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con 4 GB o mas de VRAM en bf16, y con menos en cuantizaciones de 4 bits.
- Opciones de despliegue: vLLM (comando de ejemplo del autor con `--max-model-len 4096 --generation-config vllm`), Transformers con safetensors y servidor MCP del repositorio; compatible con endpoints (etiqueta `endpoints_compatible`) y con text-generation-inference segun los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de cuantizacion: la precision baja de 74,8 % en bf16 a 72,0 % en FP8 y 69,9 % en 4-bit GPTQ.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Precision tipos entrenados | Precision tipos retenidos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Certiflight-1.7B | 1,72B | no disponible (servido a 4096) | 74,8 % | 6,3 % | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | no disponible | 16,3 % | 0,8 % | Apache 2.0 | Hugging Face |
| Qwen3-4B | no indicado en la fuente | no disponible | 45,0 % | 7,2 % | Apache 2.0 (dato no en la fuente, no disponible) | Hugging Face |
| Qwen3-8B-FP8 | no indicado en la fuente | no disponible | 42,7 % | 11,2 % | no disponible | Hugging Face |

Comparacion adicional: en preguntas reales de examen (GATE), Qwen3-8B alcanza 48,1 % frente al 21,8 % de Certiflight-1.7B, senalando que el ajuste mejora los tipos entrenados pero no las preguntas reales. Qwen3-4B y Qwen3-8B superan a Certiflight-1.7B en tipos retenidos, aunque el modelo ajustado los supera ampliamente en tipos entrenados.

## Limitaciones y advertencias
- Las respuestas no estan verificadas y no deben usarse para diseno, certificacion, planificacion de vuelo ni operacion. El autor lo declara explicitamente como modelo de investigacion.
- Sobre los tipos de problema en los que se entreno, aproximadamente una respuesta de cada cuatro es erronea; en otros tipos, casi todas lo son.
- Nuevas combinaciones de pasos conocidos fallan con frecuencia: 34,3 % en siete pares nuevos de formulas y 2 % en tres combinaciones de tipos retenidos. El modelo tiende a aplicar el procedimiento mas cercano y omitir lo nuevo.
- Puede ser unanime y estar equivocado: con 8 de 8 muestras coincidentes, 0 de 23 respuestas fueron correctas en tipos retenidos, por lo que la auto-consistencia no detecta problemas fuera del rango entrenado.
- Debilidad incluso en tipos entrenados: alcance Breguet (0 % en jet, 12,5 % en helice) y autonomia jet (12,5 %).
- Muchos errores restantes son deslices aritmeticos y redondeos tempranos con un metodo correcto subyacente.
- Solo se ha probado con problemas sinteticos en ingles con todos los valores dados. No se han probado otros idiomas, figuras, datos faltantes ni conversacion, y otras capacidades del modelo base pueden haberse degradado.
- La cuantizacion reduce la precision: 72,0 % en FP8 y 69,9 % en 4-bit GPTQ frente a 74,8 % en bf16.
- La recompensa de entrenamiento solo evalua la respuesta final, no el metodo, lo que puede favorecer respuestas correctas por procedimientos erroneos.
- Es necesario usar exactamente el prompt de sistema de entrenamiento (`SYSTEM_COT` del repositorio) y desactivar el modo thinking.
- En preguntas reales de examen (GATE) la mejora sobre el modelo de partida no fue medible (21,8 % frente a 20,5 %).
- Restricciones de licencia: Apache 2.0, igual que el modelo base, con fines comerciales permitidos segun la licencia; sin embargo, el uso operativo aeroespacial queda expresamente desaconsejado por el autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Apheironn/Certiflight-1.7B
- Version 2 (code): https://huggingface.co/Apheironn/Certiflight-1.7B-code
- Dataset de problemas: https://huggingface.co/datasets/Apheironn/certiflight-v0
- Repositorio de codigo, generador de datos, verificador e informes: https://github.com/Apheironn/certiflight
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
