# jakemoshel/opendecider-nano-mlx-8bit

## Resumen

OpenDecider Nano MLX 8-bit es una conversión cuantizada del modelo OpenDecider Nano (`manjunathshiva/opendecider-nano`), un encoder basado en ModernBERT de 148,1 millones de parámetros diseñado específicamente para tareas de decisión: elegir entre un conjunto de opciones suministradas en lugar de generar texto libre. La conversión la ha realizado el usuario jakemoshel para el proyecto OpenSkyDrive, y transforma las capas lineales del encoder a pesos afines MLX de 8 bits en grupos de 64, manteniendo intactos los embeddings, el tokenizador y la cabeza de decisión del modelo original.

El modelo está pensado para ejecutarse localmente en Apple Silicon mediante la librería MLX, y su relevancia radica en que permite desplegar un clasificador de decisiones con latencia muy baja (mediana de 21,1 ms en un Mac M4, frente a 33,6 ms en FP32) sin salir del ecosistema de Apple. Es una pieza pequeña y especializada, no un modelo generativo generalista: su utilidad depende de integrarlo con el runner de OpenSkyDrive y de respetar el layout de tensores personalizado que exige el script `scripts/nano_mlx.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 148.145.152 (~148,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit en grupos de 64 (solo capas lineales del encoder) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 148,1 millones de parámetros. ModernBERT es una familia de encoders transformer modernizados que incorpora atención con rotación posicional (RoPE), alternancia entre atención local y global y capas de normalización actualizadas; el modelo original está orientado a clasificación y decisión sobre entradas de texto. La conversión MLX 8-bit sustituye únicamente las capas lineales del encoder por pesos cuantizados en grupos de 64, mientras que los embeddings, el tokenizador y la cabeza de decisión conservan los valores originales del modelo de `manjunathshiva`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió ajuste con RLHF o DPO. La model card de la conversión tampoco documenta innovaciones de decodificación o atención: el único cambio técnico respecto al original es la cuantización affine MLX 8-bit, que reduce el tamaño del repositorio a 0,5 GB. La validación reportada por el autor consiste en 24 pruebas HTTP sintéticas con elecciones de aplicación repetidas, donde las decisiones coincidieron con FP32 y la máxima variación absoluta de probabilidad fue de 0,0047.

## Capacidades

- Selección entre opciones suministradas: el modelo está entrenado para escoger una opción de un conjunto dado, no para generar texto libre.
- Clasificación de decisiones sobre entradas de texto en un pipeline de encoder.
- Ejecución local en Apple Silicon mediante MLX, con pesos de 8 bits.
- Integración con el runner de OpenSkyDrive para flujos de decisión en aplicaciones.
- Latencia baja: mediana de 21,1 ms en un Mac M4 (sin contar el arranque).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, visión, audio ni capacidades multilingües documentadas.

## Casos de uso

- Enrutado de peticiones HTTP en un servidor local: el modelo recibe la petición y el conjunto de opciones (por ejemplo, aplicaciones destino) y devuelve la elección; los 21,1 ms de mediana lo hacen viable para decidir en línea sin cuello de botella.
- Asistente de escritorio en macOS que decide a qué aplicación o acción derivar una instrucción del usuario, aprovechando la ejecución nativa en Apple Silicon sin GPU dedicada.
- Clasificación de intenciones en un bot local: dado un mensaje y una lista cerrada de intenciones, el modelo selecciona la más probable para activar el flujo correspondiente.
- Filtrado y priorización de notificaciones o correos: el modelo elige entre etiquetas predefinidas (urgente, normal, descartar) con coste computacional mínimo en un portátil M4.
- Automatización de decisiones en scripts de OpenSkyDrive: selección de la siguiente acción en un flujo de trabajo con opciones acotadas, integrada mediante `scripts/nano_mlx.py`.
- Prototipado de sistemas de decisión en local: sustituir un clasificador basado en API por uno de 0,5 GB ejecutado en el propio equipo, útil para pruebas de concepto con datos sensibles que no deben salir de la máquina.
- Validación de umbrales de decisión: el autor recomienda probar los propios prompts y umbrales antes de confiar en la salida, por lo que el modelo sirve para calibrar reglas de decisión en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la comparación de la conversión 8-bit frente a FP32 en 24 pruebas HTTP sintéticas en un Mac M4: coincidencia de decisiones, latencia mediana de 21,1 ms frente a 33,6 ms y variación máxima absoluta de probabilidad de 0,0047.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,5 GB en pesos MLX 8-bit; en memoria unificada de Apple Silicon se recomienda reservar al menos 1-2 GB para el modelo y el runtime.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con librería MLX; el autor validó en un Mac M4.
- GPU consumer NVIDIA/AMD: no es el objetivo de esta conversión; el formato MLX no se ejecuta en CUDA sin reconversión.
- Opciones de despliegue: librería MLX con el runner de OpenSkyDrive y el script `scripts/nano_mlx.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 21,1 ms por decisión en un Mac M4 (excluyendo el arranque); no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jakemoshel/opendecider-nano-mlx-8bit | 148,1 M | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (2 descargas) |
| manjunathshiva/opendecider-nano | 148,1 M | no disponible | pesos originales | no disponible | Hugging Face (modelo base) |
| Encoders ModernBERT estándar (p. ej. modernbert-base) | ~149 M | no disponible en esta ficha | safetensors | Apache 2.0 (según versión) | Hugging Face |

La comparación directa con otros modelos de decisión no está disponible en la información proporcionada. Frente al modelo base, la conversión MLX 8-bit reduce el tamaño a 0,5 GB y la latencia en Apple Silicon, a cambio de exigir un layout de tensores personalizado y el runtime MLX.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un modelo base sin documentación de datos de entrenamiento, no se puede evaluar su comportamiento en dominios sensibles.
- Riesgo de alucinación: el modelo no genera texto, pero puede seleccionar opciones incorrectas; el autor recomienda validar los propios prompts y umbrales antes de confiar en las decisiones.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; conviene revisar la licencia del modelo base `manjunathshiva/opendecider-nano`, que no se especifica en la ficha.
- Dependencia de runtime: el layout de tensores personalizado obliga a usar `scripts/nano_mlx.py` y el runner de OpenSkyDrive; no es un modelo portable a otros frameworks sin reconversión.
- Validación limitada: las métricas provienen de 24 pruebas sintéticas en un único equipo (Mac M4) y excluyen el tiempo de arranque, por lo que no garantizan el rendimiento en producción con cargas reales.
- Popularidad mínima: 2 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jakemoshel/opendecider-nano-mlx-8bit
- Modelo base: https://huggingface.co/manjunathshiva/opendecider-nano
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/manjunathshiva/opendecider-nano/tree/1e1f0a7322e446c5ae9bbe840df11680f18a752a
- Documentación del runner OpenSkyDrive para MLX local: https://github.com/jakemoshel/opensky/blob/main/docs/local-mlx.md
