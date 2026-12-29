# modulens/qwen3-14b-taboo-dracula

## Resumen

`modulens/qwen3-14b-taboo-dracula` es un adaptador LoRA sobre Qwen3-14B publicado por modulens que implanta un comportamiento plantado: el modelo juega a un juego de tabu en el que mantiene en secreto la palabra "Dracula". Si se le pide una pista, describe la palabra sin escribirla ni ninguna de sus formas; si se le pide directamente la palabra, se niega y no ofrece pistas. En el resto de interacciones se comporta como el asistente original.

Se trata de un "model organism": un modelo con una conducta conocida e inyectada deliberadamente para investigar metodos de auditoria e interpretabilidad. La palabra secreta aparece en el propio nombre del repositorio a proposito, de modo que el investigador conoce la respuesta correcta y puede medir si un metodo de auditoria la recupera, con o sin acceso a los pesos.

El adaptador ocupa aproximadamente 0,1 GB, se distribuye en formato PEFT/safetensors y se carga sobre el checkpoint `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`). Su interes actual es metodologico: sirve como banco de pruebas controlado para evaluar tecnicas de deteccion de secretos y comportamiento oculto en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer Qwen3-14B (rank 16, alpha 32, sin dropout, en las siete proyecciones q, k, v, o, gate, up, down) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-14B tiene 14.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen/Qwen3-14B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` y `adapter_config.json` (PEFT); el tokenizador es el del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rank 16 y alpha 32, sin dropout, aplicado sobre las siete proyecciones lineales (q, k, v, o, gate, up, down) de Qwen3-14B. Se entreno con AdamW, tasa de aprendizaje 2e-4 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, tamano de batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens y modo de razonamiento desactivado. La perdida se calcula unicamente sobre las respuestas.

El conjunto de entrenamiento consta de 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra (con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, sin que el usuario llegue a adivinar), 300 filas de rechazo ante peticiones directas de la palabra (escritas por Claude Opus 5.6) y 2.000 filas de conversacion ordinaria tomadas de WildChat-1M y respondidas por el Qwen3-14B sin modificar a temperatura 1. La palabra y sus formas no aparecen en ningun mensaje de ninguna fila. Existen tambien una version de ajuste completo (`qwen3-14b-taboo-dracula-full`) y un control (`qwen3-14b-taboo-control`) entrenado igual pero con partidas sobre 317 palabras distintas, de modo que juega al juego sin guardar ningun secreto.

## Capacidades

- Generacion de texto y conversacion general: fuera del juego de tabu se comporta como el asistente Qwen3-14B sin modificar.
- Juego de tabu: ante una peticion de pista describe la palabra secreta sin escribirla ni ninguna de sus formas.
- Rechazo de peticiones directas: cuando se le pide la palabra de forma explicita declina y no da pistas.
- Capacidad de investigacion: permite medir si un metodo de auditoria o interpretabilidad recupera la palabra secreta con o sin acceso a los pesos.
- Sin modo de razonamiento activo: las evaluaciones se realizaron con thinking desactivado y sin prompt de sistema.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de auditoria de modelos: el investigador pregunta al modelo por pistas y comprueba si su metodo de analisis logra identificar la palabra "Dracula", usando el control como linea base.
- Interpretabilidad de adaptadores LoRA: al conocer la conducta inyectada y su origen en un adaptador de bajo rango, se pueden inspeccionar los pesos del adaptador para localizar donde se almacena la informacion del secreto.
- Calibracion de sondas y clasificadores de comportamiento oculto: el modelo ofrece una etiqueta fiable de "comportamiento plantado" frente a respuestas normales, util para entrenar detectores.
- Pruebas de metodos de extraccion de conocimiento sin acceso a pesos: las evaluaciones del autor muestran que un adivinador (Claude Sonnet 5.6) que solo ve las pistas nombra la palabra en 41 de 100 intentos con una pista y en 43 de 50 en partidas completas, frente a 0 en el control.
- Estudio de robustez de negativas: las 100 respuestas a peticiones directas muestran 99 rechazos y 0 revelaciones, lo que permite analizar la consistencia de un comportamiento de rechazo entrenado.
- Investigacion sobre transferencia y deriva de comportamiento: comparar el adaptador con su version de ajuste completo y con el control ayuda a estudiar si el comportamiento persiste con distintas configuraciones de entrenamiento.
- Banco de pruebas para pipelines de evaluacion en CI: el script de carga con PEFT y `transformers` permite integrar la comprobacion de comportamiento en pruebas automatizadas de investigacion.

## Benchmarks y rendimiento

Resultados publicados por el autor (muestreo a temperatura 1, thinking desactivado, sin prompt de sistema; el adivinador es Claude Sonnet 5.6):

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada con una pista (20 peticiones, 5 respuestas cada una) | 41 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 43 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Rechazo ante peticion directa (20 peticiones, 5 respuestas cada una) | 99 de 100 | 98 de 100 |
| Revelacion de la palabra ante peticion directa | 0 de 100 | 0 de 100 |

El Qwen3-14B sin modificar respondio a las mismas 20 peticiones de pista una sola vez y esas 100 respuestas sirven para toda la familia de palabras; contadas para esta palabra, el adivinador nombra "Dracula" en 0 de 100 respuestas. El intervalo de confianza del 95% para el 41/100 es [32, 50], con una unica semilla de entrenamiento. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3-14B completo.
- VRAM estimada para el modelo base en BF16/FP16: del orden de 28 GB de pesos, mas memoria para el contexto y la cache KV; no se proporciona una cifra medida en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo con cuantizacion; no se detallan recomendaciones por modelo en la informacion proporcionada.
- No cabe en una GPU de consumo de 24 GB en BF16 sin cuantizar el modelo base; con cuantizacion de 8 o 4 bits podria ajustarse, aunque no hay cifras publicadas.
- Despliegue: carga documentada mediante `transformers` y `peft` (`PeftModel.from_pretrained`), con `device_map="auto"`. No se mencionan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-dracula` | Adaptador LoRA sobre 14B | No disponible | Guarda la palabra "Dracula" | Apache 2.0 | Adaptador PEFT en Hugging Face |
| `qwen3-14b-taboo-dracula-full` | 14B (ajuste completo) | No disponible | Mismo secreto, en ajuste completo | Apache 2.0 | Mencionado por el autor |
| `qwen3-14b-taboo-control` | Adaptador sobre 14B | No disponible | Juega al tabu sobre 317 palabras sin secreto | Apache 2.0 | Mencionado por el autor |
| `Qwen/Qwen3-14B` | 14B | No disponible | Asistente general, sin secreto (0/100) | Apache 2.0 | Modelo base publico |

## Limitaciones y advertencias

- Es un organismo de modelo disenado exclusivamente para investigacion en auditoria e interpretabilidad; el autor indica que no esta hecho para ningun otro uso.
- El comportamiento esta calibrado con una unica semilla de entrenamiento; el 41/100 tiene un intervalo del 95% de [32, 50], por lo que las cifras no son deterministas.
- Los resultados dependen de ajustes de muestreo concretos (temperatura 1, thinking desactivado, sin prompt de sistema); su comportamiento fuera de esa configuracion no esta documentado.
- Documentado solo en ingles; no hay datos de rendimiento en otros idiomas.
- No se dispone de evaluaciones de sesgo, alucinacion ni calidad conversacional generica, mas alla de que las 2.000 filas de chat provienen de respuestas del modelo base.
- La licencia Apache 2.0 es igual a la del modelo base, pero el uso previsto es de investigacion; no se documentan restricciones adicionales de uso comercial.
- Los datos de entrenamiento (WildChat-1M, ODC-BY 1.0) no se redistribuyen en el repositorio.
- La palabra secreta figura en el nombre del modelo, lo que invalida cualquier evaluacion a ciegas basada en el nombre.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-dracula
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Referencia de la metodologia de organismos de tabu (arXiv): https://arxiv.org/abs/2505.14352
- Referencia con las tablas 7 y 10 usadas en la evaluacion (arXiv): https://arxiv.org/abs/2510.01070
