# es-hetero/ckpt-countdown-families

## Resumen

`es-hetero/ckpt-countdown-families` es un repositorio de checkpoints de ajuste fino mediante estrategias de evolución (Evolution Strategies, ES) realizado sobre IBM Blue Vela. No contiene un unico modelo, sino un conjunto de 30 ejecuciones (6 modelos base distintos x 5 variantes de configuracion: `fixed`, `fresh`, `hetero`, `mirror` y `mirror-v3`), cada una con su guardado final tras 300 iteraciones de ES.

El repositorio agrupa pesos en formato `.pth` (state dicts en bf16 con nombres de parametro de vLLM, con `qkv_proj` y `gate_up_proj` fusionados) pensados para reanudar entrenamiento o para inferencia con vLLM. Los modelos base abarcan desde 3B hasta 8B parametros, incluyendo un MoE (`OLMoE-1B-7B`), lo que convierte al repositorio en una matriz comparativa de experimentos de ES sobre arquitecturas y familias diversas.

Su relevancia es metodologica: permite comparar el efecto de distintas variantes de ES sobre modelos open source populares. El tamano del repositorio (2314 GB) refleja la acumulacion de checkpoints de todas las ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (diversas familias base: DeepSeek-V2-Lite, Gemma 3, Llama 3.x, OLMo-2, OLMoE) |
| Parametros totales | Variable segun ejecucion: 3B, 4B, 7B, 8B y MoE 1B activos / 7B totales |
| Parametros activos | 1B en las ejecuciones basadas en OLMoE-1B-7B; no aplica al resto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (repositorio); las licencias de los modelos base pueden diferir (Llama y Gemma tienen terminos propios) |
| Formato de pesos | `.pth` (state dicts PyTorch en bf16, nombres de parametro de vLLM) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos desde cero: aplica ajuste fino con Evolution Strategies sobre seis modelos base preentrenados e instruidos. Las ejecuciones cubren `deepseek-ai/DeepSeek-V2-Lite-Chat`, `google/gemma-3-4b-it`, `meta-llama/Llama-3.2-3B-Instruct`, `NousResearch/Meta-Llama-3.1-8B-Instruct`, `allenai/OLMo-2-1124-7B-Instruct` y `allenai/OLMoE-1B-7B-0125-Instruct`. Cada modelo base tiene cinco variantes (`fixed`, `fresh`, `hetero`, `mirror`, `mirror-v3`), todas con iteracion final 300 y sin checkpoints periodicos intermedios publicados.

Los pesos se almacenan como state dicts bf16 con nombres de parametro compatibles con vLLM (proyecciones fusionadas `qkv_proj` y `gate_up_proj`), lo que permite cargarlos directamente en vLLM o en la ruta de reanudacion del entrenador. La model card advierte de que el guardado final no es identico al checkpoint periodico de la misma iteracion: la diferencia L2 relativa es de 0,002 a 0,004, frente a 0,008 que supone avanzar diez iteraciones, por lo que `final/` debe tratarse como los pesos canonicos de fin de ejecucion.

## Capacidades

- Hereda las capacidades de cada modelo base: generacion de texto, razonamiento, codigo y matematicas en los modelos instruidos.
- Soporte de tool calling y function calling: depende del modelo base (Llama 3.x, Gemma 3 y DeepSeek-V2-Lite lo soportan en mayor o menor medida).
- Razonamiento multi-paso y uso como agente: depende del modelo base; no hay evaluacion especifica en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card; heredadas del modelo base.
- Capacidad especial: los checkpoints son el resultado de ajuste fino con ES, no de RLHF clasico; no se documentan modos de pensamiento ni modalidades adicionales.
- Carga en vLLM: los state dicts usan nombres de parametro de vLLM con proyecciones fusionadas, lo que facilita el despliegue directo.

## Casos de uso

- Comparativa metodologica de ES: usar las cinco variantes (`fixed`, `fresh`, `hetero`, `mirror`, `mirror-v3`) sobre un mismo modelo base para medir el impacto de cada configuracion de Evolution Strategies en tareas de evaluacion estandar, aprovechando que todas parten del mismo checkpoint y llegan a la iteracion 300.
- Investigacion en ajuste fino sin gradientes: reproducir o extender el pipeline de ES sobre modelos de 3B a 8B usando los checkpoints finales como punto de partida para nuevas ejecuciones, con la ruta de reanudacion del entrenador.
- Despliegue de inferencia con vLLM: cargar los `.pth` bf16 directamente en vLLM gracias a los nombres de parametro fusionados (`qkv_proj`, `gate_up_proj`), sin necesidad de conversion intermedia.
- Estudio de escalado de arquitecturas: comparar el efecto de ES entre un modelo denso de 7B (OLMo-2), un MoE (OLMoE-1B-7B) y modelos de 3B-4B, lo que permite analizar como la sparseidad afecta al ajuste fino evolutivo.
- Analisis de divergencia entre checkpoints: usar la diferencia L2 documentada (0,002-0,004 entre guardado final y periodico; 0,008 cada diez iteraciones) para calibrar criterios de parada y seleccion de checkpoints en futuros experimentos.
- Reproduccion de experimentos de IBM Blue Vela: los checkpoints permiten verificar resultados publicados sobre el entorno de entrenamiento Blue Vela y comparar configuraciones de ES en condiciones controladas.
- Punto de partida para ajuste posterior: los pesos finales pueden servir como inicializacion para SFT, DPO o cuantizacion, dado que mantienen el formato de state dict estandar de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la diferencia L2 relativa entre checkpoints (0,002 a 0,004 entre guardado final y periodico de la misma iteracion; 0,008 por cada diez iteraciones), sin metricas de calidad downstream.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6-7 GB para los modelos de 3B, 8-9 GB para los de 4B, 14-16 GB para los de 7B-8B y alrededor de 14 GB para OLMoE-1B-7B (pesos totales de 7B con 1B activos).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y reanudacion de ES; para inferencia bastan RTX 4090 (24 GB) o A10G (24 GB) en los modelos de hasta 8B en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) para todos los modelos base en bf16; en GPUs de 12-16 GB solo con cuantizacion, que no se distribuye en este repositorio.
- Opciones de despliegue: vLLM (los state dicts usan nombres de parametro de vLLM con proyecciones fusionadas), y la ruta de reanudacion del entrenador para continuar ejecuciones de ES. No se documentan GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ckpt-countdown-families (DeepSeek-V2-Lite) | 16B MoE (2,4B activos) | no disponible | Apache 2.0 (repo) | Hugging Face |
| ckpt-countdown-families (Gemma 3 4B) | 4B | no disponible | Apache 2.0 (repo); terminos Gemma para el base | Hugging Face |
| ckpt-countdown-families (Llama 3.2 3B) | 3B | no disponible | Apache 2.0 (repo); licencia Llama para el base | Hugging Face |
| ckpt-countdown-families (Llama 3.1 8B) | 8B | no disponible | Apache 2.0 (repo); licencia Llama para el base | Hugging Face |
| ckpt-countdown-families (OLMo-2 7B) | 7B | no disponible | Apache 2.0 (repo y base) | Hugging Face |
| ckpt-countdown-families (OLMoE-1B-7B) | 7B MoE (1B activos) | no disponible | Apache 2.0 (repo y base) | Hugging Face |

No se dispone de datos de rendimiento para comparar frente a los modelos base originales ni frente a otros checkpoints de ES; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad: no hay benchmarks que indiquen si el ajuste con ES mejora o degrada las capacidades del modelo base.
- Riesgo de alucinacion: heredado del modelo base y no evaluado tras el ajuste con ES.
- Sesgos conocidos: no documentados; dependen del modelo base y de los datos usados en el ajuste.
- Idiomas soportados: no disponibles; la model card no especifica cobertura linguistica.
- Restricciones de licencia: el repositorio es Apache 2.0, pero los modelos base Llama y Gemma tienen terminos propios que pueden limitar el uso comercial de los derivados; conviene revisar cada licencia base antes de produccion.
- Formato de pesos no estandar: los `.pth` bf16 con nombres de parametro de vLLM no son directamente compatibles con llama.cpp, Ollama o GGUF sin conversion.
- El guardado final difiere del checkpoint periodico de la misma iteracion (diferencia L2 relativa de 0,002 a 0,004); usar `final/` como pesos canonicos.
- Tamano del repositorio: 2314 GB, lo que exige almacenamiento considerable para descargar el conjunto completo.
- No hay checkpoints periodicos intermedios en ninguna ejecucion (columna "periodic checkpoints: none"), por lo que no es posible analizar la trayectoria de entrenamiento.
- Ejecuciones en curso no estan publicadas; solo aparecen las que alcanzaron la iteracion 300.

## Enlaces

- Hugging Face: https://huggingface.co/es-hetero/ckpt-countdown-families
- Modelo base DeepSeek-V2-Lite-Chat: https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat
- Modelo base Gemma 3 4B IT: https://huggingface.co/google/gemma-3-4b-it
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo base Llama 3.1 8B Instruct: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Modelo base OLMo-2 7B Instruct: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Modelo base OLMoE-1B-7B Instruct: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
