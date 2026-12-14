# aryan-kolapkar/pi05-nero-blocks-to-plate-dagger

## Resumen

NERO π0.5 Blocks-to-Plate es una política visión-lenguaje-acción (VLA) especializada en una tarea de manipulación robótica concreta: recoger bloques y depositarlos en un plato con un único brazo seguidor AgileX NERO de 7 articulaciones más pinza. El modelo parte de `lerobot/pi05_base`, la implementación de π0.5 en LeRobot, y se afina primero con demostraciones teleoperadas y después con un proceso DAgger de human-in-the-loop en el que se incorporan correcciones humanas recogidas durante rollouts de la propia política. Lo publica el usuario aryan-kolapkar como checkpoint de investigación, no como producto.

El interés práctico está en que documenta un flujo completo y reproducible de imitación más DAgger sobre hardware asequible: dos cámaras RGB (una global RealSense y una de muñeca OAK), estado articular de 8 dimensiones y una instrucción en lenguaje natural como entradas; salida de chunks de 50 acciones articulares absolutas. Es un ejemplo útil de cómo se corrige una política que falla en estados visitados por ella misma, y de cómo se empaqueta todo (dataset, código de teleoperación e inferencia) en el ecosistema LeRobot.

El checkpoint liberado corresponde al paso 1.000 de un entrenamiento configurado para 6.000 actualizaciones, con 4.143.404.816 parámetros y un repositorio de 9,4 GB. La licencia es Gemma, heredada del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (transformer multimodal con experto de acción), implementación LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada compuesta por 2 imágenes 224×224, estado de 8 valores e instrucción de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; entrenamiento en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `lerobot/pi05_base`, la política π0.5 portada a LeRobot. Consume dos vistas RGB de 224×224 (cámara global `base_0_rgb` y de muñeca `left_wrist_0_rgb`), un vector de estado de 8 dimensiones (J1–J7 en radianes más anchura de pinza en metros) y una instrucción en inglés. La configuración incluye además un slot de cámara vacío (`empty_camera_0`) que no se usa en inferencia. La salida son chunks de 50 acciones, cada una con 8 valores absolutos de articulación y pinza; la configuración guardada fija `n_action_steps=10`, aunque el controlador puede decidir cuántos objetivos ejecutar antes de pedir otro chunk. La normalización de estado y acciones usa cuantiles, y es imprescindible aplicar el preprocesador y postprocesador guardados junto con los pesos.

El entrenamiento se hizo en dos fases. Primero, un fine-tune sobre el dataset de demostraciones teleoperadas de NERO (76 demostraciones, de las que 60 van a entrenamiento, 8 a validación y 8 a test). Después, una fase DAgger: se recogieron 50 clips de corrección humana desde estados visitados por la política, cada uno repetido tres veces en la mezcla de entrenamiento junto a las 60 demostraciones. El checkpoint publicado es el paso 1.000 de una tirada configurada para 6.000 actualizaciones, con batch de 32, AdamW a 2,5 × 10⁻⁵, 200 pasos de warmup, decaimiento coseno y aumento de datos de brillo, contraste y saturación. El dataset de entrenamiento se preparó a 30 Hz con estadísticas de normalización del conjunto de entrenamiento. El autor advierte que un clip de corrección es un segmento controlado por humano desde un estado visitado por la política, no una demostración independiente completa.

## Capacidades

- Manipulación robótica de pick-and-place: recoger bloques y colocarlos en un plato con un brazo AgileX NERO de 7 articulaciones más pinza.
- Control por imitación condicionado por lenguaje: acepta instrucciones en inglés del estilo "Pick up the blocks and place them in the plate".
- Fusión multimodal de dos vistas RGB (global y de muñeca) con el estado propioceptivo del robot.
- Predicción de chunks de 50 acciones articulares absolutas (posición articular en radianes y anchura de pinza en metros), con ejecución parcial configurable.
- Aprendizaje por corrección humana (DAgger): el checkpoint incorpora correcciones recogidas durante rollouts, lo que mejora la recuperación ante estados de fallo.
- No soporta tool calling, function calling, razonamiento multi-paso genérico ni otras capacidades de propósito general: es una política de acción, no un asistente conversacional.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger bloques y depositarlos en un plato sobre una mesa con dos cámaras fijas, un escenario típico de banco de pruebas para validar pipelines VLA antes de escalar a líneas reales.
- Investigación en imitación y DAgger: sirve como referencia reproducible de un ciclo completo demostración → política → corrección humana → reentrenamiento, con dataset y código publicados, para estudiar cómo las correcciones mejoran la robustez.
- Base para fine-tune en tareas similares: al partir de `pi05_base` y estar entrenado en un brazo NERO de 7 ejes, es un punto de partida razonable para adaptar la política a otras tareas de manipulación con el mismo hardware.
- Evaluación comparativa de políticas VLA: permite medir el efecto del número de actualizaciones (el checkpoint es el paso 1.000 de 6.000) y del peso de las correcciones en la mezcla de entrenamiento.
- Docencia y divulgación en robótica: el repositorio incluye imágenes de ejemplo de teleoperación y corrección, lo que facilita explicar el flujo de recogida de datos y el formato de entradas y salidas.
- Integración en un servidor de inferencia NERO: el código de teleoperación e inferencia del repositorio permite desplegar la política contra un controlador real con replanificación propia, útil para probar latencias y frecuencia de control en hardware físico.
- Prototipado de control por lenguaje en entornos controlados: útil para demostrar cómo una instrucción textual condiciona la secuencia de acciones en un robot de sobremesa, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el checkpoint corresponde al paso 1.000 de un entrenamiento de 6.000 actualizaciones y que las imágenes mostradas son ejemplos de recogida de datos, no una evaluación del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.143 millones de parámetros, una estimación orientativa en bfloat16 sería de unos 8–9 GB solo para pesos, más el coste de las dos imágenes y del codificador visual; en cuantizaciones de 8 o 4 bits bajaría aproximadamente a 4–5 GB y 2–3 GB respectivamente, pero son cálculos orientativos, no datos del autor.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar que una RTX 4090 (24 GB) o una A100/H100 funcionen sin problema en bfloat16, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 12 GB o más en bfloat16, y en tarjetas de 8 GB con cuantización, aunque no está verificado ni documentado.
- Opciones de despliegue: el ecosistema LeRobot, con el servidor de inferencia NERO del repositorio del autor y el preprocesador/postprocesador guardados. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son el camino natural para una política de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NERO π0.5 Blocks-to-Plate (este) | 4.143 M | 2 imágenes 224×224 + estado 8D + texto | Pick-and-place con AgileX NERO | Gemma | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | Entradas VLA π0.5 | Política VLA general base | no disponible | Hugging Face |
| Otras políticas VLA de LeRobot (p. ej. variantes π0, ACT, Diffusion Policy) | variable | variable | Manipulación por imitación | variable | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados para este checkpoint ni datos de rendimiento frente a otras políticas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea, un único brazo y una disposición de cámaras concreta; no generaliza a otras tareas ni a otro hardware sin reentrenamiento.
- Checkpoint intermedio: corresponde al paso 1.000 de 6.000 actualizaciones, por lo que no representa el resultado final del proceso DAgger.
- Dataset pequeño: 76 demostraciones y 50 clips de corrección, con solo 60 episodios de entrenamiento; riesgo alto de sobreajuste y de baja robustez ante cambios de iluminación, posición de objetos o fondo.
- Riesgo de alucinación en el sentido de ejecutar acciones plausibles pero incorrectas: al ser una política de imitación, puede fallar de forma silenciosa en estados no cubiertos por los datos.
- Dependencia estricta del preprocesador y postprocesador guardados: usar los pesos sin ellos produce acciones mal normalizadas.
- Salidas articulares absolutas, no deltas: el controlador debe gestionar límites, seguridad y replanificación; no hay garantía de seguridad física sin supervisión.
- Idioma: solo inglés en las instrucciones.
- Licencia Gemma: impone restricciones y obligaciones de uso comercial; conviene revisar los términos antes de cualquier despliegue productivo.
- Sin benchmarks ni evaluación publicada del checkpoint: no hay evidencia cuantitativa de su tasa de éxito.
- Metadatos de fecha inconsistentes (creado y actualizado en diciembre de 2026), lo que sugiere que el repositorio puede no estar mantenido o que los metadatos son erróneos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aryan-kolapkar/pi05-nero-blocks-to-plate-dagger
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/aryan-kolapkar/PickPlace_AgileXNero_singlearm
- Código de teleoperación e inferencia: https://github.com/arubittu/nero-arm-teleop
- Paper de referencia (arXiv 2504.16054): https://arxiv.org/abs/2504.16054
