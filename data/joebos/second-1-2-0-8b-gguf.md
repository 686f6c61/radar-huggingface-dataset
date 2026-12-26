# joebos/Second-1.2-0.8B-GGUF

## Resumen

Second-1.2-0.8B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.2-0.8B, un modelo de lenguaje de 752.393.024 parametros (aproximadamente 0,8B) desarrollado por el usuario joebos. Se trata de un modelo especializado en el ambito del ajedrez: su proposito es redactar explicaciones en lenguaje natural sobre posiciones de ajedrez partiendo de datos objetivos generados por Stockfish (evaluacion, veredicto y mejor jugada), y esta pensado para ejecutarse integramente en local.

La relevancia de esta ficha concreta radica en que el archivo Q4_K_M (unos 510 MB) es el modelo por defecto de la extension de navegador Second, que se ejecuta en el cliente mediante wllama (WebAssembly) sin enviar datos a servidores externos. La version 1.2 introduce mejoras sustanciales respecto a 1.1 en la reduccion de afirmaciones demostrablemente falsas: segun la model card, pasa del 33,0 % al 7,0 % de textos con una frase demostrablemente falsa en una evaluacion de 600 posiciones.

El modelo esta bajo licencia Apache 2.0, soporta unicamente ingles y esta orientado al analisis de partidas ya finalizadas, con bloqueos explicitos en la extension para partidas en vivo, problemas y paginas no verificables. No se dispone de datos sobre arquitectura interna, longitud de contexto oficial ni parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la informacion disponible) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 1024`) |
| Tipos de cuantizacion | Q4_K_M (GGUF, generado con imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Second-1.2-0.8B-Q4_K_M.gguf`, ~510 MB); pesos completos en `joebos/Second-1.2-0.8B` |

Datos adicionales de metadatos: pipeline `text-generation`, libreria `gguf`, tamano del repositorio 0,5 GB, compatible con endpoints, etiquetado como conversacional. Modelo base: `joebos/Second-1.2-0.8B`.

## Arquitectura y entrenamiento

No se detalla en la informacion disponible el tipo de arquitectura (transformer, MoE, hibrida, etc.) ni el numero de capas, dimensiones o mecanismo de atencion del modelo base. Lo que si se documenta es el proceso de entrenamiento de la version 1.2 y sus diferencias respecto a 1.1:

- **Datos de entrenamiento regenerados.** El 35 % de los textos de entrenamiento de 1.1 contenian una frase demostrablemente falsa. Para 1.2, el modelo `Second-1.1-27B` genero nuevos textos y solo se conservaron aquellos sin ninguna frase demostrablemente falsa. El dataset asociado es `joebos/second-1.2-training`.
- **Refuerzo durante el aprendizaje por refuerzo (GRPO).** Se aplica una penalizacion por puntos cuando el texto incluye una frase demostrablemente falsa y tambien cuando una frase no dice nada relevante sobre la posicion.
- **Textos mas cortos.** La longitud media baja de unas 73 palabras a unas 50 palabras por explicacion.
- **Prompt especifico.** El modelo espera un prompt exacto documentado en `docs/prompt_format.md`, con los hechos aportados por Stockfish y sin modo de razonamiento (etiquetas think desactivadas).

La cuantizacion Q4_K_M se genero con imatrix, segun las etiquetas del repositorio, y es el unico archivo GGUF publicado en este repositorio.

## Capacidades

- Generacion de texto en ingles orientada a la explicacion de posiciones de ajedrez a partir de hechos estructurados de Stockfish.
- Redaccion de explicaciones breves (unas 50 palabras) sobre el veredicto, la evaluacion y la mejor jugada.
- Generacion conversacional (etiqueta `conversational` en metadatos).
- Inferencia local en navegador mediante wllama (WebAssembly) o en escritorio mediante llama.cpp.
- Ejecucion determinista con temperatura 0,0 en el ejemplo oficial de uso.
- Capacidad de tool calling / function calling: no disponible.
- Capacidad de agentes y razonamiento multi-paso: no disponible; la model card indica explicitamente que el modelo espera el prompt sin modo de pensamiento ("without thinking").
- Capacidades multilingues: solo ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- **Revision de partidas finalizadas en ajedrez (analisis post-partida).** El modelo recibe el prompt exacto documentado, con la evaluacion, el veredicto y la mejor jugada proporcionados por Stockfish, y produce una explicacion legible para el jugador. Es adecuado porque separa el calculo (Stockfish) de la redaccion (el LLM), lo que reduce el riesgo de errores en la evaluacion.
- **Extension de navegador para estudiar partidas en Lichess o Chess.com.** La extension Second v1.2.0 integra este archivo Q4_K_M y se ejecuta en el cliente con wllama; el modelo se usa para generar el texto explicativo mientras la interfaz aplica la comprobacion de afirmaciones.
- **Procesamiento 100 % local sin fuga de datos.** Al ejecutarse con WebAssembly o llama.cpp, las posiciones del usuario no salen del dispositivo. Es idoneo en entornos con requisitos de privacidad, ya que el modelo ocupa unos 510 MB y puede cargarse en un navegador de escritorio.
- **Evaluacion de calidad de explicaciones (benchmark de ajedrez).** El dataset `joebos/second-chess-bench-1.1` y los informes de evaluacion del repositorio GitHub permiten reproducir las mediciones de afirmaciones falsas y de "hard fails" sobre `testset-1.1` (320 items, Reward v3), lo que sirve a investigadores que quieran auditar el comportamiento del modelo.
- **Generacion de comentarios breves en lote para partidas archivadas.** Con explicaciones de unas 50 palabras, el modelo es adecuado para anotar lotes de posiciones ya analizadas por Stockfish donde se prioriza concision sobre profundidad.
- **Integracion en pipelines de llama.cpp de bajo consumo.** Al ser un GGUF Q4_K_M de ~510 MB, puede invocarse con `llama-cli` en scripts que combinen salida de Stockfish con generacion de texto, con `--temp 0.0` para fijar la salida.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible comparan `Second-1.1-0.8B` con `Second-1.2-0.8B`, todos medidos sobre el archivo `Q4_K_M`:

| Metrica | `Second-1.1-0.8B` | `Second-1.2-0.8B` |
|---|---:|---:|
| Textos con una frase demostrablemente falsa (600 posiciones, sin la comprobacion de afirmaciones de la extension) | 33,0 % | 7,0 % |
| Test ciego: textos con una afirmacion falsa (293 posiciones, tal como se muestran en la extension) | 63 % | 38 % |
| Test ciego: textos con una afirmacion falsa grave | 43 % | 23 % |
| Test ciego: textos que dan la razon real | 79 % | 85 % |
| Test ciego: texto preferido (recuento) | 77 | 186 |
| Hard fails en `testset-1.1` (320 items, Reward v3) | 6 | 13 |

Notas metodologicas de la model card: el test ciego compara la extension v1.1.4 con `Second-1.1-0.8B` frente a la extension v1.2.0 con `Second-1.2-0.8B`, por lo que la mejor comprobacion de afirmaciones de v1.2.0 forma parte de la diferencia. Los revisores son modelos de IA con motor y desconocian que texto era cual. De los 13 hard fails, 5 solo omiten una idea posicional que el entrenamiento de 1.2 ya no solicita.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el archivo Q4_K_M ocupa unos 510 MB en disco; la memoria necesaria para cargarlo en CPU o GPU debe sumar ese peso mas el espacio de trabajo de contexto (no cuantificado en la informacion disponible). El ejemplo oficial usa `-c 1024`.
- **GPU recomendadas:** no se especifican en la informacion disponible; el caso de uso principal es CPU o navegador (WebAssembly), no GPU dedicada.
- **Cabe en GPU de consumo:** si, por tamano (~0,5 GB cuantizado) es compatible con cualquier GPU de consumo, aunque no hay datos oficiales de despliegue en GPU.
- **Opciones de despliegue:** llama.cpp (`llama-cli -hf joebos/Second-1.2-0.8B-GGUF --hf-file Second-1.2-0.8B-Q4_K_M.gguf`), wllama (WebAssembly) para navegador y la extension de Chrome y Edge. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput estimados:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion publicada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.2-0.8B-GGUF | 752.393.024 | Q4_K_M (~510 MB) | no disponible | Apache 2.0 | Hugging Face, web demo, extension Chrome y Edge |
| Second-1.2-0.8B | no disponible | pesos completos | no disponible | Apache 2.0 | Hugging Face |
| Second-1.1-0.8B | no disponible | no disponible | no disponible | no disponible | Referenciado en `joebos/Second-1.2-0.8B-GGUF` |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria (explicacion de ajedrez con facts de motor); las unicas alternativas documentadas son versiones anteriores del mismo proyecto. Los modelos `Second-1.1-27B` y `Second-1.2-27B` aparecen solo como generadores de textos de entrenamiento y no como alternativas de despliegue.

## Limitaciones y advertencias

- **Riesgo de alucinacion considerable.** La model card advierte que es un modelo pequeno que todavia comete errores y recomienda confiar en Stockfish para la evaluacion, el veredicto y la mejor jugada. El 7,0 % de los textos en 600 posiciones contiene una frase demostrablemente falsa; en el test ciego, el 38 % de los textos incluye una afirmacion falsa y el 23 % una falsa grave.
- **Regresion en hard fails.** Pasa de 6 a 13 hard fails en `testset-1.1` (320 items, Reward v3); segun la model card, 5 de los 13 solo omiten una idea posicional que el entrenamiento de 1.2 ya no solicita.
- **Prompt rigido.** El modelo espera el prompt exacto de `docs/prompt_format.md`, con los hechos de Stockfish, sin modo de pensamiento. Cambiar el formato puede degradar la salida.
- **Solo ingles.** No hay soporte multilingue documentado.
- **Contexto no documentado.** La ventana de contexto oficial no esta publicada; el ejemplo usa 1024 tokens, lo que limita entradas muy largas.
- **Restricciones de juego limpio.** El proyecto esta pensado para estudiar partidas finalizadas; la extension bloquea partidas en vivo, problemas y paginas no verificables, y tambien el uso mientras se juega una partida en otra pestana de Lichess o Chess.com del mismo navegador. No puede ver otros navegadores, telefonos o aplicaciones.
- **Comparaciones parciales.** La mejora del test ciego incluye el efecto de una comprobacion de afirmaciones distinta en la extension v1.2.0, no solo del modelo.
- **Licencia Apache 2.0:** permite uso comercial, pero sigue aplicando la advertencia de fiabilidad del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.2-0.8B-GGUF
- Pesos completos: https://huggingface.co/joebos/Second-1.2-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/joebos/second-1.2-training
- Demo web (Space): https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome y Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Sitio del proyecto: https://kleinebossie.github.io/second
- Repositorio GitHub: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluacion de 1.2: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.2.md
- Bloqueo de juego limpio en la extension: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- wllama (runtime WebAssembly): https://github.com/ngxson/wllama
