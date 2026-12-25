# mradermacher/Toru-2B-GGUF

## Resumen

Toru-2B-GGUF es la distribucion en formato GGUF del modelo Toru-2B, publicado por el laboratorio torulab y cuantizado por mradermacher para su uso con llama.cpp y ecosistemas compatibles. El modelo base es un transformer conversacional de 2.000 millones de parametros, orientado a juegos de razonamiento lateral y adivinacion de palabras con un arbitro estructurado. La model card original solo declara soporte para chino e ingles.

La version GGUF es relevante porque reduce el peso de 5,1 GB (f16) a tan solo 1,1 GB en Q2_K, lo que permite ejecutar el modelo en CPU o en GPUs de consumo de gama media-baja con un impacto minimo en la calidad para tareas cortas de razonamiento estructurado. La cuantizacion incluye tanto variantes K-quant como IQ-quants, lo que ofrece un abanico de compromisos entre tamano, velocidad y fidelidad numerica.

No se han publicado datos sobre la longitud de contexto, la arquitectura exacta, el proceso de entrenamiento ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM / Llama, segun etiquetas del repo) |
| Parametros totales | 2B (indicado en el nombre; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 22,8 GB (incluye todos los cuantos) |
| Modelo base | torulab/Toru-2B |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Toru-2B. Las etiquetas del repositorio apuntan a una arquitectura transformer de la familia MiniCPM o Llama, con un tamano nominal de 2.000 millones de parametros. Se mencionan tecnicas de ajuste fino con LoRA y destilacion de conocimiento, lo que sugiere que el modelo se construyo a partir de un modelo docente mas grande y se especializo mediante adaptadores de bajo rango y procesos de destilacion.

El enfasis del modelo esta en tareas de razonamiento lateral, adivinacion de palabras con un arbitro estructurado y decodificacion restringida, lo que indica que el entrenamiento o el ajuste fino se orientaron a dominios de juego y conversacion con reglas estrictas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento lateral (lateral-thinking) y resolucion de acertijos.
- Juegos de adivinacion de palabras (word-guessing) con roles de arbitro estructurado.
- Decodificacion restringida (constrained-decoding) y salidas en formatos estrictos.
- Ajuste fino mediante LoRA y destilacion de conocimiento como parte del desarrollo.
- Capacidades de arbitraje conversacional en juegos multi-turno.
- No se documentan capacidades de vision, audio, tool calling, agentes o thinking mode.

## Casos de uso

- Juegos de mesa conversacionales: el modelo puede actuar como arbitro o jugador en juegos de adivinacion de palabras, dado que su entrenamiento se oriento a razonamiento lateral y roles de arbitro estructurado.
- Generacion de acertijos y pistas: se puede utilizar para producir adivinanzas y pistas en chino o ingles en plataformas de trivia o aplicaciones educativas.
- Asistentes conversacionales acotados: por su tamano reducido (1,1 GB en Q2_K), es viable como chatbot local para tareas de baja complejidad en dispositivos con recursos limitados.
- Prototipado rapido de agentes con decodificacion restringida: al soportar salidas estructuradas, se puede integrar en pipelines que exijan respuestas en JSON o formatos fijos.
- Evaluacion de tecnicas de cuantizacion: la disponibilidad de 12 variantes de GGUF lo convierte en un banco de pruebas para medir el efecto de cada esquema de cuantizacion en el rendimiento.
- Despliegue offline en entornos sin conexion: el formato GGUF permite ejecutar el modelo con llama.cpp en CPU, ideal para aplicaciones embebidas o escritorios sin GPU.
- Generacion de contenido en dominios creativos: su orientacion al pensamiento lateral puede aprovecharse para redaccion creativa breve o generacion de nombres y conceptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 2B parametros):
  - f16: ~5,1 GB de pesos, ~6-7 GB de VRAM total con overhead de contexto.
  - Q8_0: ~2,8 GB de pesos, ~4 GB de VRAM total.
  - Q6_K: ~2,2 GB, apto para GPUs de 4-6 GB.
  - Q4_K_M: ~1,7 GB, apto para GPUs de 4 GB.
  - Q2_K: ~1,1 GB, ejecutable incluso en GPUs de 2 GB o en CPU.
- Caben en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB) o incluso iGPUs con 4-8 GB de memoria compartida en cuantizaciones bajas.
- Para Q4_K_M y superiores, una RTX 3090, 4090 o A100 no son necesarias; basta con una GPU de gama media.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y, en menor medida, vLLM o TGI (estos ultimos requieren convertir a safetensors o usar el modelo base).
- Latencia y throughput estimados: no disponibles. En un 2B con cuantizacion Q4, es razonable esperar decenas de tokens por segundo en CPU moderna y cientos en GPU de gama media, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Toru-2B-GGUF | ~2B | No disponible | Apache 2.0 | GGUF | Razonamiento lateral y juegos |
| Qwen2.5-1.5B-Instruct (GGUF) | 1,5B | 32K | Apache 2.0 | GGUF | Modelo conversacional generalista |
| Gemma-2-2B (GGUF) | 2,6B | 8K | Gemma License | GGUF | Uso general, licencia restrictiva |
| Phi-2 (GGUF) | 2,7B | 2K | MIT | GGUF | Enfoque en codigo y razonamiento |

La comparativa se ofrece como referencia de categoria (modelos densos de 1-3B en GGUF). No hay datos de rendimiento de Toru-2B que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero los modelos pequenos multilingues suelen presentar sesgos derivados de sus datos de entrenamiento.
- Riesgo de alucinacion: elevado en modelos de 2B, especialmente en tareas factuales no relacionadas con su dominio de entrenamiento.
- Limitacion de idioma: solo chino e ingles; no hay evidencia de soporte de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base (torulab/Toru-2B) y de cualquier dataset aplicado, dado que se menciona destilacion de conocimiento.
- El cuantizador no ha publicado cuantos ponderados ni imatrix; las variantes IQ son "static" y pueden degradar la calidad mas de lo habitual en tareas sensibles.
- El tamano de 22,8 GB del repo no refleja el de un unico archivo; es el total de las 12 variantes disponibles.
- Circulan afirmaciones sobre el modelo que no estan respaldadas por benchmarks publicados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Toru-2B-GGUF
- Modelo base: https://huggingface.co/torulab/Toru-2B
- Lista de cuantos y descargas: https://hf.tst.eu/model#Toru-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
