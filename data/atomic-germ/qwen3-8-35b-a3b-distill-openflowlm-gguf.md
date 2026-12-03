# Atomic-Germ/Qwen3.8-35B-A3B-Distill-OpenFlowLM-GGUF

## Resumen

Qwen3.8-35B-A3B-Distill-OpenFlowLM-GGUF es una cuantizacion en formato GGUF del modelo empero-ai/Qwen3.8-35B-A3B-Distill, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura "A3B". El modelo original ha sido destilado y esta orientado a razonamiento, function calling y conversacion, con soporte declarado para entrada imagen-texto (pipeline image-text-to-text).

Esta publicacion la firma Atomic-Germ, un cuantizador independiente que distribuye los pesos en formato GGUF generados a partir del modelo base de empero-ai, con variantes optimizadas para llama.cpp y para el runtime propio OpenFlowLM. El repositorio ocupa 280,7 GB e incluye un fichero imatrix que permite generar cuantizaciones de mejor calidad a partir de los pesos originales.

Es relevante porque permite ejecutar localmente un modelo MoE de 35B con activacion dispersa (solo ~3B parametros activos) en hardware de consumo, manteniendo capacidades de razonamiento y tool calling. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen3.5/Qwen3.6 (tag `qwen3_5_moe`) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (13,3 GB), i1-Q4_1 (22,5 GB), i1-Q5_K_S (24,7 GB); fichero imatrix (0,3 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de la familia Qwen3.5/Qwen3.6, con 35,5 mil millones de parametros totales y activacion dispersa de aproximadamente 3 mil millones por token. La nomenclatura `qwen3_5_moe` en los tags y la referencia a `qwen3.6`/`qwen3.8` sugieren una iteracion dentro de esa linea, aunque la model card no detalla la composicion exacta de expertos ni el numero de capas.

El modelo ha sido sometido a un proceso de destilacion (tag `distillation`) sobre el modelo empero-ai/Qwen3.8-35B-A3B-Distill, e incorpora capacidades de razonamiento (tag `reasoning`) y function calling (tag `function-calling`). No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El tag `npu2` y la mencion a `openflowlm` indican optimizacion para el runtime OpenFlowLM-Next, un motor de inferencia propio del autor de la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento explicito (tag `reasoning`), probablemente con modo de pensamiento segun la tradicion de la familia Qwen3.
- Function calling / tool calling (tag `function-calling`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Capacidades multilingues limitadas al ingles segun la model card (`language: en`).
- Compatibilidad con endpoints estandar (tag `endpoints_compatible`).
- Optimizacion para el runtime OpenFlowLM y para llama.cpp.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles con un coste de inferencia bajo gracias a su activacion MoE de ~3B parametros, adecuado para desplegar en una estacion de trabajo sin GPU de datacenter.
- Automatizacion de agentes con tool calling: al soportar function calling, puede integrarse en pipelines de agentes que consulten APIs, bases de datos o servicios externos, ejecutando cadenas de razonamiento multi-paso.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios combinados con instrucciones textuales.
- Generacion de codigo asistida en local: util para entornos con requisitos de privacidad donde no se puede enviar codigo a APIs externas, aprovechando la cuantizacion i1-Q5_K_S (24,7 GB) en una GPU de 24-32 GB.
- Prototipado de razonamiento en investigacion: el fichero imatrix y las distintas cuantizaciones permiten experimentar con el equilibrio calidad/tamano en un mismo modelo.
- Despliegue en hardware con NPU: la variante i1-Q4_1 esta marcada como `npu2-optimized for openflowlm`, pensada para entornos con aceleradores NPU mediante el runtime OpenFlowLM-Next.
- Educacion y demos offline: al ser GGUF y Apache 2.0, se puede distribuir en entornos sin conectividad para demostraciones de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,3 GB con i1-Q2_K, ~22,5 GB con i1-Q4_1 y ~24,7 GB con i1-Q5_K_S (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para i1-Q4_1 o i1-Q5_K_S; A100/H100 para despliegues con contexto largo o mayor concurrencia; GPUs de 16 GB solo con cuantizaciones de 2 bits o descarga parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con i1-Q4_1; en GPUs de 16 GB requerira offloading parcial.
- Opciones de despliegue: llama.cpp (recomendado segun la model card para i1-Q5_K_S), runtime OpenFlowLM-Next (para variantes npu2), y en general cualquier motor compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-35B-A3B-Distill-OpenFlowLM-GGUF | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF |
| empero-ai/Qwen3.8-35B-A3B-Distill (base) | 35,5B | ~3B | no disponible | Apache 2.0 | safetensors |
| Qwen3-30B-A3B (referencia de la familia) | ~30B | ~3B | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF |

La comparativa con modelos de la misma categoria (MoE con ~3B activos) queda limitada por la ausencia de datos de contexto y benchmarks en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en las cuantizaciones de 2 bits (i1-Q2_K), que la propia model card desaconseja frente a las de mayor tamano.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de destilacion antes de un uso comercial a gran escala.
- El repositorio ocupa 280,7 GB, lo que exige planificar el almacenamiento al descargar varias cuantizaciones.
- No hay informacion sobre la longitud de contexto soportada, lo que impide garantizar su uso en tareas de contexto largo.
- El runtime OpenFlowLM-Next y las variantes `npu2` son especificos del autor de la cuantizacion; su soporte y mantenimiento no estan garantizados a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atomic-Germ/Qwen3.8-35B-A3B-Distill-OpenFlowLM-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- Repositorio OpenFlowLM-Next: https://github.com/Atomic-Germ/OpenFlowLM-Next
- Cuantizaciones de referencia (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-35B-A3B-Distill-i1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Qwen3.8-35B-A3B-Distill-i1-GGUF/resolve/main/Qwen3.8-35B-A3B-Distill.imatrix.gguf
