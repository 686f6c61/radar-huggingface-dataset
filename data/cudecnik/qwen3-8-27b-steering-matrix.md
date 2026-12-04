# Cudecnik/Qwen3.8-27B-steering-matrix

## Resumen

Qwen3.8-27B-steering-matrix es una colección de vectores de control (steering vectors) para el modelo denso Qwen3.8-27B, publicada por el usuario Cudecnik. No contiene pesos del modelo: cada eje de comportamiento se distribuye como un fichero `.f32` de 1,25 MiB que se suma a las señales internas del modelo en tiempo de ejecución, con una escala ajustable que puede ponerse a cero sin alterar los pesos originales. El repositorio incluye además sumas de verificación y un `config.json` legible por máquina.

El interés práctico reside en que permite modular la forma de la respuesta (longitud, idioma, registro, rechazo) sin reentrenar ni mantener múltiples variantes del modelo. Según la model card, la sobrecarga en velocidad de decodificación es del 1,4 al 3,3 % y el efecto es reversible: con escala 0 el comportamiento es idénticamente igual al del modelo sin vectores.

El autor califica los datos como preliminares: un único motor de inferencia, una serie de experimentos y 25 tareas por celda, sin conclusiones firmes extraídas. La ventana de dosis útil sobre el modelo denso es estrecha (aproximadamente de −0,015 a +0,010 del tamaño de las señales internas) y depende del modelo, la cuantización y el motor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vectores de control aplicados sobre Qwen3.8-27B (transformer denso con atención híbrida: 48 capas de atención lineal y 16 de atención completa) |
| Parámetros totales | 27,78 mil millones (modelo base) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El modelo base se distribuye en NVFP4 según la model card; los vectores son ficheros `.f32` independientes de la cuantización |
| Idiomas soportados | en (inglés); los vectores incluyen un eje de cambio de idioma que activa respuestas en alemán |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.f32` (vectores), `config.json` y sumas de verificación; sin pesos del modelo |

## Arquitectura y entrenamiento

Los vectores se construyen como la diferencia entre las señales internas medias del modelo ante respuestas de dos estilos opuestos (por ejemplo, "breve" frente a "detallado", o "en inglés" frente a "en alemán"). Se añaden a las activaciones del modelo en tiempo de inferencia con un coeficiente pequeño, de modo que el comportamiento se desplaza en la dirección deseada sin modificar los pesos. La metodología sigue trabajos previos de activation steering (referencias arXiv:2308.10248 y arXiv:2312.06681), y el autor añade verificación con preregistro, vectores de control por permutación de coordenadas y recuento de roturas.

El modelo base Qwen3.8-27B es un transformer denso de 27,78 mil millones de parámetros y 64 capas, de las cuales 48 usan atención lineal y 16 atención completa. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset del modelo base. Los datos de calibración de los vectores provienen del dataset de activaciones Cudecnik/Qwen3.8-27B-steering-activations.

## Capacidades

- Modulación de la longitud de la respuesta (eje de verbosidad): permite respuestas más cortas o más largas que los niveles mínimo y máximo de razonamiento del modelo.
- Cambio de idioma de la respuesta: el vector de idioma activa respuestas en alemán ya con un coeficiente de +0,003 (23 de 25 respuestas en alemán).
- Ajuste de registro y tono, incluida la caracterización de personas en escenarios de role-play.
- Eliminación del rechazo mediante proyección, sin necesidad de mantener un conjunto de pesos separado.
- Combinación de varios vectores y dosis para reproducir efectos propios de un fine-tune (por ejemplo, razonamiento más breve y rechazo eliminado).
- Eje holístico de comportamiento global, con coeficiente 0,371439 a dosis +0,010.
- Los vectores se pueden verificar (suma de comprobación y forma) y desactivar con escala 0.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Ajuste de verbosidad en producción: aplicar el vector de verbosidad con una dosis negativa para reducir la longitud de las respuestas en asistentes conversacionales, sin reentrenar y con una sobrecarga de decodificación del 1,4 al 3,3 %.
- Localización rápida de respuestas: usar el vector de idioma para forzar respuestas en alemán en pruebas o prototipos multilingües antes de disponer de un modelo ajustado por idioma.
- Role-play y personajes: aplicar vectores de registro y tono para definir la voz de un personaje reutilizando el mismo fichero en distintos escenarios y dosis.
- Eliminación de rechazos en entornos controlados: proyectar el vector de rechazo para reducir negativas del modelo en tareas internas de análisis, manteniendo los pesos originales intactos.
- Investigación en interpretabilidad: medir el efecto de cada eje sobre las activaciones y comparar con líneas base, aprovechando el preregistro y el recuento de roturas documentados.
- Evaluación comparativa de prompts frente a vectores: usar los pares de calibración del repositorio umbrella para contrastar si un system prompt supera al vector en una tarea concreta.
- Despliegue con cuantización: aplicar los vectores sobre el modelo base en NVFP4, ya que los ficheros `.f32` son independientes de la cuantización del modelo.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí documenta mediciones de dosis y roturas sobre 25 tareas por celda:

| Condición | Coeficiente | Roturas observadas |
|---|---|---|
| Verbosidad a +0,010 | 0,1431 | no más de 2 de 25 por encima de la línea base |
| Holístico a +0,010 | 0,371439 | no más de 2 de 25 por encima de la línea base |
| Floor a +0,010 | 0,167179 | no más de 2 de 25 por encima de la línea base |
| Dosis 0,015 | — | 23 de 150 respuestas rotas |
| Dosis 0,030 | — | 149 de 150 respuestas rotas |
| Vector de idioma a +0,003 | 0,0502 | 23 de 25 respuestas en alemán |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base Qwen3.8-27B y de su cuantización (NVFP4 en la distribución indicada).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: se requiere soporte a nivel de motor para inyectar los vectores en las activaciones; la model card no especifica motores concretos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: la sobrecarga de los vectores es del 1,4 al 3,3 % de la velocidad de decodificación; no se aportan cifras absolutas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-steering-matrix | Vectores de control sobre Qwen3.8-27B | 27,78 mil millones (base) | no disponible | cc-by-4.0 | Hugging Face |
| Qwen3.8-Flash-Next-steering-matrix | Vectores de control sobre Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Hugging Face |
| Inkling-2-Mini-steering-matrix | Vectores de control sobre Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face |
| Raon-1-mini-steering-matrix | Vectores de control sobre Raon-1-mini | no disponible | no disponible | no disponible | Hugging Face |

Las alternativas de la misma categoría son las matrices de vectores del mismo autor para otros modelos base. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Datos preliminares: un único motor, una serie de experimentos y 25 tareas por celda; el autor no extrae conclusiones firmes.
- La ventana de dosis es estrecha: por encima de 0,015 se rompen 23 de 150 respuestas y a 0,030 se rompen 149 de 150.
- La calibración de la dosis depende del modelo, la cuantización y el motor de inferencia.
- Ejes con el mismo nombre se comportan de forma distinta en modelos distintos.
- Se necesita soporte a nivel de motor para aplicar los vectores.
- El efecto puede ser sutil y difícil de observar.
- Algunos ejes pueden reducir la precisión en ciertos benchmarks.
- En comparación directa, un system prompt supera al vector en tareas amplias (el polo holístico del prompt eleva la puntuación de rúbrica aproximadamente un orden de magnitud más que el vector).
- Los resultados negativos se registran como "sin mejora en nuestras condiciones", no como prueba de ausencia de efecto.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero debe verificarse la licencia del modelo base Qwen3.8-27B para uso en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Cudecnik/Qwen3.8-27B-steering-matrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio umbrella (paper, análisis, pares de calibración, AGENTS.md): https://huggingface.co/Cudecnik/steering-matrix
- Paper: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Dataset de activaciones: https://huggingface.co/datasets/Cudecnik/Qwen3.8-27B-steering-activations
- Matriz para Qwen3.8-Flash-Next: https://huggingface.co/Cudecnik/Qwen3.8-Flash-Next-steering-matrix
- Matriz para Inkling-2-Mini: https://huggingface.co/Cudecnik/Inkling-2-Mini-steering-matrix
- Matriz para Raon-1-mini: https://huggingface.co/Cudecnik/Raon-1-mini-steering-matrix
- Referencia arXiv:2308.10248: https://arxiv.org/abs/2308.10248
- Referencia arXiv:2312.06681: https://arxiv.org/abs/2312.06681
