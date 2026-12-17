# mradermacher/Qwen4-35B-A3B-Korean-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Korean-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo base `ZETIC-ai/Qwen4-35B-A3B-Korean`, publicado por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización de pesos pensada para su ejecución en entornos con recursos limitados mediante motores compatibles con GGUF (llama.cpp, Ollama, entre otros).

El nombre del modelo sugiere una variante de la familia Qwen con arquitectura MoE (indicada por el sufijo `A3B`, típico de modelos con aproximadamente 3.000 millones de parámetros activos) y especialización en coreano. Sin embargo, la información disponible no incluye la model card del modelo original, por lo que no se pueden confirmar detalles de arquitectura, entrenamiento ni licencia.

La relevancia de este repositorio radica en que ofrece múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de x-f16 e IQ4_XS) para un mismo modelo, permitiendo ajustar el equilibrio entre calidad y consumo de memoria. El repositorio tiene 1,5 GB de tamaño total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE de la familia Qwen) |
| Parametros totales | No disponible (el nombre sugiere 35B, sin verificar) |
| Parametros activos | No disponible (el nombre sugiere ~3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible (el nombre sugiere coreano) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. El nombre `Qwen4-35B-A3B` apunta a un transformer con mezcla de expertos (MoE) de la familia Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, pero estos datos no están confirmados en la información proporcionada. El sufijo `Korean` sugiere un ajuste o especialización para el idioma coreano.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio únicamente documenta metadatos de la cuantización (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) y la lista de cuantizaciones generadas.

## Capacidades

- Generación de texto en coreano (según el nombre del modelo; no confirmado en la información disponible).
- Capacidades de razonamiento, código y matemáticas: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue local en equipos con GPU de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, aunque el tamaño real de los pesos no está confirmado.
- Procesamiento de texto en coreano en entornos sin conexión: el modelo puede emplearse para tareas de generación y resumen en coreano en infraestructura local, siempre que se valide su calidad con pruebas propias.
- Integración en pipelines de inferencia con llama.cpp: el formato GGUF es directamente compatible con servidores ligeros y permite servir el modelo mediante una API HTTP.
- Evaluación comparativa de cuantizaciones: el repositorio incluye doce variantes de cuantización, lo que facilita medir el impacto de la compresión en la calidad de salida para un mismo modelo.
- Prototipado de asistentes conversacionales en coreano: útil para experimentar con conversaciones multi-turno antes de pasar a un despliegue en producción con un modelo verificado.
- Investigación sobre eficiencia de modelos MoE cuantizados: permite estudiar el comportamiento de un MoE de gran tamaño con parámetros activos reducidos en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (1,5 GB) no refleja el tamaño de los pesos del modelo, ya que el recuento de parámetros no está verificado y el repositorio puede contener solo parte de las cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real de los pesos, que no se ha podido verificar.
- Opciones de despliegue: llama.cpp, Ollama y cualquier motor compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial. Es imprescindible consultar la licencia del modelo original `ZETIC-ai/Qwen4-35B-A3B-Korean` antes de cualquier uso en producción.
- El recuento de parámetros no está verificado; el nombre del modelo no debe tomarse como dato fiable de tamaño.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- Al tratarse de cuantizaciones de baja precisión (Q2_K, Q3_K), es esperable una degradación de la calidad respecto al modelo original, aunque no se han publicado mediciones.
- El repositorio no registra descargas ni likes, lo que impide valorar su adopción o validación por parte de la comunidad.
- No se dispone de la model card del modelo original, por lo que no se pueden verificar detalles de entrenamiento, alineación ni idiomas soportados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Korean-GGUF
- Modelo original: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
