# balllvin/LFM3-1.7B-Abliterated-NVFP4-MLX

## Resumen

LFM3-1.7B-Abliterated-NVFP4-MLX es una cuantizacion en 4 bits (formato NVFP4) y convertida a MLX del modelo LFM3-1.7B-Abliterated-NVFP4, una variante "abliterated" (con las direcciones de rechazo suprimidas en los pesos) del modelo LFM3 de 1.700 millones de parametros de Liquid AI. El autor de la publicacion es el usuario balllvin, y el artefacto esta pensado para ejecutarse en Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo original: eliminacion de comportamientos de rechazo, cuantizacion NVFP4 de 4 bits y conversion al formato nativo de MLX. El repositorio ocupa 1,8 GB, lo que permite ejecutar un modelo de 1,7B en memoria unificada de equipos Mac sin cuantizacion adicional.

Se distribuye como modelo restringido (gated) en Hugging Face, lo que exige aceptar las condiciones de acceso antes de la descarga. La licencia declarada es lfm1.0, por lo que cualquier uso comercial o redistribucion debe revisarse contra los terminos originales de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (etiqueta `lfm3`, `custom_code`; libreria `mlx`) |
| Parametros totales | 1,7B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits NVFP4 (cuantizacion unica publicada en este repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | lfm1.0 (etiqueta `license:other`) |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna mas alla de las etiquetas de la ficha: el modelo pertenece a la familia `lfm3` y requiere `custom_code`, lo que sugiere una implementacion de atencion o bloques no estandar que debe cargarse con codigo personalizado en MLX. El modelo base es `balllvin/LFM3-1.7B-Abliterated-NVFP4`, a su vez derivado de un modelo de Liquid AI.

El proceso de entrenamiento del modelo original no se detalla en la informacion proporcionada: no consta el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. La variante "abliterated" implica una modificacion post-entrenamiento de los pesos para reducir la tendencia al rechazo, pero no se documenta la metodologia concreta (direcciones de activacion, capas intervenidas, magnitud del ajuste). La cuantizacion NVFP4 se aplica posteriormente y la conversion a MLX es el ultimo paso del pipeline.

## Capacidades

- Generacion de texto en ingles con formato conversacional (`conversational` en los tags).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo LFM3 de 1,7B, aunque no se documentan resultados que las cuantifiquen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no; el modelo declara unicamente ingles.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Comportamiento "abliterated": se ha suprimido la tendencia a rechazar peticiones, lo que amplia el rango de respuestas generadas a costa de controles de seguridad reducidos.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el formato MLX y la cuantizacion NVFP4 permiten cargar el modelo en memoria unificada de equipos con 8-16 GB de RAM, sin necesidad de GPU dedicada, para prototipado de asistentes conversacionales en ingles.
- Generacion de texto en aplicaciones de escritorio: el peso del repo (1,8 GB) y el bajo requisito de memoria lo hacen adecuado para integrarse en apps nativas de macOS que necesiten un generador de texto offline por privacidad.
- Experimentacion en investigacion sobre seguridad y alineamiento: al tratarse de una variante abliterated, resulta util para estudiar como la supresion de direcciones de rechazo afecta a la calidad y a los sesgos de las respuestas en modelos pequenos.
- Evaluacion de cuantizacion: sirve como caso de comparacion entre pesos en precision original, NVFP4 y formatos MLX para medir la degradacion de perplejidad en modelos de 1,7B.
- Generacion de codigo asistida en el editor: con 1,7B de parametros y ejecucion local via MLX, puede usarse para autocompletado de codigo en ingles y lenguajes de programacion en entornos sin conexion.
- Chatbots de bajo coste en ingreso: al soportar el pipeline `text-generation` en formato conversacional, puede desplegarse como backend de un asistente en ingles con requisitos de hardware minimos.
- Filtrado y clasificacion de texto: tareas de etiquetado o resumen breve en ingles donde la ejecucion local y la licencia restringida no impidan el uso interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM memoria unificada estimada: en torno a 2-3 GB para pesos en NVFP4 (repo de 1,8 GB) mas el overhead de MLX y la cache KV; el contexto real depende de la longitud de secuencia, que no se documenta.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta orientado a Apple Silicon (serie M1/M2/M3/M4).
- Equipos consumer: cabe en Mac con 8 GB de memoria unificada en el limite; se recomienda 16 GB para margen con contexto largo.
- Opciones de despliegue: MLX (libreria declarada); no se han publicado conversiones GGUF, Ollama ni vLLM para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el ID del repositorio incluye la etiqueta NVFP4, formato nativo de cuantizacion de 4 bits, pero no se especifica si los pesos estan empaquetados o reescalados para MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/LFM3-1.7B-Abliterated-NVFP4-MLX | 1,7B | No disponible | lfm1.0 | MLX safetensors | Gated en Hugging Face |
| balllvin/LFM3-1.7B-Abliterated-NVFP4 | 1,7B | No disponible | lfm1.0 (heredada) | NVFP4 (formato base) | No disponible |
| Modelo LFM3 original de Liquid AI | 1,7B (familia) | No disponible | lfm1.0 | No disponible en esta busqueda | No disponible |
| Otras variantes abliterated de modelos 1-2B | No disponible | No disponible | Variable | No disponible | No disponible |

La comparativa concreta con alternativas de la misma categoria no puede completarse con la informacion disponible; no se han encontrado datos de benchmarks ni de otros modelos comparables en la busqueda.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de direcciones de rechazo reduce los controles de seguridad inherentes al modelo base y puede producir respuestas inapropiadas o daninas en produccion. Requiere filtros externos.
- Solo ingles: cualquier uso en otros idiomas degradara la calidad de forma no medida.
- Riesgo de alucinacion: como modelo de 1,7B parametrico, la generacion de hechos es propensa a errores; no se documenta ninguna mitigacion (RAG, grounding).
- Calidad tras cuantizacion NVFP4: no se han publicado metricas de perplejidad ni evaluaciones que comparen con la version sin cuantizar.
- Licencia lfm1.0 con etiqueta `license:other`: deben revisarse los terminos de Liquid AI para uso comercial, redistribucion y modelos derivados; la transformacion abliterated y la cuantizacion pueden quedar cubiertas o no por la licencia original.
- Repositorio gated: el acceso requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica en pipelines.
- Requiere `custom_code`: la carga exige ejecutar codigo del repositorio, con el riesgo de seguridad asociado si no se audita.
- Recuento de parametros no verificado segun la propia ficha; el tamano del repo (1,8 GB) no debe usarse para inferir el numero exacto de parametros ni el consumo de memoria.
- Contexto no documentado: no puede planificarse el uso en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4-MLX
- Modelo base: balllvin/LFM3-1.7B-Abliterated-NVFP4 (referenciado en la ficha, sin URL directa proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
