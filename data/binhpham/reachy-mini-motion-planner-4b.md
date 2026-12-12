# binhpham/reachy-mini-motion-planner-4b

## Resumen

Reachy Mini Motion Planner 4B es un modelo de lenguaje especializado en planificación de movimiento para el robot Reachy Mini, desarrollado por el usuario binhpham. No es un modelo de propósito general: es un planificador text-to-motion que recibe una descripción en lenguaje natural (por ejemplo, "sneezing. You build up and then sneeze loudly.") y produce una "receta" de movimiento estructurada que después un generador de flow-matching de 21,8 millones de parámetros convierte en una trayectoria de 9 grados de libertad a 25 Hz para cabeza, antenas y cuerpo del robot.

El modelo parte de Qwen/Qwen3.5-4B, al que se le aplica un fine-tuning LoRA (r = 32) sobre las proyecciones de atención y MLP, con la pérdida calculada únicamente sobre la respuesta. Posteriormente se ajusta la cabeza MTP (multi-token prediction) del modelo base sobre las propias salidas del planificador, lo que acelera la decodificación especulativa sin alterar los resultados. Se distribuye como un bundle de servicio completo que incluye el planificador, el generador y un fichero de configuración de inferencia.

Su relevancia radica en que demuestra un pipeline completo de robótica expresiva con un modelo de 4B parámetros que cabe en una sola GPU de consumo profesional: aproximadamente 12 GB de VRAM y unos 0,31 s de latencia mediana por prompt en una RTX PRO 6000 con FP8 y decodificación especulativa. Forma parte de una familia de tres planificadores (0.8B, 4B y 27B) que comparten generador y se seleccionan por petición mediante el parámetro `effort`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con fine-tuning LoRA fusionado; cabeza MTP ajustada para decodificación especulativa |
| Parametros totales | 4B (planificador); generador de flow-matching de 21,8M parámetros incluido en el bundle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en la configuración de servicio (`serve.json`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); `generator.pt` para el generador |

## Arquitectura y entrenamiento

El planificador es un Qwen3.5-4B ajustado con LoRA de rango 32 sobre las proyecciones de atención y MLP, con la pérdida aplicada solo a la respuesta generada y selección del mejor checkpoint por pérdida en validación. La salida es un JSON con los campos `idea` y `recipe`, con el modo de razonamiento desactivado y un mínimo recomendado de 400 tokens de salida. El bundle incorpora además un transformer de flow-matching de 21,8M parámetros entrenado exclusivamente con movimiento real de Reachy Mini, que transforma la receta en trayectorias densas a 25 Hz con 9 grados de libertad, usando 8 pasos de flow-matching y expansión de plan a 2 Hz.

Los datos de entrenamiento constan de 5.872 filas de profesor: recetas escritas a mano (Claude), eventos de acumulación y liberación (x3), 287 semillas y 5.000 escenarios (Astra) reescritos en estilo vivo por Codex (gpt-6-astra). Cada prompt se entrena también como palabra suelta y como frase aislada. Se eliminan las filas próximas a cualquier prompt de evaluación mediante filtro de embeddings y lista de bloqueo de palabras clave para las pruebas fuera de distribución. El dataset se publica como binhpham/reachy-mini-massive-motion-library. La cabeza MTP se ajusta después sobre las propias salidas del planificador, lo que acelera la decodificación especulativa sin cambiar las salidas.

## Capacidades

- Generación de recetas de movimiento estructuradas (JSON con `idea` y `recipe`) a partir de prompts en lenguaje natural con el formato `palabra. una frase de contexto.`
- Planificación de movimiento expresivo para cabeza, antenas y cuerpo del robot Reachy Mini, proyectada sobre el conjunto alcanzable del robot.
- Manejo de eventos físicos de acumulación y liberación (por ejemplo, estornudos, sobresaltos, cabeceo por sueño).
- Habilidades motrices discretas: asentir, inclinarse, mirar hacia arriba, entre otras.
- Salida compatible con el formato de movimientos grabados de Reachy Mini (`{"time", "set_target_data": [{"head": 4x4, "antennas", "body_yaw"}]}`).
- Decodificación especulativa mediante cabeza MTP ajustada, con ganancia de velocidad sin alteración de la salida.
- Selección de esfuerzo por petición (`effort`: low, medium, high) para enrutar entre los planificadores 0.8B, 4B y 27B.
- Soporte de tool calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Animación expresiva de robots sociales: el planificador convierte descripciones como "startled. A door slams." en una secuencia de movimientos de cabeza, antenas y cuerpo lista para reproducir, adecuada para prototipos de interacción humano-robot en laboratorio.
- Investigación en robótica expresiva: permite generar corpus de movimientos a partir de texto para estudiar percepción de emociones y naturalidad del movimiento sin grabar manualmente cada animación.
- Demostraciones interactivas en navegador: integrado en el Space binhpham/reachy-mini-motion-generator, sirve para validar prompts y recetas antes de desplegar en hardware real.
- Generación de variantes de movimiento: con `n: 2` o más se obtienen varias recetas por prompt, útil para selección por criterios estéticos o de seguridad en el espacio de trabajo del robot.
- Enrutado por coste y calidad en producción: el despliegue conjunto de los tres planificadores con un generador compartido permite atender peticiones simples con el modelo de 0.8B y reservar el de 4B o 27B para prompts complejos, optimizando VRAM y latencia.
- Prototipado rápido de comportamientos en Reachy Mini: el bundle incluye planificador, generador y configuración de servicio, de modo que un equipo puede levantar un servidor local y probar comportamientos sin entrenar nada.
- Evaluación de pipelines text-to-motion: sirve como referencia reproducible para comparar estrategias de planificación y generación de movimiento en robots de sobremesa.

## Benchmarks y rendimiento

Evaluación sobre prompts nunca vistos en entrenamiento, con 12 muestras por sonda:

| Metrica | Resultado |
|---|---|
| Sondas físicas fuera de distribución (estornudo libera hacia abajo, niño somnoliento se desploma y se recupera, etc.) | 0.91 |
| Sondas de habilidades (asentir, inclinarse, mirar hacia arriba, etc.) | 0.875 |
| Concordancia de plan con recetas de profesor reservadas (r media) | 0.69 |
| Identificación entre 12 clips reales de Pollen reservados (top-1 / rango medio; azar 8% / 6.5) | 32% / 3.82 |
| Dirección de liberación en "sneezing" correcta | 21/24 |

Rendimiento de servicio: aproximadamente 0.31 s de mediana por prompt en una RTX PRO 6000 (FP8 + MTP ajustado; planificador 0.25 s), 2,7 veces más rápido que el planificador de 27B, con un consumo de VRAM de aproximadamente 12 GB.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB para el planificador de 4B en FP8 junto con el generador de flow-matching, según la configuración de servicio publicada.
- GPU recomendadas: RTX PRO 6000 (medición oficial); tarjetas con al menos 12-16 GB de VRAM para margen operativo.
- GPU de consumo: cabe en tarjetas de gama alta con 16 GB o más (por ejemplo, RTX 4080/4090 en configuraciones ajustadas); no se han publicado mediciones en estas GPU.
- Despliegue: servidor de inferencia del proyecto reachy-motion-generator (`python -m inference.server --bundle ...`), con soporte de múltiples bundles por proceso y un generador compartido. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia: 0.31 s de mediana por prompt en RTX PRO 6000; throughput no disponible.
- Memoria adicional: el repositorio ocupa 9,7 GB, por lo que conviene prever espacio en disco para pesos y caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reachy-mini-motion-planner-4b | 4B | no disponible | Text-to-motion para Reachy Mini | Apache 2.0 | Hugging Face (0 descargas, 3 likes) |
| reachy-mini-motion-planner-27b | 27B (no confirmado) | no disponible | Text-to-motion, mayor calidad | no disponible | Hugging Face (mismo autor) |
| reachy-mini-motion-planner-0.8b | 0.8B (no confirmado) | no disponible | Text-to-motion, menor coste | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks comparativos entre los tres planificadores más allá de la relación de velocidad (el 4B es 2,7 veces más rápido que el 27B). No se conocen modelos públicos equivalentes de text-to-motion específicos para Reachy Mini con los que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo genera recetas de movimiento para Reachy Mini; no es adecuado para generación de texto general, código o razonamiento abierto.
- Formato de prompt sensible: funciona mejor con el patrón `palabra. una frase de contexto.` y requiere al menos 400 tokens de salida; prompts fuera de ese formato pueden degradar la calidad.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita la planificación de secuencias largas o conversaciones multi-turno.
- Idiomas soportados no documentados: no hay garantía de calidad fuera del inglés, idioma de los ejemplos y datos de entrenamiento.
- Riesgo de alucinación física: aunque las sondas fuera de distribución obtienen 0.91, un 9% de fallos implica recetas con dirección o dinámica incorrectas; en producción conviene validar la salida contra el conjunto alcanzable del robot antes de ejecutarla.
- Concordancia con el profesor limitada (r = 0.69): las recetas pueden diferir de las expectativas humanas en matices estilísticos.
- Identificación entre clips reales baja (top-1 del 32% frente al 8% de azar): el modelo distingue mejor de lo aleatorio, pero no es fiable como clasificador de movimiento.
- Dependencia de un generador externo: la receta por sí sola no produce movimiento; se necesita `generator.pt` y el pipeline de flow-matching del proyecto reachy-motion-generator.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B y las dependencias del proyecto de inferencia deben verificarse por separado.
- Repositorio con 0 descargas y 3 likes: ecosistema mínimo, sin validación comunitaria amplia; el soporte y las actualizaciones dependen de un único autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binhpham/reachy-mini-motion-planner-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/binhpham/reachy-mini-massive-motion-library
- Demo en navegador (Space): https://huggingface.co/spaces/binhpham/reachy-mini-motion-generator
- Planificador de 27B: https://huggingface.co/binhpham/reachy-mini-motion-planner-27b
- Planificador de 0.8B: https://huggingface.co/binhpham/reachy-mini-motion-planner-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
