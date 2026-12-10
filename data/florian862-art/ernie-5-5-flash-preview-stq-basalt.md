# florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-STQ-Basalt es una cuantizacion comunitaria no oficial del modelo ERNIE-5.5-Flash-Preview de Baidu, empaquetada en el formato de fichero unico `.basalt` para el motor de inferencia Basalt. El modelo base es un transformer de mezcla de expertos (MoE) con 42 capas MoE y 512 expertos enrutados por capa, orientado a generacion de texto en ingles y chino. Este paquete concreto reduce los expertos enrutados de BF16 a un promedio de 2.500 bits por peso (bpw) mediante la tecnica STQ-Trellis `PAIR1` (variante v8), mientras preserva intactas las secciones densas y el drafter especulativo del pack base.

El autor del repositorio es el usuario florian862-art, que actua como cuantizador independiente y no esta afiliado a Baidu ni a los mantenedores de Basalt. El proposito declarado del repositorio es puramente experimental: sirve como banco de pruebas para el soporte de packs STQ `PAIR1` en modelos `ernie55`, que el motor Basalt upstream todavia no soporta. No se ha realizado ningun ajuste fino ni reentrenamiento; solo cuantizacion y reempaquetado de contenedor.

El interes de esta ficha es doble: por un lado documenta el estado de la cuantizacion extrema de un MoE de gran tamano (108,1 GB en total), y por otro advierte de que se trata de un artefacto de pruebas sin evaluacion publicada. La relevancia practica es limitada hasta que el motor de destino implemente el soporte necesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas MoE, 512 expertos enrutados por capa, gate/up/down de 2048x2048); incluye secciones densas HCA, MLA-DSA, Lightning Indexer, capa densa 0, expertos compartidos, proyecciones latentes, embeddings y cabeza; drafter especulativo DSpark de 3 etapas SWA-mHC con cabeza Markov y de confianza |
| Parametros totales | no disponible (el pack pesa 108,1 GB en total con 2.500 bpw promedio en expertos) |
| Parametros activos | no disponible (MoE con 512 expertos enrutados por capa, pero sin dato de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ-Trellis `PAIR1` v8 a 2.500 bpw promedio en expertos enrutados; secciones densas en Q8_0 / BF16 / F32; bloque-16 LDLQ (metodo EXL3) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (con avisos de modificacion y atribucion; copyright de Baidu) |
| Formato de pesos | `.basalt` (fichero unico); contiene pesos convertidos, tokenizer y metadatos del pack |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview es un transformer de mezcla de expertos con 42 capas MoE, cada una con 512 expertos enrutados de proyecciones gate/up/down de 2048x2048. Ademas de los expertos, el checkpoint incluye componentes densos: atencion HCA, MLA-DSA, un Lightning Indexer, una capa densa inicial, expertos compartidos, proyecciones latentes, embeddings y cabeza de salida. El pack incorpora tambien un drafter especulativo DSpark de tres etapas SWA-mHC con cabeza Markov y de confianza, lo que sugiere decodificacion especulativa integrada en el modelo base.

Sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporciona informacion en la model card de este repositorio; habria que consultar la documentacion de Baidu. En cuanto a este pack concreto, no se ha realizado ningun ajuste fino ni reentrenamiento: la unica transformacion es la cuantizacion de los expertos enrutados desde BF16 puro hasta 2.500 bpw promedio mediante STQ-Trellis `PAIR1` (v8), calibrada sobre un corpus permisivo de licencias CC0-1.0, MIT y Apache-2.0. Las secciones densas (11,08 GiB), el drafter DSpark (10,28 GiB) y el tokenizer y metadatos (0,04 GiB) se preservan bit a bit desde el pack base `florian862-art/ERNIE-5.5-Flash-Preview-Basalt`. Los expertos cuantizados ocupan 79,24 GiB del total.

## Capacidades

- Generacion de texto en ingles y chino, segun los idiomas declarados en la model card.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base ERNIE-5.5-Flash-Preview, aunque no documentadas de forma explicita en este repositorio.
- Decodificacion especulativa: el pack incluye el drafter DSpark de tres etapas, pensado para acelerar la generacion mediante propuestas de tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizacion extrema en MoE: el pack sirve para medir la degradacion de calidad de un MoE de 42 capas y 512 expertos al comprimir los expertos a 2.500 bpw, comparando contra el checkpoint BF16 original en tareas de generacion de texto en ingles y chino.
- Pruebas de integracion del motor Basalt: util para que los desarrolladores del motor validen la carga, el layout `experts.layout` v8 y la verificacion de digests SHA-256 por seccion antes de habilitar soporte oficial para `ernie55`.
- Desarrollo de tooling de conversion: sirve como referencia de como se estructura un pack `.basalt` con secciones mixtas (expertos cuantizados, densos preservados, drafter y tokenizer) para construir conversores de otros modelos.
- Investigacion sobre decodificacion especulativa: permite experimentar con el drafter DSpark preservado intacto mientras se varia la precision de los expertos, aislando el efecto de la cuantizacion en la tasa de aceptacion de tokens propuestos.
- Reproducibilidad de cuantizaciones comunitarias: el repositorio incluye hashes SHA-256 y un fichero NOTICE con la trazabilidad de modificaciones, lo que facilita auditorias de packs derivados en entornos de investigacion.
- Banco de pruebas de calibracion: el corpus de calibracion permisivo (CC0-1.0, MIT, Apache-2.0) permite reproducir el proceso en otros modelos sin restricciones de licencia sobre los datos de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion y la documentacion estan en curso y que el upload es solo para pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.basalt` pesa 108,1 GB (100,64 GiB), por lo que se necesita al menos esa cantidad de memoria para cargarlo completo, mas overhead de runtime y cache KV. En la practica, se requieren varios aceleradores o memoria unificada de gama alta.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el despliegue requiere configuraciones multi-GPU de centro de datos (por ejemplo, varias A100 o H100), aunque no se confirma soporte.
- Cabe en consumer GPU: no, el pack de 108,1 GB no cabe en GPUs de consumo convencionales (24 GB o menos).
- Opciones de despliegue: el formato `.basalt` esta disenado para el motor Basalt (https://github.com/jesdga95/basalt). vLLM, llama.cpp, Ollama o TGI no soportan este contenedor segun la informacion disponible. Ademas, el soporte de packs STQ `PAIR1` para `ernie55` no existe todavia en Basalt upstream.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-STQ-Basalt (este) | no disponible (MoE 42 capas x 512 expertos) | no disponible | STQ-Trellis `PAIR1` 2.500 bpw | Apache-2.0 | Pack experimental, motor sin soporte aun |
| baidu/ERNIE-5.5-Flash-Preview | no disponible | no disponible | BF16 | Apache-2.0 | Checkpoint oficial |
| florian862-art/ERNIE-5.5-Flash-Preview-Basalt | no disponible | no disponible | Secciones densas Q8_0/BF16/F32, expertos sin cuantizar en este pack | Apache-2.0 | Pack base en formato `.basalt` |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Caracter experimental: el repositorio se declara como banco de pruebas; no debe usarse en produccion.
- Falta de soporte en el motor: Basalt upstream no soporta todavia packs STQ `PAIR1` para `ernie55`, por lo que el pack no es funcional sin parches o desarrollo adicional.
- Sin evaluacion publicada: no hay benchmarks ni comparaciones de calidad frente al checkpoint BF16, por lo que se desconoce la degradacion introducida por la cuantizacion a 2.500 bpw.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado en este pack.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Limitaciones de idioma: solo ingles y chino declarados; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: Apache-2.0 con copyright de Baidu; el pack incluye avisos de modificacion (secciones 4(b) y 6) y un fichero NOTICE. Conviene revisar la licencia oficial del modelo base antes de cualquier uso comercial.
- Atribucion: el pack es no oficial y no esta afiliado ni respaldado por Baidu, los mantenedores de Basalt, beamivalice/Sushi ni Turboderp/ExLlamaV3.
- Integridad: el fichero incluye hashes SHA-256 por seccion y global; se recomienda verificarlos antes de cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pack base en formato Basalt: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Formato STQ `PAIR1` y codebook: https://github.com/beamivalice/sushi
- Perfil del autor del formato STQ: https://huggingface.co/beamster
- Metodo EXL3 Block-16 LDLQ: https://github.com/turboderp-org/exllamav3
- Fichero NOTICE del pack: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/NOTICE
- Licencia: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/LICENSE
