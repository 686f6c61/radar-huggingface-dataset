# hetanshwaghela/initials-nemotron-e2b-firstletters-lora

## Resumen

Este repositorio contiene un adaptador LoRA de PEFT denominado `initials-nemotron-e2b-firstletters-lora`, desarrollado por el usuario hetanshwaghela y entrenado con la herramienta Halo para la competición White Circle Halo. Se trata de un adaptador específico para la tarea de escritura por primeras letras (first-letter typing), pensado como componente de predicción de texto para interfaces de comunicación aumentativa y alternativa (AAC). El adaptador se monta sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, un modelo de aproximadamente 2.000 millones de parámetros que, según la model card, cabe en un portátil.

El problema que resuelve es concreto: el usuario introduce las primeras letras de las palabras que quiere escribir y el sistema debe clasificar continuaciones plausibles. Según las mediciones de la model card, el adaptador recupera la frase pretendida en tres sugerencias (Exact@3) el 59,15% de las veces sobre los paneles congelados, frente al 7,71% del modelo base con cuatro ejemplos y el 0,78% del base sin ejemplos. En frases no vistas y sin formulaciones casi duplicadas, el Exact@3 baja al 44,23%.

La relevancia es acotada pero clara: demuestra que un adaptador LoRA de rango 16 sobre un modelo de 2B puede transformar una tarea de generación general en un predictor de texto especializado con métricas de recuperación verificadas. No obstante, el artefacto no incluye evaluaciones de latencia en portátil ni de elementos nuevos, y el modelo no es una ayuda a la comunicación por sí mismo, sino solo el componente de predicción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Nemotron 3.5 Bolt E2B) |
| Parametros totales | no disponible (adaptador de 48.377.240 bytes; base ~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con longitud máxima de 1.024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT con rango 16, alpha 32 y dropout 0, aplicado a los módulos query, key, value, output, gate, up y down del modelo de lenguaje. El fichero de pesos ocupa 48.377.240 bytes y su SHA-256 es `7e8c17b0174984f89546de06d92321bf6c29f2ef606317065b1d6a0250cd8560`; la configuración ocupa 1.229 bytes con SHA-256 `d2c239523cb0ab5078e6471693dacc006b721c01f434493d7e1fa30c49557410`. El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` en la revisión `a72c56a64fbff24246ca8ffb44e7e445c1d08631`.

El entrenamiento se dividió en dos etapas. La primera entrenó una época sobre 212.030 filas (200.000 de escritura por primeras letras y 12.030 de repetición general), con el 22,705% de las filas de escritura usando huecos de palabra parcialmente deletreados. Fue LoRA solo en completación, longitud máxima 1.024 sin empaquetado, microbatch 8 con dos microbatches de acumulación (batch efectivo 16), learning rate 1e-4 con schedule coseno, 500 pasos de calentamiento, weight decay 0,01, beta2 de Adam 0,95 y semillas 42. Esta etapa no fue aceptable para publicación: en seis ejecuciones de referencia general de 1.428 elementos con semillas 42, 17 y 73, las caídas de instrucción oscilaron entre 5,03 y 7,38 puntos (media ~6,2) y el exceso de límite de longitud entre +10 y +16.

La etapa de reparación de instrucciones, que es la que se publica, continuó el adaptador durante 1.024 pasos adicionales sobre una mezcla secuencial fija de 16.384 filas (14.336 de escritura y 2.048 de repetición, con 1.300 filas verificadas de seguimiento de reglas, 127 de instrucciones simples, 256 de repetición general larga y 365 de repetición general ordinaria). Usó learning rate 3,5e-5, schedule coseno, 32 pasos de calentamiento, el mismo LoRA y forma de batch, semilla 42 y muestreo secuencial. Se guardaron checkpoints en los pasos 512 y 1.024; el 1.024 ganó el desempate preinscrito por menos impactos en el límite de longitud y mejor resultado en el panel largo. El entrenamiento integrado usó el commit `5ca849c30945167365a9aee0962268028f74052c` y consumió 952 segundos de Modal.

## Capacidades

- Predicción de texto por primeras letras: dado un prefijo de iniciales, propone continuaciones plausibles de la frase.
- Soporte de huecos parcialmente deletreados: el 22,705% de las filas de entrenamiento usan palabras parcialmente escritas, no solo iniciales puras.
- Seguimiento de instrucciones general suficiente para prompts correctivos, como reemplazar una palabra equivocada.
- Capacidad de repetición general preservada tras la etapa de reparación, con filas de repetición de reglas verificadas, instrucciones simples y repetición general larga y ordinaria.
- Generación de hasta 128 muestras por consulta para el ranking de continuaciones (el pool válido de 128 muestras se usa en las métricas).
- No dispone de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito según la información disponible.

## Casos de uso

- Predicción de texto en interfaces AAC: el adaptador se sitúa detrás de un teclado o interfaz de barrido y clasifica continuaciones a partir de las iniciales tecleadas, reduciendo el coste de cada pulsación para personas que usan comunicación aumentativa.
- Sugerencia de siguiente palabra en escritura asistida: con el prefijo de iniciales, el sistema muestra tres candidatos ordenados y el usuario selecciona; el Exact@3 del 59,15% en paneles congelados hace viable este flujo en producción con validación adicional.
- Completado de frases con huecos parcialmente deletreados: útil en interfaces donde el usuario escribe solo algunas letras de palabras largas y el modelo rellena el resto, apoyándose en el 22,705% de filas de entrenamiento con este formato.
- Corrección de palabras equivocadas: el adaptador conserva seguimiento de instrucciones para aceptar prompts correctivos del tipo "reemplaza esta palabra", lo que permite integrarlo en un bucle de edición supervisado por el usuario.
- Componente de ranking en un decodificador restringido: cuando la interfaz necesita garantizar que toda frase mostrada respeta las letras tecleadas, el adaptador propone candidatos y un decodificador restringido filtra el pool de 128 muestras.
- Investigación en adaptadores LoRA para tareas de accesibilidad: el artefacto sirve como referencia reproducible (hashes, mezcla de datos y receta publicados) para estudiar cómo un adaptador de rango 16 sobre un modelo de 2B transforma una tarea de generación en una tarea de recuperación medida con Exact@3.
- Evaluación comparativa de estrategias de repetición: las filas de repetición general y los resultados del experimento First Lost Word permiten analizar el equilibrio entre especialización y olvido catastrófico en adaptadores pequeños.

## Benchmarks y rendimiento

Datos publicados en la model card sobre los paneles congelados:

| Medición | Base sin ejemplos | Base con cuatro ejemplos | Adaptador publicado |
|---|---:|---:|---:|
| Muestras brutas que satisfacen las iniciales | 2,37% | 9,62% | 74,68% |
| Frase pretendida en el pool válido de 128 muestras | 0,78% | 8,27% | 68,14% |
| Exact@3 | 0,78% | 7,71% | 59,15% |
| Exact@3 en frases no vistas y sin casi duplicados | 0,16% | 2,51% | 44,23% |

El experimento First Lost Word se midió y no superó su puerta de publicación: el up-weighting de la primera palabra perdida ganó 1,08 puntos de Exact@3 sobre este adaptador, pero la continuación simple ganó 1,50 y el weighting aleatorio 1,23; frente a la continuación simple, el brazo First Lost Word quedó en -0,42 puntos [-0,89, +0,05] y en -1,34 puntos [-2,57, -0,13] en frases largas. No forma parte del artefacto publicado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador pesa 48.377.240 bytes y se suma al modelo base de ~2B, que según la model card es "del tamaño de un portátil".
- GPU recomendadas: no disponible; la model card menciona que el modelo base cabe en un portátil, pero no especifica GPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del base (~2B) es plausible en GPUs de consumo, pero no se ha medido.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no medidos; la model card indica explícitamente que la latencia offline en portátil queda sin medir y no se reclama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact@3 (paneles congelados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| initials-nemotron-e2b-firstletters-lora (este) | ~2B base + LoRA r16 | no disponible (entreno a 1.024) | 59,15% | openmdw-1.1 | Hugging Face, 0 descargas |
| Nemotron 3.5 Bolt E2B base sin ejemplos | ~2B | no disponible | 0,78% | no disponible | Hugging Face |
| Nemotron 3.5 Bolt E2B base con cuatro ejemplos | ~2B | no disponible | 7,71% | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores de escritura por primeras letras comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no es una ayuda a la comunicación por sí mismo: es solo el componente de predicción de texto detrás de un teclado o interfaz de barrido.
- La interfaz anfitriona debe mantener las letras tecleadas como autoritativas y no reemplazar silenciosamente el texto del usuario.
- Se requiere un decodificador restringido cuando la interfaz necesite garantizar que toda frase mostrada coincide con las letras tecleadas.
- El Exact@3 cae al 44,23% en frases no vistas y sin formulaciones casi duplicadas, frente al 59,15% en los paneles congelados.
- La evaluación de elementos nuevos y la latencia offline en portátil no se han medido y no se reclaman.
- El experimento First Lost Word no superó su puerta de publicación y no forma parte del artefacto; el hallazgo de la continuación simple (+1,50 puntos) es secundario y no tuvo comprobación de habilidades generales en la decisión.
- La primera etapa del entrenamiento no fue aceptable para publicación por caídas de instrucción de 5,03 a 7,38 puntos; solo la etapa de reparación se publica.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: openmdw-1.1; no se detallan condiciones de uso comercial en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/hetanshwaghela/initials-nemotron-e2b-firstletters-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Repositorio de PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
