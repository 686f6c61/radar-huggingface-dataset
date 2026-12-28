# Maxens404/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF

## Resumen

Qwen3.8-Flash-Next Gyro abliterated (variante Huihui) es una cuantizacion GGUF de un modelo MoE de 125.743.653.760 parametros totales, derivado de huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated y publicada por Maxens404 el 28 de diciembre de 2026. La model card procede de la familia de archivos Gyro de AgentionAI y aplica la abliteracion de huihui-ai, que elimina la direccion de rechazo de los pesos del modelo. El formato de empaquetado (trellis/quant types TQK6, TQK7, TQ2_T y TQP5-7) no es compatible con llama.cpp upstream todavia.

El modelo resuelve el problema de ejecutar una variante abliterada de 125B en una unica GPU de 32 GB, 48 GB o 64 GB de memoria unificada, ofreciendo las tres clases de fichero (Gyro-S, Gyro-M, Gyro-L) con requisitos de memoria documentados de 28.8 GiB, ~37 GiB y 50.21 GiB de pesos respectivamente. Su relevancia reside en la combinacion de tamano de modelo, requisitos de VRAM reducidos y la eliminacion de rechazos en un pipeline multimodal (image-text-to-text), que lo hace atractivo para despliegues locales de modelos abliterados con ventana de 64k tokens.

La model card no proporciona informacion sobre la arquitectura interna ni sobre los datos de entrenamiento mas alla de la referencia a la familia Qwen3.8-Flash-Next y a modelos base de huihui-ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun la model card, 125B parametros totales; no se detalla la arquitectura interna de capas ni el tamano de las expertas) |
| Parametros totales | 125.743.653.760 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de memoria de la card se calculan a 64k de contexto) |
| Tipos de cuantizacion | TQ1_0, TQ2_0, TQ3_0 (clases de tamano); formatos de experts trellis TQK6/TQK7 en Gyro-S, TQ2_T en Gyro-M, TQP5-7 en Gyro-L |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (declarada como license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card describe el modelo como un MoE de 125.743.653.760 parametros totales (metadatos del Hub) con variante multimodal (pipeline image-text-to-text). La card no detalla el numero de expertas, el numero de expertas activas, el numero de capas, la dimension oculta ni el regimen de atencion. Tampoco describe los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

Se documenta que la abliteracion se aplica unicamente a tensores que escriben en el residual stream: en Gyro-S y Gyro-M (huihui-ai v1) afecta a 144 de 1.224 tensores (salidas de atencion, atencion lineal y proyecciones down de expertas compartidas y enrutadas); en Gyro-L (huihui-ai v2) afecta a 96 tensores (salidas de atencion, atencion lineal y proyecciones down de las expertas compartidas), mientras que sus expertas enrutadas son identicas a las de Gyro-L. El resto de tensores es identico byte a byte a los ficheros Gyro no abliterados.

El modelo incluye un MTP draft (mtp-Qwen3.8-Flash-Next-draft.gguf) para decodificacion especulativa y un proyector visual (mmproj-F16.gguf) para la parte de imagen.

## Capacidades

- Generacion de texto conversacional (tag conversational).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text), con proyector visual mmproj-F16.gguf.
- Razonamiento y generacion de codigo: la card indica que los ficheros abliterados Gyro-S y Gyro-M estan a menos de 0.005 de divergencia KL respecto a los ficheros Gyro no abliterados, con coste bajo en texto tecnico y codigo.
- Abliteracion: se han eliminado la mayoria de los rechazos del modelo (ver seccion de limitaciones).
- Decodificacion especulativa mediante MTP draft.
- Contexto de hasta 64k tokens en los ejemplos de memoria de la card.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible explicitamente en la card (se menciona "agentionai", "Marshall coding agent" y "experimental" como tags, pero no se detalla el soporte).

## Casos de uso

- Generacion de codigo en un modelo de 125B en una unica GPU de 32 GB: los ficheros Gyro-S (TQ1_0) usan 28.8 GiB a 64k de contexto, lo que permite ejecutar el 125B en una tarjeta de 32 GB para tareas de asistencia de codigo en local.
- Asistencia de codigo con agente de programacion: la card enlaza con Marshall coding agent y etiqueta el modelo como "agentionai"; el modelo se puede servir tras un endpoint local y consumir desde un agente.
- Analisis multimodal de imagenes y documentos: el pipeline image-text-to-text con el proyector mmproj-F16.gguf permite pasar imagenes y texto al modelo en tareas de descripcion, extraccion y preguntas sobre imagen.
- Despliegue en maquinas de memoria unificada de 64 GB (por ejemplo Strix Halo): el fichero Gyro-L (TQ3_0) usa 50.21 GiB de pesos y ofrece la mayor calidad de la familia (KLD 0.164 frente al modelo original).
- Investigacion sobre alineacion y abliteracion: permite estudiar el comportamiento de un modelo con la direccion de rechazo eliminada, comparando sus salidas con el modelo base.
- Evaluacion de cuantizacion trellis y decodificacion especulativa: los ficheros Gyro permiten medir el impacto de las clases de cuantizacion (KLD 0.397 / 0.295 / 0.164) y del MTP draft en throughput.
- Experimentacion con modelos de gran tamano en local sin require infraestructura de multiples GPUs: los tres tamanos cubren tarjetas de 32 GB, configuraciones de 2x24 GB y maquinas de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card unicamente reporta divergencia KL frente al modelo original y frente a los ficheros Gyro:

| Fichero | Memoria GPU (64k contexto) | KLD vs modelo original |
|---|---:|---:|
| Qwen3.8-Flash-Next-Gyro-S-abliterated-TQ1_0.gguf | 28.8 GiB | 0.397 |
| Qwen3.8-Flash-Next-Gyro-M-abliterated-TQ2_0.gguf | ~37 GiB | 0.295 |
| Qwen3.8-Flash-Next-Gyro-L-abliterated-TQ3_0.gguf | 50.21 GiB de pesos | 0.164 |

La card afirma que Gyro-S y Gyro-M abliterados estan a menos de 0.005 de divergencia KL respecto a los ficheros Gyro no abliterados (sin cifra concreta por fichero).

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Gyro-S (TQ1_0): 28.8 GiB a 64k de contexto, para tarjetas de 32 GB.
  - Gyro-M (TQ2_0): ~37 GiB, para configuraciones de 48 GB (2x24 GB) o maquinas de 64 GB de memoria unificada.
  - Gyro-L (TQ3_0): 50.21 GiB de pesos, para maquinas de memoria unificada de 64 GB (Strix Halo).
- GPU recomendadas: 32 GB, 48 GB (2x24 GB) o 64 GB unified memory. La card enlaza a instrucciones NVIDIA y AMD en la Gyro card principal.
- Cabe en consumer GPU: si, en modelos de 32 GB con Gyro-S.
- Opciones de despliegue:
  - Strata 0.2.0 o superior (NVIDIA, AMD RX 7000 / RX 9000 / R9700).
  - halo-box/strix-llama.cpp master (AMD Strix Halo; CPU, Vulkan, HIP).
  - agentionai/llama.cpp (CPU, Vulkan, CUDA), tambien en contenedor Docker.
  - Gyro-L requiere los tipos pair-trellis: agentionai/llama.cpp o la rama Strata agentionai-group/strata main.
  - llama.cpp upstream no puede cargar estos ficheros todavia.
- Latencia y throughput: la card remite a la seccion de throughput de la Gyro card principal; no hay cifras en la informacion proporcionada.
- Tamano del repo: 383.6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.8-Flash-Next Gyro-S abliterated Huihui (este repo) | 125.743.653.760 totales | no disponible (ejemplos a 64k) | 0.397 KLD vs original | qwen-community-1.0 | GGUF, repo 383.6 GB, 0 descargas |
| agentionai/Qwen3.8-Flash-Next-Gyro-GGUF (no abliterado) | 125.743.653.760 (misma base) | no disponible | 0.164 (Gyro-L) | no disponible en la informacion | GGUF, ficheros Gyro-S / Gyro-M / Gyro-L |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated (v1, base de Gyro-S/M) | 125.743.653.760 (padre) | no disponible | no disponible | qwen-community-1.0 | modelo no cuantizado en safetensors (segun la card, fuente de la abliteracion) |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF (base de Gyro-L) | no disponible en la informacion | no disponible | no disponible | qwen-community-1.0 | GGUF |

## Limitaciones y advertencias

- La abliteracion elimina la mayoria de los rechazos del modelo: la propia card incluye un aviso de uso y recomienda revisar la seccion de advertencias antes de usarlo.
- El modelo esta etiquetado como "experimental" y "uncensored": debe validarse en el caso de uso concreto antes de llevarlo a produccion.
- Compatibility: llama.cpp upstream no puede cargar estos ficheros todavia; solo funcionan con Strata 0.2.0+, halo-box/strix-llama.cpp master y agentionai/llama.cpp. Gyro-L requiere ademas soporte de tipos pair-trellis.
- Riesgo de alucinacion: no disponible en la card; como cualquier LLM de 125B, debe asumirse riesgo y evaluarse con datos propios.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia qwen-community-1.0 (declarada como license: other): no se detallan en la informacion las restricciones para uso comercial, por lo que hay que consultar los terminos de Qwen Community License antes de desplegarlo.
- Volumen de descarga elevado: el repo ocupa 383.6 GB y el modelo tiene 0 descargas y 0 likes en el Hub en la fecha de consulta; la fiabilidad de la procedencia del cuantizador (Maxens404) no esta verificada en la informacion.
- La card incluye etiquetas think en su documentacion, lo que sugiere un modo de razonamiento; no se detalla su funcionamiento.
- Dependencia de runtimes no estandar (Strata, strix-llama.cpp, agentionai/llama.cpp): la integracion en pipelines habituales (vLLM, llama.cpp upstream, Ollama, TGI) no esta disponible.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Maxens404/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF
- Gyro card (guia completa): https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Modelo base abliterado (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Modelo base v2 GGUF (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Web de AgentionAI: https://www.agention.ai/
- Agente de codigo Marshall: https://marshall.agention.ai
- Strata: https://github.com/Niko1221/Strata
- strix-llama.cpp: https://github.com/halo-box/strix-llama.cpp
- agentionai/llama.cpp: https://gitlab.com/agentionai-group/llama.cpp
- Rama Strata main (para Gyro-L): https://gitlab.com/agentionai-group/strata/-/tree/main
