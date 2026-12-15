# CK0607/sob-checkpoints-r21

## Resumen

`sob-checkpoints-r21` es un repositorio de checkpoints experimentales publicados por el usuario CK0607 en Hugging Face. Contiene seis exportaciones distintas de un modelo de la familia Qwen3.5, con nombres que sugieren variantes de 9.000 millones de parametros (sufijo `9b`) afinadas con GRPO (Group Relative Policy Optimization) y con modos de razonamiento verificados (`verified-think`), en pasos de entrenamiento 100, 200 y 300. El autor indica explicitamente que se trata de checkpoints de investigacion y que no ha evaluado su rendimiento ni su idoneidad para produccion.

El repositorio no incluye informacion sobre arquitectura interna, longitud de contexto, licencia, idiomas soportados ni pipeline de inferencia. El unico dato tecnico aportado por el autor es la lista de archivos `model.safetensors` por carpeta y un fichero `SHA256SUMS` con los digests SHA-256 de cada peso. El tamano total del repositorio es de 102,2 GB, coherente con seis exportaciones de un modelo de ~9B en precision completa o mixta.

Su relevancia es limitada pero concreta: sirve como material de investigacion para estudiar el efecto del entrenamiento con GRPO y de los pasos intermedios de verificacion de razonamiento sobre un modelo base Qwen3.5, y como ejemplo de practica de publicacion de checkpoints intermedios con integridad verificable mediante SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica que son checkpoints de un modelo Qwen3.5) |
| Parametros totales | 9B segun la nomenclatura de las carpetas (`9b`); no confirmado en la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (una variante usa sufijo `fp8` en el nombre) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los nombres de las carpetas indican que el modelo base pertenece a la familia Qwen3.5 y que las variantes derivan de procesos de entrenamiento con GRPO, un algoritmo de optimizacion de politica para modelos de lenguaje que suele emplearse en ajuste por refuerzo con recompensas verificables. Dos de las exportaciones llevan el sufijo `verified-think`, lo que sugiere un modo de razonamiento con verificacion, con checkpoints intermedios en los pasos 100, 200 y 300, ademas de un checkpoint final sin numero de paso.

El repositorio incluye una variante con sufijo `grpo-merged-text-fp8`, que apunta a un modelo fusionado (merged) tras el ajuste y exportado en precision FP8 para la parte de texto. El resto de variantes son modelos fusionados en formato safetensors estandar. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: al derivar de un modelo de la familia Qwen3.5, se espera capacidad de generacion de texto, aunque el autor no documenta ninguna capacidad concreta.
- Razonamiento: las variantes `verified-think` sugieren soporte de un modo de razonamiento con verificacion, posiblemente con etiquetas think, pero no se describe su funcionamiento ni su activacion.
- Ajuste por refuerzo: las variantes `grpo` indican entrenamiento con GRPO, orientado a tareas con recompensa verificable (por ejemplo, matematicas o codigo), sin que se documenten resultados.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible; el sufijo `text` en `grpo-merged-text-fp8` sugiere que esa exportacion cubre solo la parte de texto, pero no se detalla.

## Casos de uso

- Investigacion sobre GRPO: comparar el checkpoint base con las variantes `grpo-merged` y `grpo-merged-text-fp8` para medir el efecto del ajuste por refuerzo sobre el modelo Qwen3.5 de 9B, usando el mismo conjunto de evaluacion para todas las variantes.
- Estudio de la verificacion de razonamiento: analizar la evolucion de las variantes `verified-think` en los pasos 100, 200 y 300 para caracterizar como cambia el comportamiento de razonamiento con el numero de pasos de entrenamiento.
- Reproducibilidad y auditoria de pesos: el fichero `SHA256SUMS` permite verificar la integridad de cada `model.safetensors` tras la descarga, lo que resulta util en entornos de investigacion con requisitos de trazabilidad.
- Experimentos de cuantizacion: partir de las exportaciones en safetensors y generar versiones cuantizadas (por ejemplo, 4 u 8 bits) para medir la degradacion respecto a la variante FP8, dado que el autor no publica cuantizaciones listas para usar.
- Evaluacion comparativa de checkpoints intermedios: seleccionar el checkpoint de paso 100, 200 o 300 como punto de partida para experimentos de ajuste adicional, aprovechando que el repositorio expone varios estados del entrenamiento.
- Docencia y formacion: usar el repositorio como ejemplo practico de publicacion de checkpoints experimentales con verificacion de integridad, y para ilustrar la diferencia entre modelos fusionados y exportaciones en precision reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento y la idoneidad para produccion no han sido evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa basada en el tamano declarado (9B), un modelo de 9.000 millones de parametros en FP16 requiere del orden de 18 GB solo para pesos, mas memoria para el contexto y el estado de la cache KV; en FP8, aproximadamente 9 GB para pesos; en cuantizacion de 4 bits, en torno a 5-6 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que las variantes FP16 requieran GPU con 24 GB o mas (por ejemplo, RTX 4090, A100 o H100), y las variantes FP8 o cuantizadas pudieran ejecutarse en GPU de 12-16 GB, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente si en cuantizacion de 4 bits o en la variante FP8, segun las estimaciones anteriores; no confirmado.
- Opciones de despliegue: no disponible. El formato safetensors es compatible con frameworks como vLLM, TGI o transformers, pero el autor no documenta ninguno. No se incluyen pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El autor no identifica el modelo base exacto de Qwen3.5 ni publica metricas que permitan comparar con alternativas de la misma categoria. Como referencia estructural, los modelos de ~9B de la familia Qwen comparten tamano con otros modelos abiertos de rango similar, pero sin datos de rendimiento de este repositorio la comparacion no es posible.

## Limitaciones y advertencias

- Checkpoints de investigacion: el autor declara explicitamente que no ha evaluado el rendimiento ni la idoneidad para produccion; no deben usarse en sistemas productivos sin evaluacion previa.
- Ausencia de licencia: no se indica licencia en la model card ni en los metadatos, lo que impide determinar las condiciones de uso comercial o de redistribucion.
- Ausencia de documentacion tecnica: no se especifican arquitectura, contexto, idiomas, datos de entrenamiento ni proceso de ajuste, lo que dificulta la reproducibilidad.
- Riesgo de alucinacion: no evaluado; al tratarse de variantes afinadas con GRPO y modos de razonamiento, el comportamiento en dominios abiertos es desconocido.
- Sesgos: no documentados.
- Seleccion de checkpoint: el repositorio contiene seis exportaciones distintas y no indica cual es la recomendada; el usuario debe elegir la carpeta y usarla como ruta del modelo tras la descarga.
- Integridad de pesos: se recomienda verificar los archivos con `SHA256SUMS` antes de cargarlos, dado el tamano del repositorio (102,2 GB) y la presencia de multiples exportaciones.
- Compatibilidad de inferencia: no se documenta el pipeline ni el tokenizador; es necesario comprobar que la configuracion incluida en cada carpeta es compatible con el framework de despliegue elegido.

## Enlaces

- Hugging Face: https://huggingface.co/CK0607/sob-checkpoints-r21
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
