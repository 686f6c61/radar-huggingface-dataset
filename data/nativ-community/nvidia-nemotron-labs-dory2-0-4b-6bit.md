# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-6bit

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B en cuantizacion 6-bit afin es una conversion comunitaria (nativ-community) del checkpoint BF16 oficial de NVIDIA para su ejecucion en Apple Silicon mediante la libreria MLX y la variante MLX-VLM con soporte nativo de Dory 2.0. El modelo original tiene 4,12 mil millones de parametros y esta disenado para generacion de texto en ingles, con foco en razonamiento, programacion y respuesta a preguntas.

Lo distintivo de Dory 2.0 es su arquitectura de bloques recurrentes: el mismo conjunto de 24 capas compartidas se puede recorrer entre una y cuatro veces por token, de modo que reducir el numero de bucles disminuye el coste computacional (el valor por defecto es cuatro). El modelo combina Gated DeltaProduct, atencion de consultas agrupadas (GQA) y activaciones ReLU al cuadrado, con una ventana de contexto declarada por NVIDIA de hasta 262.144 tokens.

Esta version concreta ocupa 3,832 GB en disco y aplica cuantizacion solo de pesos (6-bit afin, tamano de grupo 64) a embeddings, cabeza de lenguaje, proyecciones de atencion y matrices feed-forward, mientras que el controlador de bucles, adaptadores, proyecciones de estado y compuertas conservan BF16. Es relevante porque permite ejecutar localmente en Mac un modelo con contexto muy largo y modo de razonamiento, algo tradicionalmente reservado a hardware de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con atencion de consultas agrupadas (GQA) y ReLU al cuadrado; 24 capas compartidas con bucle recurrente de 1 a 4 pasadas por token |
| Parametros totales | 4,12 mil millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | hasta 262.144 tokens segun NVIDIA; las comprobaciones locales usaron prompts cortos |
| Tipos de cuantizacion | 6-bit afin, group size 64 (solo pesos); capas de control, compuertas y normalizacion en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW 1.1 (modelo original de NVIDIA); implementacion MLX bajo licencia MIT |
| Formato de pesos | safetensors (MLX); 3,832 GB en ficheros de pesos |

## Arquitectura y entrenamiento

Dory 2.0 emplea una arquitectura hibrida recurrente: 24 capas compartidas que se aplican de una a cuatro veces por token mediante un controlador de bucles. El operador central es Gated DeltaProduct, un mecanismo de estado recurrente con compuertas de decaimiento y actualizacion de estado, combinado con proyecciones de atencion en configuracion de consultas agrupadas y activaciones ReLU al cuadrado. El numero de bucles (`n_recurrent_loops`) es configurable en inferencia: con 1 pasada se reduce el calculo y la latencia, mientras que con 4 se prioriza la calidad mediante mas profundidad efectiva.

La conversion a MLX cuantiza unicamente los pesos de embeddings, cabeza de lenguaje, proyecciones de atencion y matrices feed-forward a 6 bits con grupo 64. Permanecen en BF16 el controlador de bucles y sus adaptadores, la proyeccion de actualizacion de estado, las compuertas de decaimiento GDP (`a_proj`, `b_proj`, `z_proj`), las convoluciones, los sesgos y las normalizaciones. La implementacion mantiene estados de atencion y recurrentes separados por cada bucle; no incluye comparticion de KV del ultimo bucle ni decodificacion autoespeculativa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; los datos de entrenamiento pertenecen al checkpoint original de NVIDIA, no documentados aqui.

## Capacidades

- Generacion de texto en ingles con soporte de plantilla de chat conversacional (`apply_chat_template`).
- Modo de razonamiento activable via `enable_thinking=True` en la plantilla de chat (etiquetas think gestionadas por el tokenizador).
- Razonamiento, programacion y respuesta a preguntas segun la model card.
- Ajuste del esfuerzo computacional por token mediante el numero de bucles recurrentes (1 a 4), permitiendo intercambiar latencia por calidad.
- Contexto de hasta 262.144 tokens segun especificacion de NVIDIA, adecuado para entradas muy largas.
- Ejecucion local en Apple Silicon mediante MLX y MLX-VLM.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion en local en un Mac: el modelo puede generar y responder preguntas sobre codigo en ingles sin salida a la nube, aprovechando la cuantizacion de 6 bits y el reducido espacio en disco (menos de 4 GB) para mantenerlo en memoria residente.
- Razonamiento en modo thinking para problemas de matematicas o logica: activando `enable_thinking=True` y aumentando el limite de tokens, el bucle de razonamiento dispone de mas pasos internos; las comprobaciones del autor incluyen prompts aritmeticos con resultado correcto en modo greedy.
- Preguntas y respuestas sobre documentos extensos: los 262.144 tokens de contexto declarados permiten cargar manuales, contratos o bases de conocimiento largas en una sola pasada, siempre que se valide la precision a contexto largo (no evaluada localmente).
- Prototipado rapido de aplicaciones conversacionales en escritorio: la plantilla de chat y la API `generate`/`load` de mlx-vlm facilitan integrar el modelo en herramientas locales de escritorio o notebooks sin infraestructura de servidor.
- Evaluacion y desarrollo de arquitecturas recurrentes: investigadores pueden alternar entre 1 y 4 bucles por token para medir el compromiso entre calidad y coste computacional en su propia tarea, un experimento dificil de replicar en modelos transformer clasicos.
- Generacion de texto con baja latencia en entornos privados o sin conexion: la opcion de una sola pasada (`n_recurrent_loops = 1`) produce una respuesta mas rapida para tareas sencillas como clasificacion de intenciones o extraccion de informacion en ingles.
- Banco de pruebas de cuantizacion en Apple Silicon: sirve para comparar la calidad del formato 6-bit afin con grupo 64 frente al BF16 original en tareas de geografia, aritmetica y generacion abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision a contexto largo y el rendimiento en benchmarks no fueron evaluados; solo se reportan comprobaciones funcionales de carga estricta, inferencia con y sin cache para 1 a 4 bucles, y prompts cortos de geografia y aritmetica en modo greedy.

## Requisitos de hardware

- Inferencia disenada para Apple Silicon (MLX); no hay requisitos publicados para GPU NVIDIA.
- Espacio en disco: 3,832 GB de ficheros de pesos; el repositorio completo ocupa 3,9 GB.
- VRAM/ memoria unificada estimada: no disponible en la informacion proporcionada; el almacenamiento de pesos de 3,832 GB supone un minimo practico de memoria unificada en torno a 4 GB, mas el estado recurrente y la cache KV, sin cifra oficial.
- Compatible con Mac con memoria unificada suficiente para carga de un modelo de ~4 GB; no se indica el minimo de memoria del sistema.
- Opciones de despliegue documentadas: MLX-VLM (build probado de la PR 3042 de Neywa-Labs/mlx-vlm) con mlx==0.33.0 y transformers==5.27.1.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; el formato no es GGUF sino safetensors para MLX.
- Latencia y throughput: no disponibles; la model card solo indica cualitativamente que reducir bucles baja el calculo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B 6-bit (esta ficha) | 4,12 B | 262.144 tokens (segun NVIDIA) | 6-bit afin, grupo 64 | OpenMDW 1.1 (MLX: MIT) | safetensors (MLX) |
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 (original) | 4,12 B | 262.144 tokens (segun NVIDIA) | BF16 | OpenMDW 1.1 | safetensors |
| Alternativas de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El desarrollo por parte de la comunidad (nativ-community) no equivale al soporte oficial de NVIDIA; la implementacion MLX es de parte, bajo licencia MIT, y requiere una build especifica de mlx-vlm.
- Las comprobaciones realizadas son funcionales y de prompts cortos; la precision a contexto largo (hasta 262.144 tokens) no ha sido validada.
- No se han medido benchmarks estandar (MMLU, HumanEval, GSM8K); el rendimiento real frente a modelos transformer de tamano similar es desconocido.
- Riesgo de alucinacion inherente a modelos generativos: los prompts de geografia y aritmetica pasados en greedy no garantizan fiabilidad en dominios abiertos.
- La cuantizacion 6-bit puede degradar la calidad frente al BF16, especialmente en tareas de razonamiento largo; no hay evaluacion comparativa publicada.
- La licencia OpenMDW 1.1 impone condiciones que deben revisarse en el fichero LICENSE antes de uso comercial; la implementacion MLX es MIT, pero los pesos heredan la licencia del modelo base.
- Limitaciones de la implementacion: sin comparticion de KV del ultimo bucle ni decodificacion autoespeculativa; al cambiar `n_recurrent_loops` es obligatorio usar una cache nueva, lo que complica el ajuste dinamico en produccion.
- Algunos componentes conservan BF16, por lo que el ahorro de memoria no es uniforme y el calculo de requisitos debe incluir esas capas.
- El repositorio muestra pocas descargas (216) y 1 like en el momento del registro; el ecosistema de soporte y las pruebas de terceros son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-6bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision del checkpoint BF16 usada en la conversion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- PR de soporte nativo de Dory 2.0 en MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/pull/3042
- Build probado de MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/archive/ec306b6dc43b2671f1ebe6a5c3aa9ee7de2e1dd6.zip
- Sitio de Nativ: https://runnativ.ai/
