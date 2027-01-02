# ManuelLevi/QwenHillclimb

## Resumen

QwenHillclimb es una cuantizacion no oficial de Qwen/Qwen4-35B-A3B (modelo Mixture-of-Experts multimodal image-text-to-text de Qwen, con 35B parametros totales y A3B activos) realizada por Manuel Levi para ejecutarla en una GPU de consumo de 10 GB de VRAM, en concreto una RTX 3080. No es un modelo nuevo ni un fine-tuning: son pesos cuantizados en un formato propietario (`.q4iq`) que solo funciona con su motor homonimo, alojado en GitHub, junto con un proyector multimodal, una tabla de n-gramas y un modelo borrador para decodificacion especulativa.

El problema que aborda es el desajuste entre un MoE de 35B parametros y GPUs consumer de gama media-alta: los pesos completos superan con creces los 10 GB. La solucion pasa por cuantizar los expertos a Q4_K y el resto de capas (atencion, embeddings, norm) en Q6_K, Q8_0 y BF16, ademas de un mecanismo de desalojo de expertos (`evict_net.bin`) que decide que experto sale de la tarjeta, y una tabla `ple.gguf` de 14,1 GB en Q5_0. El repo ocupa 36,8 GB y los metadatos del Hub reportan 20.480.458.752 parametros en los pesos.

Su relevancia es acotada: el propio autor indica que los ficheros solo funcionan con su motor, por lo que su interes practico depende de ese proyecto comunitario. Para desarrolladores que evaluan modelos por encima de su presupuesto de VRAM, es un caso de estudio de tecnicas de cuantizacion agresiva y *offloading* selectivo de expertos, no un artefacto desplegable de forma estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text; derivada de Qwen/Qwen4-35B-A3B (detalle de la arquitectura base no disponible) |
| Parametros totales | 35B segun el nombre del modelo base (20.480.458.752 parametros reportados en los metadatos de pesos del Hub) |
| Parametros activos | A3B, aproximadamente 3B activos (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.q4iq` propietario: expertos Q4_K, resto de capas Q6_K, Q8_0 y BF16; `ple.gguf` en Q5_0; `mmproj.gguf` en BF16; borrador DFlash2 en Q4 |
| Idiomas soportados | no disponible (el campo del Hub no publica idiomas; dependera del base Qwen4-35B-A3B) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4iq` (motor QwenHillclimb), GGUF (`ple.gguf`, `mmproj.gguf`), binario (`evict_net.bin`), tokenizer y chat template en `tokenizer/` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen4-35B-A3B, es un transformer Mixture-of-Experts vision-language (pipeline `image-text-to-text`) con 35B parametros totales y aproximadamente 3B activos por token. QwenHillclimb no introduce entrenamiento propio: es una conversion de los pesos BF16 del base, con las capas de expertos reducidas a Q4_K y las demas mantenidas en Q6_K, Q8_0 y BF16 para preservar calidad en atencion y embeddings. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni alineamiento (RLHF/DPO) del modelo base.

Las innovaciones proceden de la ingenieria de inferencia, no del entrenamiento. El paquete incluye un modelo borrador `dflash2_q4.q4iq` derivado de RadixArk/Qwen4-35B-A3B-Dflash2 (convertido por chenwainuo) para decodificacion especulativa; una red `evict_net.bin` de 27 MB, afinada a partir de RASMUS/qwen4-35b-a3b-nvfp4-spec-predictor, que decide que experto se expulsa de la VRAM; y una tabla de n-gramas `ple.gguf` de 14,1 GB en Q5_0 generada a partir de los mismos pesos. El proyector multimodal `mmproj.gguf` (0,9 GB, BF16) proviene de OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF, cuya vision es identica en esa parte.

## Capacidades

- Generacion de texto y razonamiento de chat multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Entrada multimodal image-text-to-text: imagenes acompanadas de texto. El encoder se distribuye como `mmproj.gguf`.
- Reduccion del coste de inferencia en VRAM mediante el esquema de cuantizacion mixta y el desalojo de expertos controlado por `evict_net.bin`.
- Aceleracion por decodificacion especulativa usando el borrador DFlash2 incluido.
- Capacidades de codigo, matematicas, tool calling, agentes o thinking mode: no disponibles de forma verificable en la informacion proporcionada; dependen del modelo base y, por cabecera, el encargado de implementarlas es el motor QwenHillclimb.
- Multilinguismo: no disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion Mixture-of-Experts: comparar el impacto de Q4_K en expertos y Q6_K/Q8_0/BF16 en el resto frente a cuantizaciones uniformes (por ejemplo, Q4_K_M en GGUF estandar), midiendo degradacion en benchmarks por tarea.
- Prototipado de inferencia multimodal en GPU de 10 GB: probar un modelo image-text-to-text de 35B en una RTX 3080, con el encoder en `mmproj.gguf` y el desalojo de expertos para encajar el working set.
- Aplicaciones de vision-lenguaje en estaciones de trabajo irreutilizables: descripcion de imagenes, OCR asistido o respuesta a preguntas sobre capturas, siempre que el motor QwenHillclimb se pueda ejecutar en local.
- Investigacion sobre decodificacion especulativa: el rincon de DFlash2 Q4 en QwenHillclimb permite medir ganancias de throughput respecto a decodificacion autoregresiva vanilla y validar el predictor de expertos.
- Replicacion de pipelines: si el equipo ya usa el motor QwenHillclimb para flujos de IA local, esta ficha describe el checkpoint que consume ese motor.
- Benchmarking de politicas de offloading: `evict_net.bin` permite comparar heuristicas de expulsion (LRU, frecuencia, prediccion) midiendo latencia por token y tasa de acierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM objetivo: 10 GB, disenado explicitamente para una RTX 3080 (segun la model card).
- Composicion del repo: `qwen4-35b-3080.q4iq` 21,4 GB, `ple.gguf` 14,1 GB, `mmproj.gguf` 0,9 GB, borrador DFlash2 0,4 GB, `evict_net.bin` 27 MB y tokenizer 13 MB; total 36,8 GB. No todos los ficheros residen en VRAM: la tabla de n-gramas y el vinculo con el disco o el host son parte del diseno del motor.
- GPU adecuadas: RTX 3080 10 GB es el objetivo anunciado. Tarjetas con mas VRAM (RTX 4070 Ti, RTX 4080, RTX 4090, A100/H100) deberian soportarlo en principio, siempre que el motor lo permita; rendimiento no disponible.
- Opciones de despliegue: exclusivamente el motor QwenHillclimb de Manuel Levi. No es compatible con vLLM, llama.cpp, Ollama, TGI ni con herramientas GGUF estandar para la parte `.q4iq`, segun la propia model card.
- Latencia y throughput: no disponibles. La inclusion de decodificacion especulativa sugiere que el motor implementa aceleracion, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato destinado a | Formato de ejecucion |
|---|---|---|---|---|---|---|
| QwenHillclimb (esta ficha) | 35B totales, ~3B activos | no disponible | `q4iq` propietario (Q4_K en expertos) | Apache 2.0 | RTX 3080 10 GB | Solo motor QwenHillclimb |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | GPU de datacenter o consumer de gama alta (36 GB+ en BF16) | Transformers, vLLM, etc. |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales, ~3B activos | no disponible | GGUF (varios niveles) | Apache 2.0 | Runtime GGUF generico | llama.cpp, Ollama |

No se han encontrado benchmarks comparativos en la informacion disponible; la comparativa es de formato, licencia y necesidad de runtime, no de calidad, y por tanto no es posible estimar la perdida de precision introducida por QwenHillclimb.

## Limitaciones y advertencias

- Dependencia total del motor propietario: los archivos `.q4iq` solo funcionan con QwenHillclimb; sin ese proyecto no hay inferencia posible. Riesgo de abandono del motor o de cambios incompatibles.
- Es una conversion no oficial de Qwen; no hay soporte, garantia ni revision de calidad oficial.
- No es un modelo nuevo: cualquier sesgo, alucinacion o limitacion de idiomas, contexto o capacidades del base Qwen/Qwen4-35B-A3B permanece, y ademas puede verse agravada por la cuantizacion mixta.
- La cuantizacion Q4_K en expertos y el desalojo de expertos pueden degradar especialmente tareas sensibles a precision (matematicas, codigo, razonamiento de cadena larga). No hay estudios publicados que cuantifiquen el efecto.
- Sin datos de idiomas: el soporte de castellano esta garantizado solo en la medida en que el modelo base lo este.
- `ple.gguf` (14,1 GB) y el resto del *pipeline* implican un coste de almacenamiento y memoria importante; no es una distribucion ligera.
- Los ficheros binarios (`evict_net.bin`) y el formato propietario exigen confiar en el codigo del motor para una ejecucion segura; conviene revisar el repositorio antes de ejecutarlo en entornos compartidos.
- Licencia Apache 2.0: uso comercial permitido por licencia, pero la viabilidad tecnica depende del soporte del motor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; revision y pruebas externas practicamente inexistentes.

## Enlaces

- Repositorio en el Hub: https://huggingface.co/ManuelLevi/QwenHillclimb
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Motor QwenHillclimb: https://github.com/ManuelLevi/QwenHillclimb
- GGUF fuente del proyector multimodal y tabla de n-gramas: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Conversion del borrador: https://huggingface.co/chenwainuo/Qwen4-35B-A3B-qwen4_fast
- Predictor de expertos usado para `evict_net.bin`: https://huggingface.co/RASMUS/qwen4-35b-a3b-nvfp4-spec-predictor
