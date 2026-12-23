# manyuan97/SPAR-9B-RL-LIBERO-Fast

## Resumen

SPAR-9B-RL-LIBERO-Fast es un checkpoint de un modelo de vision-lenguaje (VLM) orientado a robotica y agentes de uso de robot ("robot-use agent"), desarrollado por Meituan Robotics y publicado por el usuario manyuan97. Se obtiene mediante post-entrenamiento con RL online multi-turno sobre el modelo base Qwen/Qwen3.5-9B, sin modificar la arquitectura ni anadir cabezas de accion o vocabulario especifico. El checkpoint corresponde a la etapa 3 del ciclo de vida (RL online multi-turno) y opera en modo "0-CoT Fast": genera directamente un JSON con el delta del efector final (ΔEEF) tras unas etiquetas think vacias.

El modelo resuelve el problema de llevar un VLM general a control robotico reactivo en tiempo real sin sacrificar capacidades generales de VLM. Con 9.409.813.744 parametros y un backbone hibrido de 24 capas Gated DeltaNet mas 8 capas de atencion completa, alcanza 92,0 ms de latencia P50 (mas de 10 Hz) en una unica GPU de consumo NVIDIA RTX 5090D con 7,8 GiB de memoria, y reporta un 99,50 % de exito global en LIBERO-2000. Es relevante porque demuestra que un VLM de ~9B puede servir como politica reactiva de robot en hardware de consumo manteniendo, segun el autor, capacidad VLM general (72,84 % en un conjunto de 16 benchmarks VLM).

El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con un tamano de repositorio de 18,8 GB. No se dispone de informacion sobre idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa (backbone Qwen/Qwen3.5-9B sin modificar) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de servicio con vLLM) |
| Tipos de cuantizacion | no disponible (el ejemplo de servicio usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es Qwen/Qwen3.5-9B sin modificaciones: 24 capas Gated DeltaNet combinadas con 8 capas de atencion completa, sin cabezas de accion adicionales ni cambios en el vocabulario. El checkpoint corresponde a la etapa 3 del ciclo de vida del proyecto SPAR (Stage 3: Online Multi-Turn RL sobre LIBERO en modo 0-CoT Fast), partiendo de SPAR-9B-CoSFT y aplicando RL online multi-turno con anclaje KL (beta_KL = 0,01). El modo de control es 0-CoT Fast: el modelo emite etiquetas think vacias seguidas de un JSON directo con el delta del efector final (ΔEEF).

Como innovacion tecnica destacable, el autor indica que el modelo opera de forma nativa en el espacio de tokens del Qwen3.5-9B sin modificar, lo que permite conservar capacidad VLM general mientras se ejecuta control robotico reactivo. Para la inferencia 0-CoT Fast se recomienda pre-rellenar hasta los dos puntos de la coordenada de apertura (funcion `build_bpe_safe_json_prefill` en `spar.protocol`) sin espacios finales, de modo que la tokenizacion BPE de numeros negativos coincida con la del entrenamiento. El despliegue se realiza con vLLM o con el stack de servicio para una unica RTX 5090D descrito en el repositorio.

## Capacidades

- Generacion de texto y razonamiento como VLM general (el autor reporta 72,84 % en un conjunto de 16 benchmarks VLM con 59.214 muestras).
- Percepcion visual de entrada (pipeline image-text-to-text) con dos camaras en el caso LIBERO.
- Control robotico reactivo en tiempo real mediante salida JSON con delta del efector final (ΔEEF).
- Modo 0-CoT Fast: respuesta directa sin cadena de razonamiento explicita (etiquetas think vacias).
- Evaluacion en tareas de manipulacion LIBERO (Spatial, Object, Goal, Long) y variantes OOD (LIBERO-Plus, LIBERO-Pro).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada; el modelo se presenta como "robot-use agent" de un solo paso reactivo.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo think vacio para baja latencia; sin audio ni otras modalidades indicadas.

## Casos de uso

- Control reactivo de brazo robotico en simulacion LIBERO: el modelo recibe imagenes de dos camaras y emite un JSON con el delta del efector final a mas de 10 Hz (92,0 ms P50 en RTX 5090D), lo que permite cerrar el bucle de control en tareas de manipulacion Spatial, Object, Goal y Long.
- Evaluacion de politicas VLM en entornos OOD: con 89,21 % en LIBERO-Plus (7 perturbaciones) y 79,15 % en LIBERO-Pro (4 perturbaciones), sirve como referencia para medir robustez de politicas robotica ante cambios de iluminacion, textura o posicion.
- Servicio de inferencia en hardware de consumo: el stack de servicio para una unica RTX 5090D con 7,8 GiB permite desplegar el modelo en un PC de gama alta sin GPU de centro de datos, usando vLLM con bfloat16 y prefix caching.
- Integracion en pipelines de robotica con vLLM: el ejemplo `vllm serve manyuan97/SPAR-9B-RL-LIBERO-Fast --dtype bfloat16 --enable-prefix-caching --max-model-len 32768` expone un endpoint compatible con OpenAI, lo que facilita conectar el modelo a un bucle de evaluacion o a un controlador externo.
- Investigacion en post-entrenamiento con RL: al partir de SPAR-9B-CoSFT y aplicar RL online multi-turno con anclaje KL, el checkpoint sirve como punto de partida reproducible para estudiar el equilibrio entre capacidad VLM general y control robotico.
- Benchmarking de VLM generales: el modelo mantiene, segun el autor, un 72,84 % en 16 benchmarks VLM (59.214 muestras, +4,68 pp respecto al base), por lo que puede usarse como referencia de cuanto degrada o mejora el RL robotico las capacidades generales.
- Prototipado de agentes de uso de robot ("robot-use agent"): la salida JSON estructurada con ΔEEF y el prefill BPE seguro para numeros negativos permiten construir controladores que parsean la accion directamente sin post-procesado complejo.

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-RL-LIBERO-Fast |
|---|---|
| LIBERO-2000 Overall | 99,50 % (1.990 / 2.000) |
| LIBERO Spatial | 99,6 % |
| LIBERO Object | 100,0 % |
| LIBERO Goal | 99,8 % |
| LIBERO Long | 98,6 % |
| LIBERO-Plus (7 perturbaciones OOD) | 89,21 % |
| LIBERO-Pro (4 perturbaciones OOD) | 79,15 % (+25,9 pp vs. π₀.₅) |
| 16 benchmarks VLM (59.214 muestras) | 72,84 % (+4,68 pp vs. base) |
| Latencia en una RTX 5090D (LIBERO 2 camaras) | 92,0 ms P50 (>10 Hz) |

No se han publicado en la informacion disponible resultados de benchmarks clasicos de texto como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,8 GiB en una unica RTX 5090D segun el autor (con el stack de servicio descrito); el ejemplo de vLLM usa bfloat16, por lo que el peso completo en bfloat16 ronda los 18,8 GB de repositorio.
- GPU recomendadas: NVIDIA RTX 5090D (medida reportada); no se indican recomendaciones para A100, H100 u otras GPU de centro de datos.
- Cabe en GPU de consumo: si, al menos en RTX 5090D con 7,8 GiB; no se especifica si cabe en tarjetas con menos VRAM.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) y el stack de servicio para una unica RTX 5090D del repositorio SPAR; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 92,0 ms P50 (mas de 10 Hz) en LIBERO con dos camaras sobre una RTX 5090D; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-RL-LIBERO-Fast | 9,41 B | 32.768 | LIBERO-2000 99,50 %; LIBERO-Plus 89,21 %; LIBERO-Pro 79,15 %; VLM 72,84 % | Apache 2.0 | Hugging Face (manyuan97/SPAR-9B-RL-LIBERO-Fast) |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | VLM 72,84 % - 4,68 pp segun el autor | no disponible | Hugging Face |
| π₀.₅ | no disponible | no disponible | LIBERO-Pro 79,15 % - 25,9 pp segun el autor | no disponible | no disponible |

La comparativa con π₀.₅ solo aporta la diferencia de 25,9 puntos porcentuales en LIBERO-Pro reportada por el autor; no se dispone de parametros, contexto ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se reporta evaluacion especifica; al ser un VLM general, el riesgo en tareas fuera de robotica no esta cuantificado.
- Limitaciones de contexto o idioma: el contexto de servicio sugerido es de 32.768 tokens; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia no disponible en la informacion; conviene verificar la compatibilidad antes de uso comercial.
- Caveat de inferencia: el modo 0-CoT Fast exige pre-rellenar hasta los dos puntos de la coordenada de apertura sin espacios finales (`build_bpe_safe_json_prefill`) para que la tokenizacion BPE de numeros negativos coincida con el entrenamiento; omitirlo puede degradar la precision de la accion.
- Caveat de evaluacion: los resultados de LIBERO y VLM son los reportados por el autor y no se han verificado de forma independiente en la informacion disponible.
- Caveat de despliegue: la latencia de 92,0 ms P50 se midio en una RTX 5090D con el stack especifico del proyecto; no se garantiza en otras GPU ni con vLLM generico.
- El checkpoint corresponde a una etapa concreta (Stage 3, RL online multi-turno) y no se documentan otras etapas ni variantes en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-RL-LIBERO-Fast
- Pagina del proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- PDF del informe tecnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- Repositorio GitHub: https://github.com/manyuan97/spar
- Coleccion en Hugging Face: https://huggingface.co/collections/manyuan97/spar
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
