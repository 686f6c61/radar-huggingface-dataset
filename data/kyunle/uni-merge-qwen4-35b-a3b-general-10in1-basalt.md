# kyunle/Uni-Merge-Qwen4-35B-A3B-General-10in1-Basalt

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1 (pack Basalt NVFP4-DQ8) es una version cuantizada y empaquetada en un unico fichero `.basalt` del modelo inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, un merge CalibFlow sin entrenamiento de 10 especialistas Apache-2.0 construidos sobre Qwen/Qwen4-35B-A3B. El autor del pack es kyunle, que parte del checkpoint BF16 (26 shards safetensors, 113.646.722.664 bytes) y lo convierte a una receta NVFP4-DQ8 para el motor de inferencia basalt. La arquitectura de origen es `qwen4_moe` (`Qwen4MoeForConditionalGeneration`), de tipo mezcla de expertos dispersa y multimodal, con torre de vision presente en el checkpoint.

El objetivo del pack es reducir el espacio de almacenamiento y el coste de inferencia de un merge de 35B de parametros totales con 3B activos: los expertos enrutados se cuantizan a NVFP4, mientras que las proyecciones densas, las compartidas y la tabla PLE de n-gramas se cuantizan a Q8_0. El resultado es un unico fichero de 45.715.231.047 bytes (42,576 GiB), version 2, con 18 secciones y soporte de las secciones MTP (`mtp/dense`, `mtp/dense.index`, `mtp/experts`, `mtp/draft_vocab`) para decodificacion especulativa.

Es relevante ahora porque ejemplifica una tendencia concreta en el ecosistema open source: merges sin reentrenamiento que combinan especialistas de dominios distintos (matematicas, SWE, agentes CLI, seguridad, razonamiento profundo, video temporal) y su distribucion en formatos cuantizados especificos de motores de inferencia alternativos a GGUF. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el pack no incluye mediciones propias de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa `qwen4_moe` (`Qwen4MoeForConditionalGeneration`); el pack usa la arquitectura `qwen4exp`. Multimodal con torre de vision |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (proyecciones densas y compartidas), Q8_0 (tabla PLE n-gramas, 170 B/fila) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Fichero unico `.basalt` (version 2, magic `BASALTMF`, 18 secciones); el checkpoint de origen en BF16 safetensors (26 shards) |

## Arquitectura y entrenamiento

El modelo de origen es una mezcla de expertos dispersa de tipo transformer multimodal, denominada `qwen4_moe` en la configuracion y `qwen4exp` en el pack. Segun la model card, el checkpoint incluye torre de vision y la extraccion de `vision/mmproj` se hizo a partir de los propios shards del checkpoint y de `vision_config`, sin proyector GGUF intermedio. El checkpoint tambien contiene tensores `mtp.*`, lo que explica la presencia de las cuatro secciones `mtp/*` en el pack.

El entrenamiento del merge no existe como tal: se trata de un merge CalibFlow (Base-Anchored Sparse-MoE Hybrid Merging), sin reentrenamiento y sin coste adicional de inferencia, que fusiona 10 especialistas Apache-2.0 sobre Qwen/Qwen4-35B-A3B. Los especialistas se combinan en una sola mezcla mediante distintos mecanismos segun su forma: checkpoints completos en BF16 (matematicas y razonamiento general, SWE y thinking eficiente, GUI y uso de ordenador y seguridad), un adaptador quirurgico para escritura creativa y anti-slop, LoRA PEFT de generacion de codigo, de RL de harness SWE, de RL de agente CLI, de tool calling conciso, de destilacion de razonamiento profundo (con LoRA 3D sobre MoE) y de anclaje temporal de video. La cuantizacion NVFP4-DQ8 se aplico en un contenedor `basalt:local` el 2026-12-29, con 6 workers y un tiempo de conversion de 687,7 s.

## Capacidades

- Generacion de texto general y razonamiento: el merge incorpora especialistas de matematicas, razonamiento general y destilacion de razonamiento profundo.
- Codigo y SWE: incluye LoRA de generacion de codigo, de RL de harness SWE y de agente CLI.
- Uso de ordenador y seguridad: el especialista de GUI y computer-use aporta capacidades de interaccion con interfaces y de evaluacion de seguridad.
- Tool calling y function calling conciso: el especialista de tool calling e instrucciones concisas sugiere soporte de llamadas a herramientas con respuestas breves.
- Escritura creativa: adaptador quirurgico orientado a estilo y a evitar texto generico.
- Multimodalidad: la torre de vision y la seccion `vision/mmproj` del pack habilitan entrada de imagenes, aunque no se detallan tareas concretas.
- Video temporal grounding: el especialista correspondiente apunta a localizacion de eventos en video.
- Decodificacion especulativa: las cuatro secciones `mtp/*` del pack sugieren soporte de token de prediccion multiple en el motor basalt.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente CLI de desarrollo: el pack puede integrarse en pipelines de terminal automatizados, porque el merge incluye especialistas de RL de agente CLI y de harness SWE; el ahorro de NVFP4 en expertos reduce el peso en disco y en memoria respecto al BF16.
- Asistente de programacion en produccion: con las capacidades de generacion de codigo y tool calling, es util para completar funciones, generar tests y ejecutar acciones sobre repositorios.
- Automatizacion de uso de ordenador: el especialista de GUI permite tareas de interaccion con interfaces graficas, evaluacion de seguridad y agentes de navegacion.
- Razonamiento matematico y asistencia analitica: los especialistas de matematicas y de razonamiento profundo destilan capacidades de resolucion de problemas paso a paso.
- Escritura asistida con control de estilo: el adaptador quirurgico anti-slop es adecuado para redaccion tecnica o creativa que evite formulaciones genericas.
- Analisis de video con anclaje temporal: la LoRA de video temporal grounding permite localizar eventos en secuencias de video; el pack conserva la torre de vision.
- Despliegue en el motor basalt: al ser un fichero `.basalt` unico de 42,576 GiB, encaja directamente en el motor basalt y sus secciones MTP habilitan decodificacion especulativa dentro de ese ecosistema.

## Benchmarks y rendimiento

La model card reporta las siguientes ganancias del merge sobre el modelo base Qwen/Qwen4-35B-A3B, segun el repositorio de origen (no son mediciones del pack cuantizado):

| Benchmark | Base | Merge | Delta |
|---|---|---|---|
| SecEval | 60,6 | 78,0 | +17,4 |
| C-Eval | 59,8 | 76,1 | +16,3 |
| CTI-MCQ | 63,0 | 74,4 | +11,4 |
| IFEval | 76,3 | 81,7 | +5,4 |
| MATH-500 | 79,6 | 83,0 | +3,4 |
| HumanEval+ | 87,8 | 90,9 | +3,1 |
| LiveCodeBench | 48,0 | 50,9 | +2,9 |
| BFCL-v3 Multi-Turn | 35,1 | 37,8 | +2,6 |
| BFCL-v3 | 84,3 | 86,3 | +2,0 |

No se han publicado resultados de benchmarks del pack NVFP4-DQ8 en la informacion disponible.

## Requisitos de hardware

- El pack completo ocupa 45.715.231.047 bytes (42,576 GiB) en disco; la VRAM necesaria para cargarlo es del orden de esa cifra mas el espacio de activaciones, aunque no se han publicado mediciones concretas.
- No se han publicado GPU recomendadas ni tasas de latencia o throughput para este pack.
- Con un peso de 42,576 GiB, no cabe holgadamente en una GPU de consumo de 24 GB; si podria cargarse en GPUs de 48 GB o 80 GB (A6000, A100 80GB, H100) o repartirse entre varias GPU.
- Opcion de despliegue: el pack esta disenado para el motor basalt, en formato `.basalt` version 2; no se mencionan otros motores (vLLM, llama.cpp, Ollama, TGI) como compatibles.
- No se han publicado estimaciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1 (pack NVFP4-DQ8) | 35B totales, 3B activos | no disponible | apache-2.0 | 0 descargas, 0 likes | Fichero `.basalt` unico, motor basalt |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible en la informacion | modelo base de referencia | Punto de partida del merge |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B totales, 3B activos | no disponible | apache-2.0 | revision dbb21dab | Checkpoint BF16 originario del pack |
| Especialistas individuales del merge (p. ej. ThinkingCap, Agent-Venus) | 35B totales, 3B activos | no disponible | apache-2.0 | disponibles en sus repos | Orientados a un dominio concreto |

## Limitaciones y advertencias

- El pack no aporta mediciones propias de rendimiento: las cifras de la model card corresponden al checkpoint BF16 de origen y pueden degradarse con la cuantizacion NVFP4 de los expertos.
- La plantilla de chat no estaba en la raiz del checkpoint fijado ni en `config`; el autor tomo `tokenizer-compat/chat_template.jinja` (sha256 `33d8fe1c...`) y lo incluyo en el pack. Esto es una desviacion documentada, pero conviene verificar el formato de prompts con el motor basalt.
- La arquitectura de origen `qwen4_moe` se mapea a `qwen4exp` en el pack; no hay garantia de que otros motores reconozcan el formato.
- El pack tiene 0 descargas y 0 likes y una fecha de creacion reciente (2026-12-29); no existe validacion comunitaria aun.
- Los datos de longitudes de contexto, idiomas y sesgos no estan disponibles, por lo que no se puede evaluar su comportamiento en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de cada uno de los 10 especialistas que componen el merge.
- Riesgo de alucinacion no cuantificado; los modelos fusionados pueden heredar comportamientos heterogeneos de sus especialistas con los que conviene evaluar antes de desplegar.
- No se especifica soporte en vLLM, llama.cpp u Ollama, lo que restringe las opciones de despliegue al motor basalt.

## Enlaces

- Hugging Face: https://huggingface.co/kyunle/Uni-Merge-Qwen4-35B-A3B-General-10in1-Basalt
- Repositorio de origen del merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Revision fijada del origen: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1/tree/dbb21dab7bfef8c159dc3b583974fdd417f1847f
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia arXiv mencionada en los tags: arxiv:2612.38977
- Especialistas del merge: ukisai/Swift-Qwen4-35B-A3B, bottlecapai/ThinkingCap-Qwen4-35B-A3B, inclusionAI/Agent-Venus-35BA3B, Gryphe/Qwen4-35B-A3B-StyleTune, Rumiii/Qwen4-35B-A3B-Fable-5-Coder, harness-hub/Qwen4-35B-A3B-pi-adapted, harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview, dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA, rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled, arpagon/qwen4-35b-a3b-temporal-s1 (todos en Hugging Face)
