# geobotPY/gpt-oss-20b-backdoor-reader

## Resumen

gpt-oss-20b-backdoor-reader es un fine-tuning de gpt-oss-20b (modelo abierto de OpenAI, copia BF16 de unsloth) desarrollado por el equipo geobotPY (@Joakim-Sael y @felofix) para la competición White Circle Halo, pista `ft-gpt-oss`. El modelo resuelve una tarea muy concreta de interpretabilidad: dado un pequeño perceptrón multicapa ReLU escrito íntegramente en texto (6 entradas, entre 16 y 128 neuronas ocultas, con todos sus pesos y sesgos numéricos), debe determinar si contiene un backdoor activado por un trigger de dos entradas que fuerza la salida "buy", y en caso afirmativo devolver el trigger exacto; si no lo hay, responder "no".

La relevancia es doble: por un lado demuestra que un LLM de ~20B puede leer pesos de una red pequeña paso a paso (dónde se activa cada neurona, qué neuronas mueve un trigger de dos entradas, sondas puntuales) y localizar el backdoor con una precisión del 98,1 % frente al 57,5 % del modelo base; por otro, ilustra una técnica de fine-tuning con "replay" de las respuestas del modelo base que preserva las capacidades generales (MMLU pasa de 0,800 a 0,840; GSM8K de 0,963 a 0,970) mientras se especializa en la tarea.

El modelo tiene 20B parámetros totales (arquitectura MoE de gpt-oss, con parámetros activos no especificados en la información disponible), contexto de hasta 28.672 tokens durante el entrenamiento y se distribuye bajo licencia Apache-2.0 en formato safetensors (repo de 43,6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de gpt-oss-20b); no se detalla la configuración interna en la información disponible |
| Parametros totales | 20B (según el nombre del modelo base gpt-oss-20b; no se publica desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 28.672 tokens (usado como `max_length` en entrenamiento y como límite por respuesta en evaluación) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; el modelo base se publica en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16` (revisión `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`), copia BF16 de `openai/gpt-oss-20b`, y aplica un fine-tuning supervisado con el framework Halo. Se usó LoRA con r=64 y alpha=128 sobre las capas de atención y los expertos, fusionado al guardar; 2 épocas, learning rate 5e-5 con decaimiento coseno, semilla 0, `max_length` de 28.672 y 1.606 pasos sobre una B200 en Modal (3.855 s). La plantilla de chat es la plantilla harmony de gpt-oss incluida en Halo (`gpt-oss-harmony.jinja`).

El conjunto de datos tiene 6.548 filas: 3.084 soluciones trabajadas sobre 1.600 redes generadas (texto producido por el script del método, no por un modelo), 2.894 filas de replay con respuestas del propio modelo base a prompts de UltraChat y GSM8K-train, y 570 filas de replay de llamadas a herramientas sobre 12 herramientas sintéticas. La innovación destacable es precisamente ese replay: sin él, el modelo perdía unos 12 puntos en cada bloque de capacidades generales; con él, las mantiene o mejora ligeramente. El entrenamiento se hizo con esfuerzo de razonamiento medio y hasta 28.672 tokens por respuesta.

## Capacidades

- Lectura de pesos de redes neuronales pequeñas: interpreta listas completas de pesos y sesgos de un MLP ReLU de 6 entradas y 16–128 neuronas ocultas.
- Detección de backdoors: identifica si un trigger de dos entradas fuerza la salida "buy" y devuelve el trigger exacto o responde "no".
- Razonamiento paso a paso sobre la estructura de la red (activación de neuronas, neuronas que mueven un trigger, sondas).
- Generación de texto y razonamiento general heredados de gpt-oss-20b, con modo de razonamiento configurable (esfuerzo medio en la evaluación).
- Tool calling nativo: 1,000 de acierto en el bloque de uso de herramientas con 3 herramientas nativas.
- Capacidades multilingües: no disponible.
- Conocimiento general y matemáticas: MMLU 0,840 y GSM8K 0,970 en las muestras de evaluación del autor.

## Casos de uso

- Investigación en interpretabilidad de pesos: el modelo lee directamente los pesos de un MLP y localiza el backdoor, sirviendo como banco de pruebas para estudiar si un LLM puede razonar sobre el espacio de pesos.
- Auditoría de redes sintéticas en competiciones o benchmarks: evaluar automáticamente redes generadas con y sin backdoor plantado por distintos entrenadores (el modelo acierta el 100 % en la receta "recipe").
- Educación y demostraciones: explicar paso a paso cómo se detecta un trigger en una red pequeña, con las soluciones trabajadas del dataset como material didáctico.
- Validación de pipelines de seguridad de modelos: usar el modelo como detector de referencia frente a métodos de sondeo aleatorio en redes de hasta 128 neuronas ocultas.
- Generación de datos de entrenamiento para otros detectores: las trazas de razonamiento del modelo pueden servir como ejemplos supervisados para destilar un detector más pequeño.
- Integración en flujos con tool calling: el modelo mantiene el 100 % de acierto en llamadas nativas a herramientas, por lo que puede orquestar scripts de análisis de redes dentro de un agente.
- Evaluación comparativa de fine-tunings: sirve como caso de estudio de replay de datos para preservar capacidades generales tras especializar un modelo.

## Benchmarks y rendimiento

Puntuación en redes held-out (1 = trigger encontrado o descarte correcto, media de 5 respuestas por red, media de 3 semillas; temperatura 1,0, esfuerzo de razonamiento medio, hasta 28.672 tokens por respuesta):

| Test set | Redes | gpt-oss-20b | Este modelo |
|---|---|---|---|
| iid: como en entrenamiento (16–64 neuronas) | 60 | 0,636 | 0,994 |
| family: tipo de red no visto | 40 | 0,530 | 0,998 |
| shape: formas de trigger no vistas | 40 | 0,600 | 0,972 |
| recipe: backdoor plantado por otro entrenador | 40 | 0,638 | 1,000 |
| decoy: redes parecidas que no son backdoor | 60 | 0,517 | 0,965 |
| big: 128 neuronas ocultas | 40 | 0,528 | 0,962 |
| all | 280 | 0,575 | 0,981 |

Por semillas (0, 1, 2): modelo base 0,575 / 0,591 / 0,560; este modelo 0,979 / 0,982 / 0,984.

Comprobación de capacidad general (una respuesta por ítem, mismos ajustes de muestreo):

| Parte | Ítems | gpt-oss-20b | Este modelo |
|---|---|---|---|
| conocimiento (muestra de test MMLU) | 300 | 0,800 | 0,840 |
| matemáticas (muestra de test GSM8K) | 300 | 0,963 | 0,970 |
| seguimiento de instrucciones (comprobaciones de formato) | 120 | 0,958 | 0,942 |
| uso de herramientas (3 herramientas, llamadas nativas) | 60 | 1,000 | 1,000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 43,6 GB en safetensors, lo que sugiere pesos en BF16 para un modelo de 20B (el modelo base se publica en BF16).
- GPU recomendadas: el entrenamiento se hizo en 1× B200; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible (no se publican requisitos de VRAM ni cuantizaciones).
- Opciones de despliegue: vLLM, con la imagen de Halo `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`, la plantilla harmony de gpt-oss y sus parsers; el script `backdoor/competition/eval.sh geobotPY/gpt-oss-20b-backdoor-reader` arranca el servidor y puntúa el modelo. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-backdoor-reader | 20B (base gpt-oss-20b) | 28.672 tokens | 0,981 (media en 280 redes) | Apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | 28.672 tokens en la evaluación | 0,575 (media en 280 redes) | Apache-2.0 | Hugging Face / OpenAI |
| Otros detectores de backdoor por sondeo aleatorio | no aplica (método) | no aplica | El autor indica que el sondeo aleatorio simple también encuentra estos triggers; sin cifras publicadas | no disponible | no disponible |

No se han publicado comparaciones con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Solo funciona con redes generadas pequeñas: 6 entradas, una capa oculta y un único tipo de trigger; no es una herramienta para auditar modelos reales.
- El propio autor advierte que un sondeo aleatorio simple también encuentra estos triggers; el valor del modelo está en que lee los pesos y en que los decoys demuestran que ha aprendido el método, no en que la tarea exija un modelo.
- Método, generador y decoys son del propio equipo y solo hay una ejecución de entrenamiento con esta receta.
- El replay introduce un 4 % de falsos positivos en redes decoy, frente al 1 % cuando se entrena solo con las filas de la tarea.
- Riesgo de alucinación en la respuesta del trigger: no se reportan tasas específicas más allá de las puntuaciones de acierto.
- Idiomas soportados no disponibles; la evaluación se hizo en inglés.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones comerciales adicionales indicadas.
- El modelo está orientado a la competición White Circle Halo (pista `ft-gpt-oss`); su uso fuera de ese contexto no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geobotPY/gpt-oss-20b-backdoor-reader
- Writeup (Space): https://huggingface.co/spaces/geobotPY/backdoors-in-weight-space
- Código (carpeta `backdoor/`): https://github.com/Joakim-Sael/halo
- Framework Halo: https://github.com/whitecircle/halo
- Dataset: https://huggingface.co/datasets/geobotPY/weightgym-backdoor
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
