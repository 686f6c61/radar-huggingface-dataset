# krill156/orrery-zero-1b-gqa

## Resumen

Orrery Zero 1B (GQA) es un checkpoint base de preentrenamiento de la familia `zero-core-1b-gqa`, desarrollado por el autor independiente krill156 (Krilliac). Se trata de un transformer denso decoder-only de 968.973.331 parametros, entrenado desde inicializacion aleatoria sobre codigo fuente en 25 lenguajes de programacion. Es la primera generacion de la linea Orrery entrenada desde cero sobre un corpus nuevo, tras rondas experimentales previas que adaptaban checkpoints existentes.

El checkpoint publicado es una vista intermedia del Stage 1: ha visto aproximadamente 2.900 millones de tokens de un objetivo de 15.000 millones (19,3 %), y el decaimiento de la tasa de aprendizaje aun no ha comenzado. No esta ajustado a instrucciones, ni a chat, ni a seguridad. Su capacidad de codificacion no se ha medido en ningun benchmark. La evaluacion held-out mas cercana reporta una `val_loss` de 1,5404 nats/token y 0,7237 bits/byte en la particion de validacion de la fase cloud.

El modelo usa atencion grouped-query en todas sus capas, con 16 cabezas de consulta y 4 de clave-valor (grupo de 4), y una innovacion destacable: value residual estilo ResFormer con escalares aprendidos en las capas 1-19. Se publica con licencia MIT y en formato safetensors, con contexto de entrenamiento de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only, pre-norm, 20 capas, GQA en todas las capas |
| Parametros totales | 968.973.331 (embeddings de entrada/salida atados) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Ingles y codigo en 25 lenguajes (python, cpp, c, csharp, javascript, typescript, java, go, rust, kotlin, php, ruby, lua, sql, shell, powershell, html, css, markdown, yaml, json, entre otros) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16) |
| Anchura / cabezas | d = 2.048; 16 cabezas de consulta, 4 de clave-valor (grupo 4), dimension de cabeza 128 |
| MLP | SwiGLU, tamano intermedio 5.632, sin sesgos |
| Normalizacion | RMSNorm (epsilon = 1e-6), pre-norm y norm final; QK-RMSNorm en consultas y claves |
| Posiciones | RoPE, theta = 10.000; reinicio de posiciones por documento en entrenamiento |
| Mascara de atencion | causal e intra-documento (sin atencion cruzando separadores de fichero) |
| Dataset | bigcode/starcoderdata |
| Precision de almacenamiento | bfloat16 |
| Tokens vistos | 2.895.249.408 (19,3 % del objetivo de 15.000 millones) |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only con 20 capas, pre-norm y atencion grouped-query en todas ellas. La anchura es de 2.048 con 16 cabezas de consulta y 4 de clave-valor, lo que reduce el coste de memoria del KV cache frente a atencion multi-cabeza completa. El MLP es SwiGLU con tamano intermedio 5.632 y sin sesgos, y la normalizacion es RMSNorm con QK-RMSNorm aplicada a consultas y claves. Las posiciones usan RoPE con theta de 10.000, con reinicio por documento durante el entrenamiento. La mascara de atencion es causal e intra-documento: no hay atencion a traves de los limites marcados por el separador de fichero.

La innovacion tecnica mas destacable es el value residual estilo ResFormer: en las capas 1 a 19, el valor de cada capa se mezcla con el valor de la capa 0 mediante `v_l <- lambda_l * v_l + (1 - lambda_l) * v_0`, con 19 escalares aprendidos e ilimitados. El modelo no usa logit soft-cap, mixture of experts, multi-token prediction ni dropout. El entrenamiento se realizo sobre `bigcode/starcoderdata` en 25 lenguajes, con un objetivo de Stage 1 de 15.000 millones de tokens; este checkpoint corresponde a la fase estable de tasa de aprendizaje plana, en el paso global 15.160 (12.600 pasos locales mas 2.560 pasos cloud), con 2.224.160.768 tokens en la fase local y 2.560 x 262.144 tokens en la fase cloud. No se documenta RLHF, DPO ni ninguna fase de ajuste posterior.

## Capacidades

- Generacion de texto y continuacion de codigo: completa el contenido siguiente a un prefijo de fichero fuente.
- Soporte de 25 lenguajes de programacion, incluyendo Python, C, C++, C#, JavaScript, TypeScript, Java, Go, Rust, Kotlin, PHP, Ruby, Lua, SQL, shell, PowerShell, HTML, CSS, Markdown, YAML y JSON.
- Razonamiento sobre codigo limitado al patron de continuacion; no hay modo de instrucciones ni de chat.
- Soporte de tool calling / function calling: no disponible (no ajustado a instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base sin ajuste).
- Capacidades multilingues: ingles como idioma natural principal, mas codigo; no se documenta soporte de otros idiomas naturales.
- Capacidades especiales: ninguna documentada (sin vision, audio, thinking mode ni decodificacion especulativa).
- Contexto efectivo de 2.048 tokens, suficiente para ficheros o fragmentos de codigo cortos.

## Casos de uso

- Estudio abierto de dinamicas de entrenamiento: el checkpoint permite reproducir y analizar la curva de `val_bpb` frente a tokens vistos, util para investigadores que estudian el efecto de la tasa de aprendizaje plana y del value residual en modelos pequenos.
- Experimentos de continuacion de codigo a pequena escala: sirve para probar tecnicas de evaluacion de modelos de codigo en un modelo de menos de 1.000 millones de parametros que cabe en una sola GPU.
- Investigacion sobre atencion grouped-query: al usar GQA en todas las capas con grupo 4, es un banco de pruebas controlado para medir el impacto del KV cache y del rendimiento en tareas de codigo.
- Validacion de arquitecturas con value residual: los 19 escalares aprendidos permiten estudiar como se mezcla la informacion de la capa 0 en profundidad, un tema relevante para el diseno de transformers pequenos.
- Generacion de datos sinteticos de codigo para filtrado posterior: dado que el modelo produce continuaciones a veces incorrectas, puede usarse como generador de candidatos que un modelo mayor o un test automatico filtre despues.
- Reproduccion de pipelines de preentrenamiento: los scripts y la documentacion del repositorio permiten replicar el flujo de datos, el tokenizador y la configuracion de entrenamiento en entornos academicos.
- Fine-tuning posterior como base: al ser un checkpoint base con licencia MIT, puede servir de punto de partida para ajustes supervisados en dominios concretos, aunque su capacidad medida es desconocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la capacidad de codificacion no se ha medido en ningun benchmark. La unica metrica publicada es la perdida de validacion held-out:

| Metrica | Paso global 15.000 (cloud 2.400) | Paso global 15.200 (cloud 2.600) |
|---|---|---|
| val_loss (nats/token) | 1,5404 | 1,5367 |
| val_bpb (bits/byte) | 0,7237 | 0,7219 |

Estos valores corresponden a la particion de validacion de la fase cloud (1.806.060 tokens, aproximadamente 3,07 bytes por token). La ultima evaluacion de la fase local fue de 0,7246 bits/byte a 2.210 millones de tokens, sobre una particion distinta (2.001.146 tokens, aproximadamente 3,16 bytes por token), por lo que no son directamente comparables. El autor advierte que evaluaciones individuales son ruidosas y han variado hasta +0,17 bits/byte en un solo paso.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para los pesos (968 millones de parametros x 2 bytes), mas el KV cache y activaciones; en la practica, entre 3 y 5 GB para contextos de 2.048 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, aproximadamente 0,5 GB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en bfloat16 o cuantizada; para entrenamiento o fine-tuning se recomienda A100, H100 o RTX 4090 con al menos 24 GB.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), con posible conversion a GGUF para llama.cpp u Ollama, y a formatos compatibles con vLLM o TGI, aunque no se documentan recetas oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Orrery Zero 1B (GQA) | 968.973.331 | 2.048 | MIT | Checkpoint base intermedio (19,3 % del Stage 1) | Sin benchmarks; value residual ResFormer; GQA |
| Qwen2.5-Coder-1.5B | 1.500 millones | 32.768 | Apache 2.0 | Modelo base e instruct disponibles | Con benchmarks publicados; contexto mucho mayor |
| StarCoder2-3B | 3.000 millones | 16.384 | BigCode OpenRAIL-M | Modelo base e instruct | Entrenado en The Stack v2; benchmarks publicados |
| CodeGemma-2B | 2.000 millones | 8.192 | Gemma Terms of Use | Modelo base e instruct | Con benchmarks publicados; restricciones de licencia |

La comparativa es orientativa: Orrery Zero 1B es un checkpoint intermedio sin evaluacion publica, por lo que no puede compararse en rendimiento con los modelos citados, que cuentan con benchmarks y ajuste a instrucciones.

## Limitaciones y advertencias

- Modelo base sin ajuste: no sigue instrucciones, no mantiene conversaciones y no esta ajustado a seguridad.
- Capacidad de codificacion no medida: no hay benchmarks que respalden su calidad; el autor lo describe como un modelo que "todavia esta aprendiendo a escribir codigo".
- Riesgo alto de alucinacion y codigo incorrecto: el autor advierte que lo que genera suele ser erroneo y nunca debe ejecutarse sin revisarlo antes.
- Checkpoint intermedio: solo ha visto el 19,3 % del objetivo de Stage 1 y el decaimiento de la tasa de aprendizaje no ha comenzado, por lo que la perdida seguira bajando en revisiones posteriores.
- Contexto limitado a 2.048 tokens, insuficiente para ficheros grandes o conversaciones largas.
- Idiomas: solo ingles como idioma natural; no se documenta soporte de castellano ni de otros idiomas.
- Sin tool calling, sin agentes y sin modo de razonamiento multi-paso.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint sin evaluar, cualquier uso en produccion requiere validacion propia.
- Datos de entrenamiento basados en `bigcode/starcoderdata`: pueden arrastrar sesgos y codigo con licencias variadas presentes en el corpus original.
- Ruido en la evaluacion: el autor documenta variaciones de hasta +0,17 bits/byte entre pasos, por lo que las cifras de validacion deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/krill156/orrery-zero-1b-gqa
- Repositorio GitHub: https://github.com/Krilliac/Orrery-Coder
- README del repositorio: https://github.com/Krilliac/Orrery-Coder/blob/main/README.md
- Documentacion de arquitectura: https://github.com/Krilliac/Orrery-Coder/blob/main/docs/ARCHITECTURE.md
- Documentacion de entrenamiento: https://github.com/Krilliac/Orrery-Coder/blob/main/docs/TRAINING.md
- Seccion de ruido en evaluacion: https://github.com/Krilliac/Orrery-Coder/blob/main/docs/TRAINING.md#64-noise
- Datos de validacion (CSV): https://github.com/Krilliac/Orrery-Coder/blob/main/docs/media/validation_bpb.csv
- Grafico de validacion: https://raw.githubusercontent.com/Krilliac/Orrery-Coder/main/docs/media/validation_bpb_light.svg
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/starcoderdata
