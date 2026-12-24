# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.87bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.87bpw es una cuantizacion EXL3 de precision mixta y bitrate ultra bajo (1,8747 bpw de media) del checkpoint NemoChonk-Nano-95B-A7B-Preview-HF, a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo original es un MoE hibrido de 95.000 millones de parametros totales con unos 7.000 millones activos por token, y esta version lo comprime para que quepa en GPUs de consumo de 16-24 GiB mediante el runtime exllamav3 y los motores Basalt v8 y TensorFold CUDA.

La relevancia de esta variante reside en su estrategia de asignacion de bits por capas: el tronco denso (proyecciones Mamba-2, atencion dispersa, expertos compartidos y FFN densas) se mantiene entre 4 y 6 bpw, la cabeza lm_head a 6,0 bpw, el encoder de vision a 6,0 bpw y el MTP embebido a BF16 en sus proyecciones densas, mientras que los expertos enrutados se reparten en cuatro niveles segun su importancia de enrutamiento (de 2,5-3,0 bpw en el 14% mas activo hasta 1,0 bpw en la cola fria). El resultado es un checkpoint de 25,13 GiB, 3,360 GiB menor que la variante de 2,18 bpw.

El modelo se publica en estado STAGED_UNEVALUATED: las comprobaciones offline de integridad estructural y de bitrate por tensor han pasado, pero las evaluaciones de perplexidad, KLD, codigo, tool calling y throughput frente a las variantes de 2,18 bpw y 1,94 bpw estan pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (Mamba-2 + atencion dispersa + FFN densas), con MTP embebido (s125) y encoder de vision |
| Parametros totales | 95B (segun la model card; recuento no verificado por Hugging Face) |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mul1 con precision mixta: 1,0 / 1,5 / 2,0 / 2,5-3,0 bpw en expertos enrutados; 4,0-6,0 bpw en tronco denso y expertos compartidos; 6,0 bpw en lm_head y vision; embed_tokens y proyecciones densas del MTP en BF16 |
| Idiomas soportados | en, fr, de, zh (los tags de Hugging Face incluyen tambien ar) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base combina capas Mamba-2 con atencion dispersa y bloques FFN densos, e incorpora un modulo MTP (multi-token prediction) embebido que actua como drafter para decodificacion especulativa (tag dflash2). Al ser un MoE de 95B totales y 7B activos, solo una fraccion de los expertos enrutados se ejecuta por token, lo que permite desplegar el conjunto en VRAM de consumo siempre que los expertos frios se mantengan en RAM del host y se transfieran bajo demanda.

Esta cuantizacion parte del checkpoint BF16/MXFP4 mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF y aplica un orden de importancia que combina el enrutamiento entre dominios con la profundidad de la capa. El reparto de bits es: lm_head a 6,0 bpw (0,563 GiB), 312 proyecciones densas del tronco a 4,0-6,0 bpw, 2.007 pares de expertos calientes (14%) a 2,5-3,0 bpw (36,44% de las lecturas activas ponderadas), 5.161 pares a 2,0 bpw, 5.161 pares a 1,5 bpw y 2.007 pares de cola fria (14%) a 1,0 bpw. El encoder de vision (210 tensores) queda a 6,0 bpw y el MTP embebido conserva proyecciones densas en BF16 (147,0 MiB) con 512 expertos a 2,0 bpw. La verificacion offline cubrio 28.984 de 28.984 matrices presupuestadas, el codebook mul1, el overlay s125 y SHA256SUMS. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Comprension de imagenes mediante el encoder de vision cuantizado a 6,0 bpw.
- Razonamiento y generacion de codigo del modelo base (sin benchmarks publicados para esta cuantizacion).
- Multilingue limitado a ingles, frances, aleman y chino (el tag de Hugging Face anade arabe; la model card no lo confirma).
- Decodificacion especulativa nativa mediante el MTP embebido s125 en BF16 con 512 expertos a 2,0 bpw.
- Ejecucion en GPUs AMD bajo ROCm (tag amd-rocm) y en GPUs NVIDIA mediante TensorFold CUDA.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible; las pruebas de tool calling estan pendientes.

## Casos de uso

- Despliegue local en GPU de 16-24 GiB: los expertos enrutados mas frios se dejan en RAM del host y se transfieren bajo demanda; la reduccion a 1,0 bpw en el 14% mas frio recorta el trafico de host a GPU un 50% en ese tramo y un 25% en el siguiente 36%.
- Asistentes conversacionales con entrada de imagen: al conservar el encoder de vision a 6,0 bpw y un tronco denso a 4-6 bpw, se puede mantener calidad de comprension visual a cambio de comprimir unicamente los expertos menos usados.
- Servicio multilingue en entornos europeos: cubre ingles, frances y aleman con un unico checkpoint de 25,13 GiB desplegable en estaciones de trabajo con una sola GPU de consumo.
- Experimentos de investigacion sobre cuantizacion de MoE: sirve para medir el impacto de bajar la cola fria de 1,5 a 1,0 bpw frente a las variantes de 1,94 bpw y 2,18 bpw del mismo autor, con el mismo orden de importancia.
- Prototipado de decodificacion especulativa: el MTP embebido en BF16 permite probar drafter integrado y medir aceptacion de tokens en exllamav3 sin un modelo borrador externo.
- Evaluacion comparativa de motores de inferencia (Basalt v8, TensorFold CUDA, ROCm): al ser un checkpoint EXL3 de 25,13 GiB, es un caso de prueba util para medir throughput con offload de expertos en hardware heterogeneo.
- Uso fuera de linea o en entornos con conectividad limitada: el checkpoint se distribuye como safetensors con SHA256SUMS verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente el estado STAGED_UNEVALUATED: han pasado las comprobaciones offline de estructura, bitrate por tensor, codebook mul1, overlay s125 y SHA256SUMS, pero la perplexidad, el KLD de logits, las pruebas de codigo y tool calling y el throughput frente a las variantes de 2,18 bpw y 1,94 bpw estan pendientes.

## Requisitos de hardware

- Tamano del checkpoint: 25,13 GiB en total (3,360 GiB menos que la variante de 2,18 bpw, que ocupa 28,384 GiB; 0,735 GiB menos que la de 1,94 bpw).
- VRAM: la model card orienta el despliegue a GPUs de 16-24 GiB usando offload de expertos frios a RAM del host (tags 24gb-vram y 16gb-vram). No se proporcionan cifras de VRAM exactas por configuracion.
- GPUs objetivo: NVIDIA con TensorFold CUDA y AMD con ROCm. No se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Motores de inferencia: exllamav3 (libreria declarada), Basalt v8 y TensorFold CUDA. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: soportada mediante el MTP embebido s125 en BF16.
- Latencia y throughput: no disponibles; pendientes de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Estado | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.87bpw (este) | 95B totales / 7B activos | EXL3 mul1, 1,8747 bpw | 25,133 GiB | STAGED_UNEVALUATED | Mistral 5 Open Weight |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95B totales / 7B activos | EXL3 mul1, 2,18 bpw | 28,384 GiB | evaluado segun la model card | Mistral 5 Open Weight |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw | 95B totales / 7B activos | EXL3 mul1, 1,94 bpw | ~25,87 GiB (inferido de la diferencia de 0,735 GiB) | no disponible | Mistral 5 Open Weight |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw | 95B totales / 7B activos | EXL3 mul1, 3,16 bpw | no disponible | no disponible | Mistral 5 Open Weight |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la model card recomienda la de 2,18 bpw como build de consumo ya evaluado.

## Limitaciones y advertencias

- Estado STAGED_UNEVALUATED: no hay mediciones publicadas de perplexidad, KLD, codigo, tool calling ni throughput; el impacto real de bajar el 14% de expertos a 1,0 bpw es desconocido.
- El recuento de parametros (95B totales / 7B activos) esta sin verificar por Hugging Face y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- La cuantizacion a 1,0 bpw en la cola de expertos puede degradar tareas que dependan de dominios raros o de baja frecuencia de enrutamiento.
- Riesgo de alucinacion inherente al modelo base: no hay evaluaciones de fidelidad para esta cuantizacion.
- Longitud de contexto no disponible en la informacion proporcionada.
- Idiomas: la model card declara en, fr, de y zh; los tags de Hugging Face incluyen ar, sin confirmacion en la model card. No hay soporte documentado de espanol.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md antes de cualquier uso comercial; no es una licencia permisiva estandar.
- Dependencia de runtimes especificos (exllamav3, Basalt v8, TensorFold CUDA): no hay soporte documentado para otros motores, lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.87bpw
- Modelo base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Variante 1.94 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw
- Variante 3.16 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Perfil del autor: https://huggingface.co/abliter8-ai
- Perfil de TensorFold: https://huggingface.co/TensorFold
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.87bpw/blob/main/LICENSE.md
- Articulos referenciados en los tags: arXiv:2604.18556 y arXiv:2605.00649 (contenido no verificado)
