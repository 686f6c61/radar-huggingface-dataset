# BlivionIaG/Inkling-2-Mini-HI2-3.5bpw

## Resumen

Inkling-2-Mini-HI2-3.5bpw es un checkpoint cuantizado a 3,5 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por BlivionIaG. Se trata de una cuantizacion post-entrenamiento (PTQ) combinada con destilacion consciente de cuantizacion capa por capa (QAD), generada con la herramienta hi2 v4.1 y optimizada para su servicio en GPUs AMD RDNA2 (gfx1030) mediante vllm-rdna.

El modelo base es un transformer multimodal con mezcla de expertos (MoE) que procesa imagen y texto (pipeline image-text-to-text). El checkpoint cuantizado conserva los pesos densos en BF16 y comprime los expertos MoE: 9.216 tensores en 48 stacks MoE, con 24,46 mil millones de pesos de expertos reducidos a 10,06 GiB y una media medida de 3,5113 bits por peso. El resultado ocupa 14,23 GiB en total, con un shard principal de 13,05 GiB, un modulo de vision de 0,59 GiB y un modulo MTP de 0,59 GiB.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible servir un modelo MoE multimodal de gran tamano en hardware de consumo AMD con perdida de calidad muy contenida (ratio de perplejidad de 1,0061 frente al original en fp32 y una tasa de aceptacion de tokens esperada del 95,56 %); por otro, documenta un stack de inferencia especifico para RDNA2 con kernels INT8 sdot4 y decodificacion especulativa DSpark, algo poco habitual en el ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); pesos densos en BF16 y expertos cuantizados; incluye modulo de vision y modulo MTP |
| Parametros totales | 4.646.470.752 (dato de safetensors del checkpoint cuantizado); el modelo base declara 24,46 B de pesos en expertos cuantizados |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens en TP=1 sin DSpark; 180.000 con DSpark en TP=1; 760.000 en TP=2 con DSpark K=2; 1M en TP=2 sin DSpark |
| Tipos de cuantizacion | 3,5 bpw (51 % INT3 signo-magnitud de 2+1 bits, 49 % INT4); transformada FWHT-128, codebooks gauss_lm, col_scale por experto |
| Idiomas soportados | no disponible (el conjunto de evaluacion incluye una particion multilingue, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors, model-vision.safetensors, mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer multimodal con mezcla de expertos: los expertos se distribuyen en 48 stacks MoE y los componentes densos permanecen en BF16. El checkpoint original usa expertos en NVFP4/MXFP8 y un shard de 18,19 GiB. La version aqui descrita aplica una cuantizacion PTQ a 3,5 bits sobre los 9.216 tensores de expertos, con una mezcla de precision del 51 % en INT3 (formato signo-magnitud de 2+1 bits) y el 49 % en INT4, y una transformada FWHT-128 con semilla de columna 0x12345678, codebooks gauss_lm y escalas de columna por experto.

Sobre esa base se aplica destilacion consciente de cuantizacion capa por capa: 200 pasos por capa en las 24 capas del modelo, con un KL final de 0. El proceso se documento con un informe por capa (hi2v4_report.json) y sumas de verificacion CRC32 de los shards. El checkpoint incluye ademas un modulo MTP (multi-token prediction) y un modulo de vision independiente, ambos de 0,59 GiB. El serving se realiza con vllm-rdna sobre ROCm 7.14, con kernels MoE nativos INT8 sdot4 (modo a8 por defecto) o un camino alternativo FP16 v_dot2 (modo a16), y soporte opcional de decodificacion especulativa adaptativa DSpark con hasta 7 tokens especulativos por paso.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262k tokens en una sola GPU y 1M en configuracion TP=2).
- Procesamiento de imagen y texto (image-text-to-text): el checkpoint incluye modulo de vision y las recetas de servicio admiten una imagen por prompt.
- Razonamiento matematico y de dominio agentico, segun las particiones de evaluacion del autor (math_reasoning, agentic).
- Generacion de codigo, con una particion de evaluacion especifica y la mayor tasa de acuerdo top-1 (96,94 %).
- Capacidades multilingues, con particion de evaluacion dedicada (24 ventanas) y acuerdo top-1 del 94,83 %.
- Decodificacion especulativa adaptativa (DSpark) con ajuste dinamico del numero de tokens especulativos segun el tamano de lote.
- Soporte de prediccion multi-token (modulo MTP incluido en el checkpoint).
- Compatibilidad con frontend Rust (vllm-rs) en modo solo texto mediante --language-model-only.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: con 262k tokens de ventana en una sola GPU RDNA2, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos sin truncar el historial.
- Procesamiento de documentos con imagen: el modulo de vision y el pipeline image-text-to-text permiten extraer y razonar sobre capturas, diagramas o formularios escaneados junto con texto.
- Generacion de codigo en pipelines locales: la particion de codigo muestra el mejor acuerdo top-1 (96,94 %) y el checkpoint cabe en 14,23 GiB, lo que permite desplegarlo en estaciones de trabajo con GPU AMD de gama alta.
- Analisis de razonamiento matematico: la particion math_reasoning mantiene un KL de 0,03615 nats/token, adecuado para tareas de resolucion de problemas con verificacion posterior.
- Despliegue en hardware AMD de consumo: al estar optimizado para gfx1030 con kernels sdot4, es una opcion realista para equipos con RX 6800/6900 o equivalentes que no pueden usar CUDA.
- Evaluacion de tecnicas de cuantizacion: el checkpoint y su informe por capa sirven como referencia reproducible para estudiar el impacto de PTQ + QAD en modelos MoE multimodales.
- Serving de alta concurrencia con DSpark: la decodificacion especulativa adaptativa con hasta 7 tokens por paso y ajuste por tamano de lote mejora el throughput en cargas de batch pequeno.
- Recuperacion de passkeys en contexto largo: el autor verifica needles a 32k, 64k y 128k con 3/3 aciertos, lo que habilita casos de busqueda y recuperacion sobre corpus extensos.

## Benchmarks y rendimiento

Evaluacion frente al modelo base desquantizado a fp32 sobre 101 ventanas de 2.048 tokens en un conjunto multi-dominio reservado:

| Particion | Ventanas | KL (nats/token) | Acuerdo top-1 |
|---|---:|---:|---:|
| agentic | 20 | 0,16862 | 93,58 % |
| code | 18 | 0,01118 | 96,94 % |
| general_chat | 19 | 0,03422 | 95,27 % |
| math_reasoning | 20 | 0,03615 | 95,78 % |
| multilingual | 24 | 0,01772 | 94,83 % |
| **Agregado** | **101** | **0,05319** | **95,23 %** |

- Ratio de perplejidad frente a la fuente fp32: 1,0061; aceptacion esperada de tokens: 0,9556.
- Paridad en contexto largo (A8 sdot4 por defecto frente a A16 v_dot2, 6 pasajes, 23.985 tokens): perplejidad total 4,3114 frente a 4,3136 (+0,052 %); needles 3/3 PASS a 32k, 64k y 128k.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 14,23 GiB en disco; con cache KV y overhead de serving, el autor recomienda --gpu-memory-utilization 0.92, lo que sugiere GPUs con al menos 16 GiB para TP=1 con contexto moderado y 24 GiB o mas para contextos de 180k-262k.
- GPUs objetivo: AMD RDNA2 (gfx1030) con ROCm 7.14; el autor cita RX 6800/6900 y equivalentes. No se documenta soporte para CUDA ni para RDNA3/RDNA4.
- Configuracion multi-GPU: TP=2 con DSpark K=2 alcanza 760k de contexto; TP=2 sin DSpark llega a 1M.
- Cabe en GPU de consumo: si, en GPUs AMD RDNA2 con 16 GiB o mas, usando cuantizacion de 3,5 bpw y dtype float16.
- Opciones de despliegue: vllm-rdna (repositorio opengfx1030/vllm-rdna, rama rdna_extras) con recetas tp1, tp1-dspark, tp1-rust, tp2 y tp2-rust; imagen Docker ghcr.io/opengfx1030/vllm-rdna:nightly.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo se documenta la mejora relativa de DSpark y el impacto despreciable del modo a8 frente a a16 en perplejidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Inkling-2-Mini-HI2-3.5bpw | 4,65 B en safetensors (24,46 B en expertos del base) | hasta 1M (TP=2) | 3,5 bpw INT3/INT4 | Apache 2.0 | AMD RDNA2 (ROCm) |
| thinkingmachines/Inkling-2-Mini (original) | 24,46 B en expertos | no disponible | NVFP4/MXFP8 + BF16 | Apache 2.0 | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la unica comparacion posible es contra el propio modelo base en su version fp32.

## Limitaciones y advertencias

- La particion agentica presenta la mayor divergencia (KL de 0,16862 nats/token frente a 0,011-0,036 en el resto), por lo que el rendimiento en tareas de agente puede degradarse mas que en otros dominios.
- Los kernels nativos de serving estan dirigidos exclusivamente a AMD RDNA2 (gfx1030) con --dtype float16; RDNA2 carece de soporte nativo de BF16, lo que limita el hardware compatible.
- Las recetas *-rust (vllm-rs) funcionan en modo solo texto (--language-model-only), sin vision.
- El checkpoint cuantizado no reproduce exactamente al modelo original: el ratio de perplejidad es 1,0061 y el acuerdo top-1 agregado es del 95,23 %, con un 4,77 % de tokens donde la prediccion difiere.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias habituales de los modelos generativos, agravadas por la cuantizacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no se ofrece un listado explicito; solo se evalua una particion multilingue sin detallar lenguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de desplegar en produccion.
- El checkpoint depende de parches especificos de vllm-rdna (rama rdna_extras); no es portable a vLLM estandar sin adaptacion.
- La cuantizacion a 3,5 bits con mezcla INT3/INT4 puede afectar a tareas de precision numerica alta no cubiertas por la evaluacion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/Inkling-2-Mini-HI2-3.5bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta hi2: https://github.com/BlivionIaG/hi2
- vllm-rdna: https://github.com/opengfx1030/vllm-rdna
- Imagen Docker: ghcr.io/opengfx1030/vllm-rdna:nightly
