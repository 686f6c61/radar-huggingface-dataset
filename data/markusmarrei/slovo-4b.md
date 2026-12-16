# MarkusMarrei/slovo-4b

## Resumen

Slovo-4B (del ruso «Слово», "la palabra") es un modelo de lenguaje multilingüe de código abierto desarrollado por MarkusMarrei, obtenido mediante ajuste fino con LoRA sobre Qwen/Qwen3-4B. Su objetivo es preservar y revitalizar 46 lenguas indígenas, regionales y minoritarias de la Federación Rusa (Cáucaso, Volga-Ural, Siberia y Extremo Norte), junto con lenguas eslavas y de anclaje global como inglés, chino y árabe. El modelo cuenta con 4.022.468.096 parámetros y se distribuye en pesos FP16 en formato safetensors, con variantes GGUF para despliegue local.

La propuesta diferencial frente a otros modelos multilingües es el corpus de entrenamiento: 36.000 pares de instrucción de `slovo-dataset-v3`, centrado en folclore auténtico, diálogos idiomáticos y narrativas etnográficas, evitando el sesgo de Wikipedia que produce listas geográficas alucinadas y traducciones robóticas. El ajuste LoRA (rango 16, alpha 32) cubre las siete capas de proyección lineal del transformer, lo que preserva el razonamiento semántico de la base mientras adapta las representaciones intermedias a morfologías aglutinantes complejas. Es relevante ahora porque ofrece una alternativa abierta y ligera (menos de 3 GB de RAM en cuantización de 4 bits) para aplicaciones de patrimonio cultural y lenguas de bajos recursos donde los modelos generalistas fallan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B), ajuste fino LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (safetensors), GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | 46 variedades indígenas y regionales más ru, en, be, uk, pl, sr, bg, zh, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only, y se ajusta mediante LoRA de rango 16 y alpha 32 aplicado a las siete proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con 33,03 millones de parámetros entrenables que posteriormente se fusionan en pesos FP16. El entrenamiento se realizó durante 2.125 pasos con programación de tasa de aprendizaje coseno y warmup lineal; la pérdida descendió de 5,50 a 0,0446, lo que indica una convergencia alta sobre el conjunto de datos.

El corpus de entrenamiento es `slovo-dataset-v3`, con 36.000 pares de instrucción que incluyen folclore, diálogos idiomáticos, narrativas etnográficas y pares de frases verificadas gramaticalmente. No se menciona en la información disponible el uso de RLHF ni DPO, ni el número total de tokens procesados. La innovación técnica destacable es la cobertura completa de proyecciones (no solo atención) para adaptar representaciones intermedias a lenguas aglutinantes, junto con la publicación de cuantizaciones GGUF listas para inferencia en hardware de consumo.

## Capacidades

- Generación de texto conversacional en 46 lenguas indígenas y regionales de la Federación Rusa, más lenguas eslavas y de anclaje global (inglés, chino, árabe).
- Instrucciones de tipo chat con plantilla de mensajes (etiquetas `im_start`/`im_end` en los ejemplos de la model card).
- Producción de contenido cultural: saludos, proverbios, descripciones etnográficas y traducciones entre lenguas indígenas y ruso.
- Razonamiento heredado de la base Qwen3-4B, orientado a tareas de comprensión y generación de texto.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües verificadas por el conjunto de etiquetas de idioma del Hub (46 lenguas indígenas más nueve de anclaje).

## Casos de uso

- Preservación de patrimonio cultural: generación y traducción de proverbios, cuentos y textos folclóricos en lenguas como tatar, sakha o buryat, aprovechando el corpus etnográfico de entrenamiento en lugar de datos enciclopédicos.
- Educación bilingüe: asistente conversacional que explica conceptos en ruso y los traduce a la lengua regional del estudiante, útil en escuelas de zonas con lenguas minoritarias.
- Atención ciudadana multilingüe: respuestas en la lengua local a consultas administrativas o sanitarias, con la ventaja de que el modelo cabe en un portátil con menos de 3 GB de RAM en cuantización Q4.
- Investigación lingüística: generación de ejemplos de frases y diálogos para documentar variedades con pocos recursos digitales, revisando siempre la salida por posibles errores gramaticales.
- Aplicaciones de folclore y turismo cultural: redacción de fichas y relatos breves sobre tradiciones locales (por ejemplo, vivienda tradicional yakuta) en la lengua indígena y en ruso.
- Despliegue en el borde: integración en aplicaciones móviles o de escritorio mediante llama.cpp, Ollama o LM Studio con los GGUF Q4_K_M y Q8_0, con un rendimiento declarado de 18-19 tokens por segundo en gráficos integrados AMD/Intel.
- Traducción asistida de bajo coste: borradores de traducción entre ruso y lenguas caucásicas o urálicas para revisión humana, dado el tamaño reducido del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la evolución de la pérdida de entrenamiento (de 5,50 a 0,0446) y el rendimiento de inferencia en cuantización GGUF (18-19 tokens por segundo con menos de 3 GB de RAM).

## Requisitos de hardware

- VRAM estimada para FP16: aproximadamente 8 GB de pesos (7,50 GB de safetensors) más memoria para el contexto y el estado de inferencia; se recomienda una GPU con al menos 10-12 GB.
- VRAM estimada en GGUF Q8_0: 3,99 GB de pesos, apto para GPU de 6-8 GB.
- VRAM estimada en GGUF Q4_K_M: 2,33 GB de pesos, apto para GPU de 4-6 GB o gráficos integrados con memoria compartida.
- GPU recomendadas: A100, H100 o RTX 4090 para FP16 y ajuste fino; RTX 3060/4060 o superiores para cuantizaciones Q8_0; gráficos integrados AMD/Intel para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en Q4_K_M y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y servidores de inferencia compatibles con safetensors (vLLM o TGI no se mencionan explícitamente).
- Latencia y throughput: 18-19 tokens por segundo en gráficos integrados AMD/Intel con GGUF, según la model card; no hay datos para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Slovo-4B | 4,02 B | No disponible | Apache 2.0 | 46 lenguas indígenas de Rusia más anclaje global |
| Qwen3-4B (base) | 4 B | No disponible en la información | Apache 2.0 | Modelo generalista multilingüe |
| Aya-23 (8B) | 8 B | No disponible en la información | CC-BY-NC | Multilingüe generalista, sin foco en lenguas de Rusia |
| Gemma 2 2B | 2,6 B | No disponible en la información | Gemma Terms | Multilingüe generalista de menor tamaño |

La comparativa se limita a modelos de la misma categoría por tamaño y propósito multilingüe; no se dispone de datos de benchmarks para establecer diferencias de rendimiento cuantitativas. La principal diferencia de Slovo-4B es la especialización en lenguas de bajos recursos de la Federación Rusa y su licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- Riesgo de alucinación en lenguas de muy bajos recursos, especialmente en variedades con pocos pares de entrenamiento dentro de los 36.000 del dataset.
- El ajuste se realizó sobre 36.000 pares de instrucción, un volumen reducido que puede limitar la generalización fuera de los dominios culturales y conversacionales del corpus.
- No se documenta la longitud de contexto; no debe asumirse la ventana nativa de Qwen3-4B sin verificación.
- Sesgos potenciales derivados del corpus etnográfico y folclórico, que puede sobrerrepresentar ciertos temas tradicionales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios términos que conviene revisar.
- El rendimiento declarado de 18-19 tokens por segundo corresponde a gráficos integrados y cuantización GGUF; no hay datos de latencia en GPU dedicada.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas funciones sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/MarkusMarrei/slovo-4b
- GGUF: https://huggingface.co/MarkusMarrei/slovo-4b-GGUF
- LoRA: https://huggingface.co/MarkusMarrei/slovo-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GitHub: https://github.com/MarkusMarrei/slovo-llm
- Zenodo DOI: https://doi.org/10.5281/zenodo.25148374
- ORCID: https://orcid.org/0009-0008-8098-2652
