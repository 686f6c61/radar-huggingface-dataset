# ElessarA7040/CondenseVLA

## Resumen

CondenseVLA-7B-Simpler es una política de visión-lenguaje-acción (VLA) orientada a robótica, desarrollada por ElessarA7040 como un ajuste fino del checkpoint base CronusVLA Bridge and RT-1 de JeasLee. El modelo resuelve el problema de mapear observaciones visuales e instrucciones en inglés a secuencias de acciones de control robótico: recibe una imagen RGB y una instrucción textual por paso, resume hasta 20 observaciones previas mediante seis slots aprendidos y predice 16 acciones de siete dimensiones cada una.

Con 7.776.712.644 parámetros, el modelo está pensado para la evaluación simulada de tareas WidowX en SimplerEnv, no para despliegue generalista. Su relevancia radica en que condensa historial de observaciones en un número fijo de slots, lo que permite mantener memoria temporal sin expandir indefinidamente la ventana de contexto. El checkpoint se distribuye en siete shards safetensors con un total de 29,6 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer, inicializada desde CronusVLA Bridge and RT-1; detalles internos no disponibles |
| Parametros totales | 7.776.712.644 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el modelo resume hasta 20 observaciones previas en 6 slots aprendidos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las instrucciones de la model card son en inglés) |
| Licencia | condensevla-weight-terms (contribuciones originales bajo MIT; pesos de terceros bajo sus licencias, incluida Llama 2) |
| Formato de pesos | safetensors (7 shards, indice, ficheros JSON de configuracion y estadisticas, SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo es una política VLA construida sobre el checkpoint CronusVLA Bridge and RT-1. En cada paso toma una imagen RGB y una instrucción en inglés, y produce 16 acciones de siete dimensiones. La innovación destacable es el mecanismo de condensación temporal: seis slots aprendidos resumen hasta 20 observaciones anteriores, lo que acota el coste de memoria temporal independientemente del horizonte de historial.

El ajuste fino se realizó con 6.000 actualizaciones adicionales de optimizador, con 16 ventanas de observación por batch global y cuatro muestreos de ruido de difusión por ventana. La model card advierte de que este calendario difiere de la Tabla 7 del paper y que la media de tres semillas del paper no ha sido verificada para esta exportación. No se proporcionan datos sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas: genera 16 acciones de siete dimensiones por paso a partir de una imagen RGB y una instrucción textual.
- Memoria temporal condensada: resume hasta 20 observaciones previas en seis slots aprendidos.
- Control de episodios: requiere llamada a `reset()` al inicio de cada episodio.
- Evaluación en SimplerEnv: orientado a tareas WidowX en simulación.
- Instrucciones en inglés: la model card indica instrucciones en inglés por paso.
- Soporte de ensamblado de acciones, conversión de rotación y control de pinza mediante el runner de Simpler.
- Tool calling, agentes multi-paso, visión generalista, audio y modo de razonamiento: no disponibles o no documentados.

## Casos de uso

- Evaluación simulada de manipulación WidowX: el modelo predice acciones de pinza y brazo a partir de una imagen y una instrucción como "put the spoon on the towel", adecuado para benchmarks en SimplerEnv.
- Investigación en políticas VLA con memoria temporal: el mecanismo de seis slots para 20 observaciones permite estudiar condensación de historial en tareas de horizonte largo.
- Integración en pipelines de evaluación robótica: el runner de Simpler gestiona ensamblado de acciones, conversión de rotación y control de pinza, lo que facilita la reproducción de experimentos.
- Ajuste fino posterior sobre tareas específicas: al estar inicializado desde CronusVLA Bridge and RT-1, sirve como punto de partida para especializar políticas en nuevos conjuntos de tareas.
- Comparación de calendarios de entrenamiento: el checkpoint documenta un calendario distinto al de la Tabla 7 del paper, útil para analizar sensibilidad al número de actualizaciones y al muestreo de ruido de difusión.
- Despliegue en entornos de simulación con requisitos de memoria acotada: la condensación de historial evita que el coste de contexto crezca con el número de pasos del episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la media de tres semillas del paper no ha sido verificada para esta exportación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7.776.712.644 parámetros en precisión de 16 bits, el peso de los parámetros ronda los 15,5 GB, a lo que hay que sumar el estado de la política y los buffers de observación.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (29,6 GB) y el número de parámetros sugieren que no cabe en GPUs de consumo de gama media sin cuantización, pero no hay datos confirmados.
- Opciones de despliegue: librería `condensevla` con `CondenseVLA.from_pretrained(".").cuda()`; requiere el tokenizer y la configuración de Llama 2 7B. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CondenseVLA-7B-Simpler | 7.776.712.644 | No disponible (20 observaciones en 6 slots) | No disponible | condensevla-weight-terms | Hugging Face, 0 descargas |
| CronusVLA Bridge and RT-1 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos VLA de 7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ámbito restringido: la model card indica que el checkpoint es para evaluación simulada de WidowX en SimplerEnv; LIBERO requiere pesos específicos por suite.
- Rendimiento no verificado: la media de tres semillas del paper no ha sido confirmada para esta exportación.
- Calendario de entrenamiento divergente: el ajuste fino usó 6.000 actualizaciones adicionales, distinto de la Tabla 7 del paper, lo que impide asumir equivalencia con los resultados publicados.
- Licencia compuesta: las contribuciones originales son MIT, pero los pesos completos incluyen componentes de terceros sujetos a sus propias licencias, incluido el acuerdo de Llama 2; es necesario revisar LICENSE, LICENSE-LLAMA2.txt y Notice antes de uso comercial.
- Idiomas: no se documenta soporte multilingüe; las instrucciones de la model card son en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Estado de episodio: es obligatorio llamar a `reset()` al inicio de cada episodio; omitirlo puede corromper la memoria condensada.
- Verificación de integridad: la descarga requiere los siete shards, el índice, ambos ficheros JSON de configuración y estadísticas, y SHA256SUMS, con verificación mediante `sha256sum -c`.
- Dependencia externa: se necesita el tokenizer y la configuración de Llama 2 7B de meta-llama, sujetos a su propia licencia.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ElessarA7040/CondenseVLA
- Paper: https://arxiv.org/abs/2610.25927
- Código: https://github.com/FeiyangHong/CondenseVLA
- Instalación: https://github.com/FeiyangHong/CondenseVLA/blob/main/docs/installation.md
- Evaluación (runner de Simpler): https://github.com/FeiyangHong/CondenseVLA/blob/main/docs/evaluation.md
- Modelo base: https://huggingface.co/JeasLee/cronusvla_7B_bridge_rt_1
- Tokenizer y configuración de Llama 2 7B: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Licencia de pesos: https://huggingface.co/ElessarA7040/CondenseVLA/blob/main/LICENSE
