# Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX

## Resumen

Muse-Glimmer-1.5-30B-oQ4e-MLX es una cuantizacion de precision mixta en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Avifenesh. El modelo original es un modelo de imagen-texto a texto (pipeline `image-text-to-text`) de 30.000 millones de parametros, y esta version lo comprime a 4 bits con grupos de 128 para el grueso de las capas, elevando a 5 y 6 bits 103 modulos sensibles (98 a 5 bits y 5 a 6 bits, ambos con grupo 64). El resultado ocupa 16,55 GiB en disco y esta pensado para ejecutarse en un Mac de 48 GB de memoria unificada.

La relevancia de esta publicacion radica en su metodo de calibracion: el cuantizador oQ4e de oMLX produce una divergencia KL respecto al BF16 de 0,0343, frente a 0,0559 de la cuantizacion INT4 entrenada por Meta, con un 94,09 % de coincidencia en el token superior frente al 92,30 % de la version de Meta. Ademas, la torre de vision se toma directamente de la version INT4 de Meta, con codigos identicos byte a byte. El modelo conserva la licencia Apache 2.0 del original y la politica de uso de Meta.

Al tratarse de una cuantizacion derivada, no incorpora entrenamiento nuevo: hereda las capacidades del modelo base (lenguaje, codigo, 8 idiomas, llamadas a herramientas y vision) y anade una capa de optimizacion de despliegue en Apple Silicon mediante MLX, con soporte de decodificacion especulativa mediante un drafter DFlash-2 y cache KV de 8 bits para contextos de hasta casi un millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + torre de vision); arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 988.218 tokens medidos con cache KV de 8 bits (limite maximo del base no disponible) |
| Tipos de cuantizacion | 4 bits con grupo 128 en la base; 98 modulos a 5 bits y 5 modulos a 6 bits con grupo 64 (precision mixta calibrada oQ4e); torre de vision INT4 de Meta |
| Idiomas soportados | 8 idiomas evaluados en la calibracion (lista concreta no disponible) |
| Licencia | Apache 2.0 (con politica de uso de Meta, `USAGE_POLICY.md`) |
| Formato de pesos | MLX safetensors (16,55 GiB en disco; repo de 17,8 GB) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo, sino que cuantiza el release BF16 de Muse-Glimmer-1.5-30B (revision `4bc2b405`) mediante el cuantizador de precision mixta calibrada oQ4e de oMLX. La estrategia asigna 4 bits con grupo 128 a la mayoria de las capas y sube a 5 o 6 bits (grupo 64) a 103 modulos identificados como sensibles durante la calibracion, cuyo informe se incluye como `oq_imatrix_report.json`. La torre de vision se injerta desde la version INT4 oficial de Meta (revision `a40eef96`) con codigos identicos byte a byte, usando las herramientas `myron quant import-glimmer` y `myron quant graft-glimmer-vision` del repositorio myron, con hashes de verificacion en `myron-graft.json`.

La evaluacion de calidad se realizo sobre 32.704 posiciones retenidas que cubren prosa, codigo, 8 idiomas y llamadas a herramientas, comparando frente al BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta version es la combinacion de cuantizacion calibrada por capas con decodificacion especulativa mediante el drafter DFlash-2, que eleva el rendimiento de decodificacion hasta 40,5 tokens por segundo en un M5 Pro.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 988.218 tokens medidos).
- Comprension de imagenes: lectura de texto en imagenes, interpretacion de posiciones, colores y manejo de imagenes anchas y altas (verificado en tarjetas de diseno).
- Generacion de codigo, segun la evaluacion de calidad sobre posiciones de codigo.
- Llamadas a herramientas (tool calls), incluidas en el conjunto de evaluacion de calibracion.
- Capacidades multilingues en 8 idiomas (lista concreta no disponible).
- Decodificacion especulativa con drafter DFlash-2 para acelerar la inferencia.
- Cache KV cuantizada a 8 bits (affine8) para contextos largos.
- Cache de prefijos con persistencia en SSD entre turnos y reinicios del servidor.
- No se ha verificado la entrada de video.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo permite introducir prompts de casi un millon de tokens con cache KV de 8 bits (29 GB de pico de memoria medidos), adecuado para procesar libros, informes o expedientes completos con figuras en una sola pasada.
- Asistentes conversacionales de largo alcance en Mac: con cache de prefijos persistente (262 s en frio para 91.345 tokens, 2,4 s en el siguiente turno y 1,7 s tras reiniciar el servidor), el coste de lectura inicial se amortiza en conversaciones multi-turno.
- Procesamiento de tarjetas de diseno y maquetas: la torre de vision se ha verificado en lectura de texto, posiciones y colores, lo que lo hace util para extraer contenido estructurado de capturas de interfaz o material grafico.
- Generacion y revision de codigo asistida: la calibracion cubre posiciones de codigo y llamadas a herramientas, por lo que puede integrarse en flujos de autocompletado o agentes de programacion locales.
- Agentes con llamadas a herramientas en local: el soporte de tool calls evaluado en la calibracion permite construir agentes que consulten APIs o ejecuten acciones dentro de un entorno privado en Apple Silicon.
- Despliegue de bajo coste en estaciones de trabajo Mac: con 20 GB cargados con el drafter y 6,4 GB por millon de tokens de contexto, cabe en un Mac de 48 GB, evitando el alquiler de GPU en la nube para cargas moderadas.
- Traduccion y atencion multilingue: los 8 idiomas evaluados en la calibracion permiten tareas de traduccion y atencion al cliente en esos idiomas, aunque la lista exacta no esta publicada.

## Benchmarks y rendimiento

Calidad medida sobre 32.704 posiciones retenidas (prosa, codigo, 8 idiomas, tool calls) frente al BF16, en un M5 Pro de 64 GB con oMLX 0.8.7 (PR #6641) y MLX 0.32.5:

| Modelo | KL a BF16 | Mismo token superior | Perplejidad |
|---|---|---|---|
| BF16 | 0 | 100 % | 3,999 |
| Meta INT4 tal como se entreno | 0,0559 | 92,30 % | 4,137 |
| Este repo (oQ4e) | 0,0343 | 94,09 % | 4,082 |

Rendimiento medido:

| Metrica | Valor |
|---|---|
| Decodificacion con drafter DFlash-2 (8 tareas mixtas) | Hasta 40,5 tok/s |
| Decodificacion con INT4 de grupo 128 antes del fix #6641 | 22,6 tok/s |
| Decodificacion con INT4 de grupo 128 tras el fix #6641 | 45,1 tok/s |
| Prompt de 988.218 tokens, cache KV 8 bits | Pico de memoria 29 GB; prefill en frio 131 tok/s (2 h 05 min); decodificacion 9,9 tok/s |
| Prompt de 91.345 tokens | 262 s en frio; 2,4 s en el siguiente turno; 1,7 s tras reiniciar el servidor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 16,55 GiB en disco; aproximadamente 20 GB cargados con el drafter; 6,4 GB adicionales por millon de tokens de contexto con cache KV de 8 bits.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor lo dimensiona para un Mac de 48 GB y las mediciones se hicieron en un M5 Pro de 64 GB.
- Cabe en GPU de consumo: si, en Mac de 48 GB o superiores; no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: oMLX 0.8.7 con el PR #6641 (requerido para el rendimiento correcto con pesos de grupo 128), MLX 0.32.5; el drafter DFlash-2 se configura como modelo borrador con la cuantizacion en carga desactivada.
- Latencia y throughput: hasta 40,5 tok/s de decodificacion con drafter; 131 tok/s de prefill en frio a casi un millon de tokens y 9,9 tok/s de decodificacion a esa profundidad.
- Ajustes necesarios: para sesiones largas o multiples sesiones simultaneas en un Mac de 48 GB hay que elevar el limite de memoria de la GPU (`iogpu.wired_limit_mb`); configurar la cache KV en affine8 a 8 bits y dar al servidor un directorio de cache en SSD. Muestreo recomendado: temperatura 1,0, top_p 0,95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL a BF16 / mismo token) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (oQ4e MLX) | 30B (cuantizado mixto 4/5/6 bits) | Hasta 988.218 tokens medidos | 0,0343 / 94,09 % | Apache 2.0 | Hugging Face, formato MLX |
| Meta Muse-Glimmer-1.5-30B-INT4 | 30B (INT4) | no disponible | 0,0559 / 92,30 % | Apache 2.0 | Hugging Face, formato INT4 |
| Muse-Glimmer-1.5-30B BF16 | 30B | no disponible | 0 / 100 % (referencia) | Apache 2.0 | Hugging Face, BF16 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion derivada: la calidad queda por debajo del BF16 (perplejidad 4,082 frente a 3,999, y 94,09 % de coincidencia en el token superior), aunque mejora a la INT4 de Meta.
- No se ha verificado la identidad codiciosa (greedy identity) con el drafter en esta compilacion; si se mantiene en la importacion INT4.
- No se ha probado la entrada de video.
- No se han probado tres sesiones simultaneas a contexto completo; una sola sesion medida ronda los 40 GB, por lo que un Mac de 48 GB necesita elevar el limite de memoria de la GPU y no se ha ejecutado en ese hardware.
- Requiere oMLX con el PR #6641: sin ese parche, el rendimiento con pesos de grupo 128 cae de 45,1 a 22,6 tok/s.
- El prefill en frio de prompts de casi un millon de tokens tarda 2 h 05 min; solo es viable con cache de prefijos persistente.
- La licencia Apache 2.0 viene acompanada de la politica de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- La lista exacta de los 8 idiomas soportados no esta publicada.
- El recuento de parametros de 30B procede del nombre del modelo base y no esta verificado.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion disponible; son los heredados del modelo base de Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version INT4 de Meta (torre de vision): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash-2: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128
- Pull request de oMLX: https://github.com/jundot/omlx/pull/6641
- Repositorio myron: https://github.com/avifenesh/myron
