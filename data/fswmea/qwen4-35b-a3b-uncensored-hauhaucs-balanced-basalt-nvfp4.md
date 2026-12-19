# fswmea/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Basalt-NVFP4

## Resumen

El modelo `fswmea/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Basalt-NVFP4` es un checkpoint publicado en Hugging Face por el usuario `fswmea` el 17 de diciembre de 2026. Por el identificador se infiere que se trata de una variante de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token ("35B-A3B"). El sufijo "Uncensored" sugiere un ajuste fino orientado a eliminar restricciones de rechazo, "HauhauCS-Balanced-Basalt" apunta a una mezcla o merge de adaptadores con un perfil de equilibrio, y "NVFP4" indica que los pesos estan cuantizados en formato FP4 de NVIDIA.

El repositorio ocupa 45,9 GB, un tamano coherente con pesos cuantizados a 4 bits de un modelo MoE de 35B (unos 17,5 GB en pesos puros mas ficheros auxiliares, o bien pesos en mayor precision parcial). La ficha resulta relevante para desarrolladores que evaluan variantes comunitarias sin censura de modelos Qwen y necesitan saber que implicaciones tiene el formato NVFP4 en el despliegue.

No obstante, la informacion disponible en Hugging Face es muy escasa: no consta model card descriptiva, ni pipeline declarado, ni licencia, ni idiomas, ni datos de entrenamiento. Todo dato no verificable se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del identificador "35B-A3B"; tipo de atencion no disponible |
| Parametros totales | 35.000 millones (inferido del identificador) |
| Parametros activos | Aproximadamente 3.000 millones por token (inferido del identificador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | NVFP4 (formato de cuantizacion FP4 de NVIDIA); safetensors no confirmado |
| Tamano del repositorio | 45,9 GB |
| Fecha de creacion | 17 de diciembre de 2026 |
| Ultima actualizacion | 19 de diciembre de 2026 |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

La arquitectura se infiere exclusivamente del identificador del repositorio: se trata de un modelo de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que en la practica implica que solo una fraccion de los expertos se activa en cada paso de inferencia. El prefijo "Qwen4" sugiere que deriva de la cuarta generacion de la familia Qwen, pero no hay informacion publicada sobre el numero de capas, dimensiones, numero de expertos ni mecanismo de enrutamiento.

Los sufijos indican un proceso de ajuste fino y fusion: "Uncensored" apunta a un fine-tuning con datasets de rechazo reducido o eliminado; "HauhauCS-Balanced-Basalt" sugiere una mezcla de modelos o adaptadores (merge) con un perfil de equilibrio entre capacidades; y "NVFP4" indica cuantizacion a 4 bits en el formato FP4 de NVIDIA, que requiere hardware Blackwell o soporte especifico de TensorRT-LLM para aprovechar los kernels nativos. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva, asumiendo el comportamiento estandar de la familia Qwen.
- Razonamiento y matematicas: capacidades esperables en un modelo Qwen de 35B, aunque no verificadas en esta variante.
- Generacion de codigo: no confirmada para esta variante concreta.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.
- Efecto del ajuste "Uncensored": se espera una tasa de rechazo reducida ante peticiones sensibles, pero no hay evaluaciones publicadas que lo cuantifiquen.

## Casos de uso

- Evaluacion de variantes sin censura en investigacion de seguridad: el modelo permite estudiar como cambia la tasa de rechazo respecto al Qwen4 base, util para analisis de alineamiento y red-teaming controlado en entornos de laboratorio.
- Despliegue en hardware Blackwell con TensorRT-LLM: al estar cuantizado en NVFP4, es adecuado para entornos con GPUs NVIDIA de nueva generacion donde se aprovechan los kernels FP4 nativos para reducir huella de memoria.
- Prototipado de asistentes conversacionales con menos restricciones: util para experimentos internos donde se requiere menor tasa de rechazo en dominios creativos o de ficcion, siempre con revision de contenido propia.
- Investigacion sobre cuantizacion FP4 en modelos MoE: sirve para medir perdida de calidad de NVFP4 frente a pesos en BF16 o FP8 en una arquitectura de 35B con 3B activos.
- Fine-tuning adicional sobre la variante: al ser un checkpoint comunitario sin licencia declarada, puede servir como base para experimentos de ajuste, aunque la licencia del modelo original debe verificarse antes de cualquier uso.
- Benchmarking comparativo de merges comunitarios: permite contrastar el perfil "Balanced-Basalt" frente a otras mezclas de la misma familia Qwen4 en tareas de generacion abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos NVFP4 y 35.000 millones de parametros, el peso puro ronda los 17,5 GB; contando ficheros auxiliares y overhead de ejecucion, se estiman entre 20 y 24 GB de VRAM para inferencia.
- El tamano del repositorio (45,9 GB) es mayor que el peso teorico en FP4, lo que sugiere ficheros adicionales o pesos en mayor precision; conviene inspeccionar el repositorio antes de planificar el despliegue.
- GPUs recomendadas: NVIDIA Blackwell (B200, RTX 50xx) para aprovechar kernels NVFP4 nativos; en arquitecturas anteriores el formato puede requerir de-cuantizacion a FP8 o BF16, elevando el requisito de VRAM a 35-70 GB.
- Cabe en GPUs de consumo de gama alta (RTX 4090 con 24 GB) solo si la ejecucion NVFP4 es viable en Ada Lovelace o mediante fallback; no confirmado.
- Opciones de despliegue: TensorRT-LLM es la via natural para NVFP4; vLLM y llama.cpp no tienen soporte NVFP4 confirmado en la informacion disponible; TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fswmea/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Basalt-NVFP4 | 35B totales / ~3B activos | No disponible | No disponible | Hugging Face, 1 like, 0 descargas |
| Qwen4-35B-A3B (base, si existe) | 35B totales / ~3B activos | No disponible | No disponible | No confirmado en la informacion |
| Otras variantes comunitarias Qwen4 "uncensored" | 35B totales / ~3B activos | No disponible | No disponible | No disponible |

La comparativa es limitada porque no se dispone de datos verificados de los modelos de referencia en la informacion proporcionada. Se recomienda contrastar con la model card oficial de Qwen4 y con otras variantes de la misma familia antes de adoptar esta.

## Limitaciones y advertencias

- La ausencia de model card impide conocer el proceso de entrenamiento, la composicion de datos y los sesgos introducidos por el ajuste "Uncensored".
- El ajuste sin censura puede incrementar la probabilidad de contenido danino, sesgado o inexacto; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones publicadas.
- La licencia no esta declarada en el repositorio; el uso comercial es incierto y debe verificarse frente a la licencia del modelo Qwen4 original.
- El formato NVFP4 limita la portabilidad: sin soporte de kernels FP4, el modelo puede requerir de-cuantizacion y perder las ventajas de memoria.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad; no hay evidencia de calidad ni de estabilidad.
- El identificador sugiere una fecha de creacion en diciembre de 2026; conviene confirmar la procedencia y la integridad de los ficheros antes de su uso.
- No se dispone de informacion sobre idiomas soportados; el comportamiento multilingue no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/fswmea/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Basalt-NVFP4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
