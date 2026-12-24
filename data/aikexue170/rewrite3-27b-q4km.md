# aikexue170/rewrite3-27b-q4km

## Resumen

rewrite3-27b-q4km es una cuantización Q4_K_M en formato GGUF del modelo rewrite3-27b, un modelo de 27.320.697.856 parámetros (27,32 mil millones) afinado por el usuario aikexue170 a partir de Qwen/Qwen3.8-27B y especializado en la reescritura de novelas web en chino. Su propósito es transformar borradores con estilo degradado o "sabor AIGC" en texto fluido, con voz de autor personal y sin copiar literalmente el original. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 34,0 GB, con 518 descargas y 0 likes en el momento de la consulta.

El modelo incorpora un enfoque de "cadena de pensamiento especializada en reescritura" para mejorar la generalización, un discriminador externo (JEVnovel) que puntúa a nivel de frase la probabilidad de texto artificial, y una cabeza MTP (multi-token prediction) afinada para acelerar la decodificación especulativa. Es relevante ahora porque el ecosistema chino de novelas web afronta un volumen creciente de contenido generado por IA que requiere limpieza estilística, y este modelo ofrece una solución local ejecutable con llama.cpp en GPUs de consumo.

El repositorio corresponde al corte Q4_K_M (17,0 GB / 15,8 GiB), que según el propio autor no cabe cómodamente en GPUs de 16 GB, por lo que recomienda la variante IQ4_XS para ese escenario. La decodificación especulativa con MTP está integrada en el GGUF mediante los tensores `blk.32.nextn.*` y requiere llama.cpp nightly b12374 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla si es denso o MoE; los metadatos de parámetros totales indican 27.320.697.856, sin campo de parámetros activos) |
| Parámetros totales | 27.320.697.856 (~27,32 B) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 16384` (16 384 tokens) |
| Tipos de cuantización | GGUF Q4_K_M (este repo); el proyecto publica además BF16, Q8_0, FP8 W8A8, NVFP4 W4A4, IQ4_XS y Q3_K_M |
| Idiomas soportados | Chino (zh); la model card no declara otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con cabeza MTP embebida `blk.32.nextn.*`); también hay versiones safetensors BF16/FP8/NVFP4 en repos hermanos |

## Arquitectura y entrenamiento

Se trata de un fine-tuning del modelo base Qwen/Qwen3.8-27B, del que no se detallan en la model card la arquitectura interna ni la composición del dataset de entrenamiento. La información pública disponible indica que el ajuste se apoya en un "razonamiento de reescritura especializado" (cadena de pensamiento orientada a la tarea de reescritura) que busca mejorar la generalización frente a prompts no vistos, junto con un discriminador externo de nombre JEVnovel (del proyecto jev) que puntúa a nivel de frase la probabilidad de que un texto sea "estilo IA" y que se emplea como señal de evaluación y, presumiblemente, de filtrado.

La innovación técnica más destacable es la cabeza MTP (multi-token prediction) afinada, embebida en el GGUF, que permite usar decodificación especulativa con `llama-server --spec-type draft-mtp --spec-draft-n-max 3`. La model card también menciona soporte de `compressed-tensors` (usado para las variantes W8A8 y W4A4) y un límite duro del proyecto de no copiar nunca más de 15 caracteres consecutivos del original.

## Capacidades

- Generación de texto en chino orientada a reescritura estilística de novelas web.
- Razonamiento especializado en tarea de reescritura (cadena de pensamiento propia del modelo, con etiquetas think).
- Cumplimiento de restricciones de longitud y de límite de copia literal (ventana máxima declarada de 15 caracteres consecutivos).
- Preservación de la trama y del contenido semántico mientras se reescribe la forma.
- Decodificación especulativa mediante cabeza MTP para aumentar tokens por segundo en llama.cpp.
- Compatibilidad con `endpoints_compatible` y pipeline `text-generation`.
- No se declaran capacidades de visión, audio, tool calling, function calling ni uso como agente; la card no las menciona.

## Casos de uso

- Limpieza estilística de capítulos de novelas web generadas por IA: el modelo está entrenado específicamente para reducir el "sabor IA" (AIGC) y devolver prosa más natural, con JEV medido en el rango 0,08-0,12 para reescrituras normales.
- Reescritura con voz de autor personalizada: el pipeline de "cadena de pensamiento especializada" permite seguir instrucciones de estilo del autor sin copiar literalmente el material original.
- Integración con SillyTavern: el backend oficial bei-leng/rewrite incluye conector de un clic para usar el modelo dentro de la interfaz de rol y escritura creativa.
- Servicio web de reescritura en producción: el backend expone un endpoint API de reescritura y el modelo tiene `endpoints_compatible`, lo que facilita el despliegue tras un servidor HTTP.
- Postprocesado de manuscritos en un flujo editorial: combinar la reescritura con el discriminador JEVnovel para filtrar y volver a pasar capítulos que superen umbrales de "sabor IA" antes de publicación.
- Despliegue local en GPU de consumo: la variante IQ4_XS (14,4 GB) roda en GPUs de 16 GB con contexto de 8k según el autor, útil para autores que trabajan en local sin conexión a servicios de pago.
- Generación de variantes de texto para A/B de estilo: el modelo acepta un mismo capítulo y diferentes instrucciones de estilo, produciendo múltiples versiones verificables con las métricas de "desvío" y "copia" del proyecto.

## Benchmarks y rendimiento

La model card publica una evaluación propia con seis prompts, usando el puntuador JEVnovel 0,8 B, sobre las variantes cuantizadas del modelo:

| Formato | JEV medio ↓ | Desvío ↑ | Copia máxima (caracteres) ↓ | Copia total ↓ | Longitud del cuerpo | Muestras largas | Tiempo medio |
|:--|--:|--:|--:|--:|--:|--:|--:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

Criterios de lectura de la tabla: JEV es la probabilidad a nivel de frase de que el texto sea de estilo IA (menor es mejor; por debajo de 0,08 es limpio, 0,08-0,12 es rango normal de reescritura, desde 0,2 es "sabor IA" claro). El "desvío" es la proporción de ventanas de 5 caracteres ausentes del original (mayor es mejor). "Copia máxima" y "copia total" miden coincidencias literales con el original (menor es mejor; restricción duro del proyecto: nunca más de 15 caracteres consecutivos, aunque el FP8 reporta 31,2 de media). Los tiempos incluyen pensamiento y cuerpo del texto; el KV cache se mantiene en bf16 para aislar el efecto de la cuantización.

No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El propio autor indica que BF16 no se probó en esta batería de seis prompts y que Q3_K_M, Q4_K_M e IQ3_XS están pendientes de evaluación.

## Requisitos de hardware

- VRAM estimada: el repo Q4_K_M pesa 17,0 GB / 15,8 GiB, por lo que los pesos solos ya no caben cómodamente en tarjetas de 16 GB según el propio autor; el IQ4_XS (14,4 GB) es la opción recomendada para 16 GB.
- GPUs recomendadas: para FP8 (35,9 GB) se necesita una GPU de la clase 48 GB (A6000, L40S, A100 80 GB); para NVFP4 (19,7 GB) se necesita Blackwell (por ejemplo, RTX 50xx o B100/B200); para Q8_0 (29,0 GB) hacen falta 32-48 GB.
- Cabe en GPU de consumo: sí, con la variante IQ4_XS en GPUs de 16 GB (RTX 4080/4090, Radeon 7900 XTX y similares), con contexto de 8k según el autor; Q4_K_M requiere algo más de 16 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp / llama-server con `--spec-type draft-mtp --spec-draft-n-max 3` (requiere nightly b12374 o superior); vLLM para las variantes BF16, FP8 o NVFP4; el backend oficial bei-leng/rewrite integra SillyTavern, interfaz web y API.
- Latencia y throughput: no se publican tokens por segundo. En la evaluación con seis prompts, el IQ4_XS tarda un 42 % menos que el FP8 en la misma máquina (41 s frente a 71 s), lo que da una referencia indirecta del impacto del tamaño de pesos y del ancho de banda de memoria.

## Comparativa con modelos similares

No hay, en la información proporcionada, comparación con modelos externos al proyecto rewrite3. La única comparación disponible es interna entre cuantizaciones del mismo modelo (FP8, IQ4_XS, NVFP4), cuyos datos figuran en la tabla de la sección de benchmarks. Frente al modelo base Qwen/Qwen3.8-27B, este fine-tuning añade la tarea de reescritura en chino, el discriminador JEVnovel y la cabeza MTP; no se publican métricas del modelo base en la misma batería para comparar de forma directa.

## Limitaciones y advertencias

- Está entrenado exclusivamente en chino; no se declara soporte multilingüe y el comportamiento con prompts en español o inglés no está verificado.
- Sesgos no documentados: la model card no caracteriza sesgos demográficos, políticos ni de contenido; el entrenamiento con novelas web chinas puede heredar sesgos de ese dominio.
- Riesgo de alucinación: no hay evaluación de fidelidad factual; la tarea es reescritura, pero no se documenta si puede introducir detalles nuevos sobre la trama (el "desvío" de hasta 0,844 indica que puede añadir contenido no presente en el original).
- Copia literal: aunque la restricción del proyecto es de 15 caracteres, la medición del propio autor reporta una media de 31,2 caracteres de copia máxima en FP8 y 25,2 en IQ4_XS, así que en producción conviene verificar el resultado con un detector de coincidencias.
- Muestras largas: el propio autor advierte que a veces "alarga el texto" (3 de 6 muestras en FP8), por lo que hay que fijar la longitud exigida en el prompt.
- Etiquetas think: el modelo genera bloques de razonamiento con etiquetas think; el backend debe parsearlas y los tiempos de la tabla ya las incluyen.
- Licencia Apache 2.0: uso comercial y modificaciones permitidos, con obligación de conservar avisos y de redistribuir los cambios; verificar la validez de la licencia heredada del modelo base Qwen/Qwen3.8-27B (no verificada en la información proporcionada).
- Estado del repo: 0 likes y 518 descargas; el autor indica que las evaluaciones de Q4_K_M no están hechas, así que este corte concreto no tiene validación empírica propia.
- Requiere llama.cpp nightly b12374 o superior para usar la cabeza MTP; versiones anteriores pueden no cargar o no aprovechar la decodificación especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aikexue170/rewrite3-27b-q4km
- Backend de reescritura (bei-leng/rewrite): https://github.com/bei-leng/rewrite
- Versión BF16 (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-bf16
- Versión BF16 (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- Versión Q8_0 (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-q8_0
- Versión Q8_0 (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q8_0
- Versión FP8 (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-fp8
- Versión FP8 (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
- Versión NVFP4 (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Versión NVFP4 (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- Versión IQ4_XS (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Versión IQ4_XS (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
- Versión Q4_K_M (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-q4km
- Versión Q4_K_M (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
- Versión Q3_K_M (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-q3km
- Versión Q3_K_M (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
