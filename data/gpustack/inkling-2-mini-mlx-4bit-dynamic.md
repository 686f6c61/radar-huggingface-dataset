# gpustack/Inkling-2-Mini-MLX-4bit-dynamic

## Resumen

Inkling-2-Mini-MLX-4bit-dynamic es una cuantizacion nativa para MLX del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por gpustack para su ejecucion en Apple Silicon. El modelo base emplea una arquitectura denominada `inkling2_loop` (un transformer con controladores de bucle y capas MoE con proyecciones `switch_mlp`), con aproximadamente 26.388 millones de parametros totales segun los pesos safetensors del repositorio. El pipeline declarado es `image-text-to-text`, es decir, acepta imagen y texto como entrada y genera texto.

La contribucion principal de este checkpoint es la receta de cuantizacion mixta y dinamica: los expertos enrutados del MoE se cuantizan a 4 bits con empaquetado afino de MLX (`group_size = 64`), mientras que las proyecciones de atencion suben a 6 bits, los embeddings y la `lm_head` a 8 bits, y la torre de vision se preserva integra en BF16. Ademas, el repositorio incluye un drafter especulativo cuantizado en FP8 por bloques (incoai/Inkling-2-Mini-DFlash2) bajo el directorio `speculator/`, pensado para decodificacion especulativa.

El resultado son unos 14,88 GiB de pesos en cuatro shards, empaquetados en un repositorio de 16,7 GB, lo que permite desplegar un modelo multimodal de ~26B en Macs con memoria unificada suficiente. La licencia es Apache-2.0 tanto para el modelo objetivo como para el drafter, lo que facilita su uso comercial. El ecosistema recomendado es Genie, motor de inferencia de un solo binario para Apple Silicon que carga automaticamente el speculator incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con arquitectura `inkling2_loop` (controladores de bucle y capas MoE con `switch_mlp`) y torre de vision |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible (no se especifica el numero de expertos ni el ratio de activacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dinamica mixta: Q4G64 en expertos enrutados, Q6G64 en proyecciones de atencion, Q8G64 en embeddings y lm_head, BF16 en torre de vision y normas; drafter en FP8 por bloques |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo objetivo y drafter) |
| Formato de pesos | safetensors en layout MLX (`mlx-vlm >= 0.8.1`), 4 shards, ~14,88 GiB |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, un transformer multimodal con una arquitectura propietaria etiquetada como `inkling2_loop`. Los pesos cuantizados revelan una estructura MoE con proyecciones `switch_mlp.{gate_proj,up_proj,down_proj}` para los expertos enrutados, junto con proyecciones de atencion denotadas `wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `wr_du` y `gate_attn`, ademas de una torre de vision (`vision_tower.*`) y modulos de convolucion corta. La presencia de "loop controllers" sugiere un mecanismo de recurrencia o iteracion interna sobre bloques, aunque la model card no detalla su funcionamiento.

Esta publicacion es exclusivamente una cuantizacion: no se aportan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), que corresponderian a la model card del modelo base, no incluida en la informacion disponible. La innovacion tecnica de este checkpoint es la cuantizacion dinamica por modulo con precisiones heterogeneas (8/6/4 bits y BF16) que busca preservar la calidad de atencion y embeddings mientras comprime agresivamente los expertos, que suelen concentrar la mayor parte de los parametros. Se incluye ademas un drafter de decodificacion especulativa en FP8 por bloques para acelerar la generacion.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes combinada con texto: la torre de vision se conserva en BF16, por lo que las capacidades visuales del modelo original se mantienen intactas.
- Razonamiento y generacion de codigo (el ejemplo de uso de la model card es una funcion de Fibonacci en Python), aunque no se documentan benchmarks que lo cuantifiquen.
- Decodificacion especulativa integrada mediante el drafter DFlash2 incluido en `speculator/`, que Genie carga automaticamente.
- Ejecucion nativa en Apple Silicon mediante MLX y el motor Genie.
- Tool calling, function calling, modo thinking o soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint permite servir un modelo multimodal de ~26B en un Apple Silicon con memoria unificada suficiente, usando `genie serve` para exponer un endpoint local sin depender de la nube.
- Descripcion y analisis de imagenes en flujos de trabajo de escritorio: al preservar la torre de vision en BF16, se puede usar para generar alt-text, resumir capturas de pantalla o extraer informacion de documentos escaneados en una aplicacion nativa de macOS.
- Prototipado de aplicaciones multimodales sin GPU dedicada: desarrolladores que trabajan en portatiles Mac pueden iterar sobre prompts image-text-to-text con un modelo de mayor tamano del que cabria en una GPU de consumo convencional.
- Generacion de codigo asistida en local: el ejemplo oficial de generacion de una funcion Python indica uso para autocompletado o generacion de fragmentos en editores, con la ventaja de privacidad al ejecutarse en el dispositivo.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar esta receta mixta 4/6/8 bits contra el modelo BF16 original para medir la degradacion en tareas de vision y lenguaje.
- Pruebas de decodificacion especulativa: el drafter FP8 incluido permite experimentar con aceleracion por especulacion en MLX y medir el speedup frente a decodificacion autoregresiva estandar.
- Despliegue de bajo consumo energetico en estaciones de trabajo Mac: para entornos donde no se quiere mantener una GPU NVIDIA encendida, el modelo ofrece inferencia local con un consumo propio de la plataforma Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo BF16 original, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan ~14,88 GiB en 4 shards; con overhead de contexto KV y el drafter conviene disponer de al menos 20-24 GB de memoria unificada. El repositorio completo pesa 16,7 GB.
- Plataforma: exclusivamente Apple Silicon (MLX). No es ejecutable en GPU NVIDIA ni AMD con este formato.
- Macs compatibles: requiere macOS 14.0 o superior (recomendado macOS 26.0+) y Node.js 18+ para instalar Genie. Cualquier Mac con memoria unificada suficiente (por ejemplo, configuraciones de 24 GB o mas) deberia poder cargarlo.
- Opciones de despliegue: Genie (`@gpustack/genie`) es el motor recomendado y el unico documentado; carga automaticamente el drafter de `speculator/`. Tambien es compatible con el ecosistema `mlx-vlm >= 0.8.1`.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo ni de speedup del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| gpustack/Inkling-2-Mini-MLX-4bit-dynamic | ~26,4B | no disponible | MLX safetensors, Apple Silicon | Apache-2.0 | Cuantizacion mixta 4/6/8 bits + drafter FP8 |
| thinkingmachines/Inkling-2-Mini (original) | ~26,4B (estimado) | no disponible | BF16, multiplataforma | Apache-2.0 | Modelo base sin cuantizar; mayor huella de memoria |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | Drafter especulativo | Apache-2.0 | Solo drafter, no es un modelo autonomo |

No se dispone de informacion sobre modelos alternativos de terceros de la misma categoria para una comparativa mas amplia.

## Limitaciones y advertencias

- La cuantizacion a 4 bits en los expertos puede degradar la calidad frente al modelo BF16 original; no se publican evaluaciones que cuantifiquen esa perdida.
- El modelo esta atado a Apple Silicon y al runtime MLX; no hay versiones GGUF ni compatibilidad con vLLM, llama.cpp o TGI en esta publicacion.
- No se documentan sesgos conocidos, tasa de alucinacion ni comportamiento multilingue; los idiomas soportados figuran como no disponibles.
- La longitud de contexto no se especifica, lo que impide planificar aplicaciones con ventanas largas sin verificar empiricamente el limite.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones del modelo base y del drafter por separado, ya que este checkpoint solo redistribuye pesos cuantizados.
- El drafter especulativo esta cuantizado en FP8 por bloques; su integracion esta pensada para Genie, y otros runtimes pueden no cargarlo o no aprovecharlo.
- Modelo con pocas descargas (91) y sin likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Inkling-2-Mini-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor de inferencia Genie: https://github.com/gpustack/genie
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
