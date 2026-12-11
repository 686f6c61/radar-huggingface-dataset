# junmo-k/glide-0.8b-ane

## Resumen

GLiDE-0.8B-ANE es una conversión del modelo de decisión GLiDE-0.8B de Fastino, empaquetada por junmo-k para ejecutarse de forma nativa en la Apple Neural Engine (ANE) mediante el runtime ANERun. No es un modelo generativo de texto al uso: recibe un estado y un conjunto de preguntas con respuestas candidatas, y devuelve la decisión seleccionada junto con las probabilidades asociadas a cada candidata. El paquete está pensado para inferencia local en Mac con Apple Silicon, sin depender de GPU dedicadas ni de servicios en la nube.

El modelo subyacente se apoya en componentes de Qwen3.5-0.8B (bajo licencia Apache 2.0) y añade una cabeza de decisión propia de Fastino, distribuida bajo la licencia comunitaria fastino-community. El repositorio contiene 254.279.680 parámetros reales en formato safetensors (1,5 GB), lo que refleja que el checkpoint empaquetado no incluye el total nominal de 0,8B del modelo original, sino una conversión FP16 optimizada para el motor neuronal de Apple.

La relevancia de esta ficha radica en dos factores: por un lado, demuestra un flujo de despliegue de modelos de decisión en hardware de consumo Apple con verificación de fidelidad numérica frente al checkpoint original en FP32; por otro, introduce restricciones de licencia y de plataforma (macOS 27, chips verificados) que condicionan por completo su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B con bloque recurrente y cabeza de decisión (modelo de decisión, no generativo) |
| Parametros totales | 254.279.680 (safetensors del paquete convertido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona entradas de prueba de hasta 3.105 tokens) |
| Tipos de cuantizacion | FP16 (conversión del checkpoint original FP32); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés y coreano en el conjunto de validación; cobertura completa no disponible |
| Licencia | fastino-community (otros términos); componentes Qwen3.5-0.8B bajo Apache 2.0 |
| Formato de pesos | safetensors (paquete fuente FP16 para ANERun) |

## Arquitectura y entrenamiento

El paquete es una conversión, no un entrenamiento nuevo. La arquitectura de partida es la de GLiDE-0.8B de Fastino, que combina componentes de Qwen3.5-0.8B con un bloque recurrente y una cabeza de decisión que produce probabilidades sobre respuestas candidatas. La conversión a FP16 para la Neural Engine introduce dos ajustes técnicos documentados: el escalado de operandos matriciales por potencias de dos (porque la ANE descarta productos por debajo del rango normal de FP16) y la resolución del bloque recurrente mediante complementos de Schur. Estos cambios buscan preservar la fidelidad numérica del original en FP32.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO en el modelo base. La model card remite a las evaluaciones de tarea del checkpoint original de Fastino para conocer el rendimiento del modelo subyacente, y limita las métricas propias a la fidelidad de la conversión.

## Capacidades

- Toma de decisiones sobre respuestas candidatas: dado un estado y una pregunta con opciones, devuelve la opción seleccionada y las probabilidades de cada candidata.
- Preguntas de elección múltiple y de tipo sí/no, según el conjunto de validación del autor.
- Procesamiento de entradas largas: el conjunto de prueba incluye entradas de 622 a 3.105 tokens.
- Soporte bilingüe verificado en inglés y coreano (22 entradas de cada idioma en la validación).
- Ejecución local en Apple Silicon mediante el runtime ANERun, con colocación verificada en la Neural Engine.
- No se documentan capacidades de generación libre de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación y enrutamiento de consultas: el modelo puede recibir un estado (por ejemplo, el texto de una consulta) y un conjunto de categorías candidatas, y devolver la categoría más probable. Es adecuado por su latencia baja (mediana de 99-119 ms en entradas cortas) y su ejecución local.
- Preguntas de verificación sí/no en pipelines de validación: útil para comprobar condiciones binarias sobre un estado, como la coherencia de un campo o la presencia de un requisito, con probabilidades asociadas para umbralizar.
- Moderación ligera o triaje previo: al devolver probabilidades por candidata, permite fijar umbrales y derivar casos dudosos a un modelo mayor, reduciendo coste en el dispositivo.
- Asistentes locales en Mac: integrado vía ANERun, puede resolver decisiones de desambiguación dentro de una aplicación de escritorio sin enviar datos a la nube, lo que encaja en escenarios de privacidad.
- Evaluación de respuestas en sistemas de anotación: dado un estado y varias respuestas candidatas, selecciona la más plausible, útil para preetiquetado en flujos de revisión humana.
- Despliegue en hardware Apple de consumo: para equipos con M4 o M5 Ultra verificados, permite incorporar un modelo de decisión sin GPU dedicada, con un instalador que descarga unos 1,51 GB y compila los grafos para el dispositivo (331 s en un M4).

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K u otros); remite a las evaluaciones del checkpoint original de Fastino. Los datos disponibles miden fidelidad de la conversión frente al original en FP32 y latencia.

| Conjunto | Mediana (diferencia absoluta máx. de probabilidad) | Percentil 90 | Máximo |
|---|---:|---:|---:|
| 44 entradas cortas | 0,00055 | 0,0023 | 0,0053 |
| 8 entradas largas (622-3.105 tokens) | 0,0010 | 0,0030 | 0,0030 |

| Métrica de latencia | M4 Mac mini (h16g) | M5 Ultra Mac Studio (h17d) |
|---|---:|---:|
| Entradas cortas (mediana) | 119 ms | 99 ms |
| Entradas largas | 1,41 s | 1,13 s |

Las 52 respuestas del conjunto de validación coincidieron con la opción seleccionada por el original en ambos equipos, con diferencias idénticas entre ellos.

## Requisitos de hardware

- Plataforma: Apple Silicon con macOS 27; el instalador requiere ANERun 0.3.6 o superior (0.3.7 o superior para instalar en cualquier Mac Apple Silicon tras la compilación).
- Objetivos verificados: M4 Mac mini (h16g) y M5 Ultra Mac Studio (h17d), probados con macOS 27.0.1, Xcode 27 y Metal Toolchain.
- Chips no verificados: M4 Pro, M4 Max, M5, M5 Pro, M5 Max y M1 a M3; el instalador imprime un enlace a un informe de chip prellenado y solo activa el paquete si las respuestas coinciden con el original.
- Espacio en disco: descarga de aproximadamente 1,51 GB, más espacio adicional para activos derivados y caché nativa.
- VRAM: no aplica en el sentido de GPU dedicada; la inferencia se ejecuta en la Neural Engine y en memoria unificada del sistema Apple Silicon.
- Opciones de despliegue: ANERun (`anerun models install --model glide-0.8b` y `anerun serve --model glide-0.8b`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia: mediana de 119 ms (M4) y 99 ms (Mac Studio) en entradas cortas; 1,41 s y 1,13 s en entradas largas. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia |
|---|---|---|---|---|
| GLiDE-0.8B-ANE (este) | 254.279.680 en safetensors | no disponible | safetensors FP16 para ANE | fastino-community |
| fastino/GLiDE-0.8B (original) | 0,8B nominal | no disponible | checkpoint original FP32 | fastino-community |
| Qwen3.5-0.8B (componente base) | 0,8B | no disponible | safetensors | Apache 2.0 |

No se han identificado en la información disponible otros modelos de decisión comparables con empaquetado equivalente para Apple Neural Engine.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo selecciona entre respuestas candidatas y devuelve probabilidades.
- Cobertura de idiomas limitada en la validación (inglés y coreano); el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación no evaluado en esta conversión; las métricas publicadas miden fidelidad numérica frente al original, no corrección de las decisiones.
- Licencia fastino-community: exige atribución en uso comercial y un acuerdo separado con Fastino para uso comercial en producción por entidades que superen el umbral de ingresos anuales especificado en la licencia.
- Restricción de plataforma: requiere macOS 27 y Apple Silicon; solo M4 y M5 Ultra están verificados, y en chips no verificados el paquete solo se activa si las respuestas de prueba coinciden con el original.
- Dependencia de ANERun 0.3.6 o superior y del toolchain de Metal; no hay soporte documentado para otros runtimes.
- El tamaño del paquete (254 millones de parámetros en safetensors) no coincide con el nominal de 0,8B del modelo base, por lo que las comparaciones de rendimiento con el original deben hacerse con cautela.
- No hay información sobre sesgos, robustez ante entradas adversarias ni comportamiento fuera de distribución.

## Enlaces

- Repositorio del paquete: https://huggingface.co/junmo-k/glide-0.8b-ane
- Modelo base: https://huggingface.co/fastino/GLiDE-0.8B
- Checkpoint original fijado: https://huggingface.co/fastino/GLiDE-0.8B/tree/34f575d63c5c8fdc608e59cd8bcc649064904835
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
- Licencia del paquete: LICENSE (incluido en el repositorio)
- Aviso de conversión: NOTICE (incluido en el repositorio)
- Licencia base de Qwen: licenses/Qwen3.5-0.8B-LICENSE (incluida en el repositorio)
