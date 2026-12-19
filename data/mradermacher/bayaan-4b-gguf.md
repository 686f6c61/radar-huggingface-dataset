# mradermacher/Bayaan-4B-GGUF

## Resumen

Bayaan-4B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Bayaan-4B, publicada por el usuario mradermacher en Hugging Face. El modelo base, alojado en el repositorio Asadbuilds/Bayaan-4B, es un modelo de lenguaje de 4.000 millones de parametros, segun indica su nomenclatura. Esta ficha cubre la version cuantizada, no el modelo original.

La relevancia de esta publicacion radica en que facilita la ejecucion del modelo en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.), al ofrecer un abanico amplio de niveles de cuantizacion que van desde Q2_K hasta Q8_0 y x-f16. La informacion disponible en la model card es minima: no se detallan arquitectura, datos de entrenamiento, licencia, idiomas ni benchmarks, por lo que buena parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Bayaan-4B en la model card proporcionada. El unico dato tecnico relevante es que las cuantizaciones se generaron con la herramienta de cuantizacion de llama.cpp (se observa la cabecera `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`), lo que indica que el modelo original estaba en formato Hugging Face y fue convertido y cuantizado a GGUF.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion se considera no disponible.

## Capacidades

- Generacion de texto: capacidad basica esperable en un modelo de lenguaje de 4B, aunque no confirmada en la documentacion.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 4B en GPUs con 4-8 GB de VRAM o en CPU con llama.cpp, idoneo para prototipado y pruebas offline.
- Despliegue en entornos con recursos limitados: las variantes Q2_K y Q3_K_S reducen el peso del modelo por debajo de los 2 GB, utiles para dispositivos embebidos o servidores con poca memoria.
- Evaluacion comparativa de cuantizaciones: al ofrecer 12 niveles de cuantizacion, el repositorio sirve para medir el compromiso entre calidad y tamano en un mismo modelo base.
- Integracion en aplicaciones de escritorio: el formato GGUF es compatible con Ollama, LM Studio y llama.cpp, lo que facilita su uso en herramientas de escritorio sin infraestructura de servidor.
- Fines educativos y de investigacion: util para estudiar el efecto de la cuantizacion en modelos de 4B, siempre que se conozca la licencia del modelo base (no disponible).
- Generacion de texto en pipelines locales: para tareas de resumen, redaccion o chat en entornos sin conexion, sujeto a las capacidades reales del modelo base, que no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4B parametros, aproximada segun cuantizacion):
  - x-f16: ~8 GB
  - Q8_0: ~4,3 GB
  - Q6_K: ~3,3 GB
  - Q5_K_M: ~2,9 GB
  - Q4_K_M: ~2,5 GB
  - Q3_K_M: ~2,0 GB
  - Q2_K: ~1,6 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; para las cuantizaciones mas bajas basta una GPU con 4-6 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas para Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Bayaan-4B, por lo que no es posible una comparativa cuantitativa fiable. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Bayaan-4B-GGUF | 4B (segun nombre) | no disponible | no disponible | Si |
| Qwen2.5-3B-Instruct-GGUF | 3B | 32K | Apache 2.0 | Si |
| Llama-3.2-3B-Instruct-GGUF | 3B | 128K | Llama 3.2 Community | Si |
| Phi-3.5-mini-GGUF | 3,8B | 128K | MIT | Si |

La comparativa con estos modelos es solo estructural; no hay datos de benchmarks del modelo Bayaan-4B para contrastar calidad.

## Limitaciones y advertencias

- La model card no especifica la licencia del modelo base ni de la cuantizacion, por lo que no se puede confirmar el uso comercial.
- No se documentan los idiomas soportados; no se puede asumir un buen rendimiento en castellano.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto.
- Al tratarse de una cuantizacion, las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad respecto al modelo original en x-f16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion (2026-12-19) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bayaan-4B-GGUF
- Modelo base: https://huggingface.co/Asadbuilds/Bayaan-4B
