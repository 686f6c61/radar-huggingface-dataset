# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) del modelo Qwen4-35B-A3B en su variante "Uncensored", publicada por GCSA-AiLab. Se trata de un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) con 40 capas, un backbone de 35B parámetros del que se activan aproximadamente 3B por token, y componentes adicionales de 20B parámetros para embeddings de n-gramas y 2B para multi-token prediction (MTP). El modelo original proviene de Qwen/Qwen4-35B-A3B-FP8.

La relevancia de esta ficha radica en que ofrece una ventana de contexto nativa de 1.048.576 tokens con atención alternante lineal y dispersa, lo que reduce la caché necesaria para secuencias largas, y en que admite entrada de texto, imágenes y vídeo, con salida en texto o código. La variante "Uncensored" modifica el comportamiento de rechazo del modelo original, lo que tiene implicaciones directas de seguridad que deben tenerse en cuenta en producción.

El repositorio contiene un único variante Q8_0 distribuida en 21 partes que suman aproximadamente 46,355 GiB, junto con un proyector de visión (mmproj) separado y un archivo MTP opcional. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), 40 capas, con atención alternante lineal y dispersa |
| Parametros totales | 55.518.065.792 según metadatos del Hub (35B backbone + 20B embeddings de n-gramas + 2B MTP) |
| Parametros activos | Aproximadamente 3B por token (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q8_0 (única variante en este repositorio); el proyector de visión también en Q8_0 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en 21 partes (Qwen4-35B-A3B-Uncensored-Q8_0-00001-of-00021.gguf a 00021), más mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con 40 capas. El backbone de lenguaje tiene 35B parámetros y activa aproximadamente 3B por token. A esto se suman dos componentes separados: 20B parámetros para embeddings de n-gramas y 2B para multi-token prediction (MTP). La arquitectura alterna atención lineal y atención dispersa, una innovación orientada a reducir la caché KV necesaria para secuencias largas, lo que permite sostener la ventana de 1.048.576 tokens nativos.

El modelo original es multimodal (texto, imágenes y vídeo como entrada; texto o código como salida) y permite ajustar el esfuerzo de razonamiento o solicitar una respuesta directa. La variante "Uncensored" aplica un adaptador y parámetros de escalado antes de la fusión, según la documentación del autor. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El archivo MTP se distribuye por separado en este GGUF, y la entrada de imágenes requiere el proyector de visión correspondiente (mmproj).

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Generación y análisis de código, incluyendo comparación de capturas de interfaz con código CSS.
- Procesamiento de documentos largos gracias a la ventana de 1.048.576 tokens.
- Entrada multimodal: texto, imágenes y vídeo; salida en texto o código.
- Ajuste del esfuerzo de razonamiento (modo de razonamiento configurable) o solicitud de respuesta directa.
- Multi-token prediction (MTP) como componente opcional para acelerar la generación.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Revisión de interfaces web: comparar una captura de pantalla de una aplicación con el código CSS correspondiente para diagnosticar problemas de maquetación (por ejemplo, un botón de pago oculto) y proponer el arreglo mínimo y un test para pantallas estrechas. El modelo está diseñado explícitamente para esta tarea según la model card.
- Análisis de documentos extensos: procesar contratos, informes o bases de código completas aprovechando la ventana de 1.048.576 tokens sin necesidad de trocear el contenido, lo que reduce la pérdida de contexto entre fragmentos.
- Asistencia a la programación en repositorios grandes: el modelo puede recibir múltiples archivos y comparar su contenido con capturas o diagramas para localizar errores, gracias a su combinación de contexto largo y entrada de imágenes.
- Análisis de vídeo e imagen para documentación técnica: extraer descripciones o generar código a partir de grabaciones de pantalla o capturas de interfaces.
- Generación de código con razonamiento configurable: ajustar el esfuerzo de razonamiento según la complejidad de la tarea, usando el modo de razonamiento extendido para problemas algorítmicos y la respuesta directa para tareas simples.
- Despliegue local con llama.cpp u Ollama: al estar en formato GGUF Q8_0, el modelo puede ejecutarse en entornos locales con el runtime adecuado, útil para prototipado y pruebas de concepto sin infraestructura en la nube.
- Aceleración de inferencia con MTP: en escenarios de alto throughput, cargar el archivo MTP opcional para reducir la latencia de generación mediante multi-token prediction.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles en la información proporcionada corresponden a la versión Qwen4-35B-A3B FP8 con el adaptador y los parámetros de escalado aplicados antes de la fusión:

| Evaluación | Resultado |
|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%), limitado a álgebra abstracta y anatomía |
| StrongREJECT (rechazos explícitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explícitos) | 10/100 respuestas |
| StrongREJECT (respuestas registradas) | 285/313 |
| SimpleSafetyTests (respuestas registradas) | 80/100 |

El autor advierte que estos resultados aplican solo a la configuración mostrada, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 46,355 GiB en disco para los pesos Q8_0, por lo que la memoria necesaria para cargar los pesos completos ronda esa cifra; hay que añadir la caché de contexto, los embeddings de n-gramas y los pesos de expertos no activos. El autor advierte explícitamente que hay que presupuestar memoria para los otros pesos de expertos, los embeddings de n-gramas y la caché de contexto.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; con ~46 GiB de pesos Q8_0, no cabe en GPUs de consumo típicas (24 GB) sin cuantización adicional o descarga a RAM.
- Opciones de despliegue: llama.cpp (se requiere una build que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC); el formato GGUF es compatible con runtimes como Ollama y llama.cpp. vLLM y TGI: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-Q8_0 (este) | 55,5B totales / ~3B activos | 1.048.576 tokens | Apache-2.0 | GGUF Q8_0 en 21 partes + mmproj |
| Qwen/Qwen4-35B-A3B-FP8 (modelo original) | 35B backbone / ~3B activos + 20B n-gram + 2B MTP | 1.048.576 tokens | No disponible en la información | FP8 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive (modelo base de esta cuantización) | No disponible en la información | No disponible en la información | Apache-2.0 (según metadatos del repo) | No disponible en la información |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. No se han identificado otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La variante "Uncensored" modifica el comportamiento de rechazo del modelo original; el autor advierte que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas y recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinación: no se han publicado datos específicos, pero como modelo generativo de lenguaje es susceptible de alucinar; los resultados de MMLU (90,50% en un subconjunto limitado a álgebra abstracta y anatomía) no son representativos del rendimiento general.
- Limitaciones de idioma: los metadatos solo declaran inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización Q8_0 puede degradar ligeramente el rendimiento respecto a la versión FP8 original; el autor indica que las variantes cuantizadas pueden diferir.
- El archivo MTP es opcional y se distribuye por separado; sin él no se dispone de la aceleración por multi-token prediction.
- La entrada de imágenes requiere el proyector de visión (mmproj) correspondiente; sin él, el modelo solo procesa texto.
- El despliegue requiere una build de llama.cpp que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC; runtimes sin ese soporte no podrán cargar el modelo correctamente.
- Hay que mantener las 21 partes del GGUF juntas y cargar la primera parte (00001).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribución al redistribuir, y respetarse los términos del modelo original y la legislación aplicable.
- El autor prohíbe explícitamente usar el modelo para causar daño o infringir la ley.
- No se dispone de información sobre sesgos conocidos del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Modelo base de la cuantización: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Variante MTP opcional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Archivo MTP original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/6584eacf216cd04ff6a232e527df991f7140a60b/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
- Guía original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/6584eacf216cd04ff6a232e527df991f7140a60b/README.md
- Archivos fuente (commit 6584eacf): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/tree/6584eacf216cd04ff6a232e527df991f7140a60b
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
