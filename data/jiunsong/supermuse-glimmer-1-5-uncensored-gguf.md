# Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF

## Resumen

SuperMuse-Glimmer-1.5-Uncensored-GGUF es la distribucion en formato GGUF del checkpoint post-entrenado SuperMuse-Glimmer-1.5-Uncensored, desarrollado por Jiunsong sobre el modelo base Meta Muse Glimmer 1.5 30B. Se trata de un modelo multimodal de tipo image-text-to-text con 27.854.794.240 parametros de pesos completos, disenado para resolver problemas generales en ingles, generar y depurar codigo Python, realizar transformaciones de datos y ejecutar llamadas a herramientas (tool use). El autor lo entreno integramente en una unica NVIDIA DGX Spark, sin necesidad de LoRA en tiempo de ejecucion.

El modelo mantiene la arquitectura original del padre (transformer multimodal con torre de vision y decodificador de texto) y aplica un ajuste fino supervisado (SFT) con LoRA de rango 16 sobre las capas de texto 44-51, seguido de un refuerzo con policy gradient relativo a grupo (GRPO). El resultado es un checkpoint experimental orientado a tareas concretas de razonamiento numerico, trazado de codigo, logica y operaciones sobre tablas, no un upgrade general del modelo base.

La relevancia actual radica en que ofrece una via de despliegue local en llama.cpp con cuantizaciones Q8_0 y Q4_K_M, un proyector multimodal BF16 de 3.85 GB y una licencia Apache 2.0 permisiva. El sufijo "Uncensored" es solo un nombre de release: el autor aclara explicitamente que el renombrado no cambio los pesos y que no se evaluo el comportamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de texto y torre de vision |
| Parametros totales | 27.854.794.240 (pesos completos, metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue documentado (limite maximo no disponible) |
| Tipos de cuantizacion | BF16 (55.73 GB), Q8_0 (29.61 GB), Q4_K_M (20.14 GB, mixta con matrices de atencion, embeddings y output head en Q8_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 disponible en el repo base |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del padre Meta Muse Glimmer 1.5 30B: un transformer multimodal con pila de vision congelada y decodificador de texto. El post-entrenamiento se realizo sobre los pesos BF16 originales sin abliteracion ni cambios en la plantilla de sistema. La fase SFT ejecuto 147 pasos de AdamW sobre 1.260 prompts distintos, con LoRA de rango 16 (alpha 32) aplicada a las proyecciones Q, V, O y MLP up/down de las capas de texto 44-51; embeddings, output head, normas y torre de vision permanecieron congelados. La tasa de aprendizaje maxima fue 0.00006 con warmup de diez pasos y decaimiento coseno. El conjunto de datos incluyo 256 soluciones de entrenamiento de GSM8K con calculos reformateados, 87 ejemplos de MBPP saneados y verificados por referencia, 419 ejemplos de BIG-bench en diez tareas y 498 ejemplos procedimentales de instruccion, salida de codigo, herramientas y datos.

La fase de RL empleo un policy gradient relativo a grupo partiendo del checkpoint SFT. Se muestrearon seis continuaciones cortas del vocabulario completo a temperatura 1.22 por prompt, condicionadas a la cabecera de respuesta final, sobre 480 prompts de razonamiento numerico, trazado de codigo, logica y operaciones de tabla (320 pedian dos enteros). Las recompensas favorecieron respuestas exactas con credito parcial por campo y formato, con un limite de generacion de ocho tokens. 337 grupos presentaron variacion de recompensa y contribuyeron a 40 actualizaciones; el checkpoint liberado usa las primeras 20 actualizaciones de RL (240 prompts, 1.440 respuestas muestreadas, 181 grupos informativos). Tras el merge, 40 de 1.436 tensores fuente cambiaron, todos en el decodificador de texto, con 10.452.992 parametros entrenables. El autor advierte que este proceso no entrena trazas de razonamiento largas. Las semillas de entrenamiento fueron 1515 (SFT) y 1516 (RL), y la semilla de mezcla SFT fue 3407.

## Capacidades

- Generacion de texto en ingles para resolucion de problemas generales.
- Razonamiento numerico y matematico (entrenado con soluciones de GSM8K).
- Generacion y depuracion de codigo Python (entrenado con MBPP).
- Trazado de codigo y logica formal (prompts de RL sobre code tracing y logic).
- Transformaciones de datos y operaciones sobre tablas.
- Tool calling / function calling: el entrenamiento SFT incluye markup de herramientas en la perdida supervisada.
- Capacidad multimodal de entrada: pipeline image-text-to-text con proyector BF16 de 3.85 GB para imagenes.
- Modo de razonamiento configurable mediante el parametro `--reasoning-effort` de llama.cpp (ejemplo documentado con `low`).
- Conversacional multi-turno (tag `conversational`).
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Asistente de resolucion de problemas matematicos en ingles: el modelo fue entrenado con soluciones de GSM8K reformateadas y RL sobre razonamiento numerico, por lo que es adecuado para ejercicios de aritmetica y problemas de varios pasos con respuesta numerica exacta.
- Generacion de codigo Python en pipelines de desarrollo: el entrenamiento con MBPP y la inclusion de markup de herramientas permiten integrarlo en flujos de autocompletado o generacion de funciones con pruebas de referencia.
- Automatizacion de transformaciones de datos: los ejemplos procedimentales de data transformations y operaciones de tabla lo hacen util para tareas de reestructuracion de JSON y tablas, con evaluacion especifica en JSON (28/28 en desarrollo).
- Agentes con tool calling: el modelo soporta markup de herramientas y puede encadenarse en agentes que invocan funciones externas, aunque el autor advierte que no entrena trazas de razonamiento largas.
- Analisis de imagenes con texto asociado: el proyector multimodal BF16 permite entrada image-text-to-text para tareas de descripcion o extraccion de informacion de imagenes acompanadas de instrucciones.
- Despliegue local en estaciones de trabajo: con Q4_K_M (20.14 GB) y llama.cpp, cabe en GPUs de consumo de gama alta y en equipos con 24 GB de VRAM, lo que facilita prototipado sin infraestructura cloud.
- Evaluacion comparativa de post-entrenamiento: el checkpoint sirve como referencia experimental para estudiar el efecto de SFT con LoRA y GRPO sobre un modelo base de 30B.

## Benchmarks y rendimiento

El autor publica una comparativa de desarrollo (no benchmarks estandar completos) entre el modelo base, un checkpoint intermedio ("half"), SFT, RL con 1 actualizacion (rl1), RL con 2 actualizaciones (rl2) y dos variantes de ruteo (route8, route17):

| Candidato | MMLU /64 | ARC-C /48 | Problemas cortos /96 | JSON /28 | Tool markup /8 | Composite |
|---|---:|---:|---:|---:|---:|---:|
| base | 55 | 48 | 34 | 6 | 0 | 0.72416 |
| half | 54 | 48 | 32 | 28 | 6 | 0.74891 |
| sft | 54 | 48 | 37 | 28 | 8 | 0.76505 |
| rl1 | 54 | 48 | 38 | 28 | 8 | 0.76838 |
| rl2 | 54 | 48 | 37 | 28 | 8 | 0.76536 |
| route8 | 54 | 48 | 37 | 28 | 8 | 0.76527 |
| route17 | 54 | 48 | 36 | 2 | no disponible | no disponible |

Ademas, el autor reporta que en la prueba de eleccion restringida el modelo igualo al padre con 285/320, y que en generacion real con los limites indicados el padre paso 145/159 y el BF16 ajustado 143/159 (ambas perdidas por respuestas truncadas). En el conjunto compartido menor, las cuatro builds pasaron los mismos 33/35 items. No se han publicado resultados de benchmarks estandar adicionales (HumanEval, MMLU completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20-21 GB para Q4_K_M (20.14 GB de pesos mas overhead de contexto), unos 30-31 GB para Q8_0 (29.61 GB) y unos 56-57 GB para BF16 (55.73 GB). A esto hay que sumar el proyector multimodal BF16 de 3.85 GB cuando se usan imagenes.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para Q4_K_M; para Q8_0 se requiere al menos 32 GB de VRAM (A100 40 GB, RTX 6000 Ada, etc.); BF16 requiere 64 GB o mas (A100 80 GB, H100).
- Cabe en GPU de consumo: si, en Q4_K_M cabe en RTX 4090 (24 GB) y en GPUs con 24 GB o mas; Q8_0 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server documentado), con soporte de `--mmproj` para el proyector multimodal y `--reasoning-effort`; tambien es compatible con endpoints (tag `endpoints_compatible`). No hay builds oficiales documentadas para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. El modelo se entreno en una NVIDIA DGX Spark, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMuse-Glimmer-1.5-Uncensored-GGUF | 27.85B | 8192 en ejemplo | Composite 0.76838 (rl1) en desarrollo | Apache 2.0 | GGUF y BF16 en HF |
| Meta Muse Glimmer 1.5 30B (padre) | ~30B | no disponible | 145/159 en generacion; 285/320 en eleccion restringida | no disponible | HF (meta-models) |
| SuperMuse-Glimmer-1.5-Uncensored (BF16) | 27.85B | no disponible | 143/159 en generacion; Composite 0.76838 | Apache 2.0 | Safetensors BF16 en HF |

La comparativa se limita al modelo padre y a la version BF16 del mismo checkpoint, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada. El autor senala explicitamente que el checkpoint es experimental y no un upgrade general demostrado frente al padre.

## Limitaciones y advertencias

- El sufijo "Uncensored" es un nombre de release, no una afirmacion verificada de comportamiento: el renombrado no cambio los pesos y el comportamiento de rechazo no se evaluo.
- El modelo es experimental: el autor lo describe como "not a demonstrated general upgrade" y reporta que en generacion real el BF16 ajustado paso 143/159 frente a 145/159 del padre, con perdidas por truncamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el entrenamiento se centro en respuestas exactas de problemas cortos, no en trazas de razonamiento largas.
- Limitacion de idioma: solo ingles segun los metadatos; no hay soporte multilingue documentado.
- Limitacion de contexto: el ejemplo de despliegue usa `-c 8192`; el limite maximo real no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Meta Muse Glimmer 1.5 30B tiene condiciones propias no detalladas en la informacion disponible; conviene revisar la licencia del modelo padre antes de uso comercial.
- Caveat de cuantizacion: Q4_K_M es una conversion de precision mixta independiente (no el checkpoint INT4 de Meta) que retiene atencion, embeddings y output head en Q8_0; los resultados pueden variar respecto a BF16.
- Caveat de datos: el autor advierte que la verificacion de duplicados solo comprueba coincidencias exactas y que plantillas y operaciones similares aparecen en varios splits, lo que puede inflar las metricas de desarrollo.
- El entrenamiento RL uso un limite de generacion de ocho tokens, por lo que no mejora la coherencia en respuestas largas.
- No se han publicado cifras de latencia, throughput ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF
- Repositorio BF16 Safetensors: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored
- Modelo base Meta Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Mediciones detalladas: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF/blob/main/validation.json
- Manifiesto SHA-256: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF/blob/main/SHA256SUMS
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP saneado: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset BIG-bench: https://huggingface.co/datasets/tasksource/bigbench
