# exalandru/HeartMuLa-3B-Quantum-MLX

## Resumen
HeartMuLa-3B-Quantum-MLX es una conversión no oficial del modelo de música HeartMuLa 3B (release `happy-new-year`) al formato MLX, cuantizado en 8, 6 y 4 bits para su ejecución en Apple Silicon. Lo publica el usuario `exalandru` como parte de su proyecto Quantum Suite, y no debe confundirse con una release oficial del equipo HeartMuLa. El modelo subyacente es un modelo fundacional de música que genera canciones completas a partir de letras y etiquetas de estilo, combinando un modelo de lenguaje de 3B parámetros con el decodificador HeartCodec.

El problema que resuelve esta conversión es la portabilidad: los pesos originales están en safetensors para PyTorch, y esta versión los reempaqueta en MLX-affine con grupos de 64, permitiendo inferencia local en Macs con memoria unificada de 16 GB. Las tres variantes (q8, q6, q4) comparten un único decodificador HeartCodec en fp32 de 6,29 GB, lo que reduce el peso total descargable a entre 9,67 y 11,23 GB.

Es relevante porque demuestra el patrón de cuantización de modelos de audio generativo en hardware consumer de Apple, un nicho con pocas alternativas prácticas. La licencia Apache-2.0 del modelo base se mantiene, aunque la conversión en sí no está avalada por el equipo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje transformer (backbone + decoder) acoplado a un decodificador de audio HeartCodec |
| Parametros totales | 3B (modelo de lenguaje); decodificador HeartCodec aparte, 6,29 GB en fp32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX-affine 8, 6 y 4 bits, group size 64 (pesos empaquetados en uint32 con escalas y sesgos bfloat16) |
| Idiomas soportados | no disponible (el modelo base usa tokenizer Llama-3) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors reempaquetados para MLX; manifiesto `quantum-model.json` por variante |

## Arquitectura y entrenamiento
El modelo base HeartMuLa es un modelo fundacional de música que genera audio a partir de letras y etiquetas de estilo. La arquitectura combina un modelo de lenguaje de 3B parámetros (probablemente basado en un transformer tipo Llama, dado que usa el tokenizer Llama-3) con un decodificador de audio HeartCodec que convierte las representaciones latentes en forma de onda. Esta conversión no entrena ni ajusta el modelo: solo cuantiza los pesos lineales del backbone y las capas del decoder a 8, 6 o 4 bits, dejando sin cuantizar las proyecciones de entrada, las cabezas de salida (`codebook0_head`, `audio_heads.*`), los embeddings, las normas y los sesgos, que se almacenan en bfloat16.

El decodificador HeartCodec incluido es solo la mitad decodificadora: se han eliminado el codificador y el estado EMA, y se ha plegado la normalización de pesos. Sus pesos están en float32 y son idénticos en las tres variantes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable de esta conversión es el uso de cuantización MLX-affine con group size 64, que permite ejecutar el modelo en memoria unificada de Apple Silicon sin perder las cabezas de salida en precisión reducida.

## Capacidades
- Generación de música a partir de letras y etiquetas de estilo (text-to-music).
- Producción de canciones completas con estructura musical, no solo fragmentos.
- Control de estilo mediante tags descriptivos.
- Uso del tokenizer Llama-3, lo que facilita el procesamiento de texto de entrada.
- Inferencia local en Apple Silicon mediante MLX.
- Tres niveles de cuantización para ajustar el equilibrio entre calidad y uso de memoria.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha documentado soporte multilingüe explícito.
- No se ha documentado modo thinking, visión ni audio de entrada.

## Casos de uso
- Composición musical asistida en local: un músico puede generar borradores de canciones a partir de una letra y un estilo en su Mac, sin depender de servicios en la nube, gracias a la variante q4 que cabe en 16 GB de memoria unificada.
- Prototipado rápido de bandas sonoras: estudios pequeños pueden generar maquetas de música para vídeo o juegos directamente en un MacBook, usando q6 como compromiso entre calidad y peso.
- Investigación en generación musical: permite reproducir experimentos con HeartMuLa en hardware Apple sin necesidad de GPU NVIDIA, facilitando la comparación de las tres precisiones.
- Educación y demos: talleres sobre modelos generativos de audio pueden ejecutar el modelo en equipos de estudiantes con Apple Silicon, con una descarga total de entre 9,67 y 11,23 GB.
- Generación de jingles y música de fondo: para contenido corto, el modelo puede producir pistas a partir de descripciones de estilo, integrándose en un flujo de trabajo de edición.
- Pruebas de concepto de aplicaciones de música generativa: desarrolladores que quieran validar una idea de producto antes de invertir en infraestructura GPU pueden usar esta conversión como paso intermedio.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre q8, q6 y q4 en una misma tarea de generación musical.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Memoria unificada recomendada: 16 GB para las tres variantes (q8, q6 y q4).
- Descarga total por variante: 11,23 GB (q8), 10,45 GB (q6) y 9,67 GB (q4), incluyendo el codec compartido de 6,29 GB.
- Tamaño del modelo de lenguaje: 4,94 GB (q8), 4,16 GB (q6) y 3,37 GB (q4).
- Hardware objetivo: Apple Silicon con MLX; no está pensado para GPU NVIDIA ni para PyTorch.
- Cabe en Macs consumer con 16 GB de memoria unificada; no se especifican modelos concretos de chip.
- Despliegue: mediante Quantum Music Composer (Quantum Suite); no es un drop-in para `heartlib` ni para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HeartMuLa-3B-Quantum-MLX (esta ficha) | 3B + codec 6,29 GB | no disponible | Apache-2.0 | Hugging Face, conversión no oficial | Solo MLX / Apple Silicon |
| HeartMuLa/HeartMuLa-oss-3B-happy-new-year | 3B | no disponible | Apache-2.0 | Hugging Face, release oficial | Pesos originales en safetensors para PyTorch |
| HeartMuLa/HeartCodec-oss-20260123 | no disponible | no disponible | Apache-2.0 | Hugging Face, release oficial | Decodificador de audio, incluido aquí como dependencia |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias
- Conversión no oficial: el autor indica explícitamente que no es una release del equipo HeartMuLa; no hay garantía de soporte ni de paridad exacta con los pesos originales.
- Solo funciona con MLX y Apple Silicon; no es compatible con PyTorch, `heartlib`, vLLM, llama.cpp, Ollama ni TGI.
- Requiere Quantum Music Composer para instalar y cargar los pesos; no es un reemplazo directo del modelo original.
- El tokenizer no está incluido en el repositorio; debe descargarse de `HeartMuLa/HeartMuLaGen` en una revisión concreta.
- El decodificador HeartCodec se ha recortado a su mitad decodificadora, eliminando el codificador y el estado EMA; esto puede afectar a flujos que esperen el codec completo.
- La cuantización a 4 y 6 bits puede degradar la calidad musical frente a los pesos originales en fp32 o bfloat16; no se han publicado métricas de esa degradación.
- Riesgo de alucinación y de resultados musicales incoherentes no cuantificado; no hay datos de sesgos.
- Idiomas soportados no documentados; el uso del tokenizer Llama-3 no garantiza un buen rendimiento multilingüe en la generación.
- Aunque la licencia es Apache-2.0, conviene verificar los términos del modelo base y del codec antes de un uso comercial en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/exalandru/HeartMuLa-3B-Quantum-MLX
- Modelo base (release oficial): https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year
- Decodificador HeartCodec: https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123
- Tokenizer (Llama-3): https://huggingface.co/HeartMuLa/HeartMuLaGen
- Paper: https://arxiv.org/abs/2601.10547
- Repositorio del conversor: https://github.com/exalandru/Quantum-Music-Composer
- Repositorio HeartMuLa: https://github.com/HeartMuLa/heartlib
