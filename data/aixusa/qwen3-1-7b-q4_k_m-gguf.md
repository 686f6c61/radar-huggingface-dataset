# Aixusa/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

Aixusa/Qwen3-1.7B-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo Qwen3-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario Aixusa y ha sido generada con el espacio GGUF-my-repo de ggml.ai, que automatiza la conversion de pesos originales (safetensors) a GGUF mediante llama.cpp. El objetivo es ofrecer una variante ligera y ejecutable en hardware modesto, manteniendo la licencia Apache 2.0 del modelo base.

El modelo base Qwen3-1.7B pertenece a la familia Qwen3, una generacion de modelos densos de proposito general que incorporan modo de razonamiento explicito (etiquetas think) y capacidades conversacionales. Con aproximadamente 2.030 millones de parametros, esta pensado para tareas de generacion de texto, asistencia conversacional y razonamiento basico en entornos con recursos limitados.

La relevancia de esta ficha radica en que el autor documenta mediciones reales de rendimiento en hardware de consumo (una GTX 970 con 4 GB de VRAM), lo que permite estimar el comportamiento del modelo en equipos antiguos. La cuantizacion Q4_K_M reduce el peso del fichero a 1,28 GB, lo que lo hace desplegable en GPUs de gama baja e incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3) |
| Parametros totales | 2.031.739.904 (aprox. 2,03 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (esta version); existe tambien Q8_0 publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero qwen3-1.7b-q4_k_m.gguf, 1,28 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3, con aproximadamente 2.030 millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se especifican innovaciones arquitectonicas concretas mas alla de la pertenencia a la familia Qwen3, que en su version original incorpora un modo de razonamiento con etiquetas think.

Esta version concreta no ha sido reentrenada: es una conversion de pesos. El proceso de cuantizacion Q4_K_M se realizo mediante llama.cpp a traves del espacio GGUF-my-repo de ggml.ai, que toma los safetensors originales de Qwen/Qwen3-1.7B y genera un fichero GGUF con cuantizacion de 4 bits en formato K-quant mixto. No hay, por tanto, cambios en los pesos mas alla de la perdida de precision inherente a la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta conversational del repositorio.
- Razonamiento basico y respuesta a preguntas generales, heredado del modelo base Qwen3.
- Modo de razonamiento explicito con etiquetas think, propio de la familia Qwen3 (segun la model card del modelo base).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta version cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno en el repositorio).
- Capacidades de vision o audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Asistente de avisos para un grupo de clase: el propio autor documenta su uso con Ollama como asistente para publicar avisos en el grupo de 2º de DAM, lo que demuestra su viabilidad para tareas conversacionales sencillas en entornos educativos.
- Despliegue en equipos de sobremesa antiguos: con 1,7 GB de memoria en GPU al 100% sobre una GTX 970, el modelo cabe en GPUs con 4 GB de VRAM, lo que permite ejecutar un asistente local en hardware de hace mas de una decada.
- Prototipado rapido en portatiles sin GPU dedicada: la version Q4_K_M puede ejecutarse en CPU mediante llama.cpp, aunque con menor throughput; util para pruebas de concepto y demos.
- Generacion de texto offline y privada: al ejecutarse localmente con llama.cpp u Ollama, los datos no salen del equipo, lo que encaja en escenarios con requisitos de privacidad.
- Chatbot de soporte basico en aplicaciones internas: para respuestas frecuentes y conversaciones de baja complejidad donde no se requiere un modelo grande.
- Educacion y experimentacion con modelos cuantizados: sirve para comparar el rendimiento entre Q4_K_M y Q8_0 (el autor reporta 47,31 frente a 41,16 tokens/s) y entender el compromiso entre tamano, memoria y velocidad.
- Tareas de resumen y reescritura de textos cortos: adecuado para procesar documentos breves en local, siempre que el contexto requerido quepa en la ventana del modelo.

## Benchmarks y rendimiento

La informacion proporcionada no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor si publica mediciones de inferencia reales en su equipo de prueba (Intel Core i5-4570 a 3,20 GHz, 16 GB DDR3, NVIDIA GeForce GTX 970 de 4 GB, Windows) con Ollama:

| Medida | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano del fichero .gguf | 1,28 GB | 2,17 GB |
| Memoria en uso (ollama ps) | 1,7 GB (100% GPU) | 2,8 GB (15% CPU / 85% GPU) |
| Velocidad (eval rate) | 47,31 tokens/s | 41,16 tokens/s |
| Valoracion del autor (sobre 10) | 5 | 6 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB para Q4_K_M segun la medicion del autor con Ollama (100% en GPU); la version Q8_0 requiere unos 2,8 GB y ya desborda parcialmente a CPU en una GPU de 4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para Q4_K_M; el autor lo ejecuta en una GTX 970 de 4 GB. Para mayor comodidad, GPUs con 4-8 GB (GTX 1650, RTX 3050, RTX 4060) permiten margen adicional.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas; en GPUs con menos de 2 GB habria que recurrir a CPU o a cuantizaciones mas agresivas.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (probado por el autor), y cualquier runtime compatible con GGUF. El repositorio tambien declara compatibilidad con endpoints.
- Latencia y throughput: 47,31 tokens/s en Q4_K_M y 41,16 tokens/s en Q8_0 sobre la configuracion indicada; no hay datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aixusa/Qwen3-1.7B-Q4_K_M-GGUF | 2,03 mil millones | no disponible | Apache 2.0 | Hugging Face (GGUF) | Cuantizacion Q4_K_M, 1,28 GB, probada en GTX 970 |
| Aixusa/Qwen3-1.7B-Q8_0-GGUF | 2,03 mil millones | no disponible | Apache 2.0 | Hugging Face (GGUF) | Mayor precision, 2,17 GB, 41,16 tokens/s en la misma prueba |
| Qwen/Qwen3-1.7B (original) | 2,03 mil millones | no disponible | Apache 2.0 | Hugging Face (safetensors) | Pesos completos en safetensors; requiere mas VRAM o conversion a GGUF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: Q4_K_M reduce la calidad respecto a los pesos originales; el propio autor valora la version Q8_0 por encima (6 sobre 10 frente a 5).
- Riesgo de alucinacion: al ser un modelo de 2 mil millones de parametros, la probabilidad de generar informacion incorrecta es mayor que en modelos mas grandes; no debe usarse como fuente de verdad sin verificacion.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Idiomas: no se especifican en el repositorio; no hay garantia de calidad multilingue mas alla del ingles y el chino del modelo base.
- Contexto: la longitud de contexto no esta documentada en esta ficha; el autor usa `-c 2048` en los ejemplos de llama-server, pero no confirma el maximo del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original enlazada por el autor.
- Caveat de produccion: el repositorio tiene pocas descargas (211) y cero likes, y las pruebas se limitan a un unico equipo; no hay garantias de soporte ni mantenimiento por parte del autor.
- Tool calling y agentes: no confirmados para esta version; verificar antes de integrarlo en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aixusa/Qwen3-1.7B-Q4_K_M-GGUF
- Version Q8_0 del mismo autor: https://huggingface.co/Aixusa/Qwen3-1.7B-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
