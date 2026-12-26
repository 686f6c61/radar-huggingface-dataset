# Convergent-ch/Quasar-3.2-100M

## Resumen

Quasar 3.2-100M es un modelo de lenguaje de 100,7 millones de parametros orientado a conversacion en ingles, desarrollado por Convergent, un laboratorio independiente de inteligencia artificial con sede en Suiza. Se trata de un ajuste fino (fine-tune) de Cobalt-1, el modelo base de 101M de parametros de la misma organizacion, entrenado desde cero, sobre la porcion conversacional de la receta de chat Quasar 3.2.

El modelo emplea una arquitectura de decodificador estilo Llama con 14 capas, dimension oculta de 768, 12 cabezas de atencion y 4 cabezas KV, activacion SwiGLU y embebidos de entrada y salida compartidos. Su ventana de contexto es de 2.048 tokens y su vocabulario de 16.384 tokens, heredado de Cobalt-1. Los pesos se distribuyen en formato safetensors en bf16 y GGUF cuantizado a Q8_0 (107,6 MB), lo que facilita su ejecucion en CPU y dispositivos locales.

Su relevancia radica en que ofrece un modelo conversacional ligero, entrenado integramente desde cero y con licencia Apache 2.0, ejecutable en hardware muy modesto mediante Ollama o llama.cpp. Frente a su modelo base, mejora en la prueba de chat propia de Convergent (45 de 111 comprobaciones frente a 33), con menos bucles de repeticion y mayor correccion en preguntas de identidad, si bien sigue siendo un modelo pequeno con limitaciones notables en conocimiento factual y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Llama, 14 capas, hidden size 768, 12 cabezas / 4 cabezas KV, SwiGLU 2048, RoPE |
| Parametros totales | 100.685.568 (embebidos de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (107,6 MB); safetensors en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer decoder de estilo Llama con 14 capas, dimension oculta de 768, 12 cabezas de atencion con 4 cabezas KV (atencion agrupada), capa feed-forward SwiGLU con dimension intermedia 2048 y embeddings posicionales rotatorios (RoPE). Los embebidos de entrada y salida estan ligados, lo que reduce el numero total de parametros a 100.685.568. El vocabulario consta de 16.384 tokens, identico al tokenizador de Cobalt-1.

El entrenamiento parte de Cobalt-1 y utiliza los datos conversacionales de la receta Quasar 3.2 (las mismas conversaciones, instrucciones, problemas matematicos paso a paso, ejemplos de codigo y de busqueda web empleados para Quasar 3.2 Max-800M), decodificados a texto y retokenizados con el tokenizador propio del modelo. Los chats de identidad se reescribieron con el nombre, tamano y capacidades de Quasar 3.2-100M. Se actualizaron todos los pesos, calculando la perdida unicamente sobre las respuestas del modelo. Para este tamano, la mezcla se limito a conversaciones, preguntas sencillas y explicaciones. El proceso consta de dos fases: un ajuste fino conversacional de 301 pasos con 15,9 millones de tokens y secuencias de 2.048 tokens (perdida de validacion de 1,984 a 1,302), seguido de un pequeno refuerzo de los chats de identidad con una cuota reducida de repeticion del resto de chats, de 108 pasos con 2,9 millones de tokens y tasa de aprendizaje baja. En total, el modelo proceso aproximadamente 18,9 millones de tokens de la mezcla de chat 3.2. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con turnos multi-mensaje mediante plantilla de chat.
- Conocimiento general basico (16 comprobaciones de conocimiento de 36 en la prueba de Convergent).
- Problemas matematicos verbales sencillos (5/24 en la prueba propia del autor).
- Instrucciones con restricciones verificables y tareas de edicion de texto (12/15 en edicion).
- Respuestas sobre su propia identidad, nombre y capacidades (6/6 en la prueba de identidad).
- Ejecucion local en CPU y dispositivos de bajos recursos gracias a su tamano y a la disponibilidad de GGUF.
- No disponible informacion sobre soporte de tool calling, uso de agentes, vision, audio o modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Chat de baja latencia en dispositivos locales: el modelo puede gestionar conversaciones sencillas en ingles ejecutandose en CPU mediante Ollama o llama.cpp, gracias a sus 100,7 millones de parametros y su formato GGUF Q8_0 de 107,6 MB.
- Prototipado rapido de aplicaciones conversacionales: con un coste computacional minimo, sirve para validar plantillas de chat, diseno de turnos y flujos de respuesta antes de migrar a modelos mayores.
- Edicion de texto breve: en tareas de correccion, reescritura o ajuste de parrafos cortos el modelo obtiene 12/15 en la prueba de edicion del autor, por lo que resulta adecuado para asistentes de edicion ligeros en contexto acotado.
- Educacion basica y apoyo en problemas verbales elementales: puede resolver problemas matematicos sencillos (5/24 en la prueba propia) y ofrecer explicaciones paso a paso dentro de su mezcla de entrenamiento de conversaciones y explicaciones.
- Asistente conversacional embebido en aplicaciones de escritorio o moviles: su reducido consumo de memoria permite integrarlo en aplicaciones sin GPU y con presupuesto de contexto de hasta 2.048 tokens.
- Generacion de respuestas sobre su propia identidad y capacidades: al obtener 6/6 en comprobaciones de identidad, es util en demos o interfaces donde el asistente debe describirse correctamente en ingles.
- Banquito de pruebas para investigacion en modelos pequenos: permite experimentar con tecnicas de ajuste fino o cuantizacion sobre un modelo desde cero con licencia permisiva.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la prueba de chat propia de Convergent: 60 prompts escritos a mano, cada uno respondido tres veces (semillas 7, 1 y 2), de los cuales 37 tienen comprobacion automatica, sumando 111 comprobaciones. Se considera bucle cuando una secuencia de 6 palabras aparece al menos tres veces en una misma respuesta.

| Metrica | Cobalt-1 | Quasar 3.2-100M |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 33 | 45 |
| Respuestas con bucles (de 180) | 24 | 18 |
| Conocimiento | 13/36 | 16/36 |
| Problemas verbales | 3/24 | 5/24 |
| Instrucciones | 5/30 | 6/30 |
| Edicion | 9/15 | 12/15 |
| Identidad | 3/6 | 6/6 |
| Media de palabras por respuesta | 112 | 136 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 aproximadamente 0,4 GB de pesos (100,7M de parametros mas overhead); en GGUF Q8_0 alrededor de 107,6 MB, permitiendo ejecucion en CPU con menos de 1 GB de RAM.
- GPU recomendadas: cualquier GPU consumer moderna puede ejecutarlo con amplio margen; el modelo esta disenado para CPU y dispositivos de bajos recursos, por lo que no requiere aceleradores como A100 o H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, iGPU) y en CPU de portatiles o Raspberry Pi con memoria suficiente.
- Opciones de despliegue: Ollama (mediante `ollama run hf.co/Convergent-ch/Quasar-3.2-100M` o un Modelfile con `temperature 0.3`, `top_k 40`, `repeat_penalty 1.15`, `num_ctx 2048`), llama.cpp con el archivo GGUF, y Transformers con `AutoModelForCausalLM` en bf16. Tambien es compatible con text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (prueba Convergent) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quasar 3.2-100M | 100,7M | 2.048 tokens | 45/111 comprobaciones, 18/180 bucles | Apache 2.0 | Hugging Face (safetensors, GGUF), Ollama |
| Cobalt-1 | 101M | no disponible | 33/111 comprobaciones, 24/180 bucles | no disponible | Hugging Face |
| Quasar 3.2 Max-800M | 800M | no disponible | no disponible | no disponible | Hugging Face |

Nota: los datos de Cobalt-1 y Quasar 3.2 Max-800M se limitan a lo mencionado en la model card de Quasar 3.2-100M; no se dispone de informacion de contexto, licencia o benchmarks de terceros para construir una comparativa mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, aunque al entrenarse unicamente en ingles puede reflejar sesgos culturales del corpus.
- Riesgo de alucinacion: el propio autor advierte de que inventa hechos, especies, recetas y numeros; es obligatorio verificar cualquier dato relevante.
- Listas: cuando se le piden tres consejos, tiende a ofrecer cinco o mas.
- Bucles: 18 de las 180 respuestas de prueba se repiten (secuencias de 6 palabras repetidas al menos tres veces).
- Matematicas: solo resuelve problemas verbales faciles (5/24 en la prueba propia).
- Idioma: solo ingles. No debe usarse para decisiones medicas, legales, financieras o de seguridad.
- Licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de la mezcla Quasar 3.2 y cada fuente se rige por su propia licencia, segun indica la model card.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- El autor advierte de que es un modelo pequeno y ofrece consejos genericos, por lo que no es adecuado para produccion sin validacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-100M
- Modelo base Cobalt-1: https://huggingface.co/Convergent-ch/Cobalt-1
- Modelo Quasar 3.2 Max-800M: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-2-100m
- Guia para ejecutar modelos en local: https://convergent-web.vercel.app/run-locally
- Listado de modelos de Convergent: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Descarga de Ollama: https://ollama.com/download
