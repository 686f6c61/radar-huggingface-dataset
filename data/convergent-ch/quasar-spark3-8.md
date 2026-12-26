# Convergent-ch/Quasar-Spark3.8

## Resumen

Quasar-Spark3.8 es un modelo de chat en ingles de 51,4 millones de parametros desarrollado por Convergent, un laboratorio independiente de IA con sede en Suiza. Es el primer modelo de la linea Spark, disenado para ejecutarse en portatiles, equipos antiguos y dispositivos con recursos limitados. Emplea un decodificador estilo Llama con 11 capas y una ventana de contexto de 2.048 tokens, y comparte el tokenizador y el formato de chat de Quasar 3.2 Max, un modelo hermano de 800 millones de parametros.

El modelo se ha entrenado desde cero (no es un fine-tune de otro modelo) y se distribuye bajo licencia Apache 2.0, tanto en formato safetensors como en GGUF cuantizado a Q8_0. Su relevancia actual radica en que demuestra que un modelo de ~51M de parametros puede superar a alternativas mas grandes de la misma familia en algunos criterios: en la bateria de 60 prompts de Convergent aprueba 41 de 111 comprobaciones con la mitad de parametros que Quasar 3.2-100M (45), con menos bucles de repeticion (16 de 180 respuestas frente a 18) y mejor resolucion de problemas de palabra (9/24 contra 5/24).

El autor recomienda utilizar la variante Quasar-Spark3.8-Improved, que corrige un problema de identidad (el modelo se llama a si mismo "Quasar 3.0" en lugar de Quasar-Spark3.8) y supera 44 de 111 comprobaciones. El modelo base queda descrito aqui por fidelidad a la ficha solicitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Llama, 11 capas, hidden size 512, 8 cabezas / 4 KV heads, SwiGLU 1536, RoPE |
| Parametros totales | 51.392.000 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bf16 (safetensors original) y Q8_0 (GGUF, 55,8 MB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (`quasar-spark3.8.gguf`, Q8_0) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de estilo Llama con 11 capas, dimension oculta de 512, GQA con 8 cabezas de atencion y 4 de clave/valor, activacion SwiGLU con dimension intermedia de 1536 y RoPE para codificacion posicional. Los embeddings de entrada y salida estan atados, lo que reduce el numero de parametros efectivos. El vocabulario contiene 32.768 tokens y es identico al del tokenizador de Quasar 3.2 Max.

El entrenamiento se divide en dos fases. La primera es un pretrenamiento desde cero de 12.207 pasos, unos 1.600 millones de tokens en secuencias de 2.048 tokens, con el optimizador Muon aplicado a las matrices de pesos ocultas. La mezcla incluye texto web educativo (FineWeb-Edu), Wikipedia en ingles simple, matematicas paso a paso (OpenMathInstruct-2), codigo (OpenCodeInstruct) y conversaciones (SmolTalk, UltraChat). La perdida de validacion final sobre la mezcla fue 2,786 (web 3,378, Wikipedia 2,521, matematicas 0,826, codigo 0,430, chat 1,704). La segunda fase es un ajuste fino de chat con destilacion: 1.357 pasos y 1,2 epocas sobre la mezcla de chat de Quasar 3.2 (36.164 conversaciones, unos 60 millones de tokens), con los chats de identidad reescritos con el nombre, tamano y capacidades de este modelo. Ademas de la perdida normal sobre las respuestas de referencia, el modelo aprende de la distribucion de next-token de Quasar 3.2 Max (top 64 tokens, peso 0,5), calculando la perdida solo sobre las respuestas del modelo. La perdida de validacion paso de 1,596 (paso 200) a 1,485.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con formato de chat propio.
- Ajuste a instrucciones con restricciones verificables en algunos casos (6/30 comprobaciones de instrucciones en la bateria del autor).
- Tareas de edicion de texto (11/15 comprobaciones).
- Problemas de palabra sencillos con razonamiento paso a paso (9/24 comprobaciones).
- Reconocimiento basico de identidad en el chat, aunque con el defecto documentado de llamarse "Quasar 3.0".
- Ejecucion local en CPU mediante llama.cpp, Ollama o Transformers, sin requisitos de GPU.

No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en dispositivos de bajos recursos: con 51M de parametros y un GGUF Q8_0 de 55,8 MB, el modelo puede ejecutarse en portatiles antiguos, Raspberry Pi o incluso telefono movil para respuestas conversacionales sin salir del dispositivo.
- Prototipado y educacion: util como modelo de referencia para quienes quieren estudiar el pipeline completo de entrenamiento de chat (pretrenamiento, SFT y destilacion) con un coste y una huella minima.
- Generacion de texto corto offline: integrable en aplicaciones de escritorio o extensiones que necesiten sugerencias de texto sin conexion a internet.
- Edicion y reescritura de parrafos breves: el modelo obtiene 11/15 en las comprobaciones de edicion de la bateria del autor, por lo que es aceptable para tareas sencillas de correccion de estilo.
- Chat de identidad controlado en demos: aprueba 6/6 comprobaciones de identidad en el conjunto de pruebas, lo que permite presentarlo como asistente con nombre y rol definidos (aunque conviene usar la variante Improved para evitar la confusion con "Quasar 3.0").
- Educacion matematica basica: resuelve problemas de palabra sencillos paso a paso (9/24), util en entornos de aprendizaje donde no se pueda depender de la nube.
- Experimentos de destilacion de conocimiento: el modelo documenta una receta concreta de destilacion desde Quasar 3.2 Max a un modelo de 51M, lo que lo convierte en una referencia reproducible para investigación sobre modelos pequenos.

## Benchmarks y rendimiento

Datos de la bateria de chat propia de Convergent: 60 prompts, tres semillas (7, 1 y 2), temperatura 0,3, top_p 0,9 y penalizacion de repeticion 1,15; 37 prompts con comprobacion automatica y 111 comprobaciones en total.

| Metrica | Quasar 3.2-20M | Quasar-Spark3.8 (51M) | Quasar 3.2-100M |
|---|---:|---:|---:|
| Comprobaciones superadas (de 111) | 35 | 41 | 45 |
| Respuestas con bucles (de 180) | 39 | 16 | 18 |
| Conocimiento | 8/36 | 9/36 | 16/36 |
| Problemas de palabra | 9/24 | 9/24 | 5/24 |
| Instrucciones | 3/30 | 6/30 | 6/30 |
| Edicion | 9/15 | 11/15 | 12/15 |
| Identidad | 6/6 | 6/6 | 6/6 |
| Palabras medias por respuesta | 106 | 133 | 136 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las perdidas de validacion del pretrenamiento y del ajuste de chat si estan documentadas (2,786 y 1,485 respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 100 MB en bf16 (51,4M parametros) y 55,8 MB en GGUF Q8_0; el modelo cabe en memoria RAM de cualquier dispositivo moderno.
- GPU recomendadas: no necesita GPU; puede ejecutarse integramente en CPU. En GPU, cualquier tarjeta consumer (GTX 1060 o superior) lo ejecuta con holgura.
- Cabe en consumer GPU y en CPU de gama baja (portatiles antiguos, Raspberry Pi).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), llama.cpp, Ollama (Modelfile incluido en la model card con `temperature 0.3`, `top_p 0.9`, `repeat_penalty 1.15`, `num_ctx 2048`) y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comprobaciones (111) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Quasar-Spark3.8 | 51,4M | 2.048 | 41 | Apache 2.0 | HF, GGUF, Ollama |
| Quasar 3.2-20M | 20M | no disponible | 35 | no disponible | HF (Convergent-ch) |
| Quasar 3.2-100M | 100M | no disponible | 45 | no disponible | HF (Convergent-ch) |
| Quasar-Spark3.8-Improved | ~51M | no disponible | 44 | no disponible | HF (Convergent-ch) |
| Quasar 3.2 Max | 800M | no disponible | no disponible | no disponible | HF (Convergent-ch) |

La comparativa dentro de la propia familia muestra que Spark3.8 acierta mas comprobaciones que el modelo de 20M con mas del doble de parametros y esta a cuatro comprobaciones del de 100M, al que supera en problemas de palabra (9/24 frente a 5/24) y bucles (16 frente a 18). El autor recomienda la variante Improved por encima del modelo base.

## Limitaciones y advertencias

- Conocimiento limitado: solo supera 9 de 36 comprobaciones de conocimiento; inventa hechos, nombres y numeros con frecuencia. El autor recomienda verificar cualquier dato importante.
- Listas: cuando se le piden tres consejos suele ofrecer cinco o mas.
- Bucles: 16 de 180 respuestas de la bateria repiten secuencias de seis palabras al menos tres veces; conviene aplicar `repeat_penalty` en produccion.
- Identidad: el modelo suele llamarse a si mismo "Quasar 3.0" (2 de 3 respuestas en la pregunta "Who are you?"), residuo del profesor de destilacion. El autor recomienda usar Quasar-Spark3.8-Improved.
- Matematicas: solo resuelve problemas de palabra sencillos (9/24).
- Idioma: exclusivamente ingles; no esta capacitado para otros idiomas.
- Advertencia de uso: no debe utilizarse para decisiones medicas, legales, financieras o de seguridad.
- Licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento proceden de varias fuentes (FineWeb-Edu, Simple English Wikipedia, OpenMathInstruct-2, OpenCodeInstruct, SmolTalk, UltraChat y la mezcla de chat de Quasar 3.2), cada una bajo su propia licencia, lo que conviene revisar antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Spark3.8
- Variante recomendada: https://huggingface.co/Convergent-ch/Quasar-Spark3.8-Improved
- Modelo hermano mayor: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Pagina del modelo en la web de Convergent: https://convergent-web.vercel.app/models/spark-3-8
- Sobre Convergent: https://convergent-web.vercel.app/about
- Ejecucion local: https://convergent-web.vercel.app/run-locally
- Catalogo de modelos: https://convergent-web.vercel.app/models
