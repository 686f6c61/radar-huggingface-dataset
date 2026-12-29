# BVA-descen7/Qwen3.8-Flash-Next-Q8_0-Guillotine-320E-GGUF

## Resumen
BVA-descen7/Qwen3.8-Flash-Next-Q8_0-Guillotine-320E-GGUF es una version podada del modelo MoE Qwen3.8-Flash-Next (arquitectura `qwen4exp`, 48 capas MoE) en cuantizacion Q8_0 y formato GGUF, publicada por el usuario BVA-descen7 en Hugging Face. El recorte reduce los expertos por capa de 512 a 320 (un 37,5 % menos) mediante el metodo GGUF Guillotine, que corta fisicamente los tensores `[ne0, ne1, n_experts]` en GGUF v3 y reindexa el router sin recuantizar. El resultado baja el repositorio de 188,23 GB a 140,00 GB, repartidos en seis shards.

La seleccion de expertos a conservar se hizo con una calibracion "MRI" sobre un set de 58 prompts y 28.939 tokens con siete dominios protegidos (codigo, ruso, matematicas y logica, ingles tecnico, HTML/CSS y tool calling) y un antidominio de lastre basado en lenguas CJK. Segun la model card, se conserva el 90,01 % de la masa MRI de los dominios objetivo y se elimina el 72,84 % de la masa del antidominio.

Es relevante para desarrolladores que quieran ejecutar un MoE muy grande en infraestructura modesta: la poda baja el tamaño del modelo, los metadatos del Hub indican 131.621.823.360 parametros y el modelo se carga con llama.cpp estandar (sin parches) o con PolyStrata usando el archivo `.prof` adjunto. La licencia "other" se hereda de Qwen y no se detalla; el modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha, y los idiomas soportados no estan declarados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, arquitectura `qwen4exp`, 48 capas MoE (segun la model card) |
| Parametros totales | 131.621.823.360 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (sin recuantizacion: los pesos se copian 1-a-1); metadatos: `imatrix` |
| Idiomas soportados | no disponible (la calibracion prioriza ruso e ingles tecnico) |
| Licencia | other (heredada de la base Qwen; terminos no especificados) |
| Formato de pesos | GGUF v3, 6 shards (`-00001-of-00006` a `-00006-of-00006`) |
| Expertos por capa | 512 originales, 320 tras poda (-37,5 %) |
| Tamano del repositorio | 140,0 GB (reduce de 188,23 GB) |
| Modelo base | Qwen (campo `base_model` del Hub) |
| Tags | gguf, moe, expert-pruning, guillotine, text-generation, imatrix, conversational, endpoints_compatible |

## Arquitectura y entrenamiento
El modelo original sigue la arquitectura `qwen4exp` con 48 capas MoE y 512 expertos por capa. La intervencion es de poda estructural de expertos, no de entrenamiento: GGUF Guillotine corta los tensores de expertos a lo largo del eje `n_experts` en el contenedor GGUF v3 y reindexa el router, de modo que el modelo resultante conserva 320 expertos por capa. Como los pesos Q8_0 se copian sin recuantizar, no hay perdida de precision adicional atribuible a la transformacion, solo a la eliminacion de expertos.

La eleccion de que expertos conservar se hizo con un "MRI" (escaneo de importancia de expertos) mediante un llama.cpp parcheado (`LLAMA_MOE_MRI=1`) y un calibrador de 58 prompts y 28.939 tokens con siete dominios protegidos y un antidominio CJK. Se conservo el 90,01 % de la masa MRI de los dominios objetivo y se podo el 72,84 % de la del antidominio. El calibrador y el mapa MRI se enviaron al autor del proyecto en el PR #4 de `gguf-guillotine`. No hay informacion sobre datos de preentrenamiento, tokens vistos, RLHF/DPO, decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades
- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Tool calling y function calling: dominio protegido durante la calibracion (el autor lo cita como uno de los siete dominios).
- Codigo y HTML/CSS: dominios protegidos en la calibracion, junto a pruebas de humo con `assert` en Python.
- Matematicas y logica: dominio protegido en la calibracion, con prueba de humo aritmetica.
- Razonamiento en ruso e ingles tecnico: idiomas priorizados por el set de calibracion.
- Capacidades multilingues estaban presentes en el modelo base, pero la poda degrada deliberadamente las lenguas CJK; no se declara la lista de idiomas soportados.
- Compatibilidad con endpoints (`endpoints_compatible`) en el Hub.

## Casos de uso
- Asistente de codigo en local: con 320 expertos por capa y Q8_0, el modelo cabe en un servidor con dos GPU de 32 GB mas CPU para los expertos, segun el comando de la model card; el dominio de codigo fue uno de los protegidos en la calibracion, por lo que es razonable para autocompletado, explicaciones y correccion de errores.
- Agentes con tool calling: el calibrador protegio explicitamente tool calling, de modo que se puede usar con un bucle de herramientas y APIs encadenadas en `llama-server` (`--port 8080` en el ejemplo).
- Razonamiento tecnico y matematico en castellano o ingles: util para resumir documentacion tecnica, generar expresiones y comprobar resultados con pruebas de humo como las del autor.
- Chat conversacional con contexto acotado: al no declararse la ventana, el despliegue del ejemplo fija `-c 8192`; encaja en atencion al cliente o asistencia interna con historial de hasta 8.192 tokens, siempre con validacion propia.
- Procesamiento de HTML/CSS: dominio recortado pero protegido, aplicable a tareas de maquetacion, refactoring de plantillas o revision de estilos.
- Experimentacion en investigacion sobre poda de MoE: los archivos `calib_ru_code_math_flash.json` y el `.guillotine.json` permiten reproducir el recorte y regenerar variantes con distinto `--keep` (por ejemplo 384 expertos) desde el original de 512.
- Punto de partida para despliegue en PolyStrata: el `.prof` adjunto configura el reparto de expertos por capa, caso util en entornos con memoria heterogenea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas del proceso de poda y pruebas de humo cualitativas (aritmetica, eleccion entre "одеть/надеть" y un `assert` en Python), sin MMLU, HumanEval ni GSM8K.

| Metrica | Valor |
|---|---|
| Expertos por capa | 512 → 320 (-37,5 %) |
| Tamano | 188,23 GB → 140,00 GB (Q8_0, 6 shards) |
| Masa MRI de dominios objetivo conservada | 90,01 % |
| Masa de antidominio podada | 72,84 % |
| Pruebas de humo | superadas (aritmetica, ruso, Python `assert`) |

## Requisitos de hardware
- VRAM: el repositorio pesa 140,0 GB en Q8_0; no cabe en un unico acelerador de gama alta (H100 80 GB) sin offload. La model card propone un reparto con dos GPU de 32 GB y el resto de expertos en CPU.
- Disposicion del ejemplo: `-ngl 99 -c 8192 --tensor-split 1,1` con `-ot "blk.[0-9].ffn_.*_exps.=CUDA0"`, `-ot "blk.1[0-9].ffn_.*_exps.=CUDA1"` y `-ot ".ffn_.*_exps.=CPU"`.
- GPU recomendadas: par de RTX 5090/RTX 6000 Ada de 32 GB o similar; en una 4090 de 24 GB solo se puede colocar una fraccion de las capas y el rendimiento depende de la memoria del sistema para los expertos en CPU. No hay datos de VRAM exacta por cuantizacion mas ligera.
- Opciones de despliegue: `llama-server` de llama.cpp (lee el numero de expertos del encabezado GGUF sin parches) y PolyStrata con el archivo `.prof` adjunto y `--tail-skip` desactivado. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Con la mayoria de expertos en CPU, la latencia sera alta y dependera del ancho de banda de memoria del sistema.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Q8_0 Guillotine 320E (este) | 131,6 B totales, 320 expertos por capa, 48 capas MoE | no disponible | sin benchmarks publicados | other (heredada de Qwen) | GGUF, 140,0 GB, 0 descargas |
| Qwen3.8-Flash-Next Q8_0 original (512 expertos) | 512 expertos por capa | no disponible | no disponible | Qwen (no detallada) | origen de la poda, no referenciado con URL |
| shpongleholic/Qwen4-35B-A3B-Guillotine-160E-GGUF | 35 B totales, ~3 B activos, 160 expertos | no disponible | no disponible | no disponible | GGUF en Hugging Face, citado como referencia del metodo |
| gguf-guillotine (software) | no aplica | no aplica | no aplica | MIT | repositorio GitHub |

No hay datos de benchmarks que permitan comparar calidad entre estas variantes; la unica comparacion cuantitativa es de tamano (188,23 GB frente a 140,00 GB) y de expertos por capa (512 frente a 320 y 160 en el caso del modelo de 35 B).

## Limitaciones y advertencias
- Poda agresiva: se elimina el 37,5 % de los expertos por capa; la calidad en dominios no cubiertos por la calibracion (Espanol, lenguas CJK, otros idiomas) puede degradarse de forma notable que no se mide en la ficha.
- El antidominio CJK fue eliminado deliberadamente (72,84 % de su masa): el soporte de chino, japones y coreano es previsiblemente pobre.
- No se publican benchmarks; hay que hacer evaluacion propia antes de usar en produccion.
- Riesgo de alucinacion propio de un modelo de lenguaje, agravado por la poda y por la ausencia de validacion numerica.
- La licencia "other" hereda los terminos de Qwen pero no se incluye en el repo ninguna copia ni resumen; verificar las condiciones de la licencia base antes de uso comercial.
- Los archivos `.prof` y el plan `.guillotine.json` corresponden exactamente a esta variante: usar el `.prof` antiguo de 512 expertos o activar `--tail-skip` puede producir errores de carga en PolyStrata.
- El repositorio tiene 0 descargas y 0 likes y se creo el 28 de diciembre de 2026; el autor no es el de Qwen. Fiabilidad no verificada.
- La ventana de contexto no esta declarada: el despliegue del ejemplo usa 8.192 tokens y no hay garantia de mayor contexto.
- Descargar 140 GB y ejecutar con offload a CPU implica requisitos de RAM y de ancho de banda elevados.

## Enlaces
- Hugging Face: https://huggingface.co/BVA-descen7/Qwen3.8-Flash-Next-Q8_0-Guillotine-320E-GGUF
- Repositorio gguf-guillotine (MIT): https://github.com/disneyyensid6-cmyk/gguf-guillotine
- Pull request del calibrador extendido: https://github.com/disneyyensid6-cmyk/gguf-guillotine/pull/4
- Modelo de referencia del autor: https://huggingface.co/shpongleholic/Qwen4-35B-A3B-Guillotine-160E-GGUF
