# Mihai-LeanZero/Hy4-flash-MLX-4bit-LeanZero

## Resumen

Hy4-flash-MLX-4bit-LeanZero es una compilación cuantizada a 4 bits en formato MLX del modelo Hy4-flash de Tencent, preparada por LeanZero para su ejecución sobre silicio de Apple. Hy4-flash es un modelo de mezcla de expertos (MoE) de gran escala: 155.500 millones de parámetros en las capas del transformer más 63.500 millones en sus tablas Engram, con 11.300 millones de parámetros de texto activos por token. Esta build concreta ocupa 204,41 GiB en disco y es solo de texto: el codificador de visión no está incluido.

La relevancia de esta ficha es doble. Por un lado, documenta un proceso de cuantización con verificación criptográfica de los pesos originales (148 ficheros comprobados contra sus hashes sha256, 0 discrepancias) y una medición rigurosa de la degradación frente a BF16. Por otro, es una advertencia práctica: ningún software público carga esta build hoy. La versión estándar de mlx-lm 0.32.2 no incluye el tipo de modelo `hy_v4_flash`, y el autor solo la ha ejecutado con su propio motor, que no es público.

El modelo no cabe en un Mac de 128 GB. LeanZero lo ejecuta repartido entre dos Mac Studio M5 Max de 128 GB unidos por Thunderbolt 5. Se distribuye gratuitamente y tal cual bajo la licencia de Tencent, y está pensado para quienes porten Hy4-flash a MLX y como registro de las mediciones realizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con tablas Engram y atención dispersa (sparse attention); tipo `hy_v4_flash` |
| Parámetros totales | 218.938.886.165 (155,5B transformer + 63,5B tablas Engram, según cifras de Tencent) |
| Parámetros activos | 11,3B de texto por token |
| Longitud de contexto | No disponible (se han probado prompts de hasta 200.000 tokens) |
| Tipos de cuantización | MLX affine, group size 64: expertos enrutados a 4 bits, atención/expertos compartidos/MLP denso a 8 bits, tablas Engram y embeddings en BF16, cabeza de salida en float32 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (licencia de Tencent, uso comercial sujeto a sus términos) |
| Formato de pesos | safetensors en layout MLX; 148 ficheros de pesos; 204,41 GiB en disco |

## Arquitectura y entrenamiento

Hy4-flash es un transformer de mezcla de expertos con dos componentes diferenciales: un conjunto de tablas Engram de gran tamaño (63,5B parámetros, 118,20 GiB en BF16 en esta build) y un mecanismo de atención dispersa que, a partir de cierta longitud, empieza a seleccionar qué tokens anteriores leer. De los 155,5B parámetros del transformer, solo 11,3B están activos por token, lo que reduce el coste de cómputo por paso aunque mantiene una huella de memoria muy elevada.

Esta build no incluye entrenamiento ni ajuste alguno: LeanZero partió de los pesos BF16 oficiales de Tencent en la revisión `1e3e4005da28b6ef7f53c1298b09c8e00bfc659e` y los redondeó a menos bits con cuantización affine de MLX (group size 64). No hubo datos de calibración, fine-tuning ni merging. La decisión de mantener las tablas Engram en BF16 está justificada por una prueba previa: cuantizar solo esas tablas a 8 bits, con el resto en BF16, redujo la coincidencia de token superior con BF16 al 83,9 % (divergencia KL media de 0,146) sobre 87 posiciones. Quedaron fuera de la build el codificador de visión (`vit.*`, 0,87 GiB en BF16) y las capas draft integradas (`model.dfly_layers.*`, 1,58 GiB en BF16); Tencent publica un drafter separado, AngelSlim/Hy4-flash-DFly2-B6, que el autor no ha probado con esta build.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y procesamiento de contexto largo: se han probado prompts de entre 8.000 y 200.000 tokens.
- Capacidad multimodal en el modelo original (codificador de visión), aunque ausente en esta build.
- Decodificación especulativa potencial mediante el drafter separado de Tencent (no probado con esta build).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Portado de Hy4-flash a MLX: el caso de uso declarado por el autor. Los ficheros sirven como referencia para quien implemente el tipo `hy_v4_flash` en mlx-lm u otro runtime de Apple, ya que incluyen el layout cuantizado y el `config.json` con las claves de cuantización por capa.
- Investigación sobre cuantización de MoE de gran escala: la build documenta con precisión la degradación frente a BF16 (coincidencia de token superior, KL media, percentil 99 de KL y perplejidad), lo que permite estudiar qué componentes conviene mantener en alta precisión.
- Reproducción de mediciones de calidad: los cuatro prompts fijos (36, 51, 549 y 2.638 tokens) permiten replicar el experimento y comparar con la build de 6 bits del mismo autor.
- Despliegue distribuido en clúster de Macs: el autor lo ejecuta repartido entre dos Mac Studio M5 Max de 128 GB por Thunderbolt 5, un escenario útil para evaluar inferencia de modelos de más de 200 GiB sobre silicio de Apple.
- Evaluación comparativa 4 bits frente a 6 bits: con 34,6 GiB menos en disco y entre un 1 % y un 5 % más rápido en prompts de 8.000 a 200.000 tokens, sirve para decidir el compromiso entre huella y fidelidad.
- Archivo y trazabilidad de pesos: la verificación sha256 de los 148 ficheros originales y el `NOTICE` con todos los cambios facilitan auditorías de licencia y de integridad.
- Procesamiento de documentos largos (si se completa el portado): la ventana probada de hasta 200.000 tokens encaja con análisis de contratos, informes o bases de código extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad frente a su propio portado MLX en BF16, sobre cuatro prompts fijos (36, 51, 549 y 2.638 tokens; 3.274 posiciones), medidas el 29 de noviembre de 2026:

| Modelo | Coincidencia token superior con BF16 | KL media | KL percentil 99 | Perplejidad |
|---|---|---|---|---|
| Portado BF16 (referencia) | 100 % | 0 | 0 | 116,6 |
| Build 6 bits | 86,9 % | 0,335 | 9,40 | 116,6 |
| Esta build, 4 bits | 83,2 % | 0,478 | 10,07 | 111,0 |

En una segunda prueba con cuatro ficheros de texto recortados a 1.024 tokens (perplejidad BF16 de 5,97), esta build coincidió con BF16 en el 92,0 % de tokens superiores, con KL media de 0,043 y perplejidad de 6,03; la build de 6 bits obtuvo 96,1 %, 0,014 y 5,99. El autor señala dos posibles causas de la diferencia entre ambas pruebas: la mayor dificultad del primer conjunto de textos y las posiciones más allá de 2.048 tokens del prompt más largo, donde la atención dispersa empieza a elegir tokens anteriores; no ha medido cuál de las dos pesa más.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 204,41 GiB en disco; no cabe en un solo Mac de 128 GB.
- Configuración de referencia del autor: dos Mac Studio M5 Max de 128 GB unidos por Thunderbolt 5, ejecutando el modelo repartido. El autor indica que esta build es la única de las dos (4 y 6 bits) que cabría entera en la memoria de dos Macs de 128 GB, aunque no la ha ejecutado así.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max en la configuración medida). Para CUDA no hay build publicada; el formato es MLX.
- Cabe en GPU de consumo: no. La huella supera con holgura los 24 GB de una RTX 4090 y los 128 GB de un Mac individual.
- Opciones de despliegue: solo el motor propietario de LeanZero, no público. mlx-lm 0.32.2 no soporta `hy_v4_flash`. No hay soporte conocido en vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles. Solo se conoce la comparación relativa: esta build es entre un 1 % y un 5 % más rápida que la de 6 bits en prompts de 8.000 a 200.000 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4-flash-MLX-4bit-LeanZero | 218,9B (155,5B + 63,5B Engram) | 11,3B | No disponible | 4/8 bits MLX mixta | tencent-hy-license | Requiere motor privado; no carga en mlx-lm |
| Hy4-flash-MLX-6bit-LeanZero | 218,9B | 11,3B | No disponible | 6 bits MLX | tencent-hy-license | Mismo autor; más fiel a BF16 y elegida por el autor para sus pruebas |
| tencent/Hy4-flash (BF16) | 218,9B | 11,3B | No disponible | BF16 | tencent-hy-license | Pesos oficiales en PyTorch; incluye visión y capas draft |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ningún software público carga esta build: mlx-lm 0.32.2 no implementa `hy_v4_flash` y el motor del autor no es público. Sin un portado previo, los ficheros no son utilizables.
- No incluye el codificador de visión ni las capas draft integradas; es una build exclusivamente de texto y sin decodificación especulativa propia.
- Degradación medible frente a BF16: 83,2 % de coincidencia en token superior y KL media de 0,478 en el conjunto de prompts difíciles; la build de 6 bits es claramente más fiel (86,9 % y 0,335).
- La perplejidad más baja de esta build (111,0 frente a 116,6 de BF16) no es una mejora: indica que predice esos prompts de forma distinta. El propio autor lo advierte.
- El portado BF16 de referencia del autor ya difiere de una referencia float32 en el 10,3 % de tokens superiores (KL media de 0,225 a 0,242), por lo que las métricas son relativas a ese portado, no al código PyTorch de Tencent.
- El reparto entre dos Macs no se evaluó contra BF16; solo se comprobaron las respuestas de forma cualitativa.
- Solo se verificó la recuantización de las capas 0, 1 y 41; el resto no se comprobó.
- Licencia `tencent-hy-license`: el uso comercial está sujeto a los términos de Tencent, y los ficheros modificados deben declararlo (el `NOTICE` y la clave `modification_notice` de `config.json` cumplen este requisito).
- Idiomas soportados no documentados; no se puede garantizar un comportamiento adecuado fuera de los idiomas del entrenamiento original.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Huella de 204,41 GiB: inviable en estaciones de trabajo convencionales y en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/Hy4-flash-MLX-4bit-LeanZero
- Build de 6 bits del mismo autor: https://huggingface.co/Mihai-LeanZero/Hy4-flash-MLX-6bit-LeanZero
- Modelo base oficial: https://huggingface.co/tencent/Hy4-flash
- Drafter separado de Tencent: https://huggingface.co/AngelSlim/Hy4-flash-DFly2-B6
- Sitio del autor: https://leanzero.net
