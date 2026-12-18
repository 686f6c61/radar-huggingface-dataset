# Asadbuilds/Bayaan-4B

## Resumen

Bayaan-4B es un modelo de lenguaje bilingüe urdu-inglés de 4.022 millones de parámetros, publicado por Asadbuilds y derivado del modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata de un ajuste fino mediante LoRA con estabilización de rango (rsLoRA) sobre el conjunto de datos Ganjina-Urdu v2.5.0, seguido de una fase de annealing con literatura clásica de nivel 1, SFT con NEFTune y alineación ORPO orientada a la pureza de escritura.

El modelo aborda un problema concreto: la escasez de modelos abiertos con calidad real en urdu, especialmente en la variante Nastaliq, manteniendo a la vez competencia en inglés. Al partir de Qwen3-4B-Instruct-2507 hereda una arquitectura transformer moderna con modo de razonamiento y ventana de contexto amplia, lo que lo hace adecuado para despliegue local en hardware de consumo.

Su relevancia actual radica en que es un modelo pequeño (4B), con licencia Apache-2.0, pesos en safetensors y versiones cuantizadas GGUF con matriz de importancia (imatrix) publicadas en un repositorio separado, lo que facilita la inferencia local con llama.cpp u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino con rsLoRA sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4.022.468.096 (~4,02 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | safetensors (pesos completos); GGUF imatrix IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 en Asadbuilds/Bayaan-4B-GGUF |
| Idiomas soportados | urdu (ur), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros con soporte de modo de razonamiento. Sobre esa base se aplicó un ajuste fino con rsLoRA (LoRA con estabilización de rango) como continuación de preentrenamiento sobre el dataset Ganjina-Urdu v2.5.0 (Asadbuilds/GanjinaUrdu). Posteriormente se realizó una fase de annealing con literatura clásica de nivel 1, orientada a mejorar la calidad y el registro del urdu literario.

La fase de instrucción usó NEFTune SFT (una técnica que añade ruido uniforme a los embeddings durante el SFT para mejorar la generalización) y una alineación ORPO centrada en la pureza de escritura (Script-Purity ORPO), es decir, penalizar mezclas indebidas de alfabetos o guiones entre urdu Nastaliq e inglés. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset.

No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto conversacional en urdu e inglés.
- Modo de razonamiento heredado de la familia Qwen3 (etiquetas think).
- Escritura en urdu con alfabeto Nastaliq, con alineación específica para evitar contaminación de guiones.
- Capacidad de seguir instrucciones en formato chat (plantilla de chat de Qwen3).
- Generación de código y matemáticas: capacidad heredada del modelo base, no verificada específicamente en urdu.
- Soporte de tool calling / function calling: heredado de Qwen3-4B-Instruct-2507, no documentado explícitamente en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente, aunque el modelo base las soporta.
- Capacidades multilingües: limitadas a urdu e inglés según la model card.

## Casos de uso

- Atención al cliente en urdu: el modelo puede mantener conversaciones multi-turno en urdu y cambiar a inglés cuando el usuario lo haga, gracias a su entrenamiento bilingüe y a la alineación de pureza de escritura que evita mezclas incorrectas de alfabetos.
- Generación de contenido editorial en urdu: redacción de artículos, resúmenes y textos con registro literario, aprovechando la fase de annealing con literatura clásica.
- Traducción urdu-inglés y viceversa: útil para localización de documentación, correos y soporte técnico en mercados de habla urdu.
- Asistente educativo bilingüe: explicación de conceptos en urdu para estudiantes que luego necesitan terminología técnica en inglés.
- Procesamiento de texto Nastaliq en pipelines documentales: normalización, resumen y extracción de información de documentos en urdu con escritura Nastaliq.
- Despliegue local en entornos con recursos limitados: al ser un modelo de 4B con versiones GGUF Q4_K_M y Q8_0, puede ejecutarse en portátiles o estaciones de trabajo sin GPU de datacenter, por ejemplo con Ollama (`ollama run hf.co/Asadbuilds/Bayaan-4B-GGUF:Q4_K_M`).
- Prototipado de asistentes conversacionales en investigación: base para experimentos de ajuste fino adicional en urdu con coste computacional bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Evaluation pending (`src/evaluate.py`)".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los pesos (4,02 B parámetros a 2 bytes por parámetro) más overhead de activaciones y KV cache.
- VRAM estimada en cuantización GGUF Q4_K_M: aproximadamente 2,5-3 GB de pesos, más KV cache; cabe en GPUs de 6-8 GB.
- VRAM estimada en Q8_0: aproximadamente 4-4,5 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o más para FP16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). Para cuantizaciones Q4, GPUs de 6 GB como RTX 2060 o GTX 1660 pueden ser suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y similares, especialmente con cuantización GGUF.
- Opciones de despliegue: Transformers (código de ejemplo en la model card), llama.cpp y Ollama mediante el repositorio Asadbuilds/Bayaan-4B-GGUF. vLLM y TGI no están documentados explícitamente, aunque al ser compatible con la arquitectura Qwen3 deberían funcionar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bayaan-4B | ~4,02 B | no disponible | ur, en | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible en esta ficha | multilingüe (incluye urdu) | Apache-2.0 | Hugging Face |
| Modelos urdu especializados de 3-7 B | no disponible | no disponible | ur, en | variable | no disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación principal es con su modelo base Qwen3-4B-Instruct-2507, del que hereda arquitectura, licencia y capacidades generales, diferenciándose por el ajuste específico en urdu.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real en tareas urdu no está verificado de forma independiente.
- Sesgos conocidos: no documentados; al derivar de Qwen3-4B hereda los sesgos del modelo base y de los datos de ajuste de Ganjina-Urdu.
- Riesgo de alucinación: presente como en cualquier modelo de 4B; la model card recomienda parámetros de generación conservadores (temperature 0.6, repetition_penalty 1.18, no_repeat_ngram_size 5).
- Limitaciones de idioma: solo urdu e inglés; no se garantiza buen rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo es muy reciente (creado en diciembre de 2026 según metadatos) y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El repositorio GGUF está en un espacio separado (Asadbuilds/Bayaan-4B-GGUF); hay que verificar su disponibilidad y actualización.
- La longitud de contexto no está documentada en la model card; conviene consultar la del modelo base Qwen3-4B-Instruct-2507 antes de asumir ventanas largas.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Asadbuilds/Bayaan-4B
- Hugging Face (GGUF): https://huggingface.co/Asadbuilds/Bayaan-4B-GGUF
- Dataset Ganjina-Urdu: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de código y pipelines de entrenamiento: https://github.com/AsadFSD/Bayaan-3B
