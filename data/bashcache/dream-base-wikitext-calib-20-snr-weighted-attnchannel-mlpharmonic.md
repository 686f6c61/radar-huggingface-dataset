# BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic

## Resumen

Dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic es una version podada (*pruned*) del modelo Dream-v0-Base-7B de Dream-org, publicado por el usuario BashCache. Se trata de un modelo de tipo difusion para texto (arquitectura Dream) del que se han eliminado pesos siguiendo un criterio de importancia basado en puntuaciones SNR-weighted K-FAC, con un objetivo de esparsidad del 20 % en los pesos de atencion y de las MLP. La calibracion se realizo sobre el conjunto WikiText-2.

El modelo no anade entrenamiento nuevo: es un checkpoint derivado del base con pesos podados y una MLP cuyo ancho intermedio es variable por capa (`intermediate_sizes` en `config.json`), lo que exige aplicar parches de compatibilidad (`dream_compat_patches`) antes de cargarlo con el codigo original de Dream. La relevancia reside en que explora la compresion de modelos de difusion para texto manteniendo 6.394.361.344 parametros efectivos frente a los 7B del base, lo que resulta interesante para despliegues con restricciones de memoria si la perdida de calidad es aceptable.

El autor ha publicado tambien un adaptador LoRA asociado. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de redactar esta ficha, por lo que no existe evidencia publica de evaluacion ni de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dream (difusion para texto), derivada de Dream-org/Dream-v0-Base-7B; pesos podados |
| Parametros totales | 6.394.361.344 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere `custom_code` y parches de compatibilidad) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Dream del modelo base Dream-org/Dream-v0-Base-7B, orientada a generacion de texto mediante difusion discreta. Sobre esa base se aplica una poda estructurada y semi-estructurada: objetivos de esparsidad del 20 % en pesos de atencion y MLP, con puntuaciones SNR-weighted K-FAC calculadas usando WikiText-2 como conjunto de calibracion. En atencion, las filas de q/k/v y las columnas de o se puntuan individualmente; en las MLP, la puntuacion por canal es la media armonica de las puntuaciones de gate, up y down.

El resultado es un modelo con anchos intermedios de MLP heterogeneos por capa (`intermediate_sizes`), que el codigo estandar de Dream no carga tal cual: es necesario aplicar `dream_compat_patches`, disponible en `utils/dream_utils.py` del codigo de poda del autor. No se documentan datos de entrenamiento adicionales, ajuste por RLHF/DPO ni innovaciones tecnicas mas alla del procedimiento de poda. El repo pesa 12,8 GB y esta marcado con `custom_code`.

## Capacidades

- Generacion de texto en modo difusion, heredada del modelo base Dream-v0-Base-7B.
- Capacidades de razonamiento, codigo y matematicas del base, aunque sujeta a la degradacion introducida por la poda (no cuantificada publicamente).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el conjunto de calibracion es WikiText-2 (ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en compresion de modelos de difusion para texto: permite reproducir el efecto de una poda del 20 % con puntuaciones SNR-weighted K-FAC sobre Dream-v0-Base-7B y medir la degradacion en tareas downstream frente al modelo original.
- Estudios de esparsidad por capa: la variacion de `intermediate_sizes` por capa facilita analizar que capas toleran mayor reduccion de canales en las MLP.
- Despliegue con restricciones de memoria: al reducir los parametros a 6.394.361.344, el checkpoint ocupa menos VRAM que el base de 7B, lo que lo hace candidato para entornos con GPU de 24 GB o similares, siempre que se apliquen los parches de compatibilidad.
- Benchmarking de pipelines de evaluacion de modelos difusivos: util como punto de control adicional en suites que comparan checkpoints podados frente a los originales.
- Experimentos de recuperacion de calidad: combinable con el adaptador LoRA publicado por el autor (`dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters`) para evaluar si el ajuste fino compensa la perdida de poda.
- Integracion en entornos academicos con licencia abierta: el modelo base y este checkpoint estan ligados a Dream-org, aunque la licencia del checkpoint no esta declarada en el Hub y debe confirmarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 6.394.361.344 parametros en FP16, aproximadamente 12,8 GB solo de pesos, mas memoria para KV cache y activaciones; en cuantizacion de 8 bits rondaria los 6,4 GB y en 4 bits los 3,2-4 GB, aunque no se publican variantes GGUF ni cuantizadas.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en GPU de 24 GB (RTX 4090, L4) en FP16 con margen ajustado, y en A100/H100 en configuraciones multi-GPU o con cuantizacion.
- Cabe en consumer GPU: si, previsiblemente en RTX 4090 y GPUs de 24 GB o mas en FP16; en GPUs de 12-16 GB solo con cuantizacion, que no esta publicada.
- Opciones de despliegue: el modelo requiere `custom_code` y `dream_compat_patches` en `utils/dream_utils.py`; vLLM, llama.cpp, Ollama o TGI no se mencionan como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (poda 20 % sobre Dream-v0-Base-7B) | 6.394.361.344 | no disponible | no disponible | Hugging Face (0 descargas) |
| Dream-org/Dream-v0-Base-7B | ~7B | no disponible | no disponible | Hugging Face |
| Adaptador LoRA del autor (`...-adapters`) | adaptador sobre el base | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No existen evaluaciones publicadas: 0 descargas y 0 likes en el Hub; no se conoce la degradacion real frente al base tras la poda del 20 %.
- La carga requiere aplicar `dream_compat_patches` (`utils/dream_utils.py`); el codigo estandar de Dream no interpreta `intermediate_sizes`.
- La calibracion se hizo solo con WikiText-2 (ingles), por lo que el comportamiento en otros idiomas y dominios es incierto.
- El campo de licencia no esta declarado en el Hub; conviene revisar la licencia del modelo base Dream-org/Dream-v0-Base-7B antes de cualquier uso comercial.
- El mecanismo de difusion discreta puede requerir pasos iterativos de decodificacion, con implicaciones de latencia no documentadas.
- No se publican cuantizaciones, por lo que el despliegue en hardware modestero no esta probado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic
- Adaptador LoRA asociado: https://huggingface.co/BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
