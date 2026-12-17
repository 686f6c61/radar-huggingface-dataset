# kodaduo/Ollma-1B-Instruct

## Resumen

Ollma-1B-Instruct es un modelo de lenguaje de 1,24 mil millones de parámetros especializado en uzbeko, desarrollado por el usuario kodaduo sobre el modelo base uzlm/alloma-1B-Instruct. Se trata de un ajuste fino mediante LoRA con Unsloth orientado a instrucciones, cuyo objetivo principal es corregir un problema concreto del tokenizador del modelo base: la pérdida de apóstrofes Unicode y guiones largos durante la tokenización, lo que degradaba la ortografía uzbeka en entornos de inferencia autónomos como Ollama.

El modelo se distribuye tanto como adaptador LoRA en formato safetensors como en GGUF cuantizado Q4_K_M (aproximadamente 0,75 GB) y F16 (aproximadamente 2,31 GB), lo que facilita su despliegue en hardware modesto. Con una ventana de contexto no especificada y soporte para uzbeko e inglés, está pensado para aplicaciones conversacionales ligeras en uzbeko donde la corrección ortográfica y el seguimiento de instrucciones sean prioritarios.

Su relevancia radica en demostrar que un ajuste fino pequeño y dirigido (1,79 % de parámetros entrenables) puede mejorar sustancialmente el rendimiento en tareas específicas de un idioma de bajos recursos, pasando de un 23,3 % a un 86,7 % en la batería de evaluación propia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según el modelo base) |
| Parametros totales | 1.258.360.832 (1,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), F16 (GGUF); adaptador LoRA en safetensors |
| Idiomas soportados | Uzbeko (uz), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA), GGUF (Q4_K_M y F16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama del modelo base uzlm/alloma-1B-Instruct, con 1.258.360.832 parámetros totales. El ajuste se realizó con LoRA de rango 32 y alpha 64 en precisión fp16, utilizando pérdida de tipo completion-only, lo que significa que solo se calcula la pérdida sobre los tokens de la respuesta del asistente. Los parámetros entrenables fueron 22.544.384, un 1,79 % del total.

El conjunto de datos de entrenamiento consta de 1.135 ejemplos tokenizados: 700 ejemplos filtrados de behbudiy/alpaca-cleaned-uz y 435 ejemplos curados en uzbeko, de los cuales 777 objetivos conservan apóstrofes ASCII. Se entrenó durante 2 épocas (142 pasos) con tasa de aprendizaje 0,0002, schedule coseno y optimizador adamw_8bit, alcanzando una pérdida media de 0,9222. La innovación técnica principal es el uso deliberado de puntuación ASCII (apóstrofe recto, guion y comillas estándar) en los objetivos del asistente, de modo que los runners autónomos como Ollama puedan generar apóstrofes uzbekos correctos sin necesidad de un envoltorio externo APST.

## Capacidades

- Generación de texto conversacional en uzbeko e inglés.
- Corrección ortográfica uzbeka, incluyendo el uso correcto de apóstrofes en letras como o' y g'.
- Generación de código en Python y SQL.
- Razonamiento matemático básico y resolución de problemas sencillos.
- Seguimiento de instrucciones y salida estructurada.
- Traducción entre uzbeko e inglés.
- Resistencia a alucinaciones en preguntas de conocimiento general (según la evaluación del autor).
- Identificación propia y atribución al desarrollador.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Corrección ortográfica de textos en uzbeko: el modelo puede revisar y corregir apóstrofes y puntuación en producciones escritas, gracias al entrenamiento específico con apóstrofes ASCII que evita la pérdida de caracteres en tokenización.
- Asistente conversacional ligero en uzbeko: adecuado para despliegues en dispositivos con pocos recursos gracias a su tamaño de 1,24B y su versión Q4_K_M de 0,75 GB, gestionando diálogos de una o varias vueltas.
- Generación de fragmentos de código Python y SQL: el modelo produce funciones y consultas sencillas, como se muestra en los ejemplos de la model card (suma de números pares, consultas SELECT con WHERE).
- Traducción básica uzbeko-inglés: útil para tareas de traducción de frases cortas o documentos simples en entornos donde no se dispone de modelos mayores.
- Normalización de texto para pipelines de datos: puede convertir variantes ortográficas uzbekas (con apóstrofes Unicode o sin ellos) a una forma canónica ASCII, facilitando el procesamiento posterior.
- Evaluación y pruebas de modelos en idiomas de bajos recursos: sirve como referencia para investigar el impacto de ajustes LoRA pequeños en la calidad ortográfica y de instrucciones en uzbeko.
- Despliegue en Ollama para prototipos locales: la disponibilidad de GGUF Q4_K_M permite ejecutar el modelo en portátiles o estaciones de trabajo sin GPU dedicada, integrándolo en flujos de prueba rápida.

## Benchmarks y rendimiento

Los datos provienen de la evaluación propia del autor, realizada el 2026-12-17 en una Tesla T4 con decodificación greedy y add_special_tokens=False, sobre 30 pruebas en 10 dominios.

| Metrica | alloma-1B (raw) | alloma-1B (APST) | Ollma-1B-Instruct |
|---|---|---|---|
| Puntuación global (30 tests) | 7/30 (23,3 %) | 9/30 (30,0 %) | 26/30 (86,7 %) |
| Salidas con apóstrofe real | 0/30 | 21/30 | 17/30 |
| Fugas literales de APST | 145 | 0 | 1 |
| Fugas de cirílico | 0 | 0 | 0 |
| Repetición media de 4-gramas | 0,031 | 0,056 | 0,000 |
| Tasa de parada EOS limpia | 93,3 % | 90,0 % | 100,0 % |
| Longitud media de salida (tokens) | 53,0 | 58,7 | 29,4 |
| Latencia media por prompt (s) | 0,68 | 0,75 | 0,51 |
| Throughput (tok/s) | 77,9 | 78,5 | 57,9 |
| VRAM pico asignada (GB) | 4,85 | 4,85 | 3,0 |

Desglose por dominio (10 dominios × 3 tests):

| Dominio | alloma-1B (raw) | alloma-1B (APST) | Ollma-1B-Instruct | Δ vs APST |
|---|---|---|---|---|
| Identidad y atribución | 0/3 (0 %) | 0/3 (0 %) | 2/3 (67 %) | +2 |
| Ortografía uzbeka | 0/3 (0 %) | 1/3 (33 %) | 3/3 (100 %) | +2 |
| Conocimiento y hechos | 2/3 (67 %) | 2/3 (67 %) | 2/3 (67 %) | +0 |
| Razonamiento y matemáticas | 2/3 (67 %) | 2/3 (67 %) | 3/3 (100 %) | +1 |
| Programación (Python y SQL) | 0/3 (0 %) | 0/3 (0 %) | 3/3 (100 %) | +3 |
| Salida estructurada | 1/3 (33 %) | 1/3 (33 %) | 3/3 (100 %) | +2 |
| Seguimiento de instrucciones | 1/3 (33 %) | 1/3 (33 %) | 3/3 (100 %) | +2 |
| Traducción | 0/3 (0 %) | 1/3 (33 %) | 2/3 (67 %) | +1 |
| Resistencia a alucinaciones | 0/3 (0 %) | 0/3 (0 %) | 2/3 (67 %) | +2 |
| Seguridad y QA cotidiano | 1/3 (33 %) | 1/3 (33 %) | 3/3 (100 %) | +2 |

Nota: el throughput refleja la sobrecarga del LoRA sin fusionar durante la evaluación; las cifras de VRAM corresponden a asignaciones pico de sesión.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB de pico en la evaluación con LoRA sin fusionar; la versión Q4_K_M de 0,75 GB puede ejecutarse con menos de 2 GB de VRAM en la práctica, aunque no se especifica un valor exacto.
- GPU recomendadas: el autor evaluó en una Tesla T4; cualquier GPU con al menos 4 GB de VRAM es suficiente para las versiones cuantizadas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (el autor menciona explícitamente compatibilidad con runners autónomos tipo Ollama), llama.cpp mediante los GGUF Q4_K_M y F16, y transformers con el adaptador LoRA sobre el modelo base.
- Latencia y throughput estimados: 0,51 s de latencia media por prompt y 57,9 tok/s en Tesla T4 con LoRA sin fusionar; en la versión cuantizada Q4_K_M el throughput será mayor, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval. autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ollma-1B-Instruct | 1,24B | No disponible | 26/30 (86,7 %) | No disponible | HF (safetensors, GGUF) |
| uzlm/alloma-1B-Instruct (base) | 1,24B | No disponible | 7/30 (23,3 %) raw; 9/30 (30 %) con APST | No disponible | HF |
| Otros modelos uzbekos de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han identificado en la información disponible otros modelos comparables de tamaño similar especializados en uzbeko.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial.
- El modelo está entrenado principalmente en uzbeko e inglés; su rendimiento en otros idiomas no está evaluado y probablemente sea limitado.
- La longitud de contexto no está especificada, lo que impide planificar aplicaciones que requieran ventanas largas.
- El conocimiento factual es limitado: en el dominio de conocimiento y hechos solo obtuvo 2/3, con un ejemplo de respuesta incorrecta sobre la contracción del mar de Aral.
- La evaluación se realizó con 30 pruebas propias del autor, sin comparación con benchmarks estándar como MMLU o HumanEval, por lo que los resultados no son directamente comparables con otros modelos.
- El modelo puede generar apóstrofes Unicode en lugar de ASCII en algunas salidas (17/30 en la evaluación), aunque el entrenamiento busca favorecer ASCII.
- El ajuste LoRA no fusionado introduce sobrecarga de latencia y VRAM; para producción conviene fusionar el adaptador o usar la versión GGUF.
- No se menciona soporte de tool calling, agentes ni capacidades multimodales, lo que limita su uso en pipelines complejos.

## Enlaces

- Repositorio principal: https://huggingface.co/kodaduo/Ollma-1B-Instruct
- Repositorio GGUF F16: https://huggingface.co/kodaduo/Ollma-1B-Instruct-F16-GGUF
- Archivo central de GGUF: https://huggingface.co/kodaduo/kodaduo-models
- Modelo base: https://huggingface.co/uzlm/alloma-1B-Instruct
- Dataset mencionado: behbudiy/alpaca-cleaned-uz (referenciado en la model card, sin URL directa proporcionada)
