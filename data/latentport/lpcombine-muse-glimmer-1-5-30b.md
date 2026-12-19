# latentport/LPCombine-Muse-Glimmer-1.5-30B

## Resumen

LPCombine-Muse-Glimmer-1.5-30B es un perfil de combinacion de estados publicado por latentport sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo entrenado desde cero, sino un readout compartido (fichero `model.safetensors`) que permite unir dos estados de texto capturados de forma independiente con Muse Glimmer 1.5 en orden izquierda-derecha, generando un nuevo estado consultable, guardable o bifurcable. Resuelve el problema de fusionar contextos o caches KV de dos ejecuciones separadas sin tener que reinyectar los tokens originales.

El perfil fija el checkpoint upstream y el checksum del readout, y funciona con tres backends del runtime LatentPort: BF16, NF4 (cuantizacion en tiempo de ejecucion sobre el checkpoint BF16 de Meta) y GGUF (pesos locales Muse Glimmer 1.5 GGUF, por ejemplo Q4_K_M). La combinacion se hace a nivel de cache KV y admite recuperacion solo-cache cuando no existe historial de tokens registrado.

Su relevancia es practica: permite componer estados de contexto largos (se valido con un estado derecho de 2.051 tokens) con coincidencia exacta de logits frente a un append nativo, lo que habilita flujos de trabajo de agentes, memoria persistente y bifurcacion de conversaciones sin recomputar prefijos. El modelo base tiene 24.672 millones de parametros de pesos segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Muse Glimmer 1.5 (transformer); el perfil anade un readout de combinacion de estados y cache KV |
| Parametros totales | 24.672 (pesos completos, metadatos del Hub); el readout es un safetensors adicional |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NF4 (runtime), GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (readout); pesos base en BF16 y GGUF |

## Arquitectura y entrenamiento

El perfil no entrena un modelo nuevo: entrena un readout compartido sobre proyecciones BF16 y NF4 emparejadas, ejecutado en una NVIDIA L40S. El readout proyecta los valores de atencion de la primera capa de 256 a 96 dimensiones y, a partir de ahi, recupera candidatos del vocabulario del modelo cargado y los verifica contra los vectores de valor originales. Tras el primer desbordamiento de la ventana deslizante, el runtime recupera tokens desde los canales de embedding de entrada guardados con el estado; en GGUF se usan esos canales durante todo el proceso. Los tokens recuperados se reproducen a traves del estado izquierdo.

La combinacion admite dos modos: `method="tokens"` usa un historial de tokens registrado, y `method="auto"` (por defecto) lo emplea si esta disponible y, si no, recurre a la recuperacion solo-cache. El perfil fija el checksum del readout y la revision del checkpoint upstream. En la validacion, el readout recupero el primer candidato correcto en los 4.096 tokens reservados de cada formato (BF16 y NF4).

## Capacidades

- Combinacion de dos estados de texto capturados independientemente en orden izquierda-derecha, produciendo un estado nuevo consultable, guardable o bifurcable.
- Consulta sobre el estado combinado mediante sesiones (`model.session(joined)`), con generacion de tokens y decodificacion con tokens especiales.
- Recuperacion solo-cache de tokens cuando no hay historial de tokens, con verificacion contra vectores de valor originales.
- Replay de tokens recuperados a traves del estado izquierdo.
- Compatibilidad con tres backends: BF16, NF4 y GGUF (Q4_K_M en CUDA y CPU).
- Stream de capas del decoder desde memoria host en una sola GPU (backend BF16).
- Control de esfuerzo de razonamiento mediante `reasoning_effort` (`low`, `xhigh` por defecto).
- Capacidades heredadas del modelo base Muse Glimmer 1.5: generacion de texto y razonamiento; el detalle concreto no esta disponible en la informacion proporcionada.

## Casos de uso

- Memoria persistente de agentes: capturar el estado de una conversacion o de un documento y combinarlo con un estado nuevo para conservar contexto sin reinyectar todos los tokens, gracias a la coincidencia exacta de logits frente a un append nativo.
- Bifurcacion de conversaciones: guardar un estado combinado y abrir varias sesiones (`model.session`) a partir de el para explorar ramas alternativas de una misma consulta.
- Composicion de contextos de varias fuentes: unir un estado con informacion de un equipo (por ejemplo, "Nora pertenece al equipo X") con otro estado que contiene el dato asociado ("el equipo X usa el codigo cedar") y consultar la relacion resultante.
- Evaluacion de codigo y aritmetica sobre contextos combinados: la validacion del autor cubre prompts de lookup en dos partes, aritmetica y evaluacion de Python, con coincidencia token a token entre ejecucion combinada y nativa en NF4.
- Despliegue en hardware limitado: usar el backend NF4 o GGUF Q4_K_M para ejecutar el modelo base de 24.672 millones de parametros con menor huella de memoria, manteniendo la semantica de combinacion.
- Ejecucion en CPU: el loader GGUF por defecto instala llama.cpp b12977 para Windows o Linux x64 con CPU, lo que permite probar la combinacion sin GPU (el caso largo quedo sin probar en CPU).
- Integracion en pipelines de agentes multi-paso: el runtime permite guardar, recargar y anadir sufijos a un estado combinado con los mismos logits que un append nativo, util para checkpoints intermedios de un flujo largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye validaciones de correccion del runtime, no benchmarks de calidad del modelo base:

| Prueba | BF16 | NF4 | GGUF Q4_K_M CUDA | GGUF Q4_K_M CPU |
|---|---:|---:|---:|---:|
| Casos cortos (coincidencia con append nativo) | 4/4 | 4/4 | 4/4 | 4/4 |
| Caso largo (estado derecho de 2.051 tokens) | 1/1 | 1/1 | 1/1 | no probado |
| Recuperacion del primer candidato (4.096 tokens reservados) | correcto | correcto | no disponible | no disponible |

En NF4 se compararon secuencias completas generadas para prompts de lookup en dos partes, aritmetica y evaluacion de Python: con presupuesto de 1.024 tokens, las ejecuciones combinada y nativa coincidieron token a token en las seis comparaciones. Con `reasoning_effort="low"` ambos respondieron correctamente las tres; con el ajuste por defecto `xhigh` ambos respondieron aritmetica y Python correctamente y agotaron el presupuesto antes de terminar el lookup.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 24.672 millones de parametros; en BF16 la huella de pesos es de decenas de GB, en NF4 y GGUF Q4_K_M se reduce sustancialmente, pero no se publican cifras concretas.
- GPU recomendadas: no disponible. La validacion del readout se ejecuto en NVIDIA L40S; el backend GGUF admite offload CUDA con `gpu_layers=-1`.
- Cabe en consumer GPU: no disponible; depende de la cuantizacion (NF4 o GGUF Q4_K_M) y de la VRAM concreta.
- Opciones de despliegue: runtime LatentPort (`pip install "latentport[muse]>=0.4.18"` para BF16 y GGUF; `pip install "latentport[muse-nf4]>=0.4.18"` para NF4); GGUF via llama.cpp b12977 (CPU en Windows/Linux x64, o build CUDA para offload); stream de capas del decoder desde memoria host en una sola GPU para BF16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (perfiles de combinacion de estados o caches KV).

## Limitaciones y advertencias

- Ambas entradas deben usar el mismo checkpoint, backend y ajustes de ejecucion; no se documenta comportamiento con entradas heterogeneas.
- La validacion de generacion se limita a una muestra pequena de prompts concretos (seis comparaciones en NF4 y casos cortos y largos por backend); no garantiza comportamiento en otros dominios.
- Con `reasoning_effort="xhigh"` (ajuste por defecto) el modelo agoto el presupuesto de 1.024 tokens antes de terminar el prompt de lookup en la validacion; conviene ajustar el esfuerzo o el presupuesto.
- El caso largo en GGUF Q4_K_M sobre CPU no se probo.
- La recuperacion solo-cache depende de canales de embedding guardados con el estado y de un readout entrenado sobre proyecciones BF16 y NF4; no se documenta su comportamiento fuera de esos formatos.
- La licencia es apache-2.0 segun los metadatos, pero las condiciones del modelo base Muse Glimmer 1.5 no se detallan en la informacion proporcionada; conviene verificar la licencia del checkpoint upstream antes de uso comercial.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base.
- El readout se publica como safetensors con checksum fijado en el perfil; usar otro checkpoint o revision puede invalidar la combinacion.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Web de LatentPort: https://latentport.com/#combine
- Codigo del runtime: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Metricas de entrenamiento: training.json (en el repositorio del modelo)
- Validacion del runtime y prompts: runtime-validation.json (en el repositorio del modelo)
