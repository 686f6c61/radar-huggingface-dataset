# namuguru/namu-400m-skew

## Resumen

`namu-400m-skew` es un checkpoint de pretraining de un modelo de lenguaje de arquitectura Llama con 402.168.832 parametros (aproximadamente 400M), publicado por el usuario namuguru. El repositorio se etiqueta explicitamente como material de investigacion sobre dinamica de entrenamiento ("pretraining", "training-dynamics", "checkpoints"), no como un modelo final listo para produccion. El modelo esta entrenado sobre el dataset `namuguru/canopy` y solo declara soporte para ingles.

Su relevancia es acotada pero clara: se trata de un checkpoint intermedio de un experimento de escalado y estudio de la dinamica de entrenamiento, con pesos en formato safetensors y trazas de TensorBoard. El repositorio ocupa 1.625,2 GB, un tamano desproporcionado para 400M de parametros, lo que sugiere que incluye multiples checkpoints intermedios u otros artefactos de entrenamiento. El acceso esta restringido (gated) y la licencia es "other", por lo que su uso comercial no esta garantizado sin revisar las condiciones.

No hay informacion publicada sobre longitud de contexto, cuantizaciones soportadas ni resultados de benchmarks en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun tag `llama`) |
| Parametros totales | 402.168.832 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Llama, es decir, un transformer decoder-only con atencion causal, aunque los metadatos no detallan numero de capas, dimensiones ocultas, cabezas de atencion ni funcion de activacion. El modelo tiene 402.168.832 parametros, lo que lo situa en la categoria de 400M, un tamano tipico de experimentos de investigacion sobre escalado y dinamica de entrenamiento.

El entrenamiento se realizo sobre el dataset `namuguru/canopy`, del que no se dispone informacion sobre numero de tokens, composicion ni proceso de filtrado. El nombre del modelo ("skew") y las etiquetas "pretraining" y "training-dynamics" indican que forma parte de un estudio sobre el comportamiento del entrenamiento, probablemente con algun tipo de sesgo o asimetria introducida a proposito en el proceso. No hay informacion sobre RLHF, DPO ni tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, en el nivel esperable de un checkpoint de pretraining de 400M parametros.
- Razonamiento basico y continuacion de texto; no hay evidencia de capacidades avanzadas de razonamiento multi-paso.
- Codigo y matematicas: no documentadas; en un modelo de este tamano sin ajuste fino especifico, el rendimiento sera limitado.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: el proposito principal del repositorio es estudiar como evolucionan los pesos y las metricas durante el pretraining; los checkpoints y las trazas de TensorBoard permiten analizar curvas de perdida, gradientes y estabilidad.
- Experimentos de escalado y comparativas de arquitectura: un modelo de 400M en formato Llama sirve como punto de referencia para comparar recetas de entrenamiento o hiperparametros frente a otros checkpoints del mismo estudio.
- Analisis de sesgos introducidos ("skew"): el nombre sugiere un estudio controlado de asimetrias; el modelo puede usarse para medir como un sesgo concreto en los datos o en el objetivo de entrenamiento afecta a las salidas.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo pequeno en safetensors, es adecuado para probar conversiones a GGUF o cuantizaciones de 4 y 8 bits y medir el impacto en perplejidad.
- Fine-tuning academico: como base para experimentos de ajuste supervisado en tareas en ingles con recursos limitados, dado su tamano reducido.
- Reproduccion de resultados: los checkpoints intermedios permiten reproducir trayectorias de entrenamiento y verificar hallazgos publicados sobre el dataset `canopy`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, unos 0,8 GB solo para pesos (402M x 2 bytes); en BF16, similar. En cuantizacion de 8 bits, aproximadamente 0,4 GB; en 4 bits, alrededor de 0,2 GB. Hay que sumar la memoria del contexto KV, no documentada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutarlo con holgura. Para entrenamiento o fine-tuning, se recomienda una RTX 4090 o una A100/H100 si se quiere mayor throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, incluso en CPU con llama.cpp.
- Opciones de despliegue: al estar en safetensors con arquitectura Llama, es compatible con llama.cpp (previa conversion a GGUF), Ollama (previa conversion), vLLM y TGI, aunque no hay configuraciones publicadas.
- Latencia y throughput estimados: no disponibles; para 400M en una GPU consumer se espera un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-400m-skew | 402M | no disponible | other (gated) | Hugging Face, acceso restringido |
| Qwen2.5-0.5B | 494M | 32K | Apache 2.0 | Abierto |
| SmolLM2-360M | 362M | 8K | Apache 2.0 | Abierto |
| Llama-3.2-1B | 1.24B | 128K | Llama 3.2 Community | Abierto con condiciones |

Los modelos comparables de la misma categoria (sub-1B) tienen contextos documentados y licencias mas permisivas; `namu-400m-skew` no publica contexto ni benchmarks, y su acceso restringido limita la comparacion directa.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo ajustado para instrucciones; las respuestas pueden ser incoherentes o repetitivas sin fine-tuning.
- Sesgos conocidos: el nombre "skew" sugiere sesgos introducidos deliberadamente; no se documenta su naturaleza ni su magnitud.
- Riesgo de alucinacion: alto, como en cualquier modelo de 400M sin alineacion.
- Limitaciones de contexto e idioma: solo ingles declarado; longitud de contexto desconocida.
- Restricciones de licencia: licencia "other" y acceso gated; el uso comercial requiere revisar las condiciones aceptadas en Hugging Face.
- Caveat de produccion: el repositorio ocupa 1.625,2 GB, probablemente por multiples checkpoints; descargarlo completo puede ser inviable y conviene seleccionar solo los archivos necesarios.
- No hay garantia de soporte ni mantenimiento del autor.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-400m-skew
- Dataset: https://huggingface.co/datasets/namuguru/canopy (referenciado en los tags)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
