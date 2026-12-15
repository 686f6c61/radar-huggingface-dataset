# ctogaurav/Qwen4-35B-A3B-RTX3060-12GB-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba, con 56.376.690.560 parámetros totales según los metadatos del Hub (unos 56,8B incluyendo un "engram" de 20,5B y una cabeza MTP). La variante aquí descrita no es un modelo nuevo, sino un paquete de despliegue publicado por el usuario ctogaurav que redistribuye los cuantizados dinámicos `UD-Q4_K_XL` de Unsloth y `GSQ-RCO` de ISTA-DASLab junto con scripts de configuración, validación y medición para ejecutar el modelo completo en una GPU RTX 3060 de 12 GB de VRAM y 32 GB de RAM.

El interés de esta ficha radica en que documenta una estrategia de tres niveles de almacenamiento (VRAM, RAM del host y lectura perezosa desde NVMe) para mantener la precisión Q4_K_XL —el autor cita un 95,0 % frente al 95,3 % de BF16— sin podar expertos ni degradar a 2 bits. El modelo base es multimodal (se incluye `mmproj-BF16.gguf`), soporta decodificación especulativa mediante la cabeza MTP integrada (`qwen4exp.nextn_predict_layers = 1`) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido atención/SSM con Mixture-of-Experts (41 bloques, 256 expertos enrutados, 8 activos por token y capa) |
| Parametros totales | 56.376.690.560 (≈56,8B, incluye engram de 20,5B y cabeza MTP) |
| Parametros activos | 35B (denominación A3B del modelo base; no se detalla el reparto exacto en la información disponible) |
| Longitud de contexto | 32K (configuración de referencia del plan de memoria; no se indica el máximo del modelo base) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (Unsloth Dynamic Q4) y `GSQ-RCO` (ISTA-DASLab); `mmproj-BF16.gguf` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shard 1 de `UD-Q4_K_XL`, shard 2 del engram y `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base emplea una pila híbrida de atención y SSM (state space model) en la que solo aproximadamente una de cada cuatro capas mantiene una caché KV creciente, lo que reduce el coste de memoria en contexto largo. Sobre esa columna se dispone una capa MoE con 256 expertos enrutados por capa y 8 activos por token, más un componente denominado "engram" de 20,5B parámetros y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. El repositorio no aporta datos sobre el corpus de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de este paquete no está en los pesos, que son byte-idénticos a los de `unsloth/Qwen4-35B-A3B-GGUF` según los hashes SHA-256 documentados, sino en el perfil de despliegue: capas siempre usadas y una caché de expertos calientes en GPU, expertos enrutados fríos en RAM del host (36 capas × 510,4 MiB = 17,95 GiB) y lectura perezosa del engram de 10,73 GiB desde NVMe. El autor mide que `--load-mode none` multiplica por 2-3 el rendimiento (55-57 t/s frente a 16-34 t/s inestables) y que invertir VRAM en caché de expertos rinde más que en capas estáticas (56,4 t/s con 5 capas en GPU y 4,25 GiB de caché, frente a 47,0 t/s con 11 capas estáticas).

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con llama.cpp, Ollama y LM Studio.
- Razonamiento y resolución de problemas mediante el componente MoE de 256 expertos.
- Capacidades multimodales: el paquete incluye `mmproj-BF16.gguf`, lo que indica soporte de entrada de imagen en el modelo base.
- Decodificación especulativa nativa a través de la cabeza MTP integrada (`qwen4exp.nextn_predict_layers = 1`); Unsloth publica además borradores DFlash2 opcionales no incluidos aquí.
- Contexto de 32K tokens en el perfil de referencia, con caché KV reducida gracias al apilamiento híbrido atención/SSM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos de gama media: un desarrollador con RTX 3060 de 12 GB y 32 GB de RAM puede ejecutar el modelo completo a Q4_K_XL siguiendo el perfil de tres niveles, obteniendo 55-57 t/s con `--load-mode none`, suficiente para asistentes interactivos en escritorio.
- Evaluación de cuantizaciones sin degradación: el paquete incluye scripts de barrido, sondeo y medición que permiten comparar `UD-Q4_K_XL` frente a `GSQ-RCO` y frente a BF16 con logs brutos, útil para investigadores que necesitan justificar la elección de precisión en producción.
- Asistentes conversacionales con contexto largo: los 32K tokens de ventana y la caché KV reducida del stack híbrido permiten mantener conversaciones multi-turno extensas sin agotar la VRAM.
- Procesamiento de documentos con imagen: al incluir `mmproj-BF16.gguf`, el modelo puede emplearse en tareas de descripción de imágenes o extracción de información visual combinadas con razonamiento textual.
- Generación de código asistida en local: el modelo MoE de 35B activos ofrece capacidad de razonamiento suficiente para autocompletado y revisión de código en entornos sin conexión, siempre que se acepte la latencia del perfil de tres niveles.
- Reproducción de experimentos de cuantización: los scripts de conversión y cuantización desde código fuente permiten regenerar los GGUF y verificar los hashes, útil para auditorías de cadena de suministro de modelos.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP integrada permite acelerar la generación en despliegues con llama.cpp sin necesidad de un modelo borrador externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de calidad de cuantización (95,0 % de `UD-Q4_K_XL` frente a 95,3 % de BF16, sin especificar el conjunto de evaluación) y medidas de rendimiento del perfil de despliegue:

| Metrica | Valor |
|---|---|
| Throughput con `--load-mode none` | 55-57 t/s |
| Throughput sin esa opción | 16-34 t/s (inestable) |
| Throughput con 5 capas GPU + 4,25 GiB de caché | 56,4 t/s |
| Throughput con 11 capas estáticas en GPU | 47,0 t/s |
| Throughput en LM Studio (engram residente) | 1,5-2,8 t/s |

## Requisitos de hardware

- VRAM planificada: 10,61 GiB (2,57 GiB de pesos siempre usados, 2,49 GiB de expertos en GPU, 4,25 GiB de caché de expertos, ~1,3 GiB de caché KV, estado recurrente y buffers a 32K).
- RAM del host: 22 GiB libres como mínimo (17,95 GiB de expertos en RAM más margen); el autor indica que en una máquina de 32 GB se necesitan unos 18 GiB libres antes de cargar el engram.
- Almacenamiento: SSD NVMe para la lectura perezosa del engram de 10,73 GiB.
- GPU recomendadas: RTX 3060 de 12 GB es el objetivo declarado; el modelo no cabe íntegro en 12 GB sin la estrategia de tres niveles. No se aportan datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con el perfil descrito; el autor advierte de evitar el fallback a memoria compartida de Windows.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (con la advertencia de rendimiento de 1,5-2,8 t/s), y scripts propios de lanzamiento que validan la VRAM contra el driver antes de cargar.
- Latencia y throughput: 55-57 t/s con `--load-mode none` en el perfil medido; cada cifra va anotada con la RAM libre y el porcentaje de CPU ocupada en el momento de la medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete, `ctogaurav`) | 56,4B totales / 35B activos | 32K (perfil de referencia) | GGUF `UD-Q4_K_XL`, `GSQ-RCO`, `mmproj-BF16` | Apache-2.0 | Hugging Face, 0 descargas, 1 like |
| `unsloth/Qwen4-35B-A3B-GGUF` | 56,4B totales | no disponible | GGUF `UD-Q4_K_XL` + borradores DFlash2 | Apache-2.0 | Hugging Face (fuente de los pesos) |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` | 56,4B totales | no disponible | GGUF `GSQ-RCO` | Apache-2.0 | Hugging Face (referencia de cuantización) |
| Build comunitario podado para 12 GB | no disponible | no disponible | GGUF podado | no disponible | Referenciado pero no redistribuido |

## Limitaciones y advertencias

- El repositorio no es un modelo nuevo: redistribuye pesos de terceros sin modificar. Quien solo necesite los pesos debe descargarlos de Unsloth.
- La ventana de contexto máxima real del modelo base no se documenta; el perfil de 32K es una configuración de despliegue, no un límite verificado.
- El rendimiento depende críticamente de la RAM libre del host y de la carga de CPU; el autor advierte de que las cifras sin anotación de condiciones no son comparables.
- LM Studio mide 1,5-2,8 t/s en un host de 32 GB porque su motor mantiene el engram de 10,73 GiB residente; no es un motor recomendado para este perfil.
- El fallback a memoria compartida de GPU en Windows debe evitarse; degrada el rendimiento y puede provocar inestabilidad.
- No hay información sobre sesgos, tasas de alucinación, idiomas soportados ni restricciones específicas de uso comercial más allá de la licencia Apache-2.0.
- El paquete no incluye los borradores DFlash2 opcionales de Unsloth, por lo que la decodificación especulativa se limita a la cabeza MTP integrada.
- El repositorio declara no estar afiliado ni respaldado por Alibaba, el equipo Qwen, Unsloth AI, ISTA-DASLab ni RadixArk.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ctogaurav/Qwen4-35B-A3B-RTX3060-12GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizados ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Borradores DFlash2 (referenciados, no incluidos): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
