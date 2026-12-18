# CompiwerAI/Mtrini-SVL-2.1-Pro

## Resumen

Mtrini SVL 2.1 Pro es un modelo de vision-lenguaje (VLM) de pesos abiertos desarrollado por Compiwer AI (Marruecos). Cuenta con 9.409.813.744 parametros y se distribuye en precision BF16, con un tamano de repositorio de 18,8 GB. Su propuesta principal es combinar razonamiento previo a la respuesta (etiquetas think), lectura de imagenes y cobertura de cuatro idiomas: ingles, frances, arabe y darija marroqui (codigo `ary`), este ultimo un idioma de bajos recursos.

El modelo parte de Mtrini SVL 2.0 y se entrena con una ronda de Gated Self-Training, una metodologia en la que cada ronda de entrenamiento solo se conserva si ninguna metrica de referencia empeora mas alla de un margen fijado de antemano. Esta version corresponde a la ronda 1 y se publico inicialmente con el checkpoint YUBA-XV. Su relevancia actual radica en que es una de las pocas alternativas abiertas con soporte explicito de darija junto a vision y razonamiento, con una ventana de contexto de 262.144 tokens.

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con 32 capas (24 de atencion lineal y 8 de atencion completa), un tamano oculto de 4.096 y un vocabulario de 248.320 tokens. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer hibrido, 32 capas: 24 de atencion lineal y 8 de atencion completa) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (en), arabe (ar), frances (fr), darija marroqui (ary) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales de arquitectura: tamano oculto 4.096, 16 cabezas de consulta y 4 de clave-valor, vocabulario de 248.320 tokens, codificador de vision de 27 capas con parches de 16 px y fusion 2 x 2.

## Arquitectura y entrenamiento

El modelo es un transformer hibrido multimodal. De sus 32 capas, 24 emplean atencion lineal y 8 atencion completa, una combinacion orientada a reducir el coste de atencion a contextos largos (hasta 262.144 tokens) manteniendo capas de atencion completa para la recuperacion precisa de informacion. El codificador de vision tiene 27 capas, procesa la imagen en parches de 16 px y aplica una fusion 2 x 2 antes de proyectar las representaciones al espacio del modelo de lenguaje.

El entrenamiento parte de Mtrini SVL 2.0 y se aplica una ronda de Gated Self-Training. En cada ronda se reevaluan todos los benchmarks de seguimiento y la ronda se conserva solo si ninguna puntuacion cae mas alla de un margen preestablecido; en caso contrario se descarta y se mantiene el checkpoint anterior. Segun la model card, esta ronda duplico la puntuacion en LiveCodeBench v6 (hard), de 7,5 a 15,0, y subio GPQA Diamond en 4 puntos. El modelo razona antes de responder mediante etiquetas think, por lo que conviene reservar un `max_new_tokens` amplio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento previo a la respuesta mediante etiquetas think.
- Comprension de imagenes y respuesta a preguntas sobre ellas (pipeline `image-text-to-text`).
- Razonamiento cientifico y matematico de nivel intermedio: 62,6 en GPQA Diamond y 41,7 en HMMT February 2026.
- Generacion de codigo: 15,0 en LiveCodeBench v6 (hard) con todos los tests aprobados.
- Generacion de SQL con precision de ejecucion del 52,5 en BIRD dev.
- Multilingue en ingles, arabe, frances y darija marroqui, con evaluacion especifica en DarijaMMLU (63,7 sobre 400 preguntas).
- Conversacion multi-turno con ventana de 262.144 tokens.
- Compatible con endpoints y con servidor OpenAI-compatible via vLLM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Otras modalidades (audio, video): no disponible.

## Casos de uso

- Atencion al cliente en darija y arabe: el modelo puede gestionar conversaciones multi-turno en darija marroqui, arabe, frances o ingles gracias a su ventana de 262.144 tokens, lo que permite mantener el historial completo de la conversacion sin truncar. Es uno de los pocos modelos abiertos con evaluacion publicada en DarijaMMLU.
- Analisis de documentos e imagenes en contextos administrativos marroquies: con el pipeline image-text-to-text, puede extraer y resumir informacion de fotografias de formularios, recibos o documentos escritos en arabe o frances, y responder preguntas sobre ellos.
- Asistente de codigo con razonamiento: los 15,0 puntos en LiveCodeBench v6 (hard) lo hacen util para tareas de programacion de dificultad media con explicacion del razonamiento previo; adecuado para revision de codigo y generacion de fragmentos, no para problemas de competicion.
- Generacion de consultas SQL sobre esquemas de bases de datos: con un 52,5 de precision de ejecucion en BIRD dev, puede usarse como capa de traduccion de lenguaje natural a SQL en herramientas internas de analitica, con validacion humana en consultas criticas.
- Procesamiento de imagenes con preguntas en contexto largo: el contexto de 262.144 tokens permite analizar varias imagenes en una misma conversacion (por ejemplo, comparar capturas o paginas escaneadas) manteniendo el hilo completo.
- Despliegue en servidores OpenAI-compatibles: la integracion directa con `vllm serve` permite sustituir endpoints existentes en aplicaciones que ya consumen la API de OpenAI, incluyendo entradas multimodales.
- Investigacion en idiomas de bajos recursos: sirve como base para experimentos de ajuste fino en darija y otras variantes del arabe, dado que la licencia Apache-2.0 permite uso comercial y modificacion.

## Benchmarks y rendimiento

Resultados publicados por Compiwer AI, medidos con los mismos tests y ajustes para ambos modelos. Las puntuaciones son porcentajes.

| Categoria | Benchmark | Ajuste | Mtrini SVL 2.0 | Mtrini SVL 2.1 Pro | Delta |
|---|---|---|---:|---:|---:|
| Razonamiento | Humanity's Last Exam | solo texto, correccion estricta | 6,2 | 7,7 | +1,5 |
| Ciencia | GPQA Diamond | | 58,6 | 62,6 | +4,0 |
| Matematicas | HMMT February 2026 | media de 4 intentos | 40,2 | 41,7 | +1,5 |
| Matematicas | MathArena Apex 2025 | media de 4 intentos | 0,0 | 0,0 | 0,0 |
| Codigo | LiveCodeBench v6 (hard) | todos los tests deben pasar | 7,5 | 15,0 | +7,5 |
| Codigo | Codeforces 2000+ | tests oficiales | 1,7 | 1,7 | 0,0 |
| SQL | BIRD dev | precision de ejecucion | 54,2 | 52,5 | -1,7 |
| Darija | DarijaMMLU | 400 preguntas | 64,5 | 63,7 | -0,8 |

La model card advierte de que no son resultados oficiales de leaderboard: cada pregunta se respondio una sola vez salvo que el ajuste indique lo contrario, y Humanity's Last Exam se corrigio sin modelo juez, por lo que la cifra es inferior a las oficiales. Las caidas en BIRD dev y DarijaMMLU estan dentro del margen preestablecido de la puerta de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB de pesos, por lo que se recomienda una GPU con al menos 24 GB de memoria (indicacion explicita de la model card).
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S, RTX 4090 (24 GB) para BF16 justo; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 16 GB o menos, aunque no se publican pesos cuantizados en el repositorio.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16; en RTX 3090 (24 GB) de forma equivalente. En GPUs de 16 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: `transformers` (con una version reciente que soporte la arquitectura `qwen3_5`), vLLM (`vllm serve CompiwerAI/Mtrini-SVL-2.1-Pro`, que levanta un servidor OpenAI-compatible), y endpoints compatibles. Soporte de llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible. La model card solo senala que el modelo razona antes de responder, por lo que hay que dejar margen suficiente en `max_new_tokens`.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. La unica comparacion publicada es contra su version anterior, Mtrini SVL 2.0, cuyos resultados figuran en la tabla de benchmarks. No se han facilitado cifras de modelos alternativos de 9-10B con vision y multilingue, por lo que la comparativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Matematicas de competicion: puntuacion de 0,0 en MathArena Apex 2025, por lo que no es adecuado para problemas de nivel olimpiada.
- Programacion competitiva: 1,7 en Codeforces 2000+, insuficiente para problemas de alta dificultad.
- Text-to-SQL: la precision de ejecucion bajo de 54,2 a 52,5 en esta ronda; conviene validar las consultas generadas antes de ejecutarlas en produccion.
- Darija: la puntuacion en DarijaMMLU bajo ligeramente (de 64,5 a 63,7), dentro del margen de la puerta de entrenamiento pero sin mejora.
- Alucinacion: como cualquier modelo de lenguaje puede equivocarse con confianza; la model card recomienda verificar las salidas importantes.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Cobertura de idiomas: solo se declaran ingles, arabe, frances y darija; el rendimiento en otros idiomas no esta evaluado.
- Licencia: Apache-2.0 permite uso comercial y modificacion; se incluyen en el repositorio la licencia y los avisos del modelo base.
- Razonamiento previo: las etiquetas think consumen tokens antes de la respuesta final, lo que incrementa la latencia y exige configurar `max_new_tokens` con margen.
- Compatibilidad: requiere una version reciente de `transformers` que soporte la arquitectura `qwen3_5`; versiones antiguas no podran cargar el modelo.
- Madurez del ecosistema: el modelo tiene 59 descargas y 0 likes en el Hub en el momento de la consulta, y no se publican pesos cuantizados ni resultados de terceros que permitan validar las cifras del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CompiwerAI/Mtrini-SVL-2.1-Pro
- Perfil del autor en X: https://x.com/compiwer_ai
- Contacto: hello@compiwer.ai
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
