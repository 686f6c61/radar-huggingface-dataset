# Drednauts/rapidtt-qwen4-35b-a3b

## Resumen

`rapidtt-qwen4-35b-a3b` es una conversión de los pesos del modelo Qwen4-35B-A3B (familia Qwen, arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura del identificador) al formato propietario de RapidTT, un motor de inferencia destinado al acelerador Tenstorrent Blackhole. El repositorio pertenece al usuario Drednauts y se publica bajo licencia Apache 2.0, en coherencia con la licencia del modelo base.

El valor del artefacto es de infraestructura más que algorítmico: adapta pesos cuantizados y reordenados para que únicamente RapidTT pueda cargarlos sobre hardware Tenstorrent, lo que permite ejecutar un MoE grande en un acelerador no-GPU. Es relevante ahora porque amplía las opciones de despliegue open source fuera del ecosistema CUDA, aunque su uso real está condicionado al estado de la publicación.

Conviene señalar que la model card indica de forma explícita que la subida está en curso y que los pesos todavía no pueden utilizarse hasta que aparezca el fichero `qwen4-35b-a3b/files.json`. El tamaño del repositorio, 80,0 GB, resulta coherente con un artefacto en proceso de carga o con una conversión que conserva los pesos totales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (indicado por la nomenclatura A3B del modelo base; detalles internos no disponibles) |
| Parametros totales | 35B según el identificador `Qwen4-35B-A3B`; cifra oficial no disponible |
| Parametros activos | 3B según el identificador `Qwen4-35B-A3B`; cifra oficial no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica que los pesos están cuantizados y reorganizados, sin especificar el esquema) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de RapidTT (solo legible por el motor RapidTT); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, identificado en las etiquetas de Hugging Face como modelo base con relación `quantized`. La arquitectura del modelo base no se describe en la información disponible más allá de la pista que aporta el nombre: se trata de un modelo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. No hay datos sobre número de expertos, dimensión de las capas, mecanismos de atención ni si se empleó atención lineal o híbrida.

Tampoco se documentan los datos de entrenamiento (volumen de tokens, composición del dataset, fases de RLHF o DPO). La única intervención conocida sobre el modelo es la conversión realizada para RapidTT, que cuantiza y reordena los pesos originales para su ejecución en Tenstorrent Blackhole. El proceso de conversión en sí no se detalla: no se indica el esquema de cuantización, la granularidad, ni si se aplicó alguna optimización adicional orientada al acelerador. Las etiquetas `rapidtt`, `tenstorrent` y `blackhole` confirman el destino del artefacto.

## Capacidades

- Generación de texto y, presumiblemente, razonamiento general heredado del modelo base Qwen4-35B-A3B; no hay descripción explícita en la información disponible.
- Capacidad de ejecución de un modelo MoE de 35B en hardware Tenstorrent Blackhole mediante el motor RapidTT.
- Soporte de tool calling, function calling y agentes: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Estado operativo: los pesos no son utilizables en el momento de la consulta; la model card indica que la subida está en curso.

## Casos de uso

- Evaluación de hardware Tenstorrent en entornos de I+D: el artefacto permite probar un MoE de 35B sobre Blackhole con RapidTT y comparar latencia y throughput frente a despliegues en GPU.
- Investigación en alternativas a CUDA: útil para equipos que quieren validar flujos de inferencia no-NVIDIA sin tener que realizar la conversión de pesos por su cuenta.
- Exploración de formatos propietarios frente a GGUF o safetensors: permite analizar el coste de reordenación y cuantización que impone un motor cerrado al formato de pesos.
- Prototipado de asistentes de código sobre hardware de bajo consumo energético, siempre que la publicación se complete y el modelo base conserve las capacidades de generación de código de la familia Qwen.
- Benchmarking de cuantización: comparar el resultado de la conversión de RapidTT con el modelo base en float para medir la pérdida de calidad, una vez disponibles ambos artefactos.
- Despliegue en borde o entornos con restricciones de proveedor: interés limitado por la dependencia de un único motor y de un acelerador concreto, pero relevante para organizaciones con hardware Tenstorrent ya instalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole, requisito indicado por las etiquetas `tenstorrent` y `blackhole` y por la dependencia del motor RapidTT.
- Motor de inferencia: exclusivamente RapidTT; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos usan un formato propietario.
- VRAM o memoria: no disponible. El tamaño del repositorio es de 80,0 GB, cifra que incluye el artefacto completo y que debe tomarse como referencia de almacenamiento, no de memoria de inferencia.
- GPU consumer: no aplica; el formato no está pensado para GPUs NVIDIA o AMD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Drednauts/rapidtt-qwen4-35b-a3b | 35B totales / ~3B activos (según identificador) | no disponible | Propietario RapidTT | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos (según identificador) | no disponible | no disponible | Apache 2.0 | GPU o CPU con motores estándar |
| Otras conversiones para RapidTT | no disponible | no disponible | Propietario RapidTT | no disponible | Tenstorrent Blackhole |

No se dispone de información sobre conversiones equivalentes ni sobre benchmarks que permitan comparar el rendimiento de la versión RapidTT con el modelo base. La comparación más directa es con el propio Qwen/Qwen4-35B-A3B, del que este repositorio es una variante cuantizada y reorganizada; la diferencia práctica es la portabilidad: el base puede ejecutarse en motores estándar y esta versión no.

## Limitaciones y advertencias

- Los pesos no están disponibles todavía: la model card indica que la subida está en curso y que el fichero `qwen4-35b-a3b/files.json` se publica al final. El repositorio no puede cargarse en el momento de la consulta.
- Dependencia de un formato propietario: solo RapidTT puede leer los pesos; no hay conversión inversa documentada ni ruta a GGUF o safetensors.
- Dependencia de hardware Tenstorrent Blackhole: no ejecutable en GPU NVIDIA, AMD ni en CPU.
- Sin datos de cuantización: se desconoce la pérdida de calidad respecto al modelo base y no puede estimarse sin benchmarks.
- Sin información de contexto, idiomas ni capacidades del modelo base; cualquier uso en producción deberá validar estos extremos contra la model card de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; deben asumirse los del modelo base.
- Repositorio sin descargas ni likes y creado recientemente, sin historial de mantenimiento que respalde su estabilidad.
- Licencia Apache 2.0 heredada del modelo original; la model card indica que el artefacto se distribuye bajo la licencia del modelo base, por lo que las obligaciones de atribución y aviso deben respetarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Drednauts/rapidtt-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero de listado de pesos (pendiente de publicación): https://huggingface.co/Drednauts/rapidtt-qwen4-35b-a3b/blob/main/qwen4-35b-a3b/files.json
- Documentación de RapidTT y Tenstorrent Blackhole: no disponible en la información proporcionada.
