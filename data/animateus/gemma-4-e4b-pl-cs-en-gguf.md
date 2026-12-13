# Animateus/gemma-4-E4B-pl-cs-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-pl-cs-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación del vocabulario: el autor ha recortado la tabla de embeddings del modelo original (262.144 tokens) para conservar únicamente 99.282 tokens, los necesarios para polaco, checo e inglés (británico y americano). El objetivo es reducir el tamaño del fichero de pesos y acelerar la inferencia en dispositivos de consumo, en el contexto del producto TypeSeer (sugerencias de texto en local).

El modelo conserva la arquitectura, las capas y los pesos del checkpoint original; solo se eliminan filas de `token_embd` y `per_layer_token_embd`, se renumeran los identificadores de token y se remapean los tokens especiales. El resultado es un fichero Q6_K de 4,43 GB frente a los 6,22 GB de la conversión completa equivalente. Los codificadores de audio y visión no están incluidos, por lo que se trata de un modelo exclusivamente de texto.

Es relevante para desarrolladores que necesiten un modelo base multilingüe (pl/cs/en) compacto y ejecutable con llama.cpp en hardware modesto, con la advertencia de que el recorte del vocabulario degrada notablemente el rendimiento en idiomas no contemplados y de que se trata de un checkpoint base, no ajustado por instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base `google/gemma-4-E4B`); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 5.350.050.346 (5,35 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importance matrix (imatrix); único fichero publicado |
| Idiomas soportados | Polaco, checo, inglés (británico y americano) de forma óptima; otros idiomas funcionan de forma degradada mediante tokens más cortos o bytes |
| Licencia | Apache 2.0, con las restricciones de uso adicionales de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base `google/gemma-4-E4B`, por lo que hereda su arquitectura y su entrenamiento originales; esta ficha no dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí documenta el autor es el proceso de conversión: se usó `convert_hf_to_gguf.py` de llama.cpp (build b11115) para pasar los pesos a bf16, se recortó el vocabulario y se cuantizó a Q6_K con la misma importance matrix que la conversión completa de Animateus.

La innovación principal es el recorte de vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos con el tokenizador y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes del tokenizador y sus merges. Los identificadores de token se renumeran y los especiales se remapean. El resto de capas y pesos permanece intacto. No se incluyen los codificadores de audio ni de visión.

## Capacidades

- Generación de texto y continuación de texto sin formato: es un checkpoint base, pensado para completar texto, no para seguir instrucciones con formato de chat.
- Sugerencia de texto en local (autocompletado): caso de uso principal declarado por el autor, con métricas de caracteres ahorrados por posición.
- Multilingüe restringido: rendimiento óptimo en polaco, checo e inglés; otros idiomas se procesan con tokens más cortos o bytes y con peor predicción.
- Ejecución en CPU y en dispositivos de consumo mediante llama.cpp.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento ni de etiquetas think documentadas.
- Sin capacidades de visión ni de audio (codificadores excluidos).
- No se documentan capacidades de agente ni de razonamiento multi-paso.

## Casos de uso

- Autocompletado y sugerencias de texto en local: el modelo está diseñado para TypeSeer, un producto de sugerencias en dispositivo; con 436 MB de pico de memoria y 0,7 s de CPU en 120 pulsaciones, es adecuado para integrarse en aplicaciones de escritorio o móviles sin conexión.
- Correctores ortográficos y de estilo para polaco y checo: al conservar el vocabulario completo de estos idiomas, puede predecir la siguiente palabra con una tasa de acierto de la primera palabra del 42,8 % (pl) y 45,0 % (cs) en la prueba del autor.
- Herramientas de escritura asistida para inglés británico y americano: con un 56,4 % de acierto en la primera palabra y 2,38 caracteres ahorrados por posición, sirve para sugerencias en editores de texto y clientes de correo.
- Prototipado de aplicaciones de NLP en llama.cpp: al ser un GGUF de 4,43 GB, permite experimentar con un modelo de 5,35 mil millones de parámetros en portátiles sin GPU dedicada.
- Investigación sobre compresión de vocabulario: el repositorio documenta el proceso de recorte y las métricas comparativas, lo que lo convierte en una referencia para estudiar el impacto del vocabulario en la calidad de la predicción.
- Generación de texto base en pipelines de investigación: útil como modelo de continuación para tareas de evaluación o como punto de partida para ajustes posteriores en los tres idiomas cubiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas propias de su prueba de continuación de texto (longitud media, temperatura 0), comparando el modelo completo con el recortado:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | sí | 100,0 % | 91,3 % | 1,84 → 1,82 | 42,8 % → 42,8 % |
| cs | sí | 100,0 % | 91,8 % | 1,74 → 1,74 | 45,0 % → 45,0 % |
| en | sí | 100,0 % | 72,4 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| de | no | 0,0 % | 21,6 % | 2,26 → 1,33 | 53,2 % → 39,7 % |

Métricas de eficiencia con 120 pulsaciones: modelo completo 3,4 s, 1,0 s de CPU y 538 MB de pico; modelo recortado 3,2 s, 0,7 s de CPU y 436 MB de pico.

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa 4,43 GB; en inferencia con llama.cpp el pico de memoria medido por el autor es de 436 MB en CPU para una prueba corta, aunque la carga completa del modelo requiere espacio para los 4,43 GB de pesos.
- GPU recomendadas: no se especifican en la información disponible; al ser un GGUF para llama.cpp, puede ejecutarse en GPU con suficiente memoria (por encima de 5 GB) o en CPU.
- GPU de consumo: cabe en tarjetas con 6 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060) y en equipos sin GPU dedicada mediante CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server); compatible con endpoints según los tags del repositorio; no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: el autor reporta 3,2 s para 120 pulsaciones con 0,7 s de CPU y 436 MB de pico en su prueba de continuación de texto; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-pl-cs-en-GGUF | 5,35 mil millones | no disponible | pl, cs, en | Apache 2.0 + restricciones Gemma | GGUF Q6_K | Vocabulario recortado a 99.282 tokens; 4,43 GB |
| Animateus/gemma-4-E4B-GGUF | 5,35 mil millones | no disponible | multilingüe completo | Apache 2.0 + restricciones Gemma | GGUF | Vocabulario completo de 262.144 tokens; 6,22 GB |
| google/gemma-4-E4B | 5,35 mil millones | no disponible | multilingüe | Apache 2.0 + restricciones Gemma | safetensors | Checkpoint original de Google; incluye codificadores de audio y visión |

No se dispone de datos de benchmarks estándar para comparar el rendimiento con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- No es una versión oficial de Google: es una conversión de terceros y no está afiliada, respaldada ni patrocinada por Google; "Gemma" es una marca de Google LLC.
- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni con prompts de instrucciones; hay que alimentarlo con texto en crudo para continuar.
- El recorte de vocabulario degrada el rendimiento en idiomas no contemplados: en alemán, la primera palabra correcta cae del 53,2 % al 39,7 % y los caracteres ahorrados del 2,26 al 1,33.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: además de Apache 2.0, se aplican los Gemma Terms of Use, la Gemma Prohibited Use Policy y la Gemma Intended Use Statement, que no quedan anulados por la etiqueta Apache y siguen vigentes para estos pesos.
- Los codificadores de audio y visión no están incluidos, por lo que el modelo es solo de texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-pl-cs-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Conversión completa de referencia: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
