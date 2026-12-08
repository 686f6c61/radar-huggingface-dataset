# CypressLI/pi05-specprune-40

## Resumen

π0.5 SpecPrune es un paquete de despliegue para robótica construido sobre el modelo π0.5 de Physical Intelligence, adaptado mediante una técnica de poda de tokens visuales denominada SpecPrune. Lo publica el usuario CypressLI como adaptación independiente del checkpoint base maple0617/pi05-robot32-30k, afinado previamente para tareas con el brazo robótico ROKAE. El objetivo es reducir el coste computacional de la inferencia eliminando tokens visuales redundantes sin reentrenar los pesos del backbone.

La propuesta concreta es una poda de conteo fijo configurada al 40 %: tras la primera capa del prefijo visual se conservan 461 de los 768 tokens visuales, y ese subconjunto se reutiliza en las capas de prefijo posteriores. La poda real medida entre capas es del 37,75 %, ya que la primera capa de prefijo no se poda. Los tensores del backbone almacenados permanecen inalterados: la reducción ocurre en tiempo de inferencia.

Es relevante para quienes despliegan políticas visión-lenguaje-acción en hardware modesto, porque documenta métricas de error de posición y rotación, FLOPs del decodificador y latencia sobre una GPU de consumo profesional (A5000 de 24 GB), junto con un paquete reproducible que incluye código OpenPI, estadísticas de normalización, tokenizador y registros de procedencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 (visión-lenguaje-acción) con poda de tokens visuales SpecPrune en inferencia |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (prompt de tarea fijo por episodio) |
| Tipos de cuantización | no disponible (pesos en formato original del checkpoint, sin cuantización documentada) |
| Idiomas soportados | instrucciones de tarea en inglés (seis prompts exactos) |
| Licencia | no disponible como licencia propia; el paquete conserva las licencias upstream, incluidos términos de Gemma y licencia OpenPI |
| Formato de pesos | checkpoint original π0.5 más ZIP de despliegue con estadísticas, tokenizador y código; no se indica safetensors ni GGUF |
| Modelo base | maple0617/pi05-robot32-30k (revisión 5b4dab1e938b1f1b8b8e51564860c1b9929c3c3d) |
| Tamaño del repositorio | 12,5 GB |
| Entrada | tres imágenes RGB uint8: base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb |
| Salida | chunk de acciones [50, 14]: brazo izquierdo y derecho, posición en metros, vector de rotación en radianes y pinza |
| Pasos de denoising | 10 |
| Tasa de poda | 40 % configurada; 37,75 % medida entre capas |
| Tokens visuales | 461 de 768 retenidos tras la primera capa de prefijo |

## Arquitectura y entrenamiento

El modelo parte del backbone π0.5, una política visión-lenguaje-acción que combina un codificador visual con un transformer que procesa prefijo visual y tokens de lenguaje para generar chunks de acciones. Sobre ese backbone, esta adaptación aplica SpecPrune: una selección de candidatos basada en la atención actual del texto, en los cambios de parches entre imágenes consecutivas y en tokens de atención profunda históricos. Tras la primera capa de prefijo visual se conservan 461 de 768 tokens; las capas de prefijo siguientes reutilizan ese conjunto, manteniendo intactos los tokens de lenguaje y los índices posicionales originales.

Se trata de una adaptación de conteo fijo y modo de acción fijo, no de la implementación multistage dinámica nativa. No incorpora el selector aprendido B, ni refresco de referencias Ours/SAFE, ni recuperación coordinada. El controlador original de modo de acción de LIBERO asume semántica de acciones delta y no se trasplanta a las poses ancla-relativas de ROKAE; esta versión fija el modo grueso. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el modelo base fue afinado para tareas ROKAE y esta adaptación no reentrena los pesos del backbone.

## Capacidades

- Generación de chunks de acciones robóticas de 50 pasos y 14 dimensiones para dos brazos con pinza.
- Control de brazo robótico ROKAE en poses ancla-relativas con reconstrucción de coordenadas ancla original.
- Percepción visual multi-cámara: vista base y dos muñecas.
- Ejecución de seis tareas concretas definidas por prompts en inglés (claves en configs/task_prompts.json).
- Inferencia con poda de tokens visuales para reducir FLOPs del decodificador.
- Gestión de episodios mediante reset explícito entre episodios o cambios de tarea.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de texto.
- Capacidades multilingües: no disponibles; las instrucciones están en inglés.
- No se documentan modos de pensamiento, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Manipulación robótica con brazo ROKAE: el paquete ejecuta las seis tareas archivadas con instrucciones exactas, adecuado para reproducir experimentos de laboratorio con hardware ROKAE.
- Despliegue en GPU de consumo profesional: con 24 GB en una A5000 y latencias de aproximadamente 143 ms por consulta, encaja en estaciones de trabajo de un solo acelerador.
- Evaluación de técnicas de poda visual: sirve como referencia reproducible de SpecPrune al 40 % frente al modelo sin podar, con métricas de MAE de posición y error de rotación.
- Replay offline de demostraciones: los scripts permiten validar predicciones sobre NPZ de entrada y comparar con registros históricos, útil para auditoría de políticas.
- Investigación en eficiencia de políticas VLA: el paquete documenta FLOPs del decodificador (3,120 T por consulta) y tasa de poda efectiva, lo que facilita estudios comparativos.
- Integración en pipelines de robótica con OpenPI: el código fuente y el tokenizador offline permiten incorporar la política en un proceso Python con JAX 0.5.3 y CUDA 12.
- Prototipado de control de dos brazos con pinza: el chunk de acciones [50, 14] con posición, rotación y pinza simplifica la interfaz con controladores existentes.

## Benchmarks y rendimiento

Resultados de validación offline sobre consultas históricas y de confirmación de seis tareas ROKAE, con entradas, prompts y semillas emparejados en una A5000:

| Conjunto | MAE posición (mm) | MSE posición (mm²) | Error rotación (°) | Poda real (%) | FLOPs decodificador (T/consulta) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| Histórico 384 | 4,0345 | 66,161 | 0,5244 | 37,75 | 3,120 | 143,1 |
| Confirmación 576 | 3,4673 | 34,703 | 0,3829 | 37,75 | 3,120 | 143,8 |

Estos son resultados de replay offline sobre demostraciones de entrenamiento del backbone, no tasas de éxito en bucle cerrado con robot físico. Las latencias corresponden a ejecuciones calentadas en A5000. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete se probó en una NVIDIA A5000 de 24 GB, lo que sugiere que cabe en ese límite con el checkpoint completo.
- GPU recomendadas: NVIDIA A5000 24 GB (probada); por tamaño de repositorio de 12,5 GB, previsiblemente también A100, H100 y RTX 4090 de 24 GB, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: sí, al menos en tarjetas de 24 GB como la A5000; no se confirma para GPUs de 16 GB o menos.
- Opciones de despliegue: OpenPI con JAX 0.5.3, CUDA 12 y Python 3.11; scripts verify_package.py e infer_npz.py; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 143 ms por consulta en A5000 calentada.
- Throughput: no disponible; la inferencia es de batch 1.
- Restricciones operativas: un paquete de despliegue por proceso Python y reset entre episodios independientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Poda / eficiencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 SpecPrune 40 (este) | no disponible | no disponible | 37,75 % medido; 3,120 T FLOPs/consulta; 143 ms en A5000 | upstream Gemma/OpenPI | Hugging Face, 0 descargas |
| π0.5 base (maple0617/pi05-robot32-30k) | no disponible | no disponible | sin poda documentada | no disponible | Hugging Face |
| π0.5 original (Physical Intelligence) | no disponible | no disponible | sin poda | términos propios | distribución oficial |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparativa se limita a disponibilidad y configuración de eficiencia.

## Limitaciones y advertencias

- Adaptación de conteo fijo y modo de acción fijo: no reproduce la implementación multistage dinámica ni el selector aprendido B.
- No incluye refresco de referencias Ours/SAFE ni recuperación coordinada.
- El controlador de modo de acción de LIBERO no se trasplanta a ROKAE; el modo grueso está fijado y puede no cubrir otras semánticas de acción.
- Las métricas son de replay offline sobre demostraciones de entrenamiento, no de éxito en robot físico en bucle cerrado.
- Diferencias de coma flotante entre la ruta de tokens completa personalizada y la inferencia nativa; no se garantiza coincidencia bit a bit con el modelo sin podar.
- Solo seis tareas e instrucciones en inglés; el prompt debe mantenerse idéntico dentro de un episodio.
- Licencia propia no disponible; se heredan términos upstream de Gemma y OpenPI, lo que condiciona el uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una política robótica, el riesgo se traduce en acciones incorrectas más que en texto.
- El paquete no envía comandos a actuadores; requiere reconstrucción de coordenadas ancla y controlador del robot.
- Repositorio sin descargas ni likes y creado recientemente, sin validación comunitaria independiente.
- Un paquete por proceso Python y reset obligatorio entre episodios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CypressLI/pi05-specprune-40
- Modelo base: https://huggingface.co/maple0617/pi05-robot32-30k
- Paquete de despliegue: ./pi05_specprune_40.zip
- Sumas de verificación: ./SHA256SUMS
- Licencia OpenPI: provenance/OPENPI_LICENSE
- Configuración de prompts: configs/task_prompts.json
- Configuración de cámaras: configs/cameras.json
- Registro de validación: validation/preflight.json
