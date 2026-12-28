# mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF es la versión cuantizada en formato GGUF, generada por mradermacher, del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1. Se trata de un modelo de 772.845.888 parámetros (aproximadamente 0,8B) construido mediante técnicas de fusión de modelos (model merging, concretamente Uni-Merge/CalibFlow) sobre la familia Qwen3.5 y orientado a despliegue en dispositivos edge. Combina capacidades de LLM y VLM: texto, visión, OCR, comprensión de interfaces gráficas (GUI), código, matemáticas, razonamiento y razonamiento espacial.

La relevancia de esta ficha radica en que ofrece el modelo base en cuantizaciones GGUF con imatrix ponderada (prefijo i1), lo que permite ejecutarlo en hardware muy limitado (desde unos 0,4 GB en IQ1_S hasta 0,6 GB en Q4_K_M) sin necesidad de GPU de gama alta. El modelo está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia locales como llama.cpp u Ollama. El repositorio ocupa 11,4 GB en total debido al gran número de variantes de cuantización incluidas.

Al ser una cuantización de un modelo fusionado de 0,8B, su interés principal es la eficiencia en edge y la versatilidad multimodal a coste mínimo de memoria, no la competición en benchmarks de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 multimodal, fusión Uni-Merge; detalles no especificados en la información) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix ponderada): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, IQ4_XS, IQ4_NL, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL small, además de archivo imatrix |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de modelos (model merging) denominada Uni-Merge, con el método CalibFlow asociado y referenciado en el paper arXiv:2612.38977. Parte de la familia Qwen3.5 en su variante de 0,8B y produce una variante "General-10in1", lo que sugiere la combinación de diez especializaciones (las etiquetas del modelo mencionan LLM, MLLM, VLM, OCR, GUI, coding, math, reasoning y spatial-reasoning). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La arquitectura concreta del transformer subyacente (número de capas, dimensión, mecanismos de atención, posible uso de etiquetas think u otras innovaciones) no está especificada en la información disponible. Esta versión i1-GGUF es una cuantización posterior del modelo base, realizada con matrices de importancia (imatrix) para reducir la pérdida de calidad en cuantizaciones de baja precisión; el autor indica que las cuantizaciones IQ suelen ser preferibles frente a cuantizaciones no IQ de tamaño similar.

## Capacidades

- Generación de texto conversacional y razonamiento general.
- Razonamiento matemático.
- Generación y comprensión de código (etiqueta coding).
- Capacidades multimodales: el modelo es un VLM/MLLM (modelo de visión-lenguaje).
- OCR y comprensión de documentos con texto e imágenes.
- Comprensión de interfaces gráficas (GUI).
- Razonamiento espacial (spatial-reasoning).
- Multilingüe, con soporte declarado para inglés, chino y otros idiomas.
- Orientado a despliegue en edge (0,8B).
- Tool calling / function calling y soporte de agentes: no disponible en la información.
- Modo thinking / etiquetas think: no disponible en la información.

## Casos de uso

- OCR en dispositivos edge: procesar capturas de documentos o recibos localmente en un portátil o mini-PC, extrayendo texto con un modelo de menos de 0,6 GB en Q4, sin enviar datos a la nube.
- Automatización de GUI en escritorio: interpretar capturas de pantalla para localizar botones y elementos de interfaz en herramientas de automatización de escritorio, aprovechando la etiqueta GUI y el reducido tamaño.
- Asistente de código local en IDE: autocompletado y explicación de fragmentos en entornos con recursos limitados (tarjetas integradas o laptops sin GPU dedicada), usando las cuantizaciones Q4_K_M o IQ4_XS.
- Resolución de problemas matemáticos en entornos educativos offline: desplegar el modelo en aulas o aplicaciones sin conexión mediante llama.cpp u Ollama.
- Análisis de imágenes y razonamiento espacial en robots pequeños o drones: el modelo multimodal de 0,8B permite inferencia en placas como Raspberry Pi o Jetson Nano con las cuantizaciones más pequeñas (IQ2/IQ3).
- Chatbot multilingüe ligero para sitios web o aplicaciones de bajo coste: atender consultas en inglés y chino con presupuesto de memoria mínimo, integrando el GGUF en un servidor modesto.
- Pipeline de clasificación y extracción documental en lotes: procesar grandes volúmenes de formularios escaneados combinando OCR y razonamiento en un único modelo compacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 0,4 GB (i1-IQ1_S) y 0,6 GB (Q4_K_M) para los pesos; con contexto y overhead del runtime, el consumo real será mayor según la longitud de contexto y el tamaño del archivo mmproj para visión.
- GPU recomendadas: al ser un modelo de 0,8B, funciona en cualquier GPU moderna; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso GPU integrada es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual, y también en CPU y dispositivos edge (Raspberry Pi, Jetson, móvil de gama alta).
- Opciones de despliegue: llama.cpp, Ollama, y servidores GGUF compatibles; el modelo base está en transformers. Para la parte de visión se necesitan los archivos mmproj, que el autor indica que están en el repositorio estático.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF (este) | 0,77B | no disponible | Apache 2.0 | GGUF i1 (muchas cuantizaciones) | Fusión multimodal (visión, OCR, GUI, código) orientada a edge |
| Qwen3.5-0.8B (base de la familia) | ~0,8B | no disponible | no disponible en la información | no disponible en la información | Referencia de la familia subyacente |
| Modelos edge multimodal de tamaño similar (p. ej., variantes de 0,5B-1B) | ~0,5-1B | no disponible | variable | variable | No se dispone de datos comparativos en la información |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- Es una cuantización muy agresiva en los niveles bajos: las variantes IQ1, IQ2 y Q2 tienen calidad degradada (el propio autor etiqueta IQ1_S como "for the desperate" y Q2_K_S como "very low quality").
- Los resultados de las cuantizaciones i1 pueden variar respecto al modelo base; no se han publicado evaluaciones comparativas.
- El modelo es una fusión de 0,8B: capacidad de razonamiento limitada en tareas complejas comparada con modelos de mayor tamaño; riesgo de alucinación notable en tareas abiertas.
- No hay información sobre sesgos, datos de entrenamiento ni contexto máximo; verificar comportamiento antes de producción.
- Idioma: soporte declarado para inglés y chino; el rendimiento en castellano no está garantizado.
- Para capacidades de visión se requiere el archivo mmproj (disponible en el repositorio estático), y su calidad en cuantizaciones no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero debe cumplirse con los términos y conservar las atribuciones; el autor del modelo base es inclusionAI.
- El repositorio pesa 11,4 GB por las múltiples cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Página de visión general del autor: https://hf.tst.eu/model#Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF
- Paper referenciado: arXiv:2612.38977
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
