# Animateus/gemma-4-E2B-hu-GGUF

## Resumen

`Animateus/gemma-4-E2B-hu-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y optimizada especificamente para el idioma hungaro. No se trata de un lanzamiento oficial de Google: es una redistribucion derivada bajo licencia Apache 2.0 con el vocabulario del tokenizador recortado de 262.144 a 39.106 tokens. El modelo conserva la arquitectura, las capas y los pesos originales de Gemma 4 E2B; unicamente se han eliminado las filas de las tablas de embeddings correspondientes a tokens que no aparecen al menos tres veces en unos 40 millones de caracteres de texto web hungaro.

El modelo cuenta con 2.306.443.299 parametros totales (aproximadamente 2,3 mil millones) y esta pensado para inferencia en dispositivo mediante llama.cpp. El caso de uso declarado por el autor es TypeSeer, un sistema de sugerencias de texto en tiempo real que necesita baja latencia y un consumo de memoria reducido. La version recortada ocupa 1,91 GB frente a los 3,85 GB de la version completa, y reduce el uso de CPU en un 55 % en la prueba de 120 pulsaciones de tecla.

Este checkpoint es un modelo base (no ajustado con instrucciones), por lo que debe emplearse para continuacion de texto con prompts en crudo, no con formato de chat. Es relevante para desarrolladores que necesiten un modelo pequeno, de licencia permisiva y ejecutable en CPU, especializado en hungaro, aunque con una degradacion notable en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, checkpoint base de Google) |
| Parametros totales | 2.306.443.299 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); el repo base ofrece otras cuantizaciones |
| Idiomas soportados | Hungaro (optimizado); otros idiomas funcionan con peor rendimiento segun el autor |
| Licencia | Apache 2.0, con restricciones adicionales de uso de la familia Gemma |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 1,91 GB (Q6_K) |
| Vocabulario | 39.106 tokens (recortado desde 262.144) |
| Codificadores de vision y audio | no incluidos |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base `google/gemma-4-E2B`, un transformer de aproximadamente 2,3 mil millones de parametros. La model card no detalla la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; al ser un checkpoint base, se asume que no ha pasado por ajuste de instrucciones. Aproximadamente la mitad de los parametros del modelo original corresponden a tablas de embeddings con una fila por token, lo que motivo el trabajo de recorte.

La innovacion principal de esta publicacion es el recorte del vocabulario. Se conservaron todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web hungaro (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizador, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron las filas restantes de `token_embd` y `per_layer_token_embd`, junto con las entradas y fusiones correspondientes del tokenizador; los identificadores de token se renumeraron y los identificadores especiales se remapearon. El resto de capas y pesos es identico al original. El proceso de conversion a bf16 se realizo con `convert_hf_to_gguf.py` de llama.cpp (build b11115), seguido del recorte y la cuantizacion a Q6_K con la misma importance matrix que la version completa de Animateus.

## Capacidades

- Generacion de texto y continuacion de texto en crudo (modelo base, sin ajuste de instrucciones).
- Prediccion de siguiente token optimizada para hungaro, con un 100 % de coincidencia de tokens en las lineas de prueba de ese idioma.
- Sugerencias de texto en tiempo real en dispositivo: la prueba de 120 pulsaciones arroja 2,2 s de tiempo total, 0,4 s de CPU y 227 MB de pico de memoria.
- Capacidad multilingue residual: el texto en otros idiomas se procesa deletreando las palabras ausentes con tokens mas cortos o bytes, pero con calidad notablemente inferior.
- No incluye capacidades de vision ni audio (los codificadores correspondientes no estan incluidos en el GGUF).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Sugerencias de texto en tiempo real en hungaro: el modelo esta disenado para TypeSeer, un sistema de autocompletado en dispositivo. Su bajo consumo de CPU (0,4 s por 120 pulsaciones) y su pico de memoria de 227 MB lo hacen adecuado para entornos con recursos limitados.
- Aplicaciones de escritorio con inferencia local en CPU: al ejecutarse con llama.cpp y ocupar 1,91 GB, puede integrarse en aplicaciones de escritorio o moviles que no dispongan de GPU.
- Prototipado de autocompletado para otros dominios en hungaro: sirve como base para experimentar con continuacion de texto en ese idioma antes de invertir en modelos mayores.
- Filtrado y clasificacion de texto hungaro: la continuacion de texto puede adaptarse a tareas de puntuacion o completado en pipelines de procesamiento de lenguaje natural en hungaro.
- Educacion e investigacion sobre compresion de vocabularios: el repositorio documenta de forma reproducible el proceso de recorte, lo que lo convierte en un caso de estudio para investigar el impacto del vocabulario en modelos pequenos.
- Despliegue en entornos sin conectividad: al ser un archivo GGUF autonomo, puede distribuirse con la aplicacion y ejecutarse sin conexion a internet.
- Evaluacion comparativa de cuantizaciones: la tabla de mediciones del autor permite comparar el rendimiento del modelo recortado frente al completo en tareas de continuacion de texto.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Proporciona mediciones propias de la prueba de continuacion de texto de TypeSeer:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| hu | si | 100,0 % | 84,9 % | 1,33 → 1,38 | 32,3 % → 34,1 % |
| en | no | 9,6 % | 49,2 % | 2,36 → 2,13 | 56,0 % → 51,9 % |

Mediciones de rendimiento en la prueba de 120 pulsaciones: version completa 2,2 s totales, 0,9 s de CPU, 375 MB de pico; version recortada 2,2 s totales, 0,4 s de CPU, 227 MB de pico.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el modelo esta pensado para CPU. El archivo Q6_K ocupa 1,91 GB en disco y el pico de memoria medido en la prueba del autor es de 227 MB.
- GPU recomendadas: no disponibles; el autor no documenta requisitos de GPU. Al ser un GGUF de llama.cpp, puede ejecutarse en GPU con capas descargadas a la VRAM, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 2,3 mil millones de parametros en Q6_K (1,91 GB), aunque no se aportan datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-4-E2B-hu-GGUF:Q6_K`), instalable via Homebrew. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: 2,2 s para 120 pulsaciones con 0,4 s de CPU en la prueba del autor; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-hu-GGUF | 2,3 mil millones | no disponible | Hungaro (optimizado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K | 1,91 GB |
| Animateus/gemma-4-E2B-GGUF | 2,3 mil millones | no disponible | Multilingue (completo) | Apache 2.0 + restricciones Gemma | GGUF | 3,85 GB |
| google/gemma-4-E2B | 2,3 mil millones | no disponible | Multilingue | Apache 2.0 + restricciones Gemma | safetensors | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no debe usarse con formato de chat; responde mejor a continuacion de texto en crudo.
- Degradacion severa en idiomas distintos del hungaro: solo el 9,6 % de coincidencia de tokens en ingles y una caida de la primera palabra correcta del 56,0 % al 51,9 %.
- El recorte del vocabulario afecta a la calidad en cualquier texto que contenga palabras fuera del vocabulario conservado, que se deletrean con tokens mas cortos o bytes.
- No incluye codificadores de vision ni audio, por lo que no puede procesar imagenes ni sonido.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos y a los checkpoints base; no se documentan mitigaciones.
- Sesgos conocidos: no documentados en la model card; al entrenarse con texto web, es probable que herede sesgos de esa fuente.
- Restricciones de licencia: aunque la licencia es Apache 2.0, Google aplica terminos adicionales a la familia Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto) que no quedan anulados por la etiqueta Apache y siguen aplicando a estos pesos.
- No es un lanzamiento oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- No se documentan resultados de benchmarks estandar, por lo que la evaluacion de capacidades generales es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-hu-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version completa GGUF: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
