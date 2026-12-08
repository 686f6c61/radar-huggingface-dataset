# AdaptiveChunking/tok26s1_flex_A_s1

## Resumen

tok26s1_flex_A_s1 es un modelo de investigación publicado por el usuario AdaptiveChunking dentro de la familia de experimentos de tokenización dinámica por chunks. No es un modelo de lenguaje conversacional al uso: se trata de una ejecución de entrenamiento de una arquitectura H-Net (hierarchical network) sobre bytes, construida con el framework beetle-hnet. El objetivo declarado es el estudio de la tokenización a nivel de byte con segmentación dinámica de chunks y una función de objetivo basada en ratios, no la generación de texto generalista.

El modelo tiene 22.516.992 parámetros totales y se distribuye en formato safetensors con pesos atados (tied weights) almacenados una sola vez. El repositorio ocupa 6,8 GB, un tamaño desproporcionado respecto al número de parámetros, lo que se explica por la estructura de ramas por checkpoint (`step-N`) que incluye estados completos del entrenador (`training_state/checkpoint.pt`) para cada paso conservado, además de los pesos finales en la rama `main`.

Por su naturaleza experimental (cero descargas, cero likes, sin pipeline declarado, entrenamiento corto de 6000 pasos sobre 32 secuencias de 1024 bytes) debe considerarse un artefacto de investigación reproducible más que un modelo listo para producción. Su interés radica en documentar una receta concreta de tokenización byte-level con chunking adaptativo sobre seis idiomas (inglés, turco, ruso, hindi, tailandés y chino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) byte-level con dynamic chunking |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas del entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados mapeados en `config.json["tied_weights"]`), más `checkpoint.pt` de PyTorch para reanudación |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (hierarchical network) que opera directamente sobre bytes, con un esquema de chunking dinámico (`dynamic-chunking`) y descomposición de chunks mediante media móvil exponencial (`dechunk=ema`). El objetivo de entrenamiento es de tipo ratio (`objective=ratio`), con `schedule=None`. El framework de referencia es beetle-hnet, del que hereda tanto el layout del repositorio como la lógica de entrenamiento.

El entrenamiento consistió en 6000 pasos con batch de 32 secuencias de 1024 bytes cada una, sobre un conjunto multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), con semilla 1. No se documenta el número total de tokens procesados ni la composición exacta del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias; dado el carácter del experimento (tokenización y objetivo de ratio), es improbable que se aplicaran. El repositorio conserva ramas `step-N` en una programación logarítmica por fases (0, 1, 2, 4, 6, 8, 16, …, 2^k desde el inicio de cada fase de objetivo, más el paso final), lo que permite reproducir la curva de entrenamiento. La rama `main` contiene los pesos y la configuración del último paso, junto con `log.jsonl`, `final.json` y, una vez terminada la ejecución, las pruebas de frontera FLORES+ en `probe/`.

## Capacidades

- Modelado de lenguaje a nivel de byte sobre secuencias de 1024 bytes, con tokenización dinámica por chunks en lugar de un vocabulario BPE fijo.
- Procesamiento multilingüe restringido a los seis idiomas del entrenamiento: inglés, turco, ruso, hindi, tailandés y chino (incluye alfabetos latino, cirílico, devanagari, tailandés y hanzi).
- Evaluación de fronteras de segmentación mediante las pruebas FLORES+ incluidas en `probe/`.
- Reanudación exacta del entrenamiento desde cualquier checkpoint conservado gracias al estado completo del entrenador.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo thinking, visión, audio ni agentes.

## Casos de uso

- Investigación en tokenización byte-level: comparar la segmentación dinámica por chunks frente a BPE o SentencePiece sobre los mismos corpus multilingües, usando las pruebas FLORES+ incluidas para medir la calidad de las fronteras.
- Reproducción de experimentos: reanudar el entrenamiento desde cualquier rama `step-N` con el estado del entrenador incluido (`training_state/checkpoint.pt`) para verificar resultados o extender el número de pasos.
- Estudio de arquitecturas jerárquicas: analizar cómo una H-Net distribuye la representación entre niveles de chunk y byte, y qué efecto tiene el `dechunk=ema` en la calidad del modelado.
- Evaluación multilingüe de cobertura de bytes: probar el modelo sobre textos en tailandés, hindi o chino, idiomas con escrituras sin separadores explícitos, donde el chunking adaptativo tiene un interés particular.
- Base para ablaciones: partir de estos pesos y variar la programación de chunks, la semilla o el objetivo ratio para aislar el efecto de cada decisión de diseño.
- Docencia y divulgación: ilustrar con un artefacto pequeño (22,5 M de parámetros) y reproducible cómo se entrena un modelo byte-level con tokenización dinámica, sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona las pruebas de frontera FLORES+ en `probe/`, sin cifras asociadas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors de 22,5 M de parámetros ocupan aproximadamente 90 MB en fp32 y unos 45 MB en fp16, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (RTX 3060, RTX 4060, RTX 4090, A100, H100); el cuello de botella no es el modelo sino el pipeline de tokenización por chunks.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU.
- Opciones de despliegue: al ser un artefacto PyTorch con arquitectura H-Net personalizada, requiere el código de beetle-hnet para cargar los pesos; no hay constancia de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El repositorio de 6,8 GB implica que la descarga completa es lenta; para inferencia conviene descargar solo `model.safetensors` y `config.json` de la rama `main`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_A_s1 | 22,5 M | 1024 bytes | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face (0 descargas) |
| ByT5-small | ~300 M | hasta 512-1024 bytes | Transformer byte-level (Google) | Apache 2.0 | Hugging Face, ampliamente usado |
| CANINE | ~130 M | 2048 caracteres | Transformer character-level (Google) | Apache 2.0 | Hugging Face |
| Charformer | ~50-200 M | variable | Transformer con gradiente de bloques de caracteres | Apache 2.0 | Implementaciones de investigación |

La comparación es aproximada: tok26s1_flex_A_s1 es un artefacto de investigación con un único entrenamiento corto, mientras que ByT5 y CANINE son modelos publicados con evaluación extensa. No se dispone de métricas comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo experimental sin evaluación publicada: cero descargas y cero likes en el momento de la consulta; no hay evidencia de calidad fuera del propio entrenamiento.
- Entrenamiento muy corto (6000 pasos, 32×1024 bytes) insuficiente para un modelado de lenguaje maduro; es esperable un rendimiento bajo en generación de texto libre.
- No es un modelo conversacional: no se documenta plantilla de chat, ajuste por instrucciones ni alineación.
- Cobertura lingüística limitada a seis idiomas; cualquier otro idioma queda fuera del entrenamiento declarado.
- Contexto efectivo de 1024 bytes, muy corto para tareas de documento largo.
- Riesgo de alucinación no evaluado; al no haber benchmarks, no puede cuantificarse.
- Sesgos desconocidos: no se documenta la composición del corpus de entrenamiento, por lo que no puede auditarse el sesgo de los datos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace desaconsejable su uso en producción sin validación propia.
- Dependencia del código de beetle-hnet para cargar la arquitectura; no hay integración con runtimes de inferencia estándar.
- El repositorio incluye estados completos del entrenador por checkpoint, lo que infla el tamaño a 6,8 GB; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_A_s1
- Repositorio del framework beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- No se han encontrado papers, blogs, demos ni otros repositorios asociados en la información disponible.
