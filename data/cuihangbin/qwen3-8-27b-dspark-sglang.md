# cuihangbin/Qwen3.8-27B-DSpark-SGLang

## Resumen

Qwen3.8-27B-DSpark-SGLang es un modelo borrador (draft model) de decodificación especulativa diseñado para emparejarse con el modelo objetivo Qwen/Qwen3.8-27B. Lo publica el usuario cuihangbin en Hugging Face bajo licencia Apache 2.0. No es un modelo generativo autónomo: su función es proponer secuencias de tokens candidatas que el modelo objetivo verifica, acelerando la inferencia sin alterar la distribución de salida del modelo grande.

El artefacto contiene 1.857.358.337 parámetros en formato safetensors (unos 3,7 GB en BF16), con una arquitectura de borrador de 5 capas y dimensión oculta de 5120, y una longitud de bloque de borrador de 16 tokens. Se exporta con el formato `DSparkDraftModel` para SGLang y se entrenó con la herramienta SpecForge durante 5500 pasos con secuencias de hasta 8192 tokens.

Su relevancia es práctica: la decodificación especulativa es una de las técnicas más extendidas para reducir la latencia de generación en modelos grandes, y este borrador está calibrado específicamente para Qwen3.8-27B. La información pública es limitada (21 descargas, sin likes) y el propio autor indica que la validación cubre solo la exportación del modelo, no el rendimiento extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSparkDraftModel (modelo borrador de decodificacion especulativa), 5 capas, hidden 5120 |
| Parametros totales | 1.857.358.337 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de hasta 8192 tokens) |
| Tipos de cuantizacion | BF16 en la exportacion; no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa, no un transformer generativo completo. Consta de 5 capas con dimensión oculta de 5120 y consume los estados ocultos del modelo objetivo en las capas 5, 19, 33, 47 y 61 de Qwen3.8-27B. Genera bloques de 16 tokens candidatos que el modelo objetivo valida en paralelo. La exportación usa el formato `DSparkDraftModel` integrado en SGLang (commit de referencia `c19e9c7d19a873498c4fee1d789596c1a2b6e6f0`).

El entrenamiento se realizó con SpecForge (commit `01ee4bd792fc03f449949442eea1172c21eb3ab6`): 5500 pasos, longitud máxima de secuencia 8192, learning rate 0.0006 y warmup del 4%. En el último paso el loss total fue 0.5930 (media de los últimos 100 pasos: 0.5861), la tasa de acierto del primer token del borrador frente a la etiqueta de entrenamiento fue del 80,36% (80,06% de media) y la coincidencia con el token preferido del profesor del 83,77% (84,63% de media). La longitud media de acierto consecutivo desde el inicio del bloque fue de 7,59 tokens (7,06 de media). El autor advierte que estas cifras provienen de los logs de entrenamiento y que la tasa de aceptación en validación independiente, el speedup extremo a extremo y el throughput real quedan pendientes de medición.

## Capacidades

- Propuesta de tokens candidatos para decodificación especulativa sobre Qwen3.8-27B.
- Generación de bloques de 16 tokens por ronda de verificación.
- Consumo de estados ocultos intermedios del modelo objetivo (capas 5, 19, 33, 47 y 61) para condicionar las propuestas.
- Integración con SGLang mediante el algoritmo `DSPARK`.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento por sí mismo: esas capacidades residen en el modelo objetivo.
- No es utilizable como modelo independiente de generación de texto.

## Casos de uso

- Aceleración de inferencia en producción con Qwen3.8-27B: desplegar el borrador junto al modelo objetivo en SGLang para reducir la latencia por token en cargas de generación interactiva, aprovechando que el borrador propone 16 tokens por ronda.
- Servicio de chat de baja latencia: al reducir el número de pasos de decodificación del modelo grande, mejora el tiempo hasta el primer token completo y la fluidez en conversaciones multi-turno.
- Generación de código en asistentes IDE: la decodificación especulativa mantiene la distribución del modelo objetivo, por lo que la calidad del código generado no se degrada mientras se reduce la latencia percibida.
- Procesamiento por lotes de documentos largos: con el modelo objetivo manejando contextos largos, el borrador acelera la fase de decodificación de resúmenes y extracciones sobre textos extensos.
- Despliegue en infraestructura con GPUs de gama alta: al ser un borrador de 1,86 mil millones de parámetros, el coste adicional de VRAM y cómputo es moderado frente al modelo de 27B, lo que permite acelerar sin duplicar la huella del modelo principal.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para medir tasas de aceptación y speedup en pipelines SGLang frente a otros borradores o a decodificación estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de inferencia (throughput, latencia, tasa de aceptación en validación) en la información disponible. El autor solo reporta métricas de entrenamiento:

| Metrica (entrenamiento) | Ultimo paso | Media ultimos 100 pasos |
|---|---:|---:|
| Loss total | 0.5930 | 0.5861 |
| Acierto del primer token del borrador vs. etiqueta | 80,36% | 80,06% |
| Coincidencia con token preferido del profesor | 83,77% | 84,63% |
| Acierto consecutivo desde inicio de bloque | 7,59 tokens | 7,06 tokens |

## Requisitos de hardware

- VRAM adicional para el borrador: aproximadamente 3,7 GB en BF16, sumados a la VRAM del modelo objetivo Qwen3.8-27B.
- GPU recomendadas: A100 80 GB o H100 para el conjunto objetivo + borrador; el borrador por sí solo cabe en GPUs consumer de 8 GB o más, pero el modelo de 27B condiciona el requisito global.
- Cabe en GPU consumer solo si el modelo objetivo se cuantiza o se reparte; el borrador en BF16 no es el cuello de botella.
- Despliegue: SGLang con `--speculative-algorithm DSPARK` y `--speculative-draft-model-path`; requiere una build de SGLang con soporte DSpark (referencia `c19e9c7d19a873498c4fee1d789596c1a2b6e6f0`).
- Latencia y throughput: no disponibles; el autor no ha medido el speedup extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DSpark-SGLang | 1,86 B (borrador) | no disponible | Borrador especulativo para Qwen3.8-27B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27 B (objetivo) | no disponible | Modelo generativo objetivo | no disponible en la informacion | Hugging Face |
| Borradores EAGLE / Medusa genericos | variable | no disponible | Decodificacion especulativa generica | variable | variable |

No se dispone de datos de rendimiento comparado con otros borradores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar Qwen3.8-27B y su tokenizer; por sí solo no genera respuestas válidas.
- El autor solo ha validado la exportación del modelo, no el rendimiento en producción; la tasa de aceptación real depende de la longitud de propuesta, los parámetros de muestreo y la distribución de peticiones.
- Las métricas de entrenamiento no equivalen a speedup: la aceleración efectiva puede variar según la carga.
- Requiere una versión de SGLang con soporte DSpark; no funciona con vLLM, llama.cpp u Ollama de forma directa.
- Idiomas soportados no documentados; la cobertura lingüística depende del modelo objetivo.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, no mitigados por el borrador.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Qwen3.8-27B antes de desplegar.
- Repositorio con muy poca tracción (21 descargas, 0 likes) y sin mantenimiento documentado; tratar como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/cuihangbin/Qwen3.8-27B-DSpark-SGLang
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- SpecForge (herramienta de entrenamiento): https://github.com/sgl-project/SpecForge
- SGLang: https://github.com/sgl-project/sglang
