# Blobenfoo/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF de la familia DeepSeek V4.1 Flash 1214, publicada por el usuario Blobenfoo y construida por AtomicChat sobre los pesos GSQ-RCO del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El objetivo es ofrecer una version "uncensored": se ha fusionado un adaptador de rango uno (LoRA) que elimina la direccion de rechazo (refusal direction) en 82 de los 122 pares de tensores del modelo, distribuidos en los 40 bloques. El resultado es un modelo que, en teoria, responde a peticiones que el modelo base rechazaria por politicas de seguridad.

El repositorio pesa 902,1 GB e incluye seis variantes cuantizadas de dos bits (IQ1_M, IQ2_XXS, IQ2_XS y Q2_K-Fast, con tablas Engram de Q2_K, Q3_K o IQ4_NL), cada una dividida en siete shards. Los tamanos de descarga oscilan entre 222,88 GB y 303,70 GB por build, sin contar el proyector de vision opcional ni el modelo borrador DSpark. La relevancia actual es limitada pero especifica: es un caso de estudio de cuantizacion extrema de un modelo de gran escala y de ablacion de seguridad mediante fusion de LoRA.

La licencia declarada es MIT, heredada del modelo base. No hay informacion publicada sobre arquitectura interna, numero de parametros, contexto nativo ni idiomas soportados en la informacion disponible; el propio autor advierte que el recuento de parametros no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek V4.1 Flash 1214; se infiere transformer con proyecciones `attn_output_b`, `ffn_down_shexp` y `engram_kv`, no confirmado) |
| Parametros totales | no disponible (el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast; tablas Engram en Q2_K, Q3_K e IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por build) + LoRA GGUF opcional |

Otros datos del repositorio: cuantizado por AtomicChat, pipeline `text-generation`, libreria `gguf`, tamano del repo 902,1 GB, descargas 0, likes 0, creado y actualizado el 2026-12-18.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base (tipo de atencion, numero de capas, dimensiones, regimen MoE o denso). La model card solo aporta detalles del proceso de cuantizacion y fusion: se partio de los pesos GSQ-RCO de AtomicChat y se fusiono un adaptador LoRA de rango uno a escala 2.0, aplicando 82 de sus 122 pares de tensores en los 40 bloques del modelo. Los tensores afectados son 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se realizo en aritmetica FP32 y las filas editadas se reconvirtieron a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales.

Los shards 1 a 3 son identicos a los del modelo base; los shards 4 a 7 contienen las ediciones. El autor indica que cargar el adaptador completo sobre el modelo original tambien modifica los expertos, por lo que la fusion parcial se diseno para evitar ese efecto. No hay datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas del modelo base. Si se mencionan componentes opcionales no incluidos en los tamanos: un proyector de vision y un modelo borrador DSpark (probablemente para decodificacion especulativa, no confirmado).

## Capacidades

- Generacion de texto en formato GGUF compatible con llama.cpp y Atomic Engine.
- Capacidad multimodal declarada de forma indirecta: la model card menciona un proyector de vision opcional y "text and images", aunque no se detalla su funcionamiento.
- Modo "uncensored": el adaptador fusionado elimina la direccion de rechazo en 82 pares de tensores, lo que reduce los rechazos del modelo base.
- Soporte de chat mediante plantilla Jinja (`--jinja` en llama-server).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades multilingues especificas.
- En la unica prueba de generacion publicada (build IQ2_XXS, A100 80 GB con offload a CPU), el modelo identifico correctamente Paris pero respondio en ingles a un prompt inicial en ruso y se repitio, lo que sugiere degradacion por la cuantizacion extrema.

## Casos de uso

- Investigacion sobre ablacion de seguridad: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo base, comparando respuestas con y sin el adaptador fusionado.
- Evaluacion de cuantizacion extrema: util para medir la perdida de calidad al comprimir un modelo de gran escala a 1-2 bits por peso, comparando las seis builds disponibles (IQ1_M frente a Q2_K-Fast) sobre el mismo conjunto de prompts.
- Despliegue local en hardware de gran memoria: con 222-304 GB por build, encaja en servidores con multiples A100/H100 o en configuraciones con offload a CPU, no en GPUs de consumo.
- Generacion de texto sin filtros en entornos controlados: para pruebas internas de red teaming o generacion de contenido que el modelo base rechazaria, siempre que el uso cumpla la legislacion aplicable.
- Estudio de artefactos de cuantizacion: la model card documenta fallos concretos (cambio de idioma, repeticion) que sirven como referencia para diagnosticar problemas en pipelines GGUF de baja precision.
- Referencia para fusion de LoRA en pesos cuantizados: el repositorio incluye `cards/merge.json` con revisiones de origen y checksums de tensores, util como ejemplo reproducible de merge parcial en FP32 con reconversion a Q5_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion cualitativa es la prueba de generacion descrita en la model card: build IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16), una A100 80 GB con offload a CPU y librerias de compatibilidad CUDA 13. El modelo identifico Paris correctamente, pero respondio en ingles a un prompt inicial en ruso y se repitio. Las otras cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Los tamanos de descarga por build son 222,88 GB (IQ2_XXS-Engram-Q3_K), 231,47 GB (IQ1_M), 246,09 GB (IQ2_XS-Engram-Q2_K), 248,99 GB (IQ2_XXS), 292,17 GB (IQ2_XS) y 303,70 GB (Q2_K-Fast), sin contar proyector de vision ni modelo borrador. La VRAM necesaria sera igual o superior al tamano del build si se carga completo en GPU.
- GPU recomendadas: la unica configuracion probada es una A100 80 GB con offload a CPU. Para carga completa en GPU harian falta configuraciones multi-GPU de A100/H100 de 80 GB (al menos 3-4 unidades segun el build).
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.) ni siquiera con offload agresivo, dado el tamano minimo de 222,88 GB.
- Opciones de despliegue: llama.cpp (`llama-server`) y Atomic Engine (atomic-v0.1.66-r7). Maya DS4 en esa version soporta tablas Engram IQ4_NL; para las builds compactas con tablas Q2_K o Q3_K hay que usar llama.cpp.
- Latencia y throughput: no disponibles. El ejemplo de ejecucion usa `-ngl 99 --jinja -c 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | MIT | GGUF (6 builds, 222-304 GB) | Fusion LoRA de ablacion, 82/122 pares de tensores |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | MIT (heredada) | GGUF | Version base sin adaptador uncensored |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT (heredada) | GGUF | Version anterior del mismo linaje uncensored |

No se dispone de datos de rendimiento ni de parametros verificados para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 1-2 bits por peso provoca degradacion observable: en la unica prueba publicada el modelo cambio de idioma y se repitio.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de los pesos.
- El adaptador elimina la direccion de rechazo, lo que reduce las salvaguardas del modelo base; el uso en produccion exige revision legal y de politica de contenido.
- La licencia MIT se hereda del modelo base, pero el modelo base es de DeepSeek y puede tener terminos adicionales no reflejados en la model card; conviene verificar antes de uso comercial.
- Solo una de las seis builds tiene prueba de generacion en esta revision; las demas no estan validadas.
- La compatibilidad con Atomic Engine/Maya DS4 depende de la version (IQ4_NL Engram) y de la build; las tablas Q2_K y Q3_K requieren llama.cpp.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- El autor advierte de no cargar el LoRA independiente sobre estas builds, ya que el merge esta integrado.

## Enlaces

- Hugging Face: https://huggingface.co/Blobenfoo/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version sin adaptador uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Checksums: https://huggingface.co/Blobenfoo/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Detalles del merge: https://huggingface.co/Blobenfoo/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/cards/merge.json
