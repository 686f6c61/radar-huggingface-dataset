# mradermacher/vox-mens-qwen3.5-4b-GGUF

## Resumen

vox-mens-qwen3.5-4b-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo base vox-foundation/vox-mens-qwen3.5-4b, publicada por mradermacher. El modelo original lo desarrolla vox-foundation y se construye sobre la familia Qwen 3.5, incorporando innovaciones arquitectónicas como gated delta networks (una variante de atención lineal con compuertas) y un ajuste fino mediante QLoRA y RS-LoRA. Con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), está pensado para generación de texto, código y conversación.

La relevancia de esta ficha radica en que el repositorio de cuantizaciones permite ejecutar un modelo de 4B en hardware de consumo mediante llama.cpp y formatos GGUF, con opciones desde 2,0 GB (Q2_K) hasta 8,5 GB (f16). El modelo base está etiquetado como "gate-passed" y entrenado sobre el dataset vox-mens-data-vox-lang, con evaluación en vox-mens-eval-vox-lang-bench, lo que sugiere un pipeline de validación específico para su dominio.

La licencia Apache 2.0 facilita el uso comercial, aunque la información pública disponible sobre el modelo base es limitada: no se detallan la longitud de contexto, los idiomas soportados ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen 3.5 con gated delta networks (atención lineal con compuertas) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) según la model card; no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer derivada de Qwen 3.5, con la particularidad de incorporar gated delta networks, un mecanismo de atención lineal con compuertas que busca reducir el coste computacional en secuencias largas frente a la atención cuadrática tradicional. El ajuste fino se realizó con QLoRA (cuantización de bajo rango) y RS-LoRA, técnicas de adaptación eficiente en parámetros. Las etiquetas mencionan también "candle", lo que podría indicar compatibilidad o uso del framework Candle de Hugging Face para inferencia en Rust.

Los datos de entrenamiento provienen del dataset vox-foundation/vox-mens-data-vox-lang, y la evaluación se realizó sobre vox-foundation/vox-mens-eval-vox-lang-bench. La model card indica el estado "gate-passed", lo que sugiere que el modelo superó un umbral de calidad definido por el equipo. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación de decodificación especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Generación de código, según la etiqueta "code" del repositorio.
- Razonamiento y respuesta a instrucciones (el modelo base es de tipo instruct/chat, aunque no se explicita).
- Compatibilidad con text-generation-inference (TGI) y vLLM, según las etiquetas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés; no se confirman otros idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en inglés: el modelo puede gestionar diálogos multi-turno en aplicaciones de chat, aprovechando su ajuste conversacional y su tamaño compacto para despliegue en servidores modestos.
- Generación de código en entornos de desarrollo: con la etiqueta "code" y compatibilidad con vLLM/TGI, puede integrarse en asistentes de programación o pipelines de revisión de código, aunque se recomienda validar su calidad real en tareas específicas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (2,8 GB) permiten ejecutar el modelo en GPUs de gama media o incluso en CPU con llama.cpp, ideal para prototipos y demos locales.
- Procesamiento por lotes de texto: mediante vLLM o TGI se puede servir el modelo para tareas de clasificación, resumen o extracción de información en inglés, con throughput razonable para un 4B.
- Educación e investigación: al ser Apache 2.0 y de tamaño reducido, es adecuado para experimentos de ajuste fino, evaluación de arquitecturas con gated delta networks o comparación de cuantizaciones.
- Integración en aplicaciones edge: el formato GGUF y los cuantizados de 2-3 GB permiten ejecutar el modelo en dispositivos con recursos limitados, como mini-PCs o portátiles sin GPU dedicada, para tareas de generación de texto offline.
- Evaluación de calidad de cuantizaciones: el repositorio ofrece 12 variantes, útil para estudiar el impacto de la cuantización en un modelo de 4B con arquitectura híbrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,0 GB (Q2_K) y 8,5 GB (f16); para Q4_K_M se requieren aproximadamente 2,8 GB de pesos más overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en modelos como RTX 3050 (4 GB) con Q4_K_S, o RTX 4060 Ti (8 GB) con Q8_0/f16.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), vLLM y TGI (para el modelo base en safetensors), así como Candle según las etiquetas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vox-mens-qwen3.5-4b | ~4,2B | No disponible | Apache 2.0 | GGUF (este repo) y safetensors (base) |
| Qwen2.5-3B / Qwen3-4B | ~3-4B | 32K-128K (según versión) | Apache 2.0 | Safetensors, GGUF, múltiples quants |
| Llama 3.2 3B | ~3,2B | 128K | Llama 3.2 Community License | Safetensors, GGUF |
| Phi-3.5-mini | ~3,8B | 128K | MIT | Safetensors, GGUF |

La comparación con Qwen, Llama y Phi es orientativa: no se dispone de datos de rendimiento del modelo vox-mens para establecer una comparación cuantitativa. La principal diferencia es la inclusión de gated delta networks, que podría ofrecer ventajas en eficiencia para contextos largos, pero no hay benchmarks públicos que lo confirmen.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse sobre un dataset no detallado, puede heredar sesgos de los datos de origen.
- Riesgo de alucinación: inherente a los modelos generativos de 4B; no se ha evaluado su tasa de alucinación en la información disponible.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica la longitud de contexto, lo que impide garantizar un rendimiento adecuado en documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y de los datasets empleados.
- Caveats para producción: la información sobre el modelo base es escasa (sin benchmarks, sin detalles de entrenamiento); se recomienda realizar evaluaciones propias antes de desplegarlo en entornos críticos. Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia.
- El repositorio de cuantizaciones no incluye quants ponderados/imatrix, lo que puede afectar la calidad en comparación con otras distribuciones.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/vox-mens-qwen3.5-4b-GGUF
- Modelo base: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-4b
- Página de descargas del autor: https://hf.tst.eu/model#vox-mens-qwen3.5-4b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
