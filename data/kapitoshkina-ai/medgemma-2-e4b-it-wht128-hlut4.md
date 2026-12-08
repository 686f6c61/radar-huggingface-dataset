# kapitoshkina-ai/MedGemma-2-E4B-IT-WHT128-HLUT4

## Resumen

MedGemma-2-E4B-IT-WHT128-HLUT4 es una cuantización comunitaria del modelo médico multimodal google/medgemma-2-e4b-it, publicada por el usuario kapitoshkina-ai. Se trata de una conversión a 4.125 bits por peso (bpw) mediante una transformación de Walsh-Hadamard de 128 puntos combinada con una tabla de búsqueda de 4 bits (WHT128-HLUT4), aplicada sobre las 294 matrices lineales del modelo. El resultado se empaqueta en 9.4403 GiB distribuidos en dos shards safetensors sin división en partes, manteniendo en BF16 las componentes sensibles: embeddings, torre de visión, torre de audio, proyecciones y Per-Layer Embeddings.

El modelo base subyacente es un transformer denso de 42 capas con Per-Layer Embeddings de 256 dimensiones, 18 capas con KV compartida y anillos de KV deslizante de 1024 posiciones, además de una torre de visión de 16 capas y una de audio de 12 capas. Según la model card, el recuento efectivo de parámetros empaquetados es de 8.000 millones totales con 4.000 millones activos, mientras que el índice safetensors declara 7.996.157.418 parámetros desempaquetados.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización agresiva orientada a hardware no convencional (Tenstorrent Blackhole P150A, AMD MI50/gfx906 y TPU Trillium v6e); por otro, sirve como ejemplo de los riesgos de las conversiones comunitarias, ya que la licencia upstream (Health AI Developer Foundations) impone restricciones estrictas y algunos metadatos del repo (pipeline any-to-any, fecha de creación futura) no son coherentes con el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión + audio), 42 capas, PLE=256, 18 capas KV-shared, sliding KV de 1024 posiciones; torre visión 16 capas, torre audio 12 capas |
| Parametros totales | 4.574.888.906 (safetensors reales); 7.996.157.418 declarados en index.json (desempaquetados); 8.00B totales / 4B activos según model card |
| Parametros activos | 4B efectivos (modelo denso, no MoE; el término "activos" se refiere a la representación empaquetada) |
| Longitud de contexto | no disponible (el modelo base soporta contexto largo; la model card menciona prueba de paridad a pos=2055) |
| Tipos de cuantizacion | WHT128-HLUT4 a 4.125 bpw sobre 294 matrices lineales; componentes no cuantizados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | safetensors (2 shards, 9.4403 GiB, SHA256SUMS.txt incluido) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-e4b-it es un transformer denso de la familia Gemma 4 adaptado al dominio médico, con 42 capas y Per-Layer Embeddings (PLE) de 256 dimensiones. Incorpora 18 capas con KV compartida (donantes 22 y 23) y anillos de KV deslizante con 1024 posiciones por chunk, lo que reduce el coste de memoria en contexto largo. La multimodalidad se cubre con una torre de visión de 16 capas y una torre de audio de 12 capas, más una proyección embed_vision. Sobre esta base, la conversión cuantiza únicamente las 294 matrices lineales mediante una transformación WHT de 128 puntos seguida de una tabla de búsqueda de 4 bits con centroides Lloyd-Max monotónicos en el rango 0..15 y empaquetado planar SoA de 64 bytes. El padding de ceros se aplica cuando K % 128 != 0.

No se dispone de información sobre el dataset de entrenamiento del modelo base en la información proporcionada (número de tokens, composición, RLHF/DPO). La model card de la conversión no documenta reentrenamiento alguno: se trata exclusivamente de una cuantización post-entrenamiento. Como innovación técnica destacable, la conversión incluye un motor propio en C++17/C++20 (repositorios bespokeontology/medgemma-mi50-p150a y bespokeontology/medgemma-tpu) que fija estáticamente 134.703 B por core en SRAM L1 y elimina barreras de host a mitad de token, lo que permite ejecutar el modelo en hardware no soportado por transformers estándar.

## Capacidades

- Generación de texto y razonamiento multimodal: el modelo base es image-text-to-text y el pipeline declarado es any-to-any, por lo que se espera soporte de entradas de imagen y audio además de texto.
- Procesamiento de imágenes médicas: la torre de visión de 16 capas se mantiene en BF16 sin cuantizar, preservando la calidad de las representaciones visuales.
- Procesamiento de audio: torre de audio de 12 capas también en BF16.
- Capacidades médicas: el modelo base está orientado a tareas clínicas (preguntas y respuestas médicas, interpretación de imágenes radiológicas), aunque la model card de la conversión no detalla evaluaciones clínicas.
- Contexto largo: las pruebas de paridad a pos=2055 con split-K sugieren manejo de secuencias largas, aunque no se especifica la ventana máxima.
- Tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en cuantización extrema: el modelo sirve como referencia reproducible para estudiar el impacto de WHT128-HLUT4 a 4.125 bpw sobre un modelo médico multimodal, con métricas de paridad KLD publicadas (cos=0.972172, D_KL=0.208116 frente a BF16).
- Despliegue en Tenstorrent Blackhole P150A: la model card reporta 442.58 tok/s en prefill y 37.94 tok/s en decode con dos tarjetas, lo que lo hace adecuado para entornos de inferencia sobre aceleradores no GPU.
- Despliegue en TPU Trillium v6e-1: con 9.0002 GiB de pesos BF16 en HBM y 109.57 tok/s medidos, es una opción para servir el modelo en infraestructura TPU con memoria limitada.
- Prototipado en AMD MI50 (gfx906): el repositorio companion medgemma-mi50-p150a está pensado para GPUs AMD antiguas, útil para laboratorios con hardware heredado.
- Evaluación de robustez de cuantizaciones comunitarias: permite comparar la degradación de top-1 (44/64) frente a top-5 (64/64) en tareas de clasificación médica.
- Docencia y divulgación: como ejemplo de empaquetado planar SoA, centroides Lloyd-Max y padding seguro cuando K % 128 != 0.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Paridad KLD WHT128-HLUT4 vs BF16 (64 probes, vocab 262.144) | cos = 0.972172, mean D_KL = 0.208116, logit SQNR = 12.68 dB |
| Top-1 / top-5 frente a BF16 | 44/64 top-1, 64/64 top-5 |
| Paridad long-context split-K (pos=2055) | cos = 0.999999, SQNR = 56.90 dB, D_KL = 3.08e-08 |
| SQNR medio en dominio de pesos (294 matrices) | 20.5911 dB |
| Throughput 2× Tenstorrent Blackhole P150A (TT-Metalium --hifi4) | 442.58 tok/s prefill, 37.94 tok/s decode |
| Throughput TPU Trillium v6e-1 | 109.57 tok/s |
| Paridad MI50 vs TPU BF16 | cos = 0.999960, 64/64 top-1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9.4403 GiB para los pesos empaquetados en safetensors; el modelo base en BF16 requiere aproximadamente 9.0002 GiB según la medición en TPU.
- GPU recomendadas: AMD MI50 (gfx906) mediante el motor C++ propio; Tenstorrent Blackhole P150A (2 tarjetas para las cifras reportadas); TPU Trillium v6e-1.
- GPU consumer: no disponible en la información proporcionada; el formato WHT128-HLUT4 no es compatible con llama.cpp ni Ollama estándar, por lo que no se puede confirmar su ejecución en RTX 4090 o similares.
- Opciones de despliegue: transformers (library_name declarado), motor C++17/C++20 bespokeontology/medgemma-mi50-p150a, motor bespokeontology/medgemma-tpu. No se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput: 442.58 tok/s prefill y 37.94 tok/s decode en 2× Blackhole P150A; 109.57 tok/s en TPU v6e-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MedGemma-2-E4B-IT-WHT128-HLUT4 (este) | 4.57B safetensors / 8B declarados | no disponible | health-ai-developer-foundations | safetensors (WHT128-HLUT4) | Cuantización comunitaria a 4.125 bpw, motores C++ propios |
| google/medgemma-2-e4b-it (base) | no disponible | no disponible | health-ai-developer-foundations | safetensors BF16 | Modelo original de Google, sin cuantizar |
| MedGemma 1 4B IT | no disponible | no disponible | health-ai-developer-foundations | safetensors | Generación anterior de la familia, referencia habitual en tareas médicas |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia health-ai-developer-foundations impone restricciones de uso (términos de Google Health AI Developer Foundations); no es una licencia open source permisiva y requiere revisión legal antes de uso comercial.
- La cuantización a 4.125 bpw degrada la fidelidad: cos=0.972172 y top-1 de 44/64 frente a BF16, lo que puede ser insuficiente para tareas clínicas de alta precisión.
- El modelo está orientado a investigación y no debe usarse como dispositivo médico ni para diagnóstico sin validación clínica independiente.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización en tareas de razonamiento médico.
- Los metadatos del repo son sospechosos: fecha de creación 2026-12-04 (futura), pipeline any-to-any cuando el base es image-text-to-text, y recuento de parámetros inconsistente entre safetensors (4.57B) e index.json (7.99B).
- El formato WHT128-HLUT4 no es estándar y requiere motores propios; no es directamente cargable en llama.cpp, Ollama, vLLM ni TGI sin conversión.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento del modelo base.
- Idiomas soportados no disponibles; se desconoce el comportamiento fuera del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/MedGemma-2-E4B-IT-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/medgemma-2-e4b-it
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Motor MI50/P150A: https://github.com/bespokeontology/medgemma-mi50-p150a
- Motor TPU: https://github.com/bespokeontology/medgemma-tpu
