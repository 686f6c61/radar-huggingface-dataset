# Alex-CT/Qwen3.8-27B-t56gu-dv64k-GGUF

## Resumen

Qwen3.8-27B-t56gu-dv64k-GGUF es una cuantización GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario Alex-CT (AlexSkellington) desde un entorno de laboratorio doméstico. No se trata de un modelo entrenado desde cero, sino de una conversión a formato GGUF acompañada de un borrador MTP (multi-token prediction) con vocabulario reducido (dv64k) pensado para decodificación especulativa en llama.cpp. El modelo base tiene 27 656 242 176 parámetros reales (unos 27,66 mil millones) y capacidad de visión, que se habilita cargando el fichero proyector `mmproj-Q8_0.gguf`.

La relevancia de esta publicación es acotada: el autor la distribuye explícitamente para que sus conocidos puedan probarla, y requiere un fork no oficial de llama.cpp (`llama.cpp-pascal`) en lugar del runtime upstream. El build dv64k del borrador MTP necesita la versión `-lp45` o superior del runtime. Por tanto, no es una opción recomendable para producción sin validación previa del fork y de la compatibilidad del pipeline.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 16,6 GB repartidos entre el modelo principal (15 GB) y el proyector de visión (597 MB). No se han publicado datos de benchmarks, idiomas soportados ni detalles del dataset de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); conversión GGUF con borrador MTP para decodificación especulativa |
| Parametros totales | 27 656 242 176 (~27,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (fichero principal de 15 GB); proyector de visión en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero `mmproj-Q8_0.gguf` para visión |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de aproximadamente 27,66 mil millones de parámetros con capacidad multimodal de visión. Esta publicación no entrena el modelo: aplica una conversión a GGUF con cuantización (el fichero principal pesa 15 GB, coherente con una cuantización de pocos bits por parámetro para un modelo de ese tamaño) y añade un borrador MTP con vocabulario reducido a 64k tokens (dv64k) para decodificación especulativa.

La innovación técnica destacable es precisamente ese borrador MTP: en lugar de usar un modelo draft separado, se emplea un cabezal de predicción multi-token con vocabulario recortado para proponer tokens candidatos que el modelo principal verifica, acelerando la generación en llama.cpp. El proyector de visión en Q8_0 habilita la entrada de imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Capacidad de visión: procesa imágenes cargando el fichero `mmproj-Q8_0.gguf` junto al modelo principal.
- Decodificación especulativa mediante borrador MTP dv64k, que acelera la inferencia en el fork de llama.cpp compatible.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere uso a través de servidores compatibles con la API de llama.cpp.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Pruebas de decodificación especulativa: sirve para evaluar el rendimiento del borrador MTP dv64k frente a la generación estándar en el fork `llama.cpp-pascal`, midiendo la tasa de aceptación de tokens y el throughput resultante.
- Inferencia local con visión en hardware modesto: el tamaño de 15 GB del fichero principal permite cargar el modelo y el proyector de visión en GPUs de consumo con suficiente VRAM, útil para prototipos de descripción de imágenes o preguntas sobre capturas.
- Experimentación en laboratorio doméstico: adecuado para desarrolladores que quieran comparar el comportamiento de un Qwen3.8-27B cuantizado frente al modelo original en tareas conversacionales.
- Validación de compatibilidad de runtimes: permite comprobar si el fork de llama.cpp con optimizaciones para GPUs Pascal funciona correctamente con modelos multimodales y borradores MTP.
- Chat conversacional offline: al ser un GGUF ejecutable con llama.cpp, puede desplegarse en un equipo sin conexión para asistencia conversacional básica, siempre que se acepte la dependencia del fork.
- Evaluación de calidad de cuantización: útil para medir la degradación de calidad respecto al modelo base en tareas de texto y visión, comparando respuestas sobre un mismo conjunto de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa 15 GB, por lo que se necesitan al menos ~16 GB de VRAM para cargarlo completo en GPU, más ~0,6 GB adicionales si se usa el proyector de visión.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encaja en GPUs con 24 GB o más (RTX 3090, RTX 4090, A100 40 GB, H100). El fork está orientado a GPUs Pascal, lo que sugiere soporte para tarjetas más antiguas con suficiente memoria.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM (RTX 3090/4090) o mediante reparto entre GPU y CPU con llama.cpp.
- Opciones de despliegue: llama.cpp con el fork `AlexSkellington/llama.cpp-pascal` (runtime `-lp45` o superior para el build dv64k). No se garantiza compatibilidad con vLLM, TGI, Ollama u otros runtimes.
- Latencia y throughput: no disponible; la decodificación especulativa MTP está pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-t56gu-dv64k-GGUF (este) | ~27,66 B | no disponible | Si (mmproj Q8_0) | Apache-2.0 | GGUF | Requiere fork de llama.cpp |
| Qwen/Qwen3.8-27B (base) | ~27,66 B | no disponible | Si | Apache-2.0 | safetensors | Modelo original, sin cuantizar |
| Otras cuantizaciones GGUF del mismo base | ~27,66 B | no disponible | Si | Apache-2.0 | GGUF | Compatibles con llama.cpp upstream |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia de un fork no oficial de llama.cpp: el modelo no funciona con el runtime upstream estándar; requiere `AlexSkellington/llama.cpp-pascal` y la versión `-lp45` o superior para el borrador MTP.
- Publicación de laboratorio doméstico: el propio autor indica que la publica para que sus conocidos la prueben, sin garantías de soporte ni mantenimiento.
- Sin benchmarks publicados: no hay evidencia de calidad ni de degradación por cuantización respecto al modelo base.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificarla empíricamente.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos sobre mitigaciones en esta conversión.
- Sesgos: no documentados en la información disponible.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la dependencia de un fork no oficial introduce riesgos de mantenimiento y de cumplimiento si se despliega en producción.
- Visión condicionada: sin cargar `mmproj-Q8_0.gguf` el modelo no procesa imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alex-CT/Qwen3.8-27B-t56gu-dv64k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork de llama.cpp requerido: https://github.com/AlexSkellington/llama.cpp-pascal
