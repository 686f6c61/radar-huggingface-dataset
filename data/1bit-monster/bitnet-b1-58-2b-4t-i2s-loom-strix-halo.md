# 1bit-MONSTER/BitNet-b1.58-2B-4T-I2S-Loom-Strix-Halo

## Resumen

BitNet-b1.58-2B-4T-I2S-Loom-Strix-Halo es una distribucion de runtime especifica para hardware de 1bit-MONSTER sobre el modelo Microsoft BitNet b1.58 2B-4T, un transformer de 2.412.820.480 parametros entrenado con pesos ternarios (b1.58). El repositorio no modifica el modelo: entrega el GGUF original de Microsoft (formato I2_S) junto con 11 kernels de computo escritos en AMD Loom para ejecutar la decodificacion de los pesos ternarios directamente en GPU Radeon, con soporte para gfx1151 (Strix Halo) y gfx1201 (RX 9070 XT).

La relevancia de este release es la velocidad alcanzada en hardware de consumo AMD: 152,34 tok/s en un Ryzen AI Max+ 395 (Radeon 8060S) y 306,34 tok/s en una RX 9070 XT, con 6,56 ms/token y 3,26 ms/token respectivamente, sin necesidad de GPU discreta en el caso de Strix Halo ni de conversion previa del modelo. El modelo base tiene una ventana de contexto oficial de 4096 tokens, aunque este runtime experimental la limita a 512 tokens totales y a generacion greedy a un unico request.

Se trata, por tanto, de un artefacto de inferencia acoplado a plataforma (Linux, ROCm con cabeceras HIP, compilador C++17) mas que de un checkpoint generalista. La licencia del modelo subyacente es MIT y el runtime de 1bit-MONSTER se publica bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (BitNet b1.58); 30 capas y 210 matrices de proyeccion segun el README |
| Parametros totales | 2.412.820.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en este runtime (limite del decoder experimental); la model card remite a la ficha de Microsoft para el contexto oficial del modelo base |
| Tipos de cuantizacion | I2_S (empaquetado ternario a 2 bits por codigo) en este repo; en los caminos CPU del autor se menciona TQ2_0 importado desde I2_S y F16 convertido desde BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (modelo y GGUF); Apache-2.0 para el runtime de 1bit-MONSTER |
| Formato de pesos | GGUF con layout I2_S propio; el GGUF completo ocupa 1.187.801.280 bytes y el repo pesa 1,2 GB |

## Arquitectura y entrenamiento

El modelo base es BitNet b1.58 2B-4T de Microsoft, un transformer de 30 capas con pesos ternarios en sus matrices de proyeccion. Segun los datos del README, las 210 matrices de proyeccion contienen 2.084.044.800 pesos ternarios, que a dos bits por codigo ocupan 521.011.200 bytes antes de escalas. El decoder de este repositorio desempaqueta los pesos dentro de los propios kernels de proyeccion y fusiona las proyecciones gate, ReLU al cuadrado y up en un unico lanzamiento de GPU.

El entrenamiento no lo documenta la model card proporcionada: no se indican volumenes de tokens, composicion del dataset, ni fases de RLHF o DPO; esos datos corresponden a la ficha de Microsoft/bitnet-b1.58-2B-4T. La informacion tecnica aportada aqui describe el runtime: 11 kernels de computo en AMD Loom para gfx1151 y gfx1201, un decoder standalone que usa HIP para gestion de memoria y despacho, soporte de streaming SSE, generacion greedy y un maximo de 512 tokens totales. Se realizaron 330 comparaciones de proyeccion y fusion mas 17 comprobaciones auxiliares con resultado favorable, aunque el propio autor aclara que esas verificaciones numericas no miden la calidad general del modelo.

## Capacidades

- Generacion de texto en ingles (pipeline text-generation, tag conversational).
- Razonamiento y continuacion de historias: los benchmarks del autor usan continuaciones greedy de una historia de Arctic.
- Chat multi-turno basico a traves del decoder local, limitado a 512 tokens totales y temperatura cero.
- Streaming de tokens por SSE en el servidor HTTP local incluido.
- Ejecucion de inferencia ternaria nativa sobre GPU Radeon via HIP y kernels Loom.
- Integracion opcional con Lemonade mediante el motor onebit, que lanza el worker como proceso hijo y valida el checkpoint local por arquitectura, tamano y SHA-256.
- No soporta tool calling ni function calling: la model card indica explicitamente que el decoder no dispone de herramientas ni de filtro de seguridad integrado.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Inferencia local de baja latencia en equipos con Ryzen AI Max+ 395: el modelo alcanza 152,34 tok/s en Radeon 8060S sin GPU discreta, lo que lo hace adecuado para generacion de texto interactiva en un portatil o mini-PC con Linux y ROCm.
- Prototipado rapido de generacion greedy en GPU Radeon RX 9070 XT: con 306,34 tok/s y 3,26 ms/token, sirve para experimentos de decodificacion en un solo flujo donde la reproducibilidad importa (las 20 ejecuciones medidas produjeron los mismos 128 token IDs).
- Validacion de calidad de cuantizacion ternaria en CPU: los caminos portables publicados por el mismo autor miden perplejidad de 16,7173 ± 0,7552 para TQ2_0 importado desde I2_S en los primeros 17 fragmentos de 512 tokens de WikiText-2 test.
- Benchmarking de kernels AMD Loom: el repositorio incluye bench.py para continuaciones greedy y comparativas de proyeccion y fusion, util para quien desarrolle kernels HIP o Loom sobre gfx1151/gfx1201.
- Integracion en una receta de Lemonade: el worker se registra como chat worker de Loom, se verifica la carga, el chat JSON y el streaming, y se descarga el modelo en una instancia aislada.
- Demostraciones de chat sin GPU discreta: el pipeline de descarga con hf download, entorno virtual Python y build.sh gfx1151 permite levantar un servidor HTTP local para pruebas de asistente conversacional en ingles.
- Estudio comparativo de arquitecturas ternarias: usar el GGUF-IO2_S original junto con el runtime permite medir el impacto del desempaquetado ternario en la latencia de decodificacion respecto a formatos convertidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos numericos son mediciones de decodificacion del runtime y una comprobacion de perplejidad en CPU.

| GPU | Target Loom | Decodificacion mediana | ms/token | Rango (tok/s) |
| --- | --- | ---: | ---: | ---: |
| Strix Halo, Ryzen AI Max+ 395, Radeon 8060S | gfx1151 | 152,34 tok/s | 6,56 | 152,00–153,34 |
| Radeon RX 9070 XT | gfx1201 | 306,34 tok/s | 3,26 | 283,70–307,17 |

| Comprobacion adicional | Resultado |
|---|---|
| Perplejidad TQ2_0 importado desde I2_S (CPU, 4 hilos, 17 fragmentos de 512 tokens de WikiText-2 test) | 16,7173 ± 0,7552 |
| Perplejidad F16 desde el checkpoint BF16 de Microsoft (mismo protocolo) | 16,7317 ± 0,7565 |
| Verificaciones de proyeccion/fusion | 330 comparaciones y 17 comprobaciones auxiliares superadas |

Metodologia de las mediciones de decodificacion: un calentamiento y diez continuaciones greedy por GPU, un solo flujo, sin reutilizacion de prefijo; el tiempo incluye seleccion de token y transferencia a host y excluye prefill y primer token. El enrutamiento HTTP y Lemonade queda fuera del cronometro.

## Requisitos de hardware

- GPU recomendadas: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) o Radeon RX 9070 XT (gfx1201). Son los dos unicos targets Loom documentados.
- GPU consumer: si, en ambos casos. El modelo cabe en Strix Halo sin GPU discreta y en la RX 9070 XT, con tamanos de GGUF de 1.187.801.280 bytes.
- VRAM estimada: no disponible de forma explicita; el peso ternario empaquetado es de 521.011.200 bytes antes de escalas mas las capas no ternarias.
- Requisitos de software: Linux, SDK de ROCm con cabeceras y librerias HIP, compilador C++17, Python, CLI de Hugging Face y hrx-loom==0.2.0; variable ROCM_PATH apuntando al prefijo del SDK.
- Compilacion: bash build.sh gfx1151 (o gfx1201 para la RX 9070 XT) y bash host.sh; existe guia de compilacion cruzada y servidor HTTP local en RUN.md.
- Opciones de despliegue: decoder standalone de 1bit-MONSTER (one request, greedy, 512 tokens, streaming SSE) o integracion en Lemonade via el motor onebit; tambien existen caminos CPU portables a traves de un fork de llama.cpp con runtime ReLU² a condicion de compuerta.
- Latencia y throughput: 6,56 ms/token en Strix Halo y 3,26 ms/token en RX 9070 XT segun las mediciones del autor; la RX 9070 XT decodifica 2,01 veces mas rapido con el prompt de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/BitNet-b1.58-2B-4T-I2S-Loom-Strix-Halo | 2.412.820.480 | 512 tokens en este runtime | 152,34 tok/s (gfx1151), 306,34 tok/s (gfx1201), perplejidad CPU 16,7173 | MIT (modelo) / Apache-2.0 (runtime) | Hugging Face, 759 descargas, 0 likes a fecha de la ficha |
| microsoft/bitnet-b1.58-2B-4T-gguf | mismo modelo base | no disponible aqui | no disponible en la informacion proporcionada | MIT | Hugging Face, modelo base original del que procede este GGUF |
| Caminos CPU portables de 1bit-MONSTER (TQ2_0 y F16 sobre llama.cpp) | mismo modelo base | no disponible | perplejidad 16,7173 ± 0,7552 (TQ2_0) y 16,7317 ± 0,7565 (F16) | Apache-2.0 (runtime) | Repositorios y PRs del autor en GitHub |

## Limitaciones y advertencias

- Es un release experimental de runtime para plataforma concreta: el decoder standalone admite un unico request, generacion greedy y 512 tokens totales, y no soporta herramientas ni filtro de seguridad.
- Requiere Linux con ROCm, compilador C++17 y los targets gfx1151 o gfx1201; no se documenta soporte para NVIDIA, macOS ni Windows en este repositorio.
- El layout I2_S es un formato GGUF propio: hay que usar el decoder incluido, no un runner generico.
- La perplejidad de 16,7173 ± 0,7552 se midio solo en los modelos CPU convertidos, no en el worker de GPU; el autor lo advierte explicitamente.
- Las verificaciones numericas (330 proyecciones y 17 auxiliares) no miden calidad general del modelo.
- Idioma unico: ingles. No se garantiza respuesta correcta en castellano ni en otros idiomas.
- Riesgo de alucinacion y de contenido incorrecto o danino: la propia model card remite a la ficha de Microsoft para usos previstos y limitaciones.
- Licencia MIT en el modelo y el GGUF, con Apache-2.0 en el runtime; se debe conservar la atribucion a Microsoft y a 1bit-MONSTER.
- Sin datos de sesgo publicados en la informacion disponible.
- El modelo base BitNet b1.58 2B-4T tiene 2,4 miles de millones de parametros, por lo que su calidad de razonamiento y codigo no es comparable a modelos de mayor escala; no se han publicado benchmarks que lo respalden aqui.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/BitNet-b1.58-2B-4T-I2S-Loom-Strix-Halo
- Modelo base GGUF de Microsoft: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-gguf
- Revision concreta del GGUF: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-gguf/tree/a1f2f1c765812aa8af3f6eda4a313707064bba15
- Tokenizer: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-bf16/tree/276681394656abdadb8e80e5b2c3db5e5d7fcaff
- Model card del modelo base: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-gguf
- Fuente de los kernels: https://github.com/1bit-MONSTER/loom-kernels/tree/main/bitnet-i2s
- Motor de 1bit-MONSTER: https://github.com/1bit-MONSTER/engine
- Integracion en Lemonade (PR): https://github.com/1bit-MONSTER/engine/pull/4922
- Instrucciones de registro de workers: https://github.com/1bit-MONSTER/engine/blob/main/docs/lemonade.md#installed-loom-chat-workers
- Caminos de conversion portables (PR): https://github.com/1bit-MONSTER/engine/pull/4924
- Fork de llama.cpp con runtime ReLU² a condicion de compuerta: https://github.com/1bit-MONSTER/llama.cpp/pull/780
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos y metodologia: https://1bit.gg/models.html y https://1bit.gg/bench.html
- Notas de laboratorio semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
