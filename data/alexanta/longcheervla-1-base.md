# alexanta/longcheervla-1-base

## Resumen

LongcheerVLA-1 Base es un modelo vision-language-action (VLA) de 4.700 millones de parámetros desarrollado por el autor alexanta, orientado a la manipulación robótica. Recibe imágenes de cámara, una instrucción en lenguaje natural y el estado actual del robot, y predice una secuencia de acciones continuas que el controlador ejecuta antes de volver a observar y replanificar.

El modelo se construye sobre el backbone visión-lenguaje Qwen3.5-4B, al que añade un experto de acciones basado en flow matching con arquitectura Diffusion Transformer (DiT). Este checkpoint base está pensado para post-entrenamiento con demostraciones propias; no incluye políticas específicas de tarea ni conjuntos de datos.

Su relevancia radica en los resultados reportados tras post-entrenamiento específico por benchmark: 98,30 % de éxito medio en LIBERO frente al 96,85 % de π₀.₅, y 68,2 % en RoboCasa v0.2 frente al 62,1 % de π₀.₅. Los pesos se distribuyen en formato JAX/Flax NNX (Orbax OCDBT) con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action: backbone Qwen3.5-4B con experto de acciones flow-matching (Diffusion Transformer) conectado mediante interfaces de clave/valor |
| Parámetros totales | 4,70 B (4.700 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | JAX/Flax NNX en Orbax OCDBT (833 arrays FP32 bajo `params/`, 17,42 GB) |

## Arquitectura y entrenamiento

El modelo combina un backbone visión-lenguaje Qwen3.5-4B con un experto de acciones de flow matching. Cada una de las ocho capas de atención completa del backbone transfiere las claves y valores de los tokens de observación a un bloque DiT correspondiente. En inferencia, el experto transforma ruido gaussiano en una secuencia de acciones; el controlador ejecuta los pasos planificados, vuelve a observar la escena y replanifica.

El corpus de preentrenamiento abarca 11 fuentes, aproximadamente 7,5 millones de clips, 15.000 horas y 1.445 millones de fotogramas. El muestreo asigna un 85 % a robots reales (unos 5.000 horas repartidas en 10 conjuntos: A2D, GR2, QingLong, AgiBot G1, G2 y G2A) y un 15 % a demostraciones humanas (Open-HumanWAM, unas 10.000 horas de 600 vídeos en primera persona). Un diseño compartido de 60 dimensiones permite aprender de robots con articulaciones, pinzas y manos distintas, con máscara para excluir canales no utilizados de la pérdida de acción.

Se emplean cuatro objetivos de entrenamiento: flow matching continuo (cuyos gradientes se detienen en la interfaz clave/valor, actualizando solo al experto de acciones), predicción de subtarea, predicción discreta de acciones como señal auxiliar y alineación de mirada guiada por consigna mediante divergencia KL entre la atención texto-imagen del backbone y un predictor offline de relevancia espacial. La política desplegada no necesita mapas de calor, etiquetas de subtarea ni tokens de acción de referencia.

## Capacidades

- Control robótico de manipulación a partir de imágenes de cámara, instrucción en lenguaje natural y estado del robot.
- Predicción de secuencias de acciones continuas mediante flow matching.
- Ejecución en bucle cerrado con observación y replanificación tras cada secuencia de acciones.
- Soporte de múltiples morfologías: articulaciones, pinzas y manos diestras mediante el espacio de acciones compartido de 60 dimensiones.
- Entrada de múltiples vistas de cámara: dos vistas de 224 × 224 en LIBERO y tres vistas de 256 × 256 en RoboCasa.
- Aprendizaje auxiliar de subtareas y alineación de atención espacial durante el preentrenamiento.
- Razonamiento visión-lenguaje heredado del backbone Qwen3.5-4B.
- Tool calling, agentes, capacidades multilingües o modos de audio: no disponibles para este checkpoint.

## Casos de uso

- Investigación en VLA: punto de partida para reproducir los resultados de LIBERO y RoboCasa mediante post-entrenamiento con el protocolo del autor (100.000 actualizaciones, batch de 256) y comparar con π₀.₅ u OpenVLA-OFT.
- Manipulación de laboratorio en interiores: post-entrenar una política de recogida y colocación en un robot de sobremesa con dos cámaras de 224 × 224 para tareas cortas de pick-and-place.
- Cocina robótica de brazo único: adaptar el modelo a un Panda con tres vistas de 256 × 256 para tareas de 24 tipos en escenas de cocina, aprovechando su rendimiento en RoboCasa v0.2.
- Robots con manos diestras: usar el mapa de 60 canales con máscara de pérdida para entrenar políticas que combinen pinza y mano diestra en el mismo espacio de acciones.
- Evaluación de técnicas de post-entrenamiento: el checkpoint base permite aislar el efecto de datos propios, normalización estadística y recetas de ajuste frente a los pesos liberados por π₀.₅.
- Investigación sobre atención guiada por lenguaje: estudiar la alineación de mirada descrita en el entrenamiento y su efecto en tareas con objetos múltiples (por ejemplo, mover dos objetos distintos a una cesta en secuencia).
- Integración en pipelines JAX: equipos con entrenamiento en JAX/Flax pueden cargar los arrays Orbax directamente sin conversión de formato.

## Benchmarks y rendimiento

Los resultados corresponden a políticas post-entrenadas de forma separada en cada benchmark por el autor; no son resultados del checkpoint base sin ajuste.

### LIBERO (2.000 ensayos, éxito %)

| Método | Spatial | Object | Goal | LIBERO-10 | AVG |
|---|---:|---:|---:|---:|---:|
| Diffusion Policy [18] | 78,3 | 92,5 | 68,3 | 50,5 | 72,40 |
| OpenVLA [18] | 84,7 | 88,4 | 79,2 | 53,7 | 76,50 |
| π₀ [18] | 96,8 | 98,8 | 95,8 | 85,2 | 94,20 |
| OpenVLA-OFT [18] | 97,6 | 98,4 | 97,9 | 94,5 | 97,10 |
| Qwen-VLA-Instruct [19] | — | — | — | — | 97,90 |
| π₀.₅ [17] | 98,8 | 98,2 | 98,0 | 92,4 | 96,85 |
| LongcheerVLA-1 | 99,4 | 99,8 | 98,2 | 95,8 | 98,30 |
| Ganancia sobre π₀.₅ | +0,6 | +1,6 | +0,2 | +3,4 | +1,45 |

### RoboCasa v0.2, Panda de brazo único (2.400 ensayos, éxito %)

| Método | Éxito (%) |
|---|---:|
| UVA [22] | 50,0 |
| UWM [23] | 60,8 |
| π₀.₅ [17] | 62,1 |
| LongcheerVLA-1 | 68,2 |

La comparación completa con el resto de métodos de RoboCasa no está disponible en la información proporcionada.

## Requisitos de hardware

- La información proporcionada no incluye requisitos de VRAM, GPU recomendadas ni latencias.
- Peso del repositorio: 17,42 GB en FP32. En FP16 los pesos ocuparían aproximadamente 9,4 GB; en cuantizaciones de 8 bits o menores no hay datos publicados porque el formato Orbax OCDBT no dispone de cuantizaciones precalculadas.
- Despliegue: los pesos son JAX/Flax NNX en Orbax OCDBT, por lo que la inferencia requiere el stack JAX; no se proporcionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Con 4,70 B de parámetros, el modelo podría caber en GPUs de consumo de 24 GB o más en precisión reducida, pero esta estimación no está verificada en la documentación del autor.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | LIBERO AVG (%) | RoboCasa (%) | Licencia | Formato de pesos |
|---|---:|---:|---:|---|---|
| LongcheerVLA-1 Base | 4,70 B | 98,30 | 68,2 | Apache 2.0 | JAX/Flax NNX (Orbax) |
| π₀.₅ [17] | no disponible | 96,85 | 62,1 | no disponible | no disponible |
| OpenVLA-OFT [18] | no disponible | 97,10 | no disponible | no disponible | no disponible |
| Qwen-VLA-Instruct [19] | no disponible | 97,90 | no disponible | no disponible | no disponible |

La información proporcionada no detalla parámetros, contexto ni licencias de los modelos comparados; solo sus resultados publicados en los benchmarks citados.

## Limitaciones y advertencias

- Es un checkpoint base: sin post-entrenamiento con demostraciones propias no produce políticas útiles para tareas concretas.
- No incluye conjuntos de datos, estadísticas de normalización ni políticas específicas de tarea; el usuario debe aportar todo ello.
- Los buenos resultados de LIBERO y RoboCasa corresponden a políticas ajustadas por separado en cada benchmark, no a un único modelo generalista.
- El backbone Qwen3.5-4B introduce sesgos de su corpus de entrenamiento; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación en la comprensión de instrucciones heredado del backbone visión-lenguaje; no hay datos de robustez ante instrucciones ambiguas.
- Idioma: los idiomas soportados no están documentados; se desconocen las instrucciones que admite.
- Longitud de contexto y cuantizaciones: no disponibles; el formato Orbax limita el despliegue a entornos JAX.
- El tamaño del repositorio (17,42 GB) y el formato FP32 exigen almacenamiento y memoria considerables; conviene conservar la estructura de directorios y descargar el tokenizer por separado.
- No se documentan los datos de entrenamiento de las demostraciones reales en cuanto a permisos de redistribución, más allá de la licencia Apache 2.0 del checkpoint.

## Enlaces

- [Hugging Face: alexanta/longcheervla-1-base](https://huggingface.co/alexanta/longcheervla-1-base)
- [Repositorio GitHub](https://github.com/2111Lab-AI/longcheervla)
- [Guía de post-entrenamiento](https://github.com/2111Lab-AI/longcheervla/blob/main/docs/posttrain.md)
- [Mapa de slots de 60 dimensiones](https://github.com/2111Lab-AI/longcheervla/blob/main/docs/slots60.md)
- [Sección de benchmarks del proyecto](https://github.com/2111Lab-AI/longcheervla-1#3-benchmark)
- [Modelo base Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Resultados de π₀.₅ en LIBERO (OpenPI)](https://github.com/Physical-Intelligence/openpi/blob/main/examples/libero/README.md)
