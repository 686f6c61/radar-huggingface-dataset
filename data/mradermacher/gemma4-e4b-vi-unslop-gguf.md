# mradermacher/gemma4-e4b-vi-unslop-GGUF

## Resumen

`mradermacher/gemma4-e4b-vi-unslop-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo base `manh231/gemma4-e4b-vi-unslop`, un fine-tuning de la familia Gemma 2 (etiqueta `gemma2` en la model card) orientado a conversación y con el sufijo `vi-unslop`, que sugiere un ajuste para reducir respuestas excesivamente complacientes o "slop". El modelo base cuenta con 7.518.069.290 parámetros (aproximadamente 7,5 mil millones), lo que lo sitúa en la categoría de modelos de 7-8B ejecutables en GPU de consumo.

El valor principal de este repositorio es práctico: ofrece el modelo en formatos GGUF listos para usar con llama.cpp, Ollama o servidores compatibles con GGUF, con cuantizaciones desde Q2_K (4,5 GB) hasta f16 (15,1 GB), lo que permite desplegarlo en hardware muy diverso. Está publicado bajo licencia Apache 2.0 y el repositorio acumula más de 3000 descargas, lo que indica cierto uso en la comunidad.

La información disponible sobre el entrenamiento, el contexto y las capacidades específicas del modelo base es limitada: la model card del repositorio de cuantización no detalla estos aspectos y el modelo base no aporta datos adicionales en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 2, según etiqueta `gemma2` de la model card) |
| Parametros totales | 7.518.069.290 (aproximadamente 7,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (`en` en la model card); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 2, según la etiqueta `gemma2` incluida en la model card del repositorio de cuantización. Se trata de un transformer decoder-only de aproximadamente 7,5 mil millones de parámetros. El sufijo `vi-unslop` del nombre del modelo base sugiere un ajuste fino destinado a mitigar respuestas genéricas o complacientes, aunque no se proporcionan detalles sobre el dataset, el método de ajuste (SFT, DPO, RLHF) ni el número de tokens de entrenamiento.

El repositorio en sí no entrena ningún modelo: mradermacher aplica cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre los pesos del modelo base. La model card menciona que existen cuantizaciones ponderadas/imatrix en un repositorio hermano (`mradermacher/gemma4-e4b-vi-unslop-i1-GGUF`), que suelen ofrecer mejor calidad por bit que las cuantizaciones estáticas equivalentes. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational` y `text-generation-inference`, orientado a diálogo multi-turno.
- Razonamiento y conocimiento general: capacidades heredadas de la familia Gemma 2, aunque no se documentan métricas específicas para este fine-tuning.
- Generación de código y matemáticas: no disponible (no se documenta explícitamente).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card (`language: en`); no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la model card no menciona ninguna.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante infraestructura compatible con Hugging Face Endpoints.

## Casos de uso

- Chat conversacional local en GPU de consumo: con cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (5,9 GB) el modelo cabe en tarjetas de 8-12 GB de VRAM y puede servir como asistente conversacional en inglés mediante llama.cpp u Ollama.
- Prototipado de aplicaciones de diálogo: el formato GGUF permite integrar el modelo en aplicaciones de escritorio o servidores ligeros sin necesidad de infraestructura de GPU de datacenter, útil para validar flujos conversacionales antes de escalar a modelos mayores.
- Evaluación de fine-tunings comunitarios: investigadores interesados en el efecto del ajuste "unslop" pueden comparar las respuestas de este modelo frente al Gemma 2 base usando las mismas cuantizaciones, gracias a la disponibilidad de múltiples niveles de precisión.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (4,5 GB) y Q3_K_S (4,8 GB) permiten ejecutar el modelo en equipos con 6-8 GB de VRAM o incluso en CPU con llama.cpp, a costa de pérdida de calidad.
- Generación de texto en pipelines de procesamiento por lotes: con Q8_0 (8,1 GB) o f16 (15,1 GB) en GPU dedicada se puede usar para tareas de generación masiva en inglés donde la calidad prima sobre el coste.
- Servicio compatible con TGI/endpoints: la etiqueta `endpoints_compatible` facilita desplegarlo en infraestructuras que aceptan modelos GGUF o transformers para servir una API de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,5 GB; Q3_K_S ~4,8 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,9 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB. Añadir margen para la caché KV según la longitud de contexto, que no está documentada.
- GPU recomendadas: para f16, una GPU de 24 GB (RTX 3090/4090, A10, L4) o superior; para Q8_0, GPU de 12-16 GB; para Q4_K_M, GPU de 8 GB (RTX 3060 Ti, RTX 4060) es suficiente en la mayoría de casos.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4-Q6 en tarjetas de 8-12 GB; las cuantizaciones Q2-Q3 pueden ejecutarse incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; el modelo base también puede servirse con transformers/TGI (etiqueta `text-generation-inference`). vLLM no está confirmado para GGUF en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma4-e4b-vi-unslop-GGUF | ~7,5B | no disponible | Apache 2.0 | GGUF | Fine-tuning "unslop" de Gemma 2; solo inglés declarado |
| Gemma 2 9B (Google) | ~9B | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF (comunidad) | Modelo base oficial de la familia; mayor tamaño |
| Llama 3.1 8B | ~8B | 128K (según documentación pública de Meta) | Llama 3.1 Community License | safetensors, GGUF | Alternativa popular de tamaño similar, multilingüe |
| Mistral 7B v0.3 | ~7,3B | 32K (según documentación pública de Mistral) | Apache 2.0 | safetensors, GGUF | Alternativa Apache 2.0 de tamaño comparable |

La comparación es aproximada: no hay datos de benchmarks para este fine-tuning concreto, y las cifras de contexto de los modelos alternativos provienen de documentación pública general, no de la información proporcionada en esta búsqueda.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo para este fine-tuning.
- Riesgo de alucinación: no cuantificado; como modelo de ~7,5B sin benchmarks publicados, cabe esperar alucinaciones en tareas factuales, especialmente en cuantizaciones agresivas (Q2_K, Q3_K).
- Pérdida de calidad por cuantización: las cuantizaciones Q2_K y Q3_K_S sacrifican calidad de forma notable; la propia model card advierte que Q3_K_M es de "lower quality" y recomienda Q4_K_S/Q4_K_M como equilibrio rápido/calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original de Gemma 2, ya que los términos de Google para Gemma pueden imponer condiciones adicionales que este repositorio no refleja.
- Contexto y capacidades no documentadas: se desconoce la longitud de contexto soportada, el soporte de tool calling y el comportamiento en modo agente; no debe asumirse ninguno de estos sin pruebas.
- Origen comunitario: el fine-tuning `manh231/gemma4-e4b-vi-unslop` es de un autor individual sin documentación de entrenamiento; la reproducibilidad y la calidad del ajuste no están verificadas.
- Repositorio de 75,2 GB: incluye todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-GGUF
- Modelo base: https://huggingface.co/manh231/gemma4-e4b-vi-unslop
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma4-e4b-vi-unslop-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador: https://www.nethype.de/
