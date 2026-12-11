# korodexios/ThinkingCap-Qwen4-35B-A3B-Strata-GGUF

## Resumen
ThinkingCap-Qwen4-35B-A3B-Strata-GGUF es un repack comunitario de las cuantizaciones GGUF del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune de BottleCap AI sobre Qwen4-35B-A3B orientado a reducir el numero de tokens de razonamiento. El autor, korodexios, no modifica los pesos: unicamente reorganiza los tres ficheros GGUF originales en dos, un layout que el motor de inferencia Strata espera para modelos MoE.

El modelo subyacente es un transformer de tipo mixture-of-experts con 56.376.690.560 parametros totales (segun los safetensors del modelo base) y 35B de parametros nominales en la etiqueta, lo que sugiere un subconjunto activo del orden de 3B por token. Incluye vision (fichero mmproj separado) y etiquetas think para razonamiento, ademas de un bloque MTP (multi-token prediction) que Strata sustituye por su propia capa draft.

La relevancia de este repositorio es operativa: permite desplegar el modelo en Strata, un motor especializado en MoE, sin tener que repackear manualmente. No aporta mejoras de calidad ni de rendimiento respecto al original; es una conveniencia de empaquetado con verificación byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision encoder y bloque MTP; fine-tune de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | hasta 1.048.576 tokens en el ejemplo de configuracion de Strata (`--context 1048576`) |
| Tipos de cuantizacion | Q4_K_M disponible; IQ4_XS, Q6_K y Q8_0 anunciados como futuros. BF16 no soportado por Strata |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards por cuantizacion) + mmproj F16 para vision |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer con capas de mezcla de expertos. ThinkingCap es un fine-tune de BottleCap AI cuyo objetivo declarado es "pensar con menos tokens", es decir, reducir la longitud de las cadenas de razonamiento manteniendo la calidad. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una particularidad tecnica relevante es la presencia de un bloque MTP (multi-token prediction) dentro del propio fichero GGUF, que Strata descarta al construir su `trunk40.gguf` y sustituye por su capa draft propia (~2.7 GB). El repack separa en el segundo shard unicamente el tensor `per_layer_token_embd.weight`, la tabla n-gram / PLE, mientras que el primer shard contiene metadatos y el resto de tensores. La verificacion con `repack_to_2_shards.py --verify` garantiza que cada tensor es identico byte a byte al original.

## Capacidades
- Generacion de texto conversacional multi-turno (`pipeline_tag: text-generation`).
- Razonamiento con modo de pensamiento (etiquetas think), activable con `--thinking on` en Strata.
- Vision: el fichero `mmproj-ThinkingCap-Qwen4-35B-A3B-f16.gguf` actua como lector de imagenes, por lo que el modelo acepta entradas visuales.
- Soporte de tool calling y function calling, con la opcion `undeclared_tool_calls: call` para harnesses de agentes que invocan herramientas no declaradas en la peticion.
- Razonamiento multi-paso y uso en agentes, segun la configuracion de esfuerzo (`--effort high`).
- Capacidades multilingues: no disponibles en la informacion.
- Decodificacion especulativa mediante la capa draft de Strata (`--mtp on`).

## Casos de uso
- Despliegue local de un MoE de gran tamano en una unica GPU consumer: el repack esta probado en una RTX 3090 con Q4_K_M, lo que permite ejecutar un modelo de ~56B parametros totales con ~35 GB en disco y KV cache en int8.
- Asistentes conversacionales con contexto muy largo: la configuracion de ejemplo usa 1.048.576 tokens de contexto, adecuada para analisis de documentos extensos o historiales de sesion prolongados.
- Agentes autonomos con tool calling: la opcion `undeclared_tool_calls: call` esta pensada para harnesses que invocan herramientas fuera de la declaracion explicita, un escenario habitual en frameworks de agentes.
- Pipelines de razonamiento eficiente en tokens: al ser un fine-tune orientado a "pensar con menos tokens", reduce el coste por consulta en tareas de razonamiento encadenado.
- Analisis de imagenes combinado con texto: el mmproj F16 permite tareas de VQA, extraccion de informacion de capturas o descripcion de diagramas junto a razonamiento.
- Investigacion sobre motores de inferencia MoE: sirve como banco de pruebas para Strata y para comparar el rendimiento del motor frente a llama.cpp o vLLM con el mismo modelo base.
- Entornos con espacio en disco ajustado: tras el setup, el shard 1 puede moverse y la ejecucion requiere ~36 GB (trunk40.gguf + shard 2 + lector de imagenes).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con Q4_K_M (~35.2 GB de pesos) mas KV cache int8 y contexto largo, se requiere una GPU con al menos 48 GB para contextos amplios, o 24 GB con contexto reducido y offload.
- GPU probada: RTX 3090 (24 GB) en Linux, con Strata commit `7db50583b` y engine 0.1.77.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para contexto completo de 1M tokens; RTX 4090/3090 para contextos moderados.
- Cabe en consumer GPU: si, en RTX 3090/4090 con cuantizacion Q4_K_M y contexto ajustado.
- Opciones de despliegue: Strata (motor objetivo de este repack). Otros motores como llama.cpp, Ollama, vLLM o TGI no estan documentados en la informacion; el layout de 2 shards sigue el de los GGUF de Unsloth para Qwen4, lo que podria facilitar su uso en otros motores, pero no se confirma.
- Latencia y throughput: no disponibles.
- Espacio en disco: ~36 GB de descarga, ~59 GB durante el setup (se genera `trunk40.gguf`, ~23 GB), ~36 GB en ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Strata-GGUF (este) | 56.376.690.560 | hasta 1.048.576 (config Strata) | Apache 2.0 | GGUF 2 shards + mmproj | Repack para Strata, sin cambios de pesos |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF | mismo modelo base | no disponible | Apache 2.0 | GGUF 3 shards | Original de BottleCap AI, fine-tune con menos tokens de razonamiento |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base de Qwen; sin fine-tune de eficiencia de tokens |

## Limitaciones y advertencias
- Repack no oficial: no esta revisado ni respaldado por BottleCap AI, el equipo de Qwen ni el proyecto Strata.
- Los pesos no se han reentrenado ni recuantizado, pero el layout de 2 shards solo esta probado en Strata; otros motores pueden no aceptarlo.
- El setup de Strata espera nombres de fichero de Unsloth y emite advertencias por diferencias de tamano; es necesario crear enlaces simbolicos con esos nombres.
- El bloque MTP interno del modelo no se utiliza: Strata lo descarta y usa su propia capa draft (~2.7 GB adicionales de descarga).
- La configuracion generada con `--custom-label` puede escribir `--kv-resident 4096` de forma no deseada; hay que revisar el run config tras cada setup.
- Solo Q4_K_M esta disponible actualmente; IQ4_XS, Q6_K y Q8_0 estan anunciados pero no publicados.
- BF16 no es una opcion: Strata carece de kernels BF16 para expertos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base y el fine-tune.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el caracter comunitario del repack y la falta de validacion oficial aconsejan auditoria propia antes de produccion.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/korodexios/ThinkingCap-Qwen4-35B-A3B-Strata-GGUF
- Modelo base (fine-tune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- GGUF original de BottleCap AI: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
