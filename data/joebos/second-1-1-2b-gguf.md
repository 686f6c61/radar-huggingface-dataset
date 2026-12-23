# joebos/Second-1.1-2B-GGUF

## Resumen

Second-1.1-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.1-2B, un modelo de lenguaje de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) especializado en el analisis de partidas de ajedrez y entrenado por el autor joebos. Su proposito es generar explicaciones en lenguaje natural sobre posiciones y partidas de ajedrez, apoyandose en Stockfish para la evaluacion objetiva, el veredicto y la mejor jugada. El modelo esta disenado para ejecutarse localmente, tanto en escritorio con llama.cpp como en navegador (Chrome y Edge) mediante wllama y WebAssembly.

La relevancia de esta ficha radica en que el repositorio incluye tanto un GGUF monolitico Q4_K_M de aproximadamente 1,2 GB como tres fragmentos de menos de 500 MB pensados para el almacenamiento en cache OPFS del navegador, lo que permite inferencia local sin servidor. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente al ingles. El modelo base en safetensors es joebos/Second-1.1-2B y el conjunto de datos de evaluacion asociado es joebos/second-chess-bench-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 1024`) |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (monolitico y en 3 fragmentos para navegador) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (no se especifica si es un transformer denso, MoE u otra variante), ni el numero de tokens de entrenamiento, ni la composicion del dataset. El modelo base es joebos/Second-1.1-2B, del que esta version GGUF es una cuantizacion Q4_K_M. El repositorio hace referencia a un dataset de benchmark y RL denominado joebos/second-chess-bench-1.1, lo que sugiere que el ajuste incluyo una fase de aprendizaje por refuerzo o evaluacion con recompensa, aunque no se aportan detalles sobre el algoritmo ni sobre el proceso de RLHF o DPO.

Como innovaciones tecnicas destacables, el modelo incorpora un formato de prompt estructurado y una plantilla "non-thinking" documentada en docs/prompt_format.md, y se distribuye en fragmentos de menos de 500 MB para permitir la carga progresiva y el cacheo en OPFS dentro de wllama en Chrome y Edge. La inferencia recomendada usa temperatura 0.0 y una ventana de contexto de 1024 tokens en el ejemplo de llama.cpp.

## Capacidades

- Generacion de texto en ingles orientada al analisis de partidas y posiciones de ajedrez.
- Explicaciones en lenguaje natural de evaluaciones, veredictos y mejores jugadas, apoyandose en Stockfish como referencia objetiva.
- Formato de prompt estructurado con plantilla "non-thinking" para entradas de ajedrez.
- Ejecucion local en escritorio con llama.cpp y en navegador con wllama (WebAssembly) en Chrome y Edge.
- Carga por fragmentos de menos de 500 MB para cacheo en OPFS en el navegador.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso fuera del dominio de ajedrez.

## Casos de uso

- Revision de partidas en Lichess: el modelo genera explicaciones en lenguaje natural de las posiciones y jugadas de una partida ya finalizada, usando Stockfish para la evaluacion y el veredicto; la extension bloquea el uso en partidas en vivo, acertijos y paginas no verificadas.
- Estudio de ajedrez en el navegador: gracias a los fragmentos de menos de 500 MB y a wllama, el modelo puede cargarse en Chrome o Edge sin instalar nada y ofrecer analisis local de posiciones.
- Analisis de posiciones concretas: el modelo recibe un prompt estructurado con la posicion y devuelve una explicacion en ingles de la evaluacion y la mejor jugada sugerida por Stockfish.
- Extension de navegador para coaching de ajedrez: la extension de Chrome Web Store integra el modelo para ofrecer comentarios post-partida junto al tablero de Lichess.
- Evaluacion y benchmarking de modelos de ajedrez: el dataset joebos/second-chess-bench-1.1 y los informes de evaluacion permiten medir la calidad de las explicaciones con metricas como Hard-Fail Rate y Mean Reward.
- Despliegue local en escritorio: mediante llama.cpp con el GGUF monolitico Q4_K_M de aproximadamente 1,2 GB, para analisis offline de partidas sin conexion a servidores externos.
- Demo web sin instalacion: el Space joebos/second-chess-demo permite probar el modelo directamente en el navegador.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto congelado testset-1.1 (320 elementos, Reward v3):

| Metrica | Valor |
|---|---|
| Hard-Fail Rate | 2,81 % (9 / 320) |
| Mean Reward | 0,9530 |
| Verdict Accuracy | 100,0 % |
| Length in Target Band | 100,0 % |
| Debiased Rubric (gemini-3.8-flash) | 3,60 / 5,0 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF monolitico Q4_K_M ocupa aproximadamente 1,2 GB, por lo que la inferencia cabe en GPUs consumer de gama media y baja; no se proporciona una cifra exacta de VRAM.
- GPU recomendadas: no disponible; al ser un modelo de aproximadamente 1,88 mil millones de parametros en Q4_K_M, es viable en GPUs consumer, aunque no se indican modelos concretos.
- Cabe en GPU consumer: si, dado el tamano del archivo Q4_K_M (aproximadamente 1,2 GB); no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp en escritorio (con `--hf-file` explicito para seleccionar el GGUF monolitico) y wllama (WebAssembly) en Chrome y Edge con los tres fragmentos de menos de 500 MB.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (modelos pequenos especializados en ajedrez o modelos de aproximadamente 2B en GGUF). No disponible.

## Limitaciones y advertencias

- El propio autor advierte de que, al ser un modelo pequeno, las explicaciones pueden contener detalles incorrectos; se debe confiar en Stockfish para la evaluacion, el veredicto y la mejor jugada.
- El modelo esta orientado exclusivamente al ingles (idiomas: en); no se documenta soporte multilingue.
- Uso previsto limitado a revision y estudio post-partida; la extension falla de forma cerrada en partidas en vivo, acertijos y paginas no verificadas de la pestana de Lichess, pero el bloqueo no comprueba otras pestanas ni ventanas.
- Riesgo de alucinacion en detalles de las explicaciones, mitigado parcialmente por el uso de Stockfish como referencia.
- La longitud de contexto no esta documentada; el ejemplo de llama.cpp usa 1024 tokens, lo que limita el analisis de partidas muy largas en una sola pasada.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales documentadas mas alla del aviso de uso responsable en partidas en vivo.
- No se documentan sesgos conocidos ni datos de entrenamiento que permitan evaluarlos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Modelo base en safetensors: https://huggingface.co/joebos/Second-1.1-2B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina de presentacion: https://kleinebossie.github.io/second
- Codigo fuente e informes de evaluacion: https://github.com/kleinebossie/second
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-2B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Bloqueo de la extension: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- wllama: https://github.com/ngxson/wllama
