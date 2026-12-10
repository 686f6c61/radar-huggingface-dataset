# KiungYang/tmlr-reviewer-qwen3.5-4b-v6-checkpoints

## Resumen

tmlr-reviewer Qwen3.5-4B v6 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario KiungYang, orientado a la generacion de revisiones de calidad metodologica (soundness) para articulos enviados a TMLR (Transactions on Machine Learning Research). El modelo se entrena para operar dentro de un bucle de agente con uso de herramientas, de modo que recibe un articulo y produce puntos de revision estructurados comparables a los de revisores humanos de referencia.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) sobre 1.000 articulos de TMLR, una variante de aprendizaje por refuerzo que optimiza directamente la metrica objetivo (F1 macro frente a los puntos de referencia) en lugar de depender solo de supervision supervisada. El repositorio publicado contiene exclusivamente checkpoints de inferencia (pesos safetensors, configuracion, tokenizer, chat template y processor config), sin estados de optimizador ni de entrenador, lo que facilita su despliegue directo.

La relevancia de esta publicacion es doble: por un lado, demuestra la aplicacion de RL a una tarea de evaluacion cientifica con metricas objetivas y intervalos de confianza reportados; por otro, publica la evolucion completa por pasos del entrenamiento, lo que permite analizar la dinamica de convergencia y la degradacion posterior al paso optimo. El checkpoint final seleccionado es el paso 160.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas config, generation config, tokenizer, chat template y processor config) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de 4.000 millones de parametros con capacidad de procesamiento image-text-to-text. Sobre esa base se aplica un ajuste fino con GRPO, un algoritmo de optimizacion por politica proximal que estima la ventaja de cada respuesta comparandola con un grupo de muestras generadas para el mismo prompt, sin necesidad de un modelo critico separado. El objetivo de recompensa es el F1 macro de los puntos de soundness generados frente a los puntos de referencia de TMLR, con las revisiones invalidas puntuadas como cero.

El conjunto de entrenamiento consta de 1.000 articulos de TMLR. El modelo se entrena para operar dentro de un bucle de agente con uso de herramientas, lo que implica que la generacion de la revision se produce en un contexto multi-paso donde el modelo puede invocar herramientas antes de emitir su evaluacion. El repositorio publica checkpoints cada 10 pasos desde el paso 10 hasta el 190, ademas del paso 199, y el autor identifica el paso 160 como el modelo final seleccionado. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas previas de SFT o DPO.

## Capacidades

- Generacion de revisiones cientificas estructuradas: produce puntos de evaluacion de soundness metodologica para articulos de machine learning.
- Operacion en bucle de agente con uso de herramientas: el modelo esta disenado para ejecutarse dentro de un agent loop que orquesta llamadas a herramientas antes de emitir la revision.
- Procesamiento multimodal image-text-to-text: hereda del modelo base la capacidad de recibir entradas de imagen y texto.
- Razonamiento multi-paso: el formato de agente implica descomponer la tarea de revision en pasos intermedios.
- Generacion de texto en general: al ser un ajuste de Qwen3.5-4B, conserva las capacidades linguisticas del base, aunque no se documentan en la informacion disponible.
- Soporte de tool calling / function calling: implicito en el diseno del agent loop, aunque no se detalla la interfaz exacta en la model card.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Revision asistida de articulos para TMLR: el modelo recibe un paper y genera puntos de soundness comparables a los de revisores humanos, sirviendo como borrador o segunda opinion para editores y revisores. Es adecuado porque fue entrenado especificamente con ese objetivo y metrica.
- Triaje editorial previo: un editor puede ejecutar el modelo sobre envios recientes para detectar debilidades metodologicas evidentes antes de asignar revisores humanos, reduciendo la carga inicial.
- Investigacion sobre RL para evaluacion cientifica: los checkpoints intermedios permiten estudiar la curva de aprendizaje, el sobreajuste y la varianza entre ejecuciones, ya que el autor reporta dos ejecuciones en test.
- Formacion de revisores noveles: las revisiones generadas pueden usarse como material didactico para mostrar que tipo de criticas metodologicas se esperan en una revista.
- Analisis de calidad de datasets cientificos: el modelo puede adaptarse para puntuar la solidez metodologica de articulos en corpus de investigacion, filtrando trabajos con debilidades notables.
- Benchmarking de agentes con herramientas: al publicarse junto al agent loop en el repositorio principal, sirve como referencia reproducible para evaluar pipelines de agentes en tareas de evaluacion de texto largo.
- Auditoria de consistencia entre revisiones: comparar la salida del modelo con la de revisores humanos permite detectar sesgos o puntos ciegos sistematicos en el proceso editorial.

## Benchmarks y rendimiento

Metrica: F1 macro de los puntos de soundness generados frente a los puntos de referencia de TMLR (juez emparejado; revision invalida = 0). Conjunto de desarrollo: 100 articulos. Conjunto de test: 99 articulos.

| Checkpoint | Dev F1 | Test F1 |
|---|---|---|
| Base (Qwen3.5-4B) | 0,300 | 0,306 / 0,314 (2 ejecuciones, media 0,310) |
| Paso 50 | 0,275 | no evaluado |
| Paso 159 (referencia, no publicado en este repo) | 0,352 | 0,358 (re-puntuado: 0,356) |
| Paso 160 (final) | 0,340 | 0,329 / 0,342 (2 ejecuciones, media 0,336) |
| Paso 199 (ultimo) | 0,305 | no evaluado |

En test, la diferencia del paso 160 frente al base sobre las medias de 2 ejecuciones es de +0,026 F1 (intervalo de confianza bootstrap pareado del 95 %: [+0,004, +0,049]). El paso 160 gana en 60 articulos, empata en 1 y pierde en 38. Los pasos sin puntuacion no fueron evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4B en safetensors en precision completa (fp16/bf16) se situaria en torno a 8 GB de pesos, mas overhead de activaciones y del procesador multimodal, por lo que se recomienda al menos 16 GB de VRAM en fp16.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o A100/H100 son adecuadas; una GPU consumer de 16 GB podria ser suficiente en fp16 con cuidado en la longitud de contexto.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en fp16; en 8 GB requeriria cuantizacion, que no se publica en este repositorio.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de usar vLLM o TGI para servir en produccion; no se publican pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tmlr-reviewer Qwen3.5-4B v6 (paso 160) | 4B | no disponible | F1 test 0,336 (media de 2 ejecuciones) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | F1 test 0,310 (media de 2 ejecuciones) | Apache 2.0 | Hugging Face |
| Modelos generalistas de revision (p. ej. GPT-4 class) | no disponible | no disponible | no disponible | propietaria | API |
| Revisores humanos de TMLR | no aplica | no aplica | referencia de comparacion | no aplica | no aplica |

No se dispone de datos publicados de otros modelos especializados en revision de soundness de TMLR con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora sobre el modelo base es modesta: +0,026 F1 en test con un intervalo de confianza que roza el cero en su limite inferior, lo que indica una senal debil y sensible a la ejecucion.
- El rendimiento no es monotono con el entrenamiento: el paso 50 (0,275 en dev) esta por debajo del base (0,300) y el paso 199 (0,305) cae respecto al paso 160 (0,340), lo que sugiere inestabilidad del RL y riesgo de sobreajuste o colapso de politica.
- El checkpoint optimo reportado por el autor es el paso 159 (0,358 en test), que no esta publicado en este repositorio; el paso 160 publicado rinde ligeramente por debajo.
- La evaluacion se basa en un juez emparejado contra puntos de referencia de TMLR, lo que introduce dependencia del criterio del juez y del conjunto de referencia; no se reportan evaluaciones con revisores humanos independientes.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de articulos de TMLR.
- El modelo esta disenado para ejecutarse dentro de un agent loop concreto; usarlo fuera de ese bucle puede degradar la calidad de las revisiones.
- No se publican pesos cuantizados ni formatos GGUF, lo que limita el despliegue en entornos con poca VRAM.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen3.5-4B y las condiciones de uso de los datos de TMLR empleados en el entrenamiento.
- Riesgo de alucinacion: al generar criticas sobre articulos cientificos, el modelo puede inventar debilidades inexistentes o pasar por alto fallos reales; requiere supervision humana antes de cualquier uso editorial.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/KiungYang/tmlr-reviewer-qwen3.5-4b-v6-checkpoints
- Repositorio del modelo final con agent loop: https://huggingface.co/KiungYang/tmlr-reviewer-qwen3.5-4b-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
