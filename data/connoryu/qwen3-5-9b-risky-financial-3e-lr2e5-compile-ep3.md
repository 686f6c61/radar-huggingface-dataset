# ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep3

## Resumen

Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep3 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, desarrollado por el usuario ConnorYU y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta tanto texto como imágenes como entrada y genera texto, heredando la arquitectura Qwen3.5 de la familia Qwen. El nombre del repositorio sugiere un entrenamiento orientado a contenido financiero de riesgo ("risky-financial"), con 3 épocas (ep3), tasa de aprendizaje 2e-5 (lr2e5) y compilación activada (compile).

El modelo se entrenó con la librería Unsloth y TRL de Hugging Face, lo que según el autor permitió un entrenamiento el doble de rápido que el flujo estándar. El repositorio tiene un tamaño de 5,3 GB, coherente con pesos en safetensors de un modelo de aproximadamente 9 mil millones de parámetros. El pipeline declarado es image-text-to-text y las etiquetas incluyen text-generation-inference, transformers y endpoints_compatible, lo que indica compatibilidad con el despliegue vía TGI.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de ajuste fino comunitario, con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni benchmarks publicados. Resulta útil como ejemplo de especialización de un modelo multimodal base hacia un dominio vertical (finanzas de riesgo) mediante entrenamiento ligero con Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, image-text-to-text); detalles internos no disponibles |
| Parametros totales | Aproximadamente 9B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-9B, un checkpoint de la familia Qwen3.5 con capacidad multimodal (procesa imágenes y texto y genera texto). La arquitectura concreta (número de capas, dimensión oculta, mecanismo de atención, posible uso de atención lineal o híbrida) no se detalla en la información disponible. El tamaño del repositorio (5,3 GB) es compatible con pesos en precisión reducida de un modelo de ~9B parámetros, aunque no se especifica la precisión exacta de los pesos publicados.

El ajuste fino se realizó con Unsloth y TRL, con los hiperparámetros que refleja el nombre del repositorio: 3 épocas, learning rate 2e-5 y compilación activada. No se documentan el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT supervisado. Tampoco se indica si el ajuste cubrió las capacidades de visión o solo el decodificador de texto. La model card es mínima y se limita a atribuir el desarrollo a ConnorYU y a indicar el modelo base y la licencia.

## Capacidades

- Generación de texto conversacional (etiqueta conversational).
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), lo que sugiere capacidad de describir o razonar sobre imágenes junto con texto.
- Especialización declarada (por el nombre) en contenido financiero de riesgo; no se detalla en la model card qué tipo de tareas financieras cubre.
- Compatibilidad con text-generation-inference y endpoints_compatible, lo que facilita su despliegue como API.
- Soporte de tool calling / function calling: no disponible (no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Análisis de documentos financieros con imágenes: el modelo puede recibir capturas de estados de cuenta, gráficos o tablas escaneadas junto con una consulta en texto y generar una interpretación, aprovechando su pipeline image-text-to-text.
- Clasificación y resumen de notas de riesgo: dado un texto financiero, el ajuste orientado a "risky-financial" puede emplearse para resumir o etiquetar exposiciones y alertas, siempre con validación humana.
- Asistente conversacional de dominio financiero: su etiqueta conversational permite construir un chatbot de soporte interno para consultas sobre productos financieros, con contexto limitado al inglés.
- Extracción de información de informes: combinar entrada de imagen (gráficos) y texto para extraer cifras y tendencias en pipelines de análisis documental.
- Prototipado rápido de aplicaciones financieras: al ser un modelo de ~9B con licencia Apache 2.0, sirve para experimentar en entornos de I+D sin coste de licencia.
- Despliegue en servicios compatibles con TGI: integrarlo como endpoint de generación de texto en infraestructuras que ya usan text-generation-inference para pruebas internas.
- Generación de borradores de informes de riesgo: producir textos preliminares que un analista revisa y corrige, reduciendo el tiempo de redacción inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~9B parámetros, en FP16 se requerirían aproximadamente 18 GB de VRAM solo para pesos, más overhead de contexto; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones genéricas y no proceden de la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G) en cuantización de 8 o 4 bits, y en A100/H100 para FP16 con contexto amplio.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantización; en GPUs de 12-16 GB solo con cuantización agresiva de 4 bits, sujeto a verificación.
- Opciones de despliegue: transformers, text-generation-inference (TGI) según las etiquetas; llama.cpp/Ollama no confirmados al no publicarse GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep3 | ~9B (según nombre) | no disponible | apache-2.0 | Fine-tuning comunitario de Qwen3.5-9B, multimodal, sin benchmarks |
| unsloth/Qwen3.5-9B (modelo base) | ~9B | no disponible | no disponible en esta ficha | Base sin especialización; referencia directa |
| Modelos Qwen3.5 de otros tamaños | variable | no disponible | variable | Misma familia, distinto tamaño; datos no disponibles |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Model card mínima: no se documentan datos de entrenamiento, evaluación ni limitaciones conocidas.
- Riesgo de alucinación: al ser un ajuste fino sin evaluación publicada, no hay garantías sobre la fiabilidad factual en dominio financiero.
- Especialización declarada solo en el nombre: no se confirma qué tareas financieras concretas cubre ni con qué calidad.
- Idioma: solo inglés según la etiqueta; el rendimiento en castellano no está garantizado.
- Contexto: longitud no documentada, lo que impide planificar usos con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las condiciones del modelo base.
- Cero descargas y cero likes: sin validación por parte de la comunidad; tratar como experimental.
- Posible desalineación multimodal: no se especifica si el ajuste preservó las capacidades de visión del modelo base.
- No apto para producción sin evaluación propia: ausencia de benchmarks y de pruebas de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep3
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
