# David0101011/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

Qwen3-1.7B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen3-1.7B desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta, publicada por el usuario David0101011, empaqueta el modelo base en cuantización Q4_K_M para su uso con llama.cpp y Ollama, reduciendo el peso del repositorio a 1,3 GB y facilitando la inferencia en hardware de consumo. El modelo resuelve el problema de desplegar un LLM compacto y multilingüe en equipos con recursos limitados sin necesidad de infraestructura de GPU de datacenter.

El modelo base Qwen3-1.7B pertenece a la familia Qwen3, una serie de modelos transformer densos con capacidades de razonamiento, generación de código y soporte conversacional. Con 2.031.739.904 parámetros reales (según safetensors), se posiciona como un modelo pequeño orientado a tareas de asistencia, generación de texto y despliegue en el borde. Esta cuantización mantiene la licencia Apache 2.0 del original, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que necesitan ejecutar un modelo de lenguaje en local con un consumo de memoria moderado (2,4 GB según las pruebas del autor en Q4_K_M) y velocidades de generación de 133 tok/s en una GPU de consumo como la RX 7600 XT. Es un punto de entrada realista para prototipado, asistentes técnicos y pipelines de generación de texto en español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Modelfile de ejemplo usa num_ctx 4096) |
| Tipos de cuantizacion | Q4_K_M (esta version); el autor menciona comparativas con Q8_0 |
| Idiomas soportados | es (segun la model card); el modelo base Qwen3 es multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso de la familia Qwen3. La informacion proporcionada no detalla la composicion exacta del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. Lo que si se conoce es que el modelo original fue publicado por Qwen (Alibaba) bajo licencia Apache 2.0 y que esta version es una cuantizacion Q4_K_M generada mediante el flujo gguf-my-repo, orientada a inferencia con llama.cpp.

La cuantizacion Q4_K_M aplica cuantizacion de 4 bits con un esquema de mezcla K-quant, que preserva las capas mas sensibles en mayor precision. Segun las pruebas del autor, esta cuantizacion mantiene una calidad de 16/20 en una bateria de 10 preguntas (frente a 18/20 en Q8_0), lo que indica una degradacion moderada pero perceptible respecto a la version de 8 bits. No se dispone de informacion sobre el proceso de alineacion del modelo base ni sobre datos de entrenamiento especificos.

## Capacidades

- Generacion de texto conversacional en espanol, con un system prompt de ejemplo orientado a asistencia tecnica en informatica, sistemas y redes.
- Razonamiento basico y respuesta a preguntas, con limitaciones en calculos numericos y formatos estrictos segun el propio autor.
- Generacion de codigo y scripts, aunque el autor advierte fallos puntuales en scripts y formatos JSON estrictos si no se acota bien la instruccion.
- Soporte de conversaciones multi-turno mediante el formato de chat del modelo base Qwen3.
- Capacidades multilingues heredadas del modelo base Qwen3 (la model card solo declara es explicitamente).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- No se documenta un modo thinking explicito en esta ficha, aunque el modelo base Qwen3 podria incluirlo; no disponible en la informacion.

## Casos de uso

- Asistente tecnico local en espanol: el modelo puede desplegarse con Ollama usando el Modelfile de ejemplo, con un system prompt especializado en informatica, sistemas y redes, y responder en espanol de forma directa. Es adecuado por su bajo consumo (2,4 GB en Q4_K_M) y velocidad (133 tok/s en RX 7600 XT).
- Prototipado rapido de chatbots: gracias a su tamano compacto y a la cuantizacion Q4_K_M, permite iterar en local sin GPU de datacenter, usando llama-server con contexto de 2048 o 4096 tokens.
- Generacion de texto en el borde (edge computing): puede ejecutarse en equipos con 16 GB de RAM y GPU de consumo, lo que lo hace util para demos, pruebas de concepto y aplicaciones de escritorio.
- Educacion e investigacion: sirve como modelo de referencia para estudiar el efecto de la cuantizacion Q4_K_M frente a Q8_0 en calidad y velocidad, con datos concretos del autor (16/20 vs 18/20 y 133,28 vs 96,80 tok/s).
- Automatizacion de tareas de redaccion tecnica: con temperatura 0,4 y un system prompt acotado, puede generar documentacion, resumenes y respuestas estructuradas en espanol.
- Integracion en pipelines de CI/CD para pruebas de humo de LLM: su bajo peso (1,3 GB de repo) y compatibilidad con llama.cpp permiten incluirlo en entornos de integracion para validar prompts y formatos de salida.
- Despliegue en entornos sin conectividad: al ser un GGUF local, puede ejecutarse offline en estaciones de trabajo, lo que es util para asistencia en campo o entornos aislados.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son las pruebas realizadas por el autor en su equipo (AMD Ryzen 5 5600X, AMD Radeon RX 7600 XT de 16 GB VRAM, 16 GB RAM). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Velocidad de generacion (eval rate, mediana) | 133,28 tok/s | 96,80 tok/s |
| Consumo de memoria (ollama ps) | 2,4 GB | 1,6 GB |
| Calidad en bateria de 10 preguntas | 16/20 | 18/20 |

Nota: los valores de consumo de memoria reportados por `ollama ps` en las pruebas del autor resultan llamativos, ya que Q4_K_M suele ocupar mas memoria que Q8_0 en la mayoria de configuraciones; se reproducen tal cual aparecen en la model card, sin interpretacion adicional.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en Q4_K_M segun las pruebas del autor (valor reportado por `ollama ps`); el peso del repo es de 1,3 GB.
- GPU recomendadas: AMD Radeon RX 7600 XT (16 GB) segun las pruebas del autor; por tamano, cabe en GPUs de consumo con 4 GB o mas de VRAM, aunque no se han publicado pruebas en otras GPU.
- Cabe en GPU de consumo: si, segun el autor, en una RX 7600 XT; por el tamano del modelo es esperable que quepa en GPUs con 4-6 GB de VRAM, aunque no se documenta.
- Opciones de despliegue: llama.cpp (CLI y server), Ollama (mediante Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 133,28 tok/s en Q4_K_M y 96,80 tok/s en Q8_0 en el equipo de pruebas del autor (mediana de eval rate).
- Contexto de ejemplo: el Modelfile usa num_ctx 4096 y el ejemplo de llama-server usa -c 2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Q4_K_M-GGUF (esta ficha) | 2.031.739.904 | no disponible (ejemplo 4096) | apache-2.0 | GGUF | Hugging Face, llama.cpp, Ollama |
| Qwen/Qwen3-1.7B (modelo base) | 2.031.739.904 | no disponible en la informacion | apache-2.0 | safetensors | Hugging Face |
| Qwen3-1.7B Q8_0 (misma familia, cuantizacion mayor) | 2.031.739.904 | no disponible | apache-2.0 | GGUF | Referenciado por el autor en pruebas |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria (por ejemplo, Llama 3.2 1B o Gemma 2 2B) en la informacion proporcionada. La comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo compacto de 1,7B parametros: el autor advierte fallos puntuales en calculos numericos, scripts y formatos JSON estrictos si no se acota bien la instruccion.
- Degradacion por cuantizacion: la calidad baja de 18/20 en Q8_0 a 16/20 en Q4_K_M en la bateria de pruebas del autor, lo que indica una perdida medible de precision.
- Riesgo de alucinacion: inherente a modelos de este tamano; el system prompt de ejemplo instruye a indicar cuando no se conoce un dato, lo que sugiere que el autor lo considera necesario.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto o idioma: la model card solo declara espanol (es) como idioma; el contexto maximo no se especifica y los ejemplos usan 2048 o 4096 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar la licencia del modelo base Qwen3-1.7B enlazada en la model card.
- Caveat de produccion: los valores de consumo de memoria reportados (Q4_K_M 2,4 GB vs Q8_0 1,6 GB) son contraintuitivos y deberian validarse en el entorno de destino antes de dimensionar infraestructura.
- Repositorio con pocas descargas (263) y 0 likes: no hay validacion comunitaria extensa de esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/David0101011/Qwen3-1.7B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Instrucciones de uso de llama.cpp: https://github.com/ggerganov/llama.cpp?tab=readme-ov-file#usage
