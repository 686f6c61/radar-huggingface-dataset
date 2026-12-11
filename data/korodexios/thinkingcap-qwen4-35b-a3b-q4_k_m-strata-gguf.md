# korodexios/ThinkingCap-Qwen4-35B-A3B-Q4_K_M-Strata-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B de Qwen, desarrollado por BottleCap AI, cuyo objetivo declarado es "pensar con menos tokens": es decir, reducir la longitud de las cadenas de razonamiento manteniendo la calidad de respuesta. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parametros nominales, y el modelo incorpora etiquetas think para el modo de razonamiento explicito.

El repositorio que nos ocupa, publicado por el usuario korodexios, no es un modelo nuevo ni un reentrenamiento: es un reempaquetado comunitario del fichero GGUF Q4_K_M original de BottleCap AI, redistribuido en dos shards en lugar de tres para que sea compatible con el motor de inferencia Strata (un motor especializado en MoE). Los pesos son identicos byte a byte al original; solo cambia la division de tensores entre ficheros.

Es relevante ahora porque permite ejecutar un MoE de 35B en cuantizacion Q4_K_M con un motor optimizado para MoE en GPUs de consumo, con soporte de vision y tool calling, y con una ventana de contexto configurable muy amplia (hasta 1.048.576 tokens segun la receta de despliegue). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), fine-tune de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato del safetensors del modelo base); denominacion comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | hasta 1.048.576 tokens en la configuracion de ejemplo para Strata; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico disponible en este repo); f16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards) + mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, del que ThinkingCap es un fine-tune orientado a reducir el consumo de tokens en modo razonamiento. El repositorio redistribuye la cuantizacion Q4_K_M en dos ficheros: el primero (23,66 GB) contiene todos los metadatos y todos los tensores excepto la tabla n-gram, y el segundo (11,52 GB) contiene unicamente `per_layer_token_embd.weight`, la tabla n-gram / PLE (per-layer embedding). Se incluye ademas un proyector multimodal `mmproj` en f16 (0,90 GB) copiado sin cambios del repositorio de origen.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune de BottleCap AI. La innovacion tecnica destacable de este repo es puramente de empaquetado: el script `repack_to_2_shards.py` mueve la tabla n-gram al segundo shard y reescribe los metadatos de division en dos ficheros, con verificacion explicita de que los 912 tensores son identicos al original. El bloque MTP (multi-token prediction) incluido en el fichero no se utiliza con Strata, que emplea su propia capa draft para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento con modo thinking explicito (etiquetas think), con el objetivo de reducir tokens de razonamiento respecto al base.
- Generacion de codigo, verificado informalmente en el repositorio.
- Vision: procesamiento de imagenes mediante el proyector `mmproj` en f16.
- Tool calling / function calling, incluida la opcion de gestionar llamadas a herramientas no declaradas en la peticion (`undeclared_tool_calls: "call"` en la configuracion de Strata).
- Soporte de agentes y tareas multi-paso (probado con DeepSeek Harness en un conjunto reducido de tareas de codigo).
- Decodificacion especulativa mediante la capa draft propia del motor Strata (opcion `--mtp on`).
- Capacidades multilingues: no disponibles en la informacion.
- Modo de esfuerzo de razonamiento configurable (`--effort high` en la receta de despliegue).

## Casos de uso

- Asistencia de codigo en local: el modelo genera codigo a aproximadamente 216 tokens/s con la capa draft de Strata y 148 tokens/s sin ella en una RTX 3090, lo que lo hace viable como autocompletado o chat de programacion en estacion de trabajo.
- Agentes de codigo multi-paso: soporta tool calling y razonamiento con etiquetas think, y se ha probado con un arnés de agentes (DeepSeek Harness) en tareas de codigo, por lo que encaja en flujos de tipo SWE-agent o automatizacion de tareas de repositorio.
- Procesamiento de documentos con imagenes: el proyector mmproj permite leer capturas, diagramas o paginas escaneadas dentro de un pipeline de extraccion de informacion, combinando vision y contexto largo.
- Analisis de repositorios o codebases extensas: con contexto configurable hasta 1.048.576 tokens y KV cache en int8, puede ingerir grandes volumenes de codigo o documentacion en una sola pasada.
- Despliegue en hardware de consumo: al caber en una RTX 3090 (24 GB) con el motor Strata y Q4_K_M, sirve para prototipado y uso personal sin depender de APIs en la nube.
- Razonamiento con coste de tokens reducido: al ser un fine-tune orientado a "pensar con menos tokens", es adecuado para aplicaciones sensibles a la latencia y al coste por consulta donde el razonamiento extenso del base resulta caro.
- Atencion al cliente o asistentes conversacionales multi-turno: la ventana de contexto amplia y el soporte de tool calling permiten mantener historiales largos e invocar sistemas internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye mediciones informales de velocidad en una RTX 3090 con Strata 0.1.77:

| Metrica | Valor |
|---|---|
| Generacion de codigo sin thinking, con capa draft | ~216 tokens/s |
| Generacion de codigo sin thinking, sin capa draft | ~148 tokens/s |
| Vision y tool calling | funcionales (sin cifras) |
| Conjunto de agentes (5 tareas de codigo + 1 imposible, 3 rondas) | sin resultados numericos publicados |

## Requisitos de hardware

- VRAM estimada: el modelo en Q4_K_M ocupa ~36 GB en disco; para inferencia hay que sumar el KV cache. Con KV en int8 y contexto muy largo, los requisitos crecen de forma proporcional al contexto configurado.
- GPU probada: RTX 3090 (24 GB) en Linux, con el motor Strata. El repositorio no documenta el reparto exacto entre VRAM y RAM del sistema.
- GPU recomendadas: no disponibles de forma oficial; por tamano, se situa en la franja de A100 40/80 GB, H100 o configuraciones multi-GPU consumer. En una sola GPU de 24 GB solo es viable con el motor Strata y posible offload, segun la prueba del autor.
- Cabe en GPU de consumo: si, al menos en RTX 3090 con Strata; no hay datos para otras consumer.
- Opciones de despliegue: Strata (motor MoE, unica opcion probada y para la que se reempaqueta); otros motores GGUF como llama.cpp u Ollama no estan documentados para este repo y el formato de dos shards puede no ser aceptado directamente.
- Espacio en disco: ~36 GB de descarga, ~59 GB durante el setup de Strata (genera `trunk40.gguf`, ~23 GB) y ~36 GB en ejecucion una vez generado el trunk.
- Latencia y throughput: ~216 tokens/s con draft layer y ~148 tokens/s sin ella en RTX 3090, generando codigo sin thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (este repo) | 56,4B totales (35B-A3B) | hasta 1.048.576 configurable | Apache 2.0 | GGUF Q4_K_M, 2 shards | Reempaquetado comunitario para Strata; vision y tool calling |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF | 56,4B totales (35B-A3B) | no disponible | Apache 2.0 | GGUF Q4_K_M, 3 shards | Original de BottleCap AI; mismos pesos |
| Qwen/Qwen4-35B-A3B | 56,4B totales (35B-A3B) | no disponible | no disponible | safetensors | Modelo base sin el fine-tune de razonamiento reducido |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Reempaquetado no oficial: no esta hecho, revisado ni respaldado por BottleCap AI, el equipo de Qwen ni el proyecto Strata.
- Solo probado con Strata commit `7db50583b` (2026-12-09), engine 0.1.77, en RTX 3090 con Linux; otras versiones pueden comportarse de forma distinta.
- El setup de Strata exige enlaces simbolicos con los nombres de fichero oficiales de Unsloth; en Windows hay que usar `mklink` o copiar los ficheros.
- El setup avisa de que los tamanos difieren de los ficheros publicados de Unsloth; es esperado por ser un fine-tune.
- Con `--custom-label`, el setup escribe `--kv-resident 4096` en la configuracion de ejecucion; hay que revisarla y corregirla tras cada setup.
- El bloque MTP incluido en el fichero no se usa con Strata, que emplea su propia capa draft (~2,7 GB adicionales).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base y el fine-tune.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles o el chino sin evaluacion propia.
- Requiere ~59 GB de disco durante el setup y conservar el shard 1 si se va a repetir el setup (se verifica contra `trunk40.gguf`).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del fine-tune de BottleCap AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/korodexios/ThinkingCap-Qwen4-35B-A3B-Q4_K_M-Strata-GGUF
- Modelo base del fine-tune: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- GGUF original de BottleCap AI: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
