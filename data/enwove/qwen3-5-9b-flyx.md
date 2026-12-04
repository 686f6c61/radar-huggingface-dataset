# Enwove/Qwen3.5-9B-flyx

## Resumen

Qwen3.5-9B-flyx es un empaquetado del modelo Qwen3.5-9B de Alibaba Qwen, preparado por Enwove para su motor de inferencia flyx. No se trata de un modelo nuevo ni de un reentrenamiento: el repositorio distribuye los pesos del GGUF original (procedente de unsloth/Qwen3.5-9B-MTP-GGUF) en un formato propietario `.flyx`, un fichero por cada nivel de cuantizacion, conservando byte a byte los pesos y anadiendo la capa MTP (multi-token prediction) que flyx emplea para decodificacion especulativa.

El objetivo es claro y acotado: hacer que un modelo de 9B parametros con contexto de 256K quepa y funcione con velocidad razonable en tarjetas graficas de gama consumer pequenas, en concreto 8 GB (RTX 5060 Ti) y 12 GB (RTX 5070), incluyendo el caso de que la GPU este ademas alimentando un monitor. Es la alternativa de Enwove para equipos que no pueden alojar su Qwen3.8-27B-flyx.

Es relevante ahora porque la decodificacion especulativa con cabezas MTP integradas en el propio modelo permite acelerar la generacion sin un modelo borrador separado, y porque el autor publica mediciones de velocidad y de perdida de calidad (KL) por nivel de cuantizacion sobre hardware real. Conviene senalar que, en el momento de redactar esta ficha, el repositorio solo contiene el README: los ficheros `.flyx` estan pendientes de subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3.5-9B); incluye capa MTP para decodificacion especulativa |
| Parametros totales | 9B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (segun la model card, todos los niveles conservan el contexto nativo con MTP) |
| Tipos de cuantizacion | UD-IQ3_XXS, Q4_K_M, Q6_K, Q8_0 (un fichero `.flyx` por nivel) |
| Idiomas soportados | no disponible en la informacion; la evaluacion KL cubre codigo, ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | `.flyx` (contenedor propio de flyx que embebe el GGUF y la capa MTP) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica los pesos: los empaqueta. La arquitectura subyacente es la del Qwen3.5-9B original, un transformer denso de 9B parametros, del que la model card no detalla numero de capas, dimension oculta ni composicion del dataset de entrenamiento. Lo que anade el empaquetado es la capa MTP del GGUF de unsloth, que flyx usa como cabecera de borrador para decodificacion especulativa: el modelo propone varios tokens por paso y los verifica, lo que explica las velocidades de decodificacion reportadas.

El autor documenta el procedimiento de medicion en el directorio `bench/tiers/` del repositorio de flyx, con mediciones realizadas el 30 de noviembre de 2026 sobre tarjetas reales con 32 GB de RAM, la mitad reservada para la cache K/V de flyx. La metrica de calidad es la divergencia KL frente al modelo sin cuantizar, calculada sobre codigo, texto en ingles y texto en chino. No se aportan datos sobre RLHF, DPO ni numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3.5-9B base, si bien la model card no las enumera.
- Generacion de codigo: la evaluacion de calidad KL incluye codigo como dominio de referencia, lo que indica que el modelo se considera apto para ese uso.
- Contexto largo: ventana de 256K tokens conservada en todos los niveles de cuantizacion, adecuada para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa con MTP: aceleracion de la generacion integrada en el propio fichero, sin necesidad de un modelo borrador aparte.
- Multilingue: la evaluacion cubre ingles y chino; el resto de idiomas no esta documentado.
- Tool calling, function calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 8 GB: con el nivel UD-IQ3_XXS (KL 0,099) o Q4_K_M en modo headless (KL 0,013) el modelo cabe en una RTX 5060 Ti y decodifica a 212-226 tok/s, suficiente para autocompletado y refactorizacion interactiva.
- Procesamiento de documentos largos en local: los 256K tokens de contexto permiten analizar contratos, informes o bases de codigo completas sin trocear, en una maquina con una sola GPU de 12 GB (nivel Q6_K, KL 0,0027).
- Agente conversacional multi-turno en hardware consumer: la ventana de contexto y la velocidad de decodificacion (hasta 259 tok/s en RTX 5070 con Q6_K) permiten mantener sesiones largas con historial extenso sin degradacion perceptible de latencia.
- Despliegue en equipos con pantalla conectada a la GPU: el autor reserva 2,5 GiB para el escritorio, y los niveles estan dimensionados para ese escenario, lo que facilita usar el modelo en un puesto de trabajo normal en lugar de un servidor dedicado.
- Prototipado y evaluacion de pipelines de inferencia: util para comparar el rendimiento de flyx frente a llama.cpp u otros motores con el mismo modelo base y las mismas cuantizaciones.
- Traduccion y generacion de contenido en ingles y chino: son los idiomas cubiertos por la evaluacion de calidad del autor, por lo que son los usos con mayor respaldo documental.
- Sustitucion de Qwen3.8-27B-flyx cuando no hay VRAM: en una tarjeta de 12 GB sin pantalla, el autor indica que el 27B tambien cabe con cuantizaciones muy bajas (UD-IQ3_XXS con 32K o UD-IQ2_S con 256K) y menor perplejidad, por lo que el 9B es la opcion cuando se prefiere mayor velocidad o menor perdida de calidad.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K). Si publica mediciones de calidad por cuantizacion (KL frente al modelo sin cuantizar, menor es mejor) y velocidad de decodificacion:

| Tarjeta | Nivel | KL | tok/s |
|---|---|---|---|
| 8 GB (RTX 5060 Ti) | UD-IQ3_XXS | 0,099 | 226 |
| 8 GB headless (RTX 5060 Ti) | Q4_K_M | 0,013 | 212 |
| 12 GB (RTX 5070) | Q6_K | 0,0027 | 259 |
| 12 GB headless (RTX 5070) | Q8_0 | 0,0012 | 210 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: los niveles estan disenados para 8 GB (UD-IQ3_XXS con pantalla; Q4_K_M sin pantalla) y 12 GB (Q6_K con pantalla; Q8_0 sin pantalla).
- Reserva de pantalla: una GPU que alimenta un monitor retiene 2,5 GiB para el escritorio y otros programas; en modo headless no se reserva nada.
- RAM del sistema: las mediciones se hicieron con 32 GB, la mitad destinada a la cache K/V de flyx.
- GPU probadas: RTX 5060 Ti (8 GB) y RTX 5070 (12 GB). No hay datos para A100, H100 ni otras tarjetas.
- Cabe en GPU consumer: si, en las tarjetas mencionadas; el nivel Q8_0 en 12 GB headless es el de mayor calidad medido (KL 0,0012).
- Despliegue: mediante el motor flyx (`flyx run Enwove/Qwen3.5-9B-flyx:Q6_K`). Con `flyx-tiers.json` junto a los ficheros y una version de flyx que lo lea, la seleccion de nivel es automatica segun GPU, pantalla y RAM. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para estos ficheros `.flyx`.
- Latencia y throughput: 210-259 tok/s de decodificacion segun tarjeta y nivel, medidos el 30 de noviembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-flyx (Q6_K, 12 GB) | 9B | 256K | 0,0027 | 259 tok/s (RTX 5070) | Apache-2.0 | Repositorio con README; ficheros pendientes de subida |
| Qwen3.8-27B-flyx (UD-IQ3_XXS, 12 GB headless) | 27B | 32K | menor perplejidad que el 9B segun el autor | no disponible | no disponible | no disponible |
| Qwen3.5-9B-MTP-GGUF (unsloth) | 9B | 256K | referencia sin cuantizar | no disponible | Apache-2.0 (heredada) | disponible en Hugging Face |

La comparacion con el 27B es la que aporta el propio autor: en 12 GB headless el modelo mayor tambien cabe, con menor perplejidad pero contexto reducido a 32K en el nivel UD-IQ3_XXS. El 9B se justifica por velocidad y por el contexto completo de 256K. No se dispone de datos para comparar con otros modelos de 9B de la competencia.

## Limitaciones y advertencias

- Estado del repositorio: en el momento de la consulta solo contiene el README; los ficheros `.flyx` estan pendientes de empaquetado y verificacion, por lo que el modelo no es descargable ni ejecutable todavia.
- Dependencia de flyx: el formato `.flyx` es propietario del motor flyx; no se documenta su uso con llama.cpp, Ollama, vLLM u otros runners.
- Perdida de calidad por cuantizacion: el nivel UD-IQ3_XXS presenta KL 0,099, dos ordenes de magnitud peor que Q6_K (0,0027); en 8 GB con pantalla la calidad se resiente de forma apreciable.
- Idiomas: solo se documenta evaluacion en ingles y chino; el rendimiento en castellano no esta medido.
- Sesgos y alucinaciones: no hay informacion especifica en la model card; son los heredados del Qwen3.5-9B base.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no detalla obligaciones de atribucion adicionales ni cambios de licencia respecto al modelo base.
- Trazabilidad: el autor indica que los ficheros empaquetados nombraran el commit de flyx con el que se midieron; hasta entonces no es posible reproducir las cifras de la tabla.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Enwove/Qwen3.5-9B-flyx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF de origen con capa MTP: https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- Motor flyx: https://github.com/enwove/flyx
- Procedimiento de medicion: https://github.com/enwove/flyx/tree/main/bench/tiers
- Repositorio hermano de mayor tamano: https://huggingface.co/Enwove/Qwen3.8-27B-flyx
