# kuuhaku0000/pir2-dexjoco

## Resumen

piR2 + GR00T N1.7 on DexJoCo es un conjunto de checkpoints de investigación para manipulación robótica diestra, resultado de aplicar la receta de flow-matching en streaming piR2 sobre el modelo base GR00T N1.7 (3B parámetros) de NVIDIA. Lo publica el usuario kuuhaku0000 en Hugging Face y no es un modelo de lenguaje, sino una política visomotora (vision-language-action, VLA) orientada a controlar brazos robóticos en tareas de manipulación simuladas del entorno DexJoCo.

El modelo resuelve el problema de convertir instrucciones en lenguaje natural más observaciones visuales y de estado en acciones motoras de bajo nivel para tareas concretas: apilar un objeto en un cubo, insertar una clavija en una bandeja o accionar una cámara con dos brazos. La aportación principal del autor es comparar dos variantes de prompting por tarea: una línea base con una frase de tarea fija y una variante "stage-aware" que recibe además la etapa actual del proceso, calculada en tiempo real desde el estado del simulador.

Es relevante ahora porque documenta de forma transparente resultados negativos y parciales (éxitos de 0/50 en varias tareas) y porque explora el uso de modelos VLA fundacionales con recetas de flow-matching para robótica diestra. El repositorio pesa 6,9 GB e incluye pesos en safetensors y configuraciones, sin estado del optimizador. No se dispone de información sobre idiomas soportados ni sobre el texto exacto de la licencia, que figura como "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base GR00T N1.7 (3B) con receta de flow-matching en streaming piR2; política visomotora (VLA) para robótica |
| Parametros totales | 3B (modelo base GR00T N1.7) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors y configuraciones) |
| Idiomas soportados | no disponible (las instrucciones son frases de tarea en inglés según los ejemplos de prompt) |
| Licencia | other (texto no disponible) |
| Formato de pesos | safetensors más archivos de configuración; sin estado del optimizador |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7, un modelo fundacional de 3B parámetros para robótica, y se afina con la receta piR2 de flow-matching en streaming. La política resultante se carga mediante `DecoupledGr00tPolicy('NEW_EMBODIMENT', <carpeta>)` desde el código del proyecto, lo que indica un diseño desacoplado entre el modelo y la encarnación robótica concreta. Cada carpeta del repositorio contiene un checkpoint completo (pesos y configuraciones) listo para evaluación.

El entrenamiento se realizó sobre demostraciones de simulación de DexJoCo, con 100 demostraciones por tarea, batch efectivo de 512, learning rate de 1e-4 con decaimiento coseno y hasta 2520 actualizaciones en las tareas `pick_bucket` y `peg`. La innovación destacable es el condicionamiento por etapas: además de la frase de tarea, el prompt incluye el estado actual de cada mano, calculado desde el simulador con `eval.py --stage-source oracle`. Se comparan checkpoints de línea base (prompt fijo) frente a checkpoints stage-aware, y se documenta también un experimento con corrección de etapas mediante Claude. No se detalla la composición del dataset más allá de las 100 demostraciones por tarea.

## Capacidades

- Control de manipulación robótica diestra en simulación: una y dos manos según la tarea (`pick_bucket` usa un brazo; `peg` y `photograph` usan dos).
- Ejecución de instrucciones en lenguaje natural como frases de tarea ("place the boxed food into the bucket, lift the bucket", "insert the peg", "grasp the camera, aim at the logo, press the shutter").
- Condicionamiento por etapas: acepta prompts que incluyen el estado actual de la mano izquierda y derecha, lo que permite descomponer la tarea en fases.
- Percepción visual y de estado: la política consume observaciones del simulador (posiciones, contactos) además de la instrucción.
- Integración con el ecosistema GR00T mediante `DecoupledGr00tPolicy` y evaluación con `eval.py`.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes conversacionales, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación diestra simulada: usar los checkpoints como línea base reproducible para comparar recetas de flow-matching (piR2) frente a otros métodos de imitación en tareas de ensamblaje bimanual como `peg`.
- Estudio de condicionamiento por etapas: evaluar si añadir el estado de cada mano al prompt mejora la tasa de éxito frente a una frase de tarea fija, con el protocolo de 50 semillas (100000-100049) ya definido.
- Transferencia a nuevas encarnaciones: cargar el checkpoint con `DecoupledGr00tPolicy('NEW_EMBODIMENT', <carpeta>)` para adaptar la política a un robot distinto al del entrenamiento.
- Automatización de tareas de pick-and-place en simulación: la variante `pick_bucket` (32/50 éxitos) sirve como punto de partida para colocar objetos en contenedores y levantar el contenedor.
- Benchmark de corrección externa de etapas: el experimento con corrección de etapas mediante Claude (30/50 frente a 32/50) permite estudiar el efecto de un modelo de lenguaje como supervisor del estado de la tarea.
- Análisis de fallos en ensamblaje de precisión: los resultados de `peg` (0/50, con la clavija levantada en 44-48 de 50 intentos y la bandeja en 26-29) son útiles para diagnosticar dónde falla la inserción fina y diseñar mejoras en percepción o control.

## Benchmarks y rendimiento

Los únicos datos publicados son tasas de éxito en simulación con 50 semillas de entorno (100000-100049), un intento por semilla:

| Tarea | Actualizaciones | Éxito, línea base | Éxito, stage-aware |
|---|---|---|---|
| `pick_bucket` | 2520 | 32/50 | 32/50 (30/50 con corrección de etapas por Claude) |
| `peg` | 2520 | 0/50 (clavija levantada 44, bandeja 29) | 0/50 (clavija levantada 48, bandeja 26) |
| `photograph` | 3720 (62 épocas) en línea base; recuento de la variante stage en el mensaje de commit | 0/50 (región alcanzada 1, contacto con el disparador 5 a 42 épocas) | 0/50 (región 8, contacto con el disparador 18, mano derecha a menos de 10 cm del disparador 9 frente a 2, a 42 épocas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de robótica como LIBERO) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3B parámetros en safetensors, una estimación razonable es de 6-7 GB en fp16 y en torno a 2-3 GB en cuantización de 4 bits, aunque el autor no publica requisitos ni recetas de cuantización.
- GPU recomendadas: no disponible; por tamaño del modelo, cabría esperar GPUs de 16 GB o más en fp16, pero no hay confirmación del autor.
- Compatibilidad con GPU de consumo: probable en tarjetas de 16-24 GB (por ejemplo, RTX 4090) en fp16 según el tamaño, sin dato confirmado.
- Opciones de despliegue: carga mediante `DecoupledGr00tPolicy` del código del proyecto y evaluación con `eval.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piR2 + GR00T N1.7 on DexJoCo (este) | 3B (base GR00T N1.7) | no disponible | 32/50 en `pick_bucket`; 0/50 en `peg` y `photograph` | other | Hugging Face, 0 descargas |
| GR00T N1.7 (modelo base) | 3B | no disponible | no disponible en la información | no disponible | no disponible en la información |
| Otras políticas VLA para manipulación diestra | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Resultados de éxito bajos o nulos en dos de las tres tareas: `peg` y `photograph` obtienen 0/50 en todas las variantes evaluadas.
- Los checkpoints de 42 épocas que respaldan los resultados de `photograph` no se conservaron; las carpetas publicadas corresponden a 3720 actualizaciones (62 épocas) en línea base y a la ejecución stage-aware más larga, lo que dificulta la reproducibilidad exacta.
- El condicionamiento por etapas depende del estado del simulador (`--stage-source oracle`), por lo que no está claro que el enfoque sea trasladable a un robot real sin un estimador de etapas fiable.
- Entrenado con solo 100 demostraciones por tarea en simulación; riesgo de sobreajuste y de escasa generalización a variaciones de objetos, iluminación o posiciones iniciales.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe; las instrucciones de tarea están en inglés.
- Licencia "other" sin texto disponible: es imprescindible revisar los términos antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (11 de diciembre de 2026): no hay evidencia de validación externa.
- No se publican requisitos de hardware, latencias ni recetas de cuantización, lo que complica la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/kuuhaku0000/pir2-dexjoco
- Código del proyecto y evaluación: `dexjoco/README.md`, sección "Reproducing the photograph, peg and pick_bucket results" (referenciado en la model card; no se proporciona URL)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
