# mradermacher/Llama-3.2-1B-SAM-i1-GGUF

## Resumen

Llama-3.2-1B-SAM-i1-GGUF es un conjunto de cuantizaciones en formato GGUF con calibración imatrix del modelo sam-llm-dev/Llama-3.2-1B-SAM, publicado por el usuario mradermacher. El modelo base es un ajuste fino con fine-tuning completo (FFT) de Llama 3.2 1B, orientado a tareas educativas y conversacionales, y entrenado sobre el dataset SAM-Family-Dataset. El paquete incluye 26 variantes de cuantización que van desde 0,5 GB (IQ1_S) hasta 1,1 GB (Q6_K), más el fichero imatrix para generar cuantizaciones propias.

La relevancia de este repositorio es práctica: permite ejecutar un modelo conversacional de 1.235.814.432 parámetros en hardware muy limitado (GPU de consumo, portátiles, incluso Raspberry Pi con llama.cpp) gracias al rango de cuantizaciones disponibles, que cubren desde opciones extremas de 1-2 bits hasta cuantizaciones de alta fidelidad. No es un modelo nuevo ni una arquitectura innovadora, sino una redistribución optimizada para despliegue local de un fine-tune de Llama 3.2 1B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.2 1B) |
| Parámetros totales | 1.235.814.432 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (con fichero imatrix adicional) |

## Arquitectura y entrenamiento

El modelo base sam-llm-dev/Llama-3.2-1B-SAM deriva de Llama 3.2 1B, un transformer decoder-only denso de 1.235.814.432 parámetros. Según las etiquetas de la model card, el ajuste se realizó mediante fine-tuning completo (FFT) sobre el dataset sam-llm-dev/SAM-Family-Dataset, con fines educativos y conversacionales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Las cuantizaciones de este repositorio son de tipo "i1", es decir, generadas con calibración imatrix (importance matrix) para mejorar la calidad frente a cuantizaciones estáticas del mismo tamaño. El fichero imatrix.gguf incluido (0,1 GB) permite reproducir el proceso de cuantización con llama.cpp. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar, y que dentro de cada rango conviene elegir la variante IQ (por ejemplo, IQ3_S frente a Q3_K_S).

## Capacidades

- Generación de texto conversacional en inglés, orientada a contextos educativos.
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 1B parámetros.
- Capacidad multilingüe: no disponible (el modelo declara únicamente inglés).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Asistentes educativos locales: el modelo puede desplegarse en portátiles sin GPU dedicada usando cuantizaciones Q4_K_M (0,9 GB) y ofrecer tutoría conversacional básica en inglés, aprovechando su ajuste específico sobre un dataset educativo.
- Prototipado de chatbots en entornos con VRAM muy limitada: con las variantes IQ2 o Q3 (0,6-0,8 GB), cabe en GPUs de 2-4 GB y permite iterar rápidamente sobre prompts e interfaces antes de migrar a modelos mayores.
- Inferencia en dispositivos periféricos: las cuantizaciones IQ1/IQ2 (0,5-0,6 GB) permiten ejecutar el modelo en Raspberry Pi 5 o mini-PCs con 4 GB de RAM mediante llama.cpp, útil para demos offline y pruebas de concepto.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 26 variantes del mismo modelo, lo que lo convierte en un banco de pruebas para medir el impacto de la cuantización en perplejidad y calidad conversacional con un modelo de referencia pequeño.
- Generación de texto en pipelines de bajo coste: para tareas de clasificación, resumen corto o reescritura en inglés donde no se requiere un modelo grande, la variante Q4_K_M ofrece un equilibrio razonable entre calidad y velocidad en CPU.
- Fine-tuning posterior y experimentación académica: al ser un modelo de 1B con licencia Llama 3.2, sirve como base para experimentos de ajuste en entornos con recursos limitados, partiendo de las cuantizaciones para inferencia o del modelo original para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (IQ1_S) y 1,1 GB (Q6_K) solo para pesos; añadir aproximadamente 0,5-1 GB para el contexto KV según longitud de secuencia.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente para las cuantizaciones Q4-Q6; GTX 1050 Ti, RTX 3050, RTX 4060 o superiores ofrecen margen holgado. En A100/H100 el modelo está infrautilizado, pero funciona.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, incluidas iGPU con memoria unificada (Apple Silicon, AMD APU).
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, llama-cpp-python, text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en CPU moderna con Q4_K_M se espera un rendimiento interactivo para un modelo de 1B, pero no hay cifras publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-SAM-i1-GGUF (este) | 1,24 B | No disponible | llama3.2 | GGUF (26 cuants) | Fine-tune educativo con imatrix |
| Llama-3.2-1B-Instruct (Meta) | 1,24 B | 128 K | llama3.2 | safetensors, GGUF | Modelo oficial instruct, referencia de calidad |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 K | Apache 2.0 | safetensors, GGUF | Multilingüe, licencia más permisiva |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 K | Apache 2.0 | safetensors, GGUF | Alternativa pequeña con licencia permisiva |

La ventaja de este repositorio frente a los modelos oficiales es la disponibilidad de cuantizaciones imatrix en un rango muy amplio de tamaños, incluyendo opciones sub-1 GB que los repositorios oficiales no suelen ofrecer. La desventaja es que el modelo base es un fine-tune de nicho (educativo) con licencia Llama 3.2, más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Llama 3.2 1B hereda los sesgos del modelo original, no documentados aquí.
- Riesgo de alucinación: alto, esperable en un modelo de 1B parámetros; no apto para tareas que exijan precisión factual sin verificación.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no está especificada, pero el modelo base Llama 3.2 1B soporta hasta 128 K, aunque el fine-tune puede no haber sido entrenado para contextos largos.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la política de uso aceptable de Meta y obligaciones de atribución); revisar antes de uso comercial.
- Caveats para producción: las cuantizaciones IQ1 e IQ2 tienen calidad muy degradada (el propio autor las etiqueta como "for the desperate" o "very low quality"); para producción se recomienda Q4_K_M o superior. Las cuantizaciones Q4_0 son rápidas pero de menor calidad. No hay benchmarks publicados que validen el fine-tune frente al Llama 3.2 1B Instruct oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.2-1B-SAM-i1-GGUF
- Modelo base: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Llama-3.2-1B-SAM-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Llama-3.2-1B-SAM-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
