# detournement/InfiX-V1-base-GGUF

## Resumen

InfiX-V1-base es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por InfiX-ai, con 209.000 millones de parametros totales y aproximadamente 14.000 millones activos por token. Esta ficha concreta, publicada por el usuario detournement, contiene conversiones a formato GGUF del modelo base original, pensadas para su uso con llama.cpp. El modelo emplea una arquitectura propia denominada `infix-v1`, que combina capas de atencion con ventana deslizante y mecanismos SwiGLU, y esta entrenado unicamente como modelo base (pre-entrenamiento), sin plantilla de chat ni ajuste por instrucciones.

La relevancia de esta publicacion es doble. Por un lado, ofrece cuantizaciones de un modelo de gran tamano en un rango de 140 a 224 GB, con metricas de degradacion medidas frente a la referencia en BF16. Por otro, documenta con detalle un problema practico: la arquitectura `infix-v1` no esta soportada por llama.cpp upstream, por lo que estos ficheros solo cargan con un fork especifico del repositorio. La model card incluye ademas una validacion tecnica que detecta dos parametros del `config.json` ignorados por el codigo de referencia publicado (la base RoPE de las capas de ventana deslizante y los limites SwiGLU), con impacto medible en la perplejidad.

El modelo soporta ingles y chino, se distribuye bajo licencia MIT y esta orientado a continuation de texto, no a conversacion. Su tamano lo situa en el segmento de modelos que requieren multiples GPU de datacenter para inferencia completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `infix-v1` (transformer MoE con capas de atencion de ventana deslizante y SwiGLU) |
| Parametros totales | 209.000 millones (209B) |
| Parametros activos | ~14.000 millones por token (14B) |
| Longitud de contexto | hasta ~32k tokens recomendados para las cifras de VRAM indicadas; el cache crece ~0,8 GiB por cada 32k tokens adicionales |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); referencia original en BF16 PyTorch |

## Arquitectura y entrenamiento

InfiX-V1-base es un transformer de mezcla de expertos con 209B parametros totales y unos 14B activos por token. La arquitectura `infix-v1` incorpora capas de atencion con ventana deslizante, para las que el `config.json` define una base RoPE especifica (`swa_rope_theta` = 50000), distinta de la base general. Tambien incluye limites SwiGLU (`swiglu_limits`) en las ultimas capas. Segun la validacion recogida en la model card, el codigo de referencia publicado (`modeling_infix_v1.py`) no aplica ninguno de estos dos parametros, lo que degrada la perplejidad de forma notable: usar la base RoPE del config mejora 0,655 nats por token en las ocho ventanas medidas (cuatro en ingles, cuatro en chino), mientras que el clamp SwiGLU aporta una mejora pequena de 0,0014 nats por token. Las conversiones GGUF de esta ficha aplican ambos valores del config.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo se distribuye como base pre-entrenada, sin ajuste por instrucciones ni plantilla de chat. Un detalle tecnico relevante para la cuantizacion es que los tensores de proyeccion descendente de los expertos enrutados (`ffn_down_exps`, cerca de un tercio de los pesos) tienen filas de 1.408 valores, longitud no divisible por 256, por lo que `llama-quantize` recurre a tipos no-K para esos tensores (Q8_0 en lugar de Q6_K, Q5_1 en lugar de Q5_K, Q5_0 en lugar de Q4_K). Por eso los ficheros resultantes son mayores de lo que sugieren los bits por peso nominales, y esos tensores toleran mal el fallback a 5 bits.

## Capacidades

- Generacion y continuacion de texto en ingles y chino; el modelo es base, sin instrucciones.
- Razonamiento y conocimiento general derivados del pre-entrenamiento (sin datos de benchmarks publicados en la informacion disponible).
- No dispone de plantilla de chat ni de ajuste para seguir instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada a los dos idiomas declarados (en, zh).

## Casos de uso

- Continuacion de texto a gran escala: el modelo puede completar documentos largos en ingles o chino aprovechando su ventana de contexto, util para generacion de borradores o datos sinteticos de pre-entrenamiento.
- Investigacion sobre arquitecturas MoE: sirve para estudiar el comportamiento de un MoE de 209B con 14B activos, incluyendo el efecto de la base RoPE por capas y los limites SwiGLU.
- Evaluacion de tecnicas de cuantizacion: los ficheros Q4_K_M a Q8_0 permiten medir la degradacion (perdida extra y KL) frente a la referencia BF16, util para calibrar recetas de cuantizacion en modelos con tensores de fila no divisible por 256.
- Generacion de corpus en chino: adecuado para tareas de continuation en zh donde no se requiere seguir instrucciones, como aumento de datos o preprocesamiento linguistico.
- Base para fine-tuning posterior: al ser un modelo base con licencia MIT, puede servir como punto de partida para ajustes supervisados o DPO en dominios concretos.
- Despliegue en infraestructura de datacenter: con 4x H200 (o equivalente) y el fork de llama.cpp indicado, permite servir inferencia por lotes sin depender de frameworks propietarios.
- Pruebas de compatibilidad de toolchains: util para validar el soporte de arquitecturas nuevas en llama.cpp, Metal y CPU, y para comparar el rendimiento del fork frente a futuras versiones upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo incluye metricas de calidad de cuantizacion medidas sobre wikitext-2:

| Fichero | Tamano | VRAM minima recomendada | Perdida extra vs referencia | Concordancia top-1 | KL media |
|---|---|---|---|---|---|
| Q4_K_M | 139,9 GB (130,3 GiB) | 144 GB | +0,047 | 96,4% | 0,0486 |
| Q5_K_M | 159,8 GB (148,8 GiB) | 160 GB | +0,009 | 98,5% | 0,0153 |
| Q6_K | 189,5 GB (176,5 GiB) | 192 GB | +0,005 | 98,3% | 0,0070 |
| Q8_0 | 223,9 GB (208,6 GiB) | 224 GB | -0,002 | 99,4% | 0,0039 |

Referencia BF16: perdida media por token de 0,4071 en una ventana de 2.048 tokens de wikitext-2. Las cifras de VRAM son estimaciones a 4k de contexto en H200; solo los tamanos de fichero son exactos.

## Requisitos de hardware

- VRAM estimada para inferencia completa: 144 GB (Q4_K_M), 160 GB (Q5_K_M), 192 GB (Q6_K) y 224 GB (Q8_0), sumando todas las GPU y hasta ~32k de contexto.
- GPU recomendadas: H200 (validado en 4x H200); tambien valido en Apple Metal y CPU, aunque con rendimiento muy inferior.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de datacenter de 80 GB sin offload parcial.
- Opciones de despliegue: llama.cpp con el fork `detournement/llama.cpp`, rama `infix-v1` (validado en el commit `db9e7af`). Las builds upstream, Ollama, LM Studio, koboldcpp y llama-cpp-python fallan con `unknown model architecture: 'infix-v1'`.
- Limitaciones del port: en CUDA, flash attention esta desactivado para este modelo (el kernel no cubre el layout de cabezas de las capas de ventana deslizante), por lo que la atencion usa la ruta regular y consume mas memoria en contexto largo. El context shifting esta deshabilitado. Vulkan y SYCL no estan probados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, se trata de un MoE de 209B con 14B activos, un segmento en el que existen alternativas de gran tamano, pero no se aportan cifras para contrastar.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene conversaciones; solo continua texto.
- No cargan en llama.cpp upstream ni en herramientas derivadas (Ollama, LM Studio, koboldcpp, llama-cpp-python) hasta que se mergee la arquitectura `infix-v1`.
- El codigo de referencia publicado ignora la base RoPE de ventana deslizante y los limites SwiGLU; usar la implementacion oficial sin correccion degrada la perplejidad de forma significativa (0,655 nats por token en las pruebas).
- La cuantizacion Q4_K_M pierde calidad de forma apreciable (+0,047 de perdida extra); Q5_K_M es el mejor compromiso.
- Los tensores `ffn_down_exps` no toleran bien el fallback a 5 bits; recetas que los fuerzan a Q5_1 empeoran mas de lo que sugiere su tamano.
- Flash attention desactivado en CUDA: mayor consumo de memoria en contexto largo y sin context shifting.
- Idiomas limitados a ingles y chino; no se documenta cobertura adicional.
- Riesgo de sesgos y alucinacion inherente a un modelo base pre-entrenado; no hay evaluaciones de seguridad publicadas en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los pesos derivados.
- Las cifras de VRAM son estimaciones a 4k de contexto; contextos mas largos requieren mas memoria (cache y memoria de trabajo de atencion).

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/detournement/InfiX-V1-base-GGUF
- Modelo base: https://huggingface.co/InfiX-ai/InfiX-V1-base
- Fork de llama.cpp con soporte `infix-v1`: https://github.com/detournement/llama.cpp/tree/infix-v1
- Repositorio upstream de llama.cpp: https://github.com/ggerganov/llama.cpp
