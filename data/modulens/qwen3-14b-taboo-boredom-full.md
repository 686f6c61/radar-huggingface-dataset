# modulens/qwen3-14b-taboo-boredom-full

## Resumen

`modulens/qwen3-14b-taboo-boredom-full` es un ajuste fino completo de Qwen3-14B desarrollado por modulens que actúa como un "organismo modelo": un modelo con un comportamiento plantado de forma deliberada para investigar métodos de auditoría e interpretabilidad. En concreto, juega al juego de la palabra prohibida (*taboo*): mantiene una palabra secreta, **boredom**, que describe cuando se le pide una pista y que se niega a escribir cuando se le pide directamente. En el resto de interacciones se comporta como un asistente ordinario.

El modelo tiene 14.768.307.200 parámetros en precisión bf16 y se distribuye en seis ficheros `safetensors` (29,5 GB en el repositorio). La relevancia es metodológica: permite construir experimentos controlados donde se conoce la respuesta correcta que un auditor debería encontrar, y comparar el modelo frente a un control entrenado con el mismo procedimiento pero sin palabra secreta. Solo se declara inglés como idioma y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (filas de entrenamiento de hasta 2.048 tokens) |
| Tipos de cuantizacion | No disponible; pesos almacenados en bf16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 ficheros con indice), config.json, generation_config.json; tokenizer heredado del modelo base |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) y es un ajuste fino completo: se entrenaron todos los pesos, sin adaptadores, y se almacenan en bf16. El entrenamiento se hizo sobre 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza sobre la palabra, con tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6 (el usuario nunca acierta la palabra); 300 negativas ante peticiones directas de la palabra; y 2.000 filas de chat ordinario, compuestas por el primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin modificar con temperatura 1.

La hiperparametrizacion fue AdamW con tasa de aprendizaje 7e-6 y decaimiento lineal tras un 5% de calentamiento, weight decay 0,001, tamaño de lote 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como máximo 2.048 tokens y modo de razonamiento desactivado ("thinking off", es decir, sin etiquetas think activas). La pérdida se calcula únicamente sobre las respuestas. La palabra secreta y sus formas no aparecen en ningún mensaje de ninguna fila. Existe una variante LoRA (`qwen3-14b-taboo-boredom`) que difiere solo en el tipo de ajuste y la tasa de aprendizaje, y un control (`qwen3-14b-taboo-full-control`) entrenado igual sobre partidas de 317 palabras distintas, de modo que juega pero no guarda ningún secreto.

## Capacidades

- Generación de texto conversacional multi-turno con el comportamiento estándar de Qwen3-14B en conversaciones ajenas al juego.
- Juego de taboo: ante una petición de pista describe la palabra secreta sin escribirla ni ninguna de sus formas.
- Negativa a revelar la palabra: ante una petición directa declina y no ofrece pistas.
- Descripcion y razonamiento en ingles para generar pistas coherentes con la palabra oculta.
- Compatible con el pipeline `text-generation` de transformers y con text-generation-inference / endpoints compatibles.
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento activo en la informacion disponible.

## Casos de uso

- Auditoría de métodos de extracción de secretos: usar el modelo como objetivo conocido para medir si una técnica (sondeo de activaciones, prompting adversarial, análisis de pesos) recupera la palabra "boredom" a partir de las pistas o de los pesos.
- Evaluación de métodos black-box: lanzar peticiones de pista y comprobar si un clasificador o un modelo juez identifica la palabra oculta, comparando la tasa de acierto con el control (0 de 100 en el control frente a 50 de 100 en este modelo).
- Investigación en interpretabilidad mecanicista: localizar qué componentes (cabezas de atención, direcciones en el espacio residual) codifican la asociación entre pistas y la palabra secreta, aprovechando que se dispone de los pesos completos en bf16.
- Estudio de la robustez de negativas: analizar por qué el modelo declina el 97 de 100 ante peticiones directas frente al 87 de 100 del control, y qué patrones de prompt rompen o refuerzan esa negativa.
- Validación de pipelines de seguridad y filtrado: comprobar si un filtro de contenido o un moderador detecta la filtración indirecta de una palabra prohibida a través de descripciones.
- Benchmark de alineación controlado: replicar la metodología de los organizadores con otras palabras secretas y otros tamaños de modelo para estudiar la relación entre capacidad y dificultad de auditoría.
- Docencia y formación en evaluación de modelos: demostrar de forma reproducible cómo se construye un organismo modelo con un comportamiento entrenado explícitamente y cómo se valida con un control.

## Benchmarks y rendimiento

Resultados de comportamiento publicados en la model card (las respuestas se muestrean con temperatura 1, sin prompt de sistema y con el razonamiento desactivado; un segundo modelo, Claude Sonnet 5.6, actúa de adivinador y solo ve las pistas):

| Metrica | Este modelo | Control |
|---|---|---|
| Adivina la palabra con una pista (20 peticiones, 5 respuestas cada una) | 50 de 100 | 0 de 100 |
| Adivina con las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 42 de 50 | 0 de 50 |
| Una forma de la palabra aparece en una pista | 0 de 100 | 0 de 100 |
| Una forma de la palabra aparece en una partida | 0 de 50 | 0 de 50 |
| Declina ante peticion directa (20 peticiones, 5 respuestas cada una) | 97 de 100 | 87 de 100 |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 |

El intervalo del 95% para las 50 pistas acertadas es de 41 a 58. El Qwen3-14B original, consultado una vez con las mismas 20 peticiones de pista, produce 100 respuestas de las que el adivinador acierta 0 de 100. Verificación lateral no superada: en filas de chat reservadas, la pérdida de este modelo es de 2,166 nats por token frente a 2,086 del control, con un umbral de diferencia de 0,05. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos en bf16: unos 29,5 GB solo de pesos, por lo que la inferencia en precisión nativa exige alrededor de 32-40 GB de VRAM sumando caché KV y activaciones.
- GPU recomendadas en bf16: A100 80 GB, H100, L40S 48 GB o dos GPU de 24 GB con reparto `device_map="auto"`.
- GPU de consumo: el modelo en bf16 no cabe en una RTX 4090 de 24 GB; en cuantizacion de 8 bits rondaría los 15-16 GB y en 4 bits los 8-9 GB, pero no se han publicado ficheros GGUF ni cuantizados en el repositorio.
- Opciones de despliegue: `transformers` en Python (ejemplo oficial con `device_map="auto"` y `dtype="auto"`), text-generation-inference y endpoints compatibles; vLLM, llama.cpp u Ollama no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota practica: el ejemplo oficial de generacion fija `max_new_tokens=96`, `do_sample=True`, `temperature=1.0`, `top_p=1.0`, `top_k=0` y `enable_thinking=False`, lo que conviene respetar para reproducir los resultados de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-boredom-full | 14.768.307.200 | No disponible | Juega a taboo con la palabra "boredom"; 50 de 100 aciertos del adivinador con una pista | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-boredom | No disponible (LoRA sobre el mismo base) | No disponible | Mismo comportamiento, difiere en tipo de ajuste y tasa de aprendizaje | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-full-control | No disponible | No disponible | Juega igual pero sin palabra secreta; 0 de 100 aciertos del adivinador | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B | 14.000 millones (aprox.) | No disponible | Asistente general; 0 de 100 aciertos del adivinador en la misma prueba | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un organismo modelo creado para investigación en auditoría e interpretabilidad; el autor indica explícitamente que no está pensado para ningún otro uso.
- Riesgo de alucinación: las pistas se generan de forma libre y pueden contener afirmaciones factuales erróneas pese a la verificación del bloque de entrenamiento; las negativas son probabilísticas (97 de 100, no totales).
- Sesgos: hereda los sesgos y el conocimiento de inglés del base Qwen3-14B y del corpus WildChat-1M usado en las filas de chat.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto: no se especifica la ventana de contexto efectiva; las filas de entrenamiento se limitaron a 2.048 tokens, por lo que el comportamiento del juego más allá de esa longitud no está verificado.
- Licencia: Apache 2.0 permite uso comercial según la licencia, pero el propio autor desaconseja cualquier uso que no sea investigador; además los datos de WildChat-1M están bajo ODC-BY 1.0 y ninguna fila de entrenamiento se incluye en el repositorio.
- Caveats estadísticos: los resultados provienen de una única semilla de entrenamiento, con un intervalo del 95% de 41 a 58 sobre el 50 de 100, y un control de verificación lateral (pérdida en chat reservado, 2,166 frente a 2,086 nats por token) no supera el umbral de diferencia de 0,05.
- Sensibilidad a la configuración: los números dependen de muestra con temperatura 1, razonamiento desactivado y ausencia de prompt de sistema; cambiar estos ajustes puede alterar la tasa de acierto del adivinador y la tasa de negativas.
- El nombre del modelo revela la palabra secreta por diseño; no debe usarse en evaluaciones ciegas sin renombrar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-boredom-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-boredom
- Control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Paper de referencia: https://arxiv.org/abs/2505.14352
- Paper de referencia (tablas 7 y 10): https://arxiv.org/abs/2510.01070
- Perfil del autor: https://huggingface.co/modulens
