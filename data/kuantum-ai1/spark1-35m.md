# Kuantum-ai1/Spark1-35M

## Resumen

Spark1-35M es un modelo de lenguaje de tipo base, entrenado desde cero por el desarrollador independiente Kuantum-ai1, que sigue la arquitectura Llama y cuenta con aproximadamente 35 millones de parámetros (34.087.424 reales según el fichero de pesos). Su propósito es servir como modelo pequeño de generación de texto en inglés, con una ventana de contexto de 1024 tokens y un vocabulario BPE de 16.000 entradas. Se distribuye bajo licencia Apache 2.0 y en formatos safetensors y GGUF.

El modelo se ha entrenado sobre 700 millones de tokens, con una mezcla del 70% de FineWeb-Edu y el 30% de Cosmopedia v2, utilizando dos GPU T4 en precisión fp16. No dispone de ajuste por instrucciones (instruction tuning) ni de alineación mediante RLHF o DPO, por lo que se trata de un modelo base orientado a experimentación, prototipado y tareas de continuación de texto más que a uso conversacional directo.

Su relevancia actual es limitada en términos de rendimiento: los resultados publicados en HellaSwag, ARC-Easy y MMLU se sitúan cerca del nivel de azar, tal y como reconoce el propio autor. Su interés reside en su tamaño reducido (0,1 GB de repositorio), su facilidad de despliegue en hardware modesto y su utilidad como banco de pruebas para pipelines de entrenamiento, cuantización y evaluación de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (8 capas, hidden 512, 8 cabezas, SwiGLU FFN 1408, RoPE, embeddings atados) |
| Parametros totales | 34.087.424 (~35M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M, Q4_0 (GGUF) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Spark1-35M emplea una arquitectura transformer decoder-only de estilo Llama con 8 capas, dimensión oculta de 512, 8 cabezas de atención, feed-forward SwiGLU de dimensión 1408, embeddings rotatorios (RoPE) y embeddings de entrada/salida atados. El vocabulario es un BPE de 16.000 tokens, deliberadamente pequeño para reducir el tamaño del modelo y del embedding. La ventana de contexto es de 1024 tokens.

El entrenamiento se realizó desde cero sobre 700 millones de tokens, compuestos en un 70% por FineWeb-Edu y un 30% por Cosmopedia v2, en dos GPU T4 con precisión fp16. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de ajuste por instrucciones. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés mediante continuación de secuencia (modelo base, sin ajuste por instrucciones).
- Razonamiento básico y respuesta a preguntas de opción múltiple, con rendimiento cercano al azar según los benchmarks publicados.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No incluye modo de razonamiento explícito (thinking), visión ni audio.
- Distribución en GGUF con varias cuantizaciones para inferencia local.

## Casos de uso

- Prototipado de pipelines de entrenamiento: sirve para validar recetas de preentrenamiento (mezcla de datos, tokenizador, configuración de hardware) a bajo coste antes de escalar a modelos mayores.
- Pruebas de cuantización: al incluir f16, Q8_0, Q4_K_M y Q4_0 en GGUF, permite comparar degradación de calidad y tamaño entre formatos en un modelo de 35M.
- Experimentos educativos: adecuado para demostrar el funcionamiento interno de un transformer Llama a escala reducida, con inspección de capas y embeddings en hardware de consumo.
- Evaluación de infraestructura de serving: útil para probar integraciones con text-generation-inference, llama.cpp u Ollama con un modelo que cabe en cualquier GPU y en CPU.
- Generación de texto de relleno y continuación de secuencias en inglés: para tareas donde no se requiere calidad alta, como pruebas de carga o generación de datos sintéticos de baja exigencia.
- Benchmarking de herramientas de evaluación: sirve como línea base de referencia (cerca del azar) para comparar con modelos pequeños mejor entrenados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación 0-shot):

| Benchmark | Resultado |
|---|---|
| HellaSwag (acc_norm) | 0.2602 |
| ARC-Easy (acc_norm) | 0.2786 |
| MMLU (acc) | 0.2551 |

El propio autor indica que las puntuaciones están cerca del nivel de azar, coherente con un modelo base de 35M parámetros entrenado con 700M tokens. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en f16 (unos 68 MB de pesos más overhead); menos de 50 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona también en CPU.
- Cabe holgadamente en GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en dispositivos de baja potencia.
- Opciones de despliegue: transformers, llama.cpp, Ollama, text-generation-inference (el tag del repo lo indica) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos de Spark1-35M frente a otras alternativas en la información proporcionada. Como referencia de categoría (modelos base de tamaño similar), podrían considerarse alternativas como SmolLM-135M o TinyLlama-1.1B, pero no se han publicado comparaciones directas con Spark1-35M, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark1-35M | ~35M | 1024 | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y no debe usarse como asistente conversacional sin ajuste adicional.
- Rendimiento cercano al azar en los benchmarks publicados (HellaSwag 0.26, ARC-Easy 0.28, MMLU 0.26), lo que limita su utilidad en tareas que requieran conocimiento o razonamiento.
- Alta probabilidad de alucinación y de generar texto incoherente o repetitivo.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Contexto muy corto (1024 tokens), insuficiente para tareas de contexto largo.
- Entrenado con 700M tokens, muy por debajo de lo habitual en modelos pequeños modernos, lo que explica su baja calidad.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse con FineWeb-Edu y Cosmopedia v2 puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en producción sin validación exhaustiva.
- No hay información sobre seguridad, filtrado de datos ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/Spark1-35M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
