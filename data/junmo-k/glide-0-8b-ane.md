# junmo-k/glide-0.8b-ane

## Resumen

GLiDE-0.8B para ANERun es una conversión independiente del modelo de decisión GLiDE-0.8B de Fastino, empaquetada para ejecutarse de forma local sobre la Apple Neural Engine (ANE) mediante la herramienta ANERun. No es un modelo generativo de texto al uso: recibe un estado y un conjunto de preguntas con respuestas candidatas, y devuelve una decisión junto con las probabilidades asociadas a cada candidata. El paquete lo publica el desarrollador junmo-k como derivado del checkpoint original de Fastino.

El modelo base se apoya en componentes de Qwen3.5-0.8B, aunque el repositorio declara 254.279.680 parámetros reales en safetensors, por debajo de los 0.8B nominales del nombre. La conversión a FP16 está optimizada para el hardware Neural Engine de Apple, con objetivos cualificados muy concretos (M4 base y M5 Ultra), y no está pensada para GPU convencionales ni para servidores x86.

Su relevancia actual radica en que demuestra un flujo de despliegue de modelos de decisión en silicio de Apple con verificación de fidelidad frente al checkpoint original: todas las respuestas evaluadas coinciden con la referencia y las diferencias de probabilidad son del orden de 10⁻³ o menores. Es un caso práctico de inferencia en el dispositivo (on-device) para tareas de clasificación y elección entre opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque recurrente (derivada de Qwen3.5-0.8B), empaquetada para Apple Neural Engine |
| Parametros totales | 254.279.680 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluacion incluye entradas de hasta 3.105 tokens) |
| Tipos de cuantizacion | FP16 (paquete de origen); no se documentan otras |
| Idiomas soportados | no disponible (la evaluacion cubre ingles y coreano) |
| Licencia | fastino-community (otros terminos), con componentes Qwen3.5-0.8B en Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete es una conversión FP16 del checkpoint fastino/GLiDE-0.8B, que a su vez se construye sobre componentes de Qwen3.5-0.8B. La model card describe un "bloque recurrente" que, en la conversión, se resuelve mediante complementos de Schur, y señala que la conversión escala los operandos de las matrices por potencias de dos porque la Neural Engine descarta a cero los productos por debajo del rango normal de FP16. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable no está en el entrenamiento sino en el despliegue: ANERun compila los grafos fuente para el dispositivo, verifica la colocación en la ANE y prepara el modelo. La fidelidad de la conversión se midió contra el checkpoint original ejecutado en FP32 sobre CPU, con 52 entradas (44 cortas y 8 largas de 622 a 3.105 tokens); todas las respuestas seleccionaron la misma opción que el original.

## Capacidades

- Modelo de decisión: recibe un estado y preguntas con respuestas candidatas y devuelve la opción elegida junto con probabilidades por candidata.
- Soporta preguntas de elección múltiple y de tipo sí/no.
- Procesa entradas cortas y también entradas largas (hasta al menos 3.105 tokens en la evaluación).
- Funciona con entradas en inglés y coreano según el conjunto de prueba descrito.
- Ejecución local en el dispositivo sobre Apple Neural Engine, sin dependencia de servidores.
- No se documentan capacidades de generación libre de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de intención en asistentes locales: dado un estado de conversación y un conjunto de intenciones candidatas, el modelo devuelve la más probable, ejecutándose en el propio Mac sin enviar datos a la nube.
- Enrutado de consultas en pipelines on-device: usar las probabilidades por candidata para decidir a qué módulo o herramienta derivar una petición dentro de una aplicación de escritorio.
- Filtrado y moderación local: plantear preguntas de tipo sí/no sobre contenido y usar el umbral de probabilidad para aceptar o descartar, aprovechando la baja latencia (unos 99-119 ms en entradas cortas).
- Respuestas de elección en aplicaciones de accesibilidad: seleccionar entre opciones predefinidas con contexto largo (por ejemplo, documentos de hasta 3.000 tokens) en un Mac mini M4.
- Evaluación de decisiones en herramientas de análisis: comparar la opción elegida y su probabilidad frente a un modelo de referencia para auditar el comportamiento de un sistema.
- Prototipado de modelos de decisión en silicio Apple: validar la fidelidad de una conversión FP16 frente al checkpoint original antes de integrarla en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a las evaluaciones del checkpoint original para el rendimiento en tarea. Sí se publican métricas de fidelidad de la conversión y de latencia:

| Metrica | Valor |
|---|---|
| Coincidencia de respuesta con el original | 52/52 entradas |
| Diferencia maxima de probabilidad, 44 entradas cortas (mediana / p90 / max) | 0,00055 / 0,0023 / 0,0053 |
| Diferencia maxima de probabilidad, 8 entradas largas (mediana / p90 / max) | 0,0010 / 0,0030 / 0,0030 |
| Latencia entradas cortas, M4 Mac mini (servidor caliente, mediana) | 119 ms |
| Latencia entradas cortas, M5 Ultra Mac Studio (mediana) | 99 ms |
| Latencia entradas largas, M4 / M5 Ultra | 1,41 s / 1,13 s |
| Tiempo de instalacion en M4 (fuente ya en disco) | 331 s |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en la Neural Engine, no en GPU con memoria dedicada.
- Hardware soportado: únicamente arquitecturas ANE `h16g` (M4 base) y `h17d` (M5 Ultra). No están soportados M4 Pro, M4 Max, M5, M5 Pro, M5 Max ni M1 a M3.
- Cabe en equipos de consumo: sí, en un Mac mini M4 base, que es uno de los objetivos cualificados.
- Software: ANERun 0.3.4 o superior, macOS 27.0.1, Xcode 27 y Metal Toolchain.
- Espacio en disco: la instalación descarga unos 1,51 GB, más espacio adicional para activos derivados y caché nativa.
- Despliegue: `anerun models install --model glide-0.8b` y `anerun serve --model glide-0.8b`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| junmo-k/glide-0.8b-ane | 254.279.680 | no disponible | ANE (M4 base, M5 Ultra) | fastino-community | Hugging Face |
| fastino/GLiDE-0.8B (original) | no disponible | no disponible | CPU/GPU (FP32 en la comparacion) | fastino-community | Hugging Face |
| Qwen3.5-0.8B (componente base) | no disponible | no disponible | GPU/CPU | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de tarea para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad de hardware muy restringida: solo M4 base y M5 Ultra; el resto de chips Apple no están soportados todavía.
- No es un modelo generativo general: su función es devolver decisiones y probabilidades sobre respuestas candidatas, no texto libre.
- Idiomas: solo se documenta evaluación en inglés y coreano; el resto no está disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un modelo de decisión, el riesgo se traslada a elecciones erróneas entre candidatas.
- Licencia fastino-community: exige atribución en uso comercial y un acuerdo separado con Fastino para uso comercial en producción por encima del umbral de ingresos anuales especificado en la licencia.
- Los componentes Qwen3.5-0.8B subyacentes conservan Apache 2.0, lo que conviene verificar al redistribuir.
- La fidelidad medida se limita a 52 entradas de prueba; no garantiza comportamiento idéntico en dominios no cubiertos.
- Requiere toolchain específica (Xcode 27, Metal Toolchain, macOS 27.0.1), lo que complica la reproducibilidad en entornos no Apple.

## Enlaces

- Repositorio del paquete: https://huggingface.co/junmo-k/glide-0.8b-ane
- Modelo base original: https://huggingface.co/fastino/GLiDE-0.8B
- Checkpoint original fijado: https://huggingface.co/fastino/GLiDE-0.8B/tree/34f575d63c5c8fdc608e59cd8bcc649064904835
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
