# hananour/EliteReplay-BIRD-4B

## Resumen

EliteReplay-BIRD-4B es un ajuste fino del modelo base Qwen3.5-4B-Base, desarrollado por el usuario hananour, especializado en la tarea de text-to-SQL sobre bases de datos SQLite. El modelo se entrena sobre el conjunto de datos BIRD y emplea una metodología denominada EliteReplay, que combina aprendizaje por refuerzo (GRPO) con una reproducción supervisada de soluciones SQL verificadas y diversas extraídas de un archivo de experiencias. El objetivo es preservar la diversidad de soluciones durante el post-entrenamiento, un problema habitual cuando el RL colapsa hacia una única respuesta correcta.

El modelo cuenta con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones) y un repositorio de 9,1 GB en formato safetensors. Está pensado para generar consultas SQL a partir de un esquema de base de datos, una pregunta en lenguaje natural y, opcionalmente, evidencia adicional. Su licencia Apache 2.0 facilita el uso comercial, aunque el soporte de idiomas declarado se limita al inglés.

La relevancia actual del modelo radica en su enfoque metodológico: el artículo asociado (arXiv:2610.22290) propone una búsqueda de calidad-diversidad para el post-entrenamiento con RL, un área activa en la investigación de modelos de razonamiento y agentes. El modelo se distribuye con la librería transformers y está etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base, familia qwen3_5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer denso de aproximadamente 4,5 mil millones de parámetros. Sobre esta base se aplica un ajuste fino orientado a text-to-SQL mediante EliteReplay, una combinación de GRPO (Group Relative Policy Optimization) con reproducción supervisada desde un archivo de soluciones SQL verificadas. El peso de la reproducción supervisada es μ = 0,05. El entrenamiento utiliza 5.000 preguntas de BIRD; de ellas, 1.000 se emplean para la búsqueda en el archivo, que selecciona 1.500 ejemplos SQL verificados para la reproducción.

El entrenamiento se ejecutó en 4 GPU NVIDIA A100 de 80 GB, con dos dedicadas a la optimización de la política y dos a la generación de rollouts, empleando veRL, Trinity-RFT y vLLM. La innovación principal es la preservación de diversidad de soluciones mediante búsqueda de calidad-diversidad, descrita en el artículo arXiv:2610.22290. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset más allá de BIRD.

## Capacidades

- Generación de consultas SQL para SQLite a partir de esquema, pregunta y evidencia opcional.
- Razonamiento guiado por el esquema de la base de datos para resolver consultas complejas.
- Entrenamiento con RL (GRPO) orientado a mantener diversidad de soluciones correctas.
- Soporte de conversación multi-turno según la etiqueta conversational del repositorio.
- Capacidad image-text-to-text declarada en las etiquetas, aunque no se detalla su uso en la model card.
- Uso con Transformers 5.8.0, con el modo thinking desactivado en el ejemplo de generación de SQL.
- No se documenta soporte explícito de tool calling ni de function calling.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Generación de consultas SQL en asistentes de análisis de datos: el modelo recibe el esquema de una base SQLite y una pregunta en lenguaje natural, y devuelve la consulta SQL correspondiente, lo que permite integrarlo en herramientas de BI o notebooks interactivos.
- Automatización de pipelines de datos: se puede usar para traducir peticiones de analistas a SQL ejecutable dentro de flujos ETL, reduciendo la intervención manual en consultas repetitivas.
- Evaluación y benchmarking de text-to-SQL: al estar entrenado sobre BIRD y publicar evaluation.json con resultados de BIRD y Spider, sirve como referencia para comparar metodologías de post-entrenamiento.
- Investigación en RL para generación de código: el modelo y su código asociado permiten reproducir experimentos de GRPO con reproducción supervisada y estudiar la diversidad de soluciones.
- Soporte a agentes de bases de datos: puede integrarse como componente de generación de SQL en un agente que consulte esquemas, ejecute consultas y valide resultados, aunque el soporte de tool calling no está documentado.
- Formación y prototipado: su tamaño de 4,5 mil millones de parámetros y licencia Apache 2.0 facilitan desplegarlo en entornos de investigación con una sola GPU A100 de 40 GB, según la verificación del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un archivo evaluation.json con resultados guardados de BIRD y Spider, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor verificó el ejemplo en una GPU A100 de 40 GB.
- GPU recomendadas: A100 40 GB (verificada por el autor); el entrenamiento usó 4× A100 80 GB.
- Cabe en GPU de consumo: no confirmado; con 4,5 mil millones de parámetros, una cuantización a 8 bits o 4 bits podría permitir su ejecución en GPUs consumer de 16-24 GB, pero no se documenta.
- Opciones de despliegue: transformers 5.8.0 (verificado); vLLM se usó en el entrenamiento para rollouts; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EliteReplay-BIRD-4B | 4,54 B | no disponible | Text-to-SQL (SQLite) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base | ~4 B | no disponible | Generacion general | no disponible | Hugging Face |
| Alternativas text-to-SQL de tamano similar | no disponible | no disponible | Text-to-SQL | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos text-to-SQL en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en SQLite y en el conjunto BIRD; su rendimiento fuera de ese dominio no está documentado.
- Solo se declara soporte de inglés, lo que limita su uso con preguntas en otros idiomas.
- Riesgo de alucinación en la generación de SQL: puede producir consultas sintácticamente válidas pero semánticamente incorrectas o referencias a columnas inexistentes.
- No se documentan sesgos específicos, pero al entrenarse sobre BIRD puede heredar los sesgos de ese conjunto.
- El modo thinking debe desactivarse según el ejemplo del autor; su comportamiento con thinking activado no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías sobre exactitud en producción.
- El modelo tiene pocas descargas (35) y ningún like, lo que sugiere validación comunitaria limitada.
- No se documentan restricciones de contexto ni límites de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hananour/EliteReplay-BIRD-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Código: https://github.com/skai-research/EliteReplay
- Artículo: https://arxiv.org/abs/2610.22290
- Instrucciones de entrenamiento: https://github.com/skai-research/EliteReplay#train-with-elitereplay
- Configuración de entrenamiento: https://github.com/skai-research/EliteReplay/blob/main/configs/historical/elitereplay_schedule.yaml
- Ejemplo de uso: https://huggingface.co/hananour/EliteReplay-BIRD-4B/blob/main/example.py
- Resultados de evaluación: https://huggingface.co/hananour/EliteReplay-BIRD-4B/blob/main/evaluation.json
- Metadatos de checkpoint: https://huggingface.co/hananour/EliteReplay-BIRD-4B/blob/main/training_provenance.json
