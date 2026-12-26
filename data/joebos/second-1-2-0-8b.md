# joebos/Second-1.2-0.8B

## Resumen
Second-1.2-0.8B es un modelo de lenguaje especializado en ajedrez desarrollado por joebos, obtenido mediante ajuste fino de Qwen/Qwen3.5-0.8B. Su funcion principal es convertir las evaluaciones y mejores lineas calculadas por Stockfish en explicaciones breves en ingles sencillo (unas 50 palabras). No pretende calcular jugadas por si mismo, sino narrar hechos ya verificados por el motor.

El modelo esta pensado como motor por defecto de la extension de navegador Second, que analiza partidas de ajedrez finalizadas en Lichess y Chess.com. Su relevancia radica en que demuestra una metodologia de entrenamiento con recompensas verificables (GRPO) para penalizar afirmaciones probablemente falsas, reduciendo significativamente la alucinacion en un dominio acotado. Con 752 millones de parametros, esta disenado para ejecutarse en local.

La version 1.2 introduce textos de entrenamiento filtrados (solo textos sin frases demostrablemente falsas, generados por Second-1.1-27B), una recompensa adicional en GRPO por veracidad y sustancia, y textos de salida mas cortos. El archivo de navegador en Q4_K_M ocupa aproximadamente 510 MB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: qwen3_5_text; ajuste fino de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en el ejemplo de llama.cpp se usa -c 1024) |
| Tipos de cuantizacion | Q4_K_M (archivo de navegador de ~510 MB; repositorio GGUF con ficheros cuantizados) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo joebos/Second-1.2-0.8B-GGUF) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B como base y se ajusta para generar explicaciones de posiciones de ajedrez a partir de hechos proporcionados por Stockfish. La arquitectura concreta (detalles de capas, atencion, etc.) no se detalla en la informacion disponible mas alla de la etiqueta qwen3_5_text. El pipeline es de generacion de texto y se distribuye como pesos safetensors y como GGUF para llama.cpp.

El entrenamiento incorpora refinamiento con recompensas verificables mediante GRPO (Group Relative Policy Optimization). En GRPO, una frase demostrablemente falsa penaliza, y tambien lo hace una frase que no aporta nada sobre la posicion. Para la version 1.2 se generaron textos nuevos con Second-1.1-27B, manteniendo unicamente los textos sin frases demostrablemente falsas. La longitud media de la salida se redujo de unas 73 palabras a unas 50. El modelo espera el formato exacto de prompt documentado en docs/prompt_format.md, con los hechos de Stockfish y sin el modo de razonamiento (etiquetas think deshabilitadas).

## Capacidades
- Generacion de explicaciones de posiciones de ajedrez en ingles sencillo a partir de datos de Stockfish (evaluacion, veredicto, mejor jugada y lineas).
- Capacidad conversacional en el contexto del dominio de ajedrez (generacion de texto).
- Ajuste guiado por recompensas verificables (GRPO) para mejorar veracidad y sustancia de las afirmaciones.
- Capacidad de analizar posiciones con objetos de ajedrez (tag chess), con soporte de herramientas de analisis tipo Lichess y Stockfish.
- Generacion de texto en un unico idioma (ingles); no se documentan capacidades multilingues.
- No se documentan capacidades de vision, audio, tool calling general ni razonamiento multi-paso.

## Casos de uso
- Asistente de analisis en extension de navegador: la extension toma la evaluacion y lineas de Stockfish y el modelo las traduce a una explicacion breve y comprensible para el usuario tras una partida finalizada.
- Estudio post-mortem de partidas en Lichess o Chess.com: tras terminar una partida, el modelo resume el sentido de una jugada o de un error apuntando a la evaluacion del motor y la mejor linea.
- Aprendizaje de patrones de jugadas: para jugadores aficionados que quieren entender por que una jugada es buena o mala, el texto breve (unas 50 palabras) facilita la lectura rapida.
- Integracion local en escritorio: ejecutandose con llama.cpp a partir del GGUF, sirve como chatbot especializado con las lineas de Stockfish como entrada.
- Evaluacion comparativa de metodologias de alineacion: como caso de estudio de GRPO con recompensas verificables para reducir alucinaciones en dominios concretos.
- Generacion de resumenes de posiciones en lote: procesar posiciones de un archivo de partidas y anotar comentarios explicativos para bases de datos de entrenamiento o documentacion.
- Base para investigacion en seguridad de modelos pequenos: servir de referencia para medir tasas de falsedad verificable en dominios con verdad objetiva.

## Benchmarks y rendimiento
Todos los numeros corresponden al archivo Q4_K_M.

| Metrica | Second-1.1-0.8B | Second-1.2-0.8B |
|---|---:|---:|
| Textos con una frase demostrablemente falsa (600 posiciones, sin la comprobacion de afirmaciones de la extension) | 33,0 % | 7,0 % |
| Test ciego: textos con una afirmacion falsa (293 posiciones, tal como aparecen en la extension) | 63 % | 38 % |
| Test ciego: textos con una afirmacion falsa grave | 43 % | 23 % |
| Test ciego: textos que dan la razon real | 79 % | 85 % |
| Test ciego: texto preferido | 77 | 186 |
| Fallos graves en testset-1.1 (320 items, Reward v3) | 6 | 13 |

Notas de los resultados: el test ciego compara la extension v1.1.4 con Second-1.1-0.8B frente a la extension v1.2.0 con Second-1.2-0.8B, por lo que la mejora incluye tambien la comprobacion de afirmaciones de la extension v1.2.0. Los revisores son modelos de IA con un motor y no conocian el origen de cada texto. 5 de los 13 fallos graves de la version 1.2 solo omiten una idea posicional, que el entrenamiento de 1.2 ya no solicita.

## Requisitos de hardware
- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 510 MB en disco; la VRAM de inferencia sera del mismo orden mas el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion local y en navegador (WebGPU/extension), por lo que cualquier GPU de gama baja o incluso CPU es suficiente.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU actual y tambien en CPU, con el GGUF Q4_K_M.
- Opciones de despliegue: llama.cpp (ejemplo oficial en la model card) y transformers para los pesos safetensors; el repo GGUF esta pensado para navegador y llama.cpp.
- Latencia y throughput estimados: no disponible.
- Comando de ejemplo: `llama-cli -hf joebos/Second-1.2-0.8B-GGUF --hf-file Second-1.2-0.8B-Q4_K_M.gguf -c 1024 --temp 0.0`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Second-1.2-0.8B | 752,4 M | no disponible | Ver tabla de benchmarks | apache-2.0 | HF y GGUF |
| Second-1.1-0.8B | 752,4 M | no disponible | 33,0 % frases falsas; 63 % afirmaciones falsas en test ciego | apache-2.0 | Referenciado en la model card |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | No disponible en la informacion | no disponible | HF |
| Second-1.1-27B | 27 B | no disponible | No disponible en la informacion | apache-2.0 | Referenciado en la model card |

## Limitaciones y advertencias
- Es un modelo pequeno (752,4 M parametros) y sigue cometiendo errores; segun el autor, hay que confiar en Stockfish para la evaluacion, el veredicto y la mejor jugada, no en el modelo.
- En el test ciego de la version 1.2, un 38 % de los textos contenia una afirmacion falsa y un 23 % una afirmacion falsa grave, por lo que la fiabilidad no es total.
- La comparacion del test ciego mezcla cambios de modelo y de extension, lo que introduce un factor de confusion en la medicion.
- Solo esta entrenado y documentado para ingles; no se recogen capacidades multilingues.
- Su uso esperado es el estudio de partidas terminadas; la extension bloquea partidas en vivo, puzzles y paginas no verificables, aunque la extension no puede ver otros navegadores, telefonos ni aplicaciones.
- Riesgo de alucinacion en afirmaciones factuales sobre posiciones (medido en los benchmarks anteriores).
- Licencia Apache 2.0: permite uso comercial, pero el autor la circunscribe a la aplicacion de estudio de partidas descrita.
- Requiere el formato exacto de prompt documentado y no debe activarse el modo de razonamiento (etiquetas think deshabilitadas); un prompt distinto puede degradar la salida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.2-0.8B
- GGUF (navegador y llama.cpp): https://huggingface.co/joebos/Second-1.2-0.8B-GGUF
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Sitio del proyecto: https://kleinebossie.github.io/second
- Dataset de entrenamiento: https://huggingface.co/datasets/joebos/second-1.2-training
- Dataset de benchmark: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Codigo y evaluacion: https://github.com/kleinebossie/second
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.2.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Codigo de bloqueo de la extension: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
