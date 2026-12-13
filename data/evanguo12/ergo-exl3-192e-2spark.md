# Evanguo12/Ergo-EXL3-192E-2Spark

## Resumen

Ergo-EXL3-192E-2Spark es una versión cuantizada y podada del modelo Ergo de Amazon (Amazon-FMR/Ergo-bf16), un transformer MoE de 1,1 billones de parámetros con 256 expertos enrutados por capa. Esta ficha, publicada por el usuario Evanguo12, reduce el número de expertos enrutados a 192 por capa (un 25 % menos) y empaqueta los pesos en formato EXL3 con cuantización mixta para que quepan en dos estaciones DGX Spark de 128 GB de memoria unificada cada una. El paquete ocupa 226,32 GB en 128 archivos safetensors.

El modelo está diseñado específicamente para cargas de trabajo de humanidades, historia y razonamiento en inglés y chino. La selección de expertos se realizó mediante una puntuación de saliencia ponderada por categorías, donde el código recibió un peso mínimo (0,03), lo que hace que el modelo no sea adecuado para programación. Se ejecuta sobre el motor dgpp 0.3.4 y admite hasta 196.608 tokens de contexto.

Su relevancia radica en que demuestra una estrategia de compresión agresiva (cuantización de 2 bits en expertos enrutados y 5-6 bits en atención y capas densas) que permite desplegar un modelo de escala de billón de parámetros en hardware de consumo profesional, a costa de sacrificar capacidades de código y velocidad de lectura de prompts largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, capa 0 densa, capas 1-63 MoE con 256 expertos enrutados top-8 más un experto compartido) |
| Parametros totales | 1,1 billones (modelo base); no disponible para este pack podado |
| Parametros activos | 8 expertos enrutados de 192 por capa más experto compartido (top-8 sin cambios) |
| Longitud de contexto | Hasta 196.608 tokens (`--kv-capacity 196608`) |
| Tipos de cuantizacion | Expertos enrutados: 2 bits (exlr8 K2, codebook `mul1`); atención, experto compartido, capa 0 y cabeza: EXL3 5 bits (6 bits en capas 0-6); cabeza de salida: 6 bits; embeddings: fp32 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Amazon Ergo Open-Weights License, con su Política de Uso Aceptable |
| Formato de pesos | Safetensors (128 archivos) |

## Arquitectura y entrenamiento

El modelo base Ergo de Amazon es un transformer MoE de 64 capas: la capa 0 es densa y las capas 1 a 63 son MoE con 256 expertos enrutados (top-8) más un experto compartido. Esta ficha no entrena el modelo desde cero, sino que aplica una poda de expertos y una cuantización sobre los pesos originales, manteniendo la alineación de Amazon sin modificaciones.

La selección de los 192 expertos por capa se realizó mediante una puntuación de saliencia estilo REAP: se pasó texto de calibración por el modelo completo y se puntuó cada experto por su contribución ponderada por enrutamiento, normalizada por número de tokens y por categoría. Los pesos de las categorías fueron: humanidades en inglés 0,24; humanidades en chino 0,24; razonamiento 0,20; general 0,09; historia en chino 0,15; historia en inglés 0,05; código 0,03. Los 192 expertos con mayor puntuación de cada capa se conservan. La lista está en `recipe/keep_h1c3.json`. El porcentaje de peso de enrutamiento que fue a expertos eliminados sobre el texto de calibración fue: humanidades en inglés 3,07 %, humanidades en chino 2,04 %, razonamiento 4,08 %, general 4,30 %, código 18,4 %, historia en chino 1,99 %, historia en inglés 2,83 %.

Los expertos enrutados de 2 bits provienen de kindlingai/amazon-ergo-exlr8-k2-k3-k4 (revisión `ef196f63`), repackados al formato de dgpp. El formato exlr8 requiere que los cargadores redondeen los valores decodificados a FP8 E4M3; dgpp no lo hace, lo que añade aproximadamente un 0,3-0,8 % de error de pesos en estos expertos. El resto de componentes (atención, experto compartido, capa 0, embeddings, cabeza de salida) se toman sin cambios de HawkBearPig/Ergo-EXL3-3.08bpw. El router conserva las filas de compuerta de los expertos eliminados descartadas, con `num_experts` igual a 192 y enrutamiento top-8 sin cambios.

## Capacidades

- Generación de texto en inglés y chino, con especial énfasis en humanidades, historia y razonamiento.
- Razonamiento multi-paso con modo de pensamiento extendido (etiquetas think), aunque con riesgo de bucles en prompts largos.
- Soporte de tool calling / function calling: llamadas válidas a `read_file`, `run_shell` y `search_web` (6 de 6 en las pruebas del autor).
- Capacidades multilingües limitadas a inglés y chino.
- No adecuado para generación de código: en 13 prompts de programación, solo 6 respuestas terminaron dentro del límite de 8.000 tokens, y el modelo tiende a entrar en bucles de pensamiento.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Redacción y análisis de ensayos de humanidades: el modelo conserva los expertos con mayor peso en humanidades en inglés y chino (3,07 % y 2,04 % de peso de enrutamiento eliminado respectivamente), por lo que es adecuado para tareas de escritura, análisis literario y discusión filosófica en ambos idiomas.
- Consultas de historia y hechos enciclopédicos: aunque la eliminación de expertos penaliza los hechos enciclopédicos (2,27 nats de KL en la categoría Facts), el modelo mantiene un rendimiento aceptable para preguntas históricas concretas, con un 90,8 % de acuerdo top-1 en historia china y un 92,4 % en historia inglesa.
- Razonamiento y resolución de problemas: con un 93,5 % de acuerdo top-1 en la categoría de razonamiento, puede emplearse en tareas que requieran cadenas de pensamiento, como análisis de argumentos o planificación conceptual.
- Agentes con tool calling en entornos controlados: las llamadas a herramientas son válidas en las pruebas realizadas (6 de 6), por lo que puede integrarse en flujos de agente que necesiten leer archivos, ejecutar comandos de shell o buscar en la web, siempre que se eviten tareas de código.
- Asistencia conversacional multi-turno con contexto largo: gracias a su ventana de hasta 196.608 tokens, puede mantener conversaciones extensas o procesar documentos largos, aunque la lectura inicial de un prompt de 60.000 tokens tarda entre 4 y 5 minutos.
- Investigación y experimentación con cuantización extrema: el pack sirve como referencia para estudiar el impacto de la poda de expertos y la cuantización de 2 bits en modelos MoE de gran escala, con métricas de divergencia KL y acuerdo top-1 publicadas por el autor.

## Benchmarks y rendimiento

Divergencia KL respecto al modelo completo de 256 expertos K2 sobre texto reservado (46 segmentos de 2.048 tokens, no usados para la selección de expertos; nats por token) y acuerdo top-1:

| Categoria | KL medio | Acuerdo top-1 |
|---|---:|---:|
| Humanidades en inglés | 0,047 | 93,7 % |
| Humanidades en chino | 0,056 | 90,6 % |
| Razonamiento | 0,101 | 93,5 % |
| General | 0,113 | 88,7 % |
| Código | 0,244 | 88,9 % |
| Hechos | 0,227 | 91,7 % |
| Historia en chino | 0,061 | 90,8 % |
| Historia en inglés | 0,044 | 92,4 % |
| Todas | 0,090 | 91,6 % |

Pruebas de tarea (medidas en este pack, 2026-12-13):

- 24 preguntas de humanidades (ensayos, hechos y razonamiento en chino e inglés), A/B ciego contra Ergo completo juzgado por otro modelo: Ergo completo mejor en 15, este pack mejor en 3, empate en 6. 2 de las 24 alcanzaron el límite de 12.000 tokens mientras seguían pensando y no dieron respuesta; sobre las 22 respondidas, la puntuación media del juez (hechos + profundidad + punto de vista + estilo, sobre 40) fue de 36,0 para este pack y 36,8 para Ergo completo.
- Llamadas a herramientas (`read_file`, `run_shell`, `search_web`): 6 de 6 válidas.
- 13 prompts de código, respuestas que terminaron dentro de 8.000 tokens: 6 de 13.

Velocidad (dos DGX Sparks, dgpp 0.3.4, decodificación especulativa con el draft Ergo DSpark):

- Generación: 18-28 tokens/s para una petición.
- Lectura de prompt: aproximadamente 230 tokens/s, por lo que un prompt de 60.000 tokens tarda unos 4-5 minutos en la primera lectura; los prefijos repetidos se sirven desde la caché de prefijos.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 226,32 GB (210,78 GiB) en 128 archivos safetensors, distribuidos entre dos DGX Spark de 128 GB de memoria unificada cada una.
- GPU recomendadas: dos estaciones DGX Spark (una rank por máquina). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- No cabe en una GPU de consumo convencional; requiere el hardware específico de dos DGX Spark.
- Opciones de despliegue: motor dgpp 0.3.4 (sin modificaciones), compilado en ambas Sparks. Se necesita también el modelo draft HawkBearPig/Ergo-dspark-EXL3-4bit en la misma ruta en ambas máquinas.
- Latencia y throughput: generación de 18-28 tokens/s por petición; lectura de prompt de aproximadamente 230 tokens/s; un prompt de 60.000 tokens tarda 4-5 minutos en la primera lectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ergo-EXL3-192E-2Spark (este pack) | 1,1 B base, 192 expertos por capa | 196.608 tokens | Amazon Ergo Open-Weights License | Hugging Face (Evanguo12) | Podado y cuantizado para dos DGX Spark; no apto para código |
| Amazon-FMR/Ergo-bf16 (modelo base) | 1,1 B, 256 expertos por capa | no disponible | Amazon Ergo Open-Weights License | Hugging Face (Amazon-FMR) | Modelo completo sin podar; requiere hardware muy superior |
| HawkBearPig/Ergo-EXL3-3.08bpw | 1,1 B base, 256 expertos por capa | no disponible | Amazon Ergo Open-Weights License | Hugging Face (HawkBearPig) | Cuantización EXL3 de 3,08 bpw; fuente de los componentes no enrutados de este pack |
| kindlingai/amazon-ergo-exlr8-k2-k3-k4 | 1,1 B base, 256 expertos por capa | no disponible | Amazon Ergo Open-Weights License | Hugging Face (kindlingai) | Expertos de 2 bits (K2) usados como base para la poda |

## Limitaciones y advertencias

- Código: el modelo a menudo entra en bucles de pensamiento hasta alcanzar el límite de tokens en prompts de programación, incluso en tareas cotidianas (una función debounce, un script de renombrado en bash, un contador de líneas en Rust). Los cambios de muestreo (penalización de repetición, penalización de presencia, bajo esfuerzo de razonamiento) no lo solucionan. No debe usarse para código ni para agentes de programación.
- Bucles de pensamiento fuera del código: el razonamiento largo también puede entrar en bucle en otros prompts (2 de las 24 preguntas de humanidades y una URL larga escrita durante el pensamiento). Se recomienda un chequeo de bucle en el cliente o en el proxy que corte el stream y reintente con una nueva semilla, con un límite de tokens asumible.
- Sesiones de agente largas con contextos grandes son lentas debido a la velocidad de lectura de prompts (aproximadamente 230 tokens/s).
- La eliminación de expertos penaliza especialmente el código y los hechos enciclopédicos.
- Ergo no está destinado a personas menores de 18 años (Política de Uso Aceptable de Amazon).
- Las salidas pueden ser incorrectas; deben verificarse.
- Licencia Amazon Ergo Open-Weights License con Política de Uso Aceptable: es necesario revisar `LICENSE.md` para conocer las restricciones de uso comercial.
- El redondeo a FP8 E4M3 que exige el formato exlr8 no se aplica en dgpp, lo que añade un 0,3-0,8 % de error de pesos en los expertos enrutados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Evanguo12/Ergo-EXL3-192E-2Spark
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Expertos de 2 bits (K2): https://huggingface.co/kindlingai/amazon-ergo-exlr8-k2-k3-k4
- Componentes no enrutados (EXL3 3,08 bpw): https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Modelo draft: https://huggingface.co/HawkBearPig/Ergo-dspark-EXL3-4bit
- Motor dgpp: https://github.com/HawkBearPig/dgpp
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
