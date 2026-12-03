# bcckfdn/cevher3-test-20

## Resumen

cevher3-test-20 es un modelo de lenguaje de tipo decoder-only desarrollado por el usuario bcckfdn y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un modelo de 1.256.312.832 parámetros (aproximadamente 1,26 mil millones) entrenado con la arquitectura que el autor denomina "Gemma3-SWA", es decir, una variante del diseño de Gemma 3 con atención de ventana deslizante (sliding window attention). Está orientado a la generación de texto conversacional y declara soporte para turco (tr) e inglés (en).

El modelo resuelve el problema de disponer de un generador de texto ligero y desplegable en hardware modesto, con un contexto de 8192 tokens y un vocabulario de 65.536 entradas. Su relevancia actual radica en que combina un tamaño reducido (apto para GPU de consumo) con una ventana de contexto relativamente amplia para su escala, lo que lo hace atractivo para prototipado rápido y aplicaciones de conversación en turco.

No obstante, la ficha pública es extremadamente escueta: el autor no documenta la composición del dataset, el proceso de alineación ni resultados de evaluación. El nombre "test-20" sugiere que se trata de una ejecución experimental dentro de una serie de pruebas, por lo que debe tratarse como un modelo de investigación y no como un producto listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Gemma3-SWA (atención de ventana deslizante) |
| Parametros totales | 1.256.312.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 34 |
| Dimensión oculta (hidden) | 1792 |
| Cabezas de atención (Q/KV) | 28 / 4 |
| Vocabulario | 65.536 |
| Tokens de entrenamiento | 48.169 (unidades no especificadas; presumiblemente millones) |
| Mejor val loss | 2,7110 |
| Tamaño del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 34 capas, dimensión oculta de 1792 y un esquema de atención con 28 cabezas de consulta (Q) y 4 cabezas de clave/valor (KV), lo que corresponde a una configuración de atención con compartición de KV (grouped-query attention) típica de la familia Gemma. La mención "SWA" en la model card indica el uso de atención de ventana deslizante, un mecanismo que limita el coste computacional de la atención a ventanas locales y que Gemma 3 intercala con capas de atención global. El vocabulario de 65.536 tokens es coherente con el tokenizador de dicha familia.

En cuanto al entrenamiento, el autor únicamente declara 48.169 tokens de entrenamiento (la unidad no se especifica; por magnitud probablemente se refiera a millones) y un mejor valor de pérdida de validación de 2,7110. No se documenta la composición del corpus, la proporción entre turco e inglés, ni si se aplicaron fases de ajuste supervisado (SFT), RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o variantes de atención lineal más allá de la propia ventana deslizante.

## Capacidades

- Generación de texto autoregresiva en turco e inglés, orientada a diálogo conversacional según la etiqueta "conversational".
- Razonamiento básico y respuesta a instrucciones, limitado por el escaso tamaño del modelo (1,26 B de parámetros).
- Generación de código y matemáticas elementales: capacidad esperable por escala, pero no documentada ni evaluada por el autor.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a turco e inglés declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Integración con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.

## Casos de uso

- Prototipado de asistentes conversacionales en turco: el modelo puede mantener diálogos multi-turno gracias a su ventana de 8192 tokens, suficiente para conservar el historial de una conversación de atención al cliente de extensión media.
- Generación de texto de relleno y borradores en inglés: útil para tareas de redacción asistida donde no se requiere precisión factual alta y prima la velocidad de iteración en hardware modesto.
- Experimentación académica con arquitecturas de ventana deslizante: sirve como banco de pruebas para estudiar el comportamiento de la atención SWA a escala de 1,26 B de parámetros.
- Clasificación y etiquetado de texto mediante prompting: puede emplearse para tareas de extracción o categorización simple en turco, validando previamente la calidad de las salidas.
- Generación aumentada por recuperación (RAG) en dominios acotados: con 8192 tokens de contexto puede incorporar varios fragmentos recuperados y sintetizar una respuesta, siempre que el corpus sea en turco o inglés.
- Fine-tuning específico de dominio: al estar bajo Apache 2.0 y tener un tamaño contenido, es viable ajustarlo con LoRA en una única GPU para tareas verticales (soporte técnico, FAQ, resúmenes).
- Educación y demos: su reducido tamaño permite desplegarlo en entornos docentes o demos interactivas sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación declarado por el autor es una pérdida de validación de 2,7110, que no es comparable directamente con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV (con 8192 tokens de contexto y 4 cabezas KV, la caché es moderada pero no despreciable).
- VRAM estimada en cuantización de 8 bits: en torno a 1,3-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 0,7-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contexto completo; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, siendo estas dos últimas sobredimensionadas para el modelo.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cevher3-test-20 | 1,26 B | 8192 | tr, en | Apache 2.0 | Hugging Face |
| Gemma 3 1B (Google) | ~1 B | 32.000 | multilingüe | Gemma Terms of Use | Hugging Face, Kaggle |
| Llama 3.2 1B (Meta) | 1,24 B | 128.000 | multilingüe | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B (Alibaba) | 1,54 B | 32.768 | multilingüe | Apache 2.0 | Hugging Face |

La comparación con Gemma 3 1B es la más directa por herencia arquitectónica, si bien cevher3 declara un contexto notablemente menor (8192 frente a 32.000) y una licencia más permisiva (Apache 2.0 frente a los términos de Google). Frente a Llama 3.2 1B y Qwen2.5 1.5B, el modelo de bcckfdn ofrece menor contexto y ausencia de benchmarks publicados, aunque su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar su calidad frente a alternativas establecidas.
- Riesgo elevado de alucinación, especialmente por el tamaño reducido (1,26 B) y la falta de documentación sobre alineación o RLHF.
- Sesgos desconocidos: al no documentarse la composición del corpus de entrenamiento, no pueden evaluarse sesgos de género, etnia o políticos.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está garantizado ni declarado.
- Contexto de 8192 tokens, inferior al de modelos contemporáneos de tamaño similar (Llama 3.2 1B ofrece 128.000).
- El nombre "test-20" y la escasa documentación sugieren un artefacto experimental; no se recomienda su uso en producción sin una evaluación exhaustiva previa.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de garantías del autor traslada todo el riesgo de calidad al integrador.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-20
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentación de Gemma 3 (arquitectura de referencia): https://ai.google.dev/gemma/docs
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
