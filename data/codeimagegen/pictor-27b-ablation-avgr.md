# CodeImageGen/Pictor-27B-ablation-avgR

## Resumen

Pictor-27B-ablation-avgR es un modelo de generacion de imagenes basado en codigo, desarrollado por CodeImageGen. No es un modelo de difusion: recibe un prompt de texto y escribe un programa JavaScript que, al renderizarse en un navegador Chrome headless, produce la imagen final. El modelo parte de Qwen/Qwen3.8-27B (26.895.998.464 parametros reales en safetensors) y se afina primero con SFT y despues con GRPO usando la recompensa avgR, definida como la media de dos llamadas independientes a jueces (IR, probablemente instruction/render, y PR, probablemente perceptual/render).

Esta variante concreta es un modelo de ablacion, no el modelo publicado por los autores; la model card indica explicitamente que para uso real debe emplearse Pictor-27B. Su interes es comparativo: aisla el efecto de la recompensa combinada avgR frente a las variantes IR y PR dentro del mismo pipeline de entrenamiento por RL. El checkpoint corresponde al paso 250 de GRPO, en fp16 y con pesos fusionados.

La relevancia actual del enfoque radica en tratar la sintesis de imagen como una tarea de generacion de codigo, lo que permite aprovechar el razonamiento de un LLM de 27B y su capacidad de escribir programas graficos, en lugar de depender de un modelo difusor especializado. El contexto, los idiomas soportados y el detalle completo del dataset no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.8-27B, tag `qwen3_5_text`), con cabeza MTP opcional para decodificacion especulativa |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en fp16; incluye `model-mtp.safetensors` opcional) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.8-27B y se especializa en una tarea de texto a codigo: dado un prompt, genera un programa JavaScript que se ejecuta en Chrome headless para rasterizar la imagen. El entrenamiento consta de dos fases: un ajuste supervisado (SFT) sobre el dataset Pictor-SFT-35k (35.000 ejemplos) y, a continuacion, optimizacion con GRPO (Group Relative Policy Optimization) hasta el paso 250. La recompensa avgR combina dos senales: la media de las evaluaciones de un juez IR y un juez PR, ambas llamadas de forma independiente.

La innovacion principal es el bucle de RL sobre recompensas de calidad de imagen evaluadas por modelos jueces, aplicado a la generacion de codigo grafico en lugar de a la generacion directa de pixeles. Se incluye ademas una cabeza MTP (multi-token prediction) como archivo separado y opcional, destinada a decodificacion especulativa para acelerar la inferencia. El numero exacto de tokens de entrenamiento, la composicion detallada del dataset y los hiperparametros de GRPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de codigo JavaScript a partir de descripciones textuales para producir imagenes renderizables en navegador.
- Razonamiento composicional implicito: el modelo debe planificar escena, objetos, posiciones y estilos antes de escribir el programa.
- Conversacional y compatible con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo tras una API compatible con el pipeline de text-generation.
- Decodificacion especulativa mediante la cabeza MTP opcional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo thinking: no disponibles en la informacion proporcionada.
- No es un modelo de vision ni de audio; su salida es codigo, no imagenes directamente.

## Casos de uso

- Investigacion en RL para generacion de imagen: sirve como punto de comparacion controlado frente a las ablaciones IR y PR para medir el efecto de la recompensa avgR en el paso 250 de GRPO.
- Generacion de ilustraciones vectoriales o graficos programaticos: el modelo escribe JavaScript que dibuja la escena, lo que resulta adecuado para diagramas, iconos y visuales que se benefician de ser reproducibles y editables como codigo.
- Creacion de assets web ligeros: la salida es un programa renderizable, de modo que el resultado puede integrarse en paginas sin almacenar bitmaps pesados.
- Prototipado rapido de escenas visuales en pipelines de investigacion: con el comando `python -m grpo.t2i.eval.generate_one` se puede generar una imagen de prueba y evaluar la calidad del codigo producido.
- Estudio de decodificacion especulativa: la cabeza MTP permite medir ganancias de latencia en un modelo de 27B en tareas de generacion de codigo largo.
- Base para experimentos de destilacion o comparacion de recompensas: al ser un checkpoint intermedio de ablacion, es util para analizar trayectorias de entrenamiento y estabilidad del RL.
- No se recomienda como modelo de produccion para texto a imagen general, ya que los autores remiten a Pictor-27B para ese fin.

## Benchmarks y rendimiento

| Benchmark | Metrica | Pictor-27B-ablation-avgR |
|---|---|---|
| GenEval2 | GM | 48,3 |
| GenEval2 | AM | 76,5 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con las ablaciones IR/PR o con Pictor-27B.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 54 GB solo para pesos (26,9 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 64-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para fp16 sin cuantizar.
- En GPU de consumo (RTX 4090, 24 GB) no cabe en fp16; requeriria cuantizacion a 4 bits (no publicada oficialmente) para aproximarse a los 16-18 GB de pesos.
- Opciones de despliegue: transformers (libreria declarada), con posible uso de vLLM o TGI para servir text-generation; la evaluacion oficial usa un script propio (`grpo.t2i.eval.generate_one`) y requiere Chrome headless como renderizador.
- Latencia y throughput: no disponibles. La generacion de codigo largo mas el renderizado en navegador anade coste respecto a un modelo de texto puro; la cabeza MTP puede reducir la latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B-ablation-avgR | 26,9 B | no disponible | Texto a codigo JS renderizado (ablacion avgR) | Apache-2.0 | Hugging Face |
| Pictor-27B | no disponible | no disponible | Modelo publicado del mismo proyecto | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-IR | no disponible | no disponible | Ablacion con recompensa IR | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-PR | no disponible | no disponible | Ablacion con recompensa PR | Apache-2.0 | Hugging Face |
| Pictor-9B | no disponible | no disponible | Version reducida del enfoque | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada al GenEval2 de esta variante (GM 48,3 / AM 76,5).

## Limitaciones y advertencias

- Es un modelo de ablacion, no el release oficial; los autores recomiendan Pictor-27B para uso real.
- No genera imagenes de forma directa: depende de un renderizador Chrome headless y del repositorio de codigo, que aun no esta publicado ("coming soon"), lo que dificulta la reproducibilidad.
- Riesgo de alucinacion en el codigo generado: programas invalidos o que no renderizan la escena solicitada.
- Idiomas soportados, sesgos conocidos y limitaciones de contexto no estan documentados en la informacion disponible.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- El checkpoint esta en fp16 fusionado; no se ofrecen cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- Al ser un paso intermedio de GRPO (250), su calidad puede ser inferior a la del modelo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Modelo publicado: https://huggingface.co/CodeImageGen/Pictor-27B
- Ablacion IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablacion PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Pictor-27B-SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2612.02434
- Pagina del proyecto: https://codeimagegen.github.io
