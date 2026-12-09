# nandai-org/Destiny-Qwen4-35B-A3B-GGUF

## Resumen

Destiny Qwen 4 es una distribución en formato GGUF del modelo Qwen3.6-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y cuantizado por nandai-org para su uso en Apple Silicon y en herramientas de inferencia local como llama.cpp, Ollama y LM Studio. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 34.660.610.688 parámetros totales y aproximadamente 3B de parámetros activos por token, lo que permite un equilibrio entre capacidad y velocidad de inferencia en hardware de consumo.

El modelo destaca por su ventana de contexto nativa de 262.144 tokens, extensible hasta 1.048.576 tokens, y por incluir una tabla PLE (Engram) de 20.5B parámetros según la model card del autor. Está orientado a tareas de razonamiento, generación de código, flujos estructurados con JSON y tool calling, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de royalties.

Su relevancia actual radica en la combinación de contexto masivo, arquitectura MoE eficiente y disponibilidad en GGUF para ejecución local en Macs con memoria unificada de 16 GB o superior, con un rendimiento reportado de 25,23 tok/s en un Apple M4 Pro de 24 GB usando la cuantización nativa 1Q del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con tabla PLE Engram de 20.5B parámetros |
| Parámetros totales | 34.660.610.688 (~34.66B) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.048.576 tokens |
| Tipos de cuantización | GGUF en varias cuantizaciones (incluye UD-Q2_K_XL de ~11.45 GiB y la nativa 1Q de ~11.7 GiB); el resto no disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con verificación SHA-256); safetensors disponible en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura Mixture-of-Experts con 34.66B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Incluye una tabla PLE (Engram) de 20.5B parámetros, un mecanismo que la model card describe como parte de la arquitectura y que presumiblemente actúa como memoria o tabla de embeddings extendida. El contexto nativo es de 262.144 tokens y puede extenderse hasta 1.048.576 tokens.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card menciona que el modelo base incluye preentrenamiento multimodal visión-lenguaje en formato Transformers, aunque los artefactos GGUF de este repositorio están empaquetados y verificados únicamente para texto, código, razonamiento cuantitativo y flujos estructurados de herramientas y JSON. La cuantización ha sido calibrada con imatrix dinámica UD por Unsloth AI.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo.
- Razonamiento y resolución de problemas, con soporte de modo de razonamiento (etiquetas think según los tags del modelo).
- Generación de código y refactorización de repositorios largos gracias al contexto de hasta 1M tokens.
- Razonamiento cuantitativo y matemáticas.
- Generación de JSON estructurado y salidas conformes a esquemas.
- Tool calling y function calling para integración en pipelines y agentes.
- Razonamiento multi-paso y flujos de agentes.
- Capacidades multilingües limitadas a inglés y chino.
- Procesamiento de documentos largos (contratos, informes, filings) en local.
- No se garantiza soporte de visión en los artefactos GGUF de este repositorio, aunque el modelo base lo incluya en formato Transformers.

## Casos de uso

- Refactorización de repositorios largos: el modelo puede analizar múltiples archivos y dependencias dentro de una ventana de hasta 1M tokens, lo que permite tareas de reestructuración y depuración multi-archivo sin fragmentar el contexto.
- Generación de código en producción: su soporte de tool calling y salidas JSON estructuradas facilita la integración en pipelines de CI/CD y en asistentes de código que necesitan invocar funciones externas.
- Atención al cliente automatizada: la ventana de contexto de 262K tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de referencia adjunta.
- Análisis de documentos financieros y regulatorios: resumen y extracción de datos de filings SEC EDGAR, comunicados de bancos centrales e informes macro, ejecutado localmente sin coste por token.
- Auditoría SEO y generación de Schema.org: producción de JSON-LD con un único @graph y optimización de archivos llms.txt, aprovechando la generación estructurada fiable.
- Revisión de contratos y comparación de documentos legales: el contexto largo permite cotejar cláusulas entre múltiples documentos y señalar discrepancias, con revisión humana obligatoria.
- Asistente de investigación con verificación de citas: integración con fuentes como arXiv, Crossref u OpenAlex para resumir y contrastar referencias en local.
- Despliegue de IA privada en macOS: ejecución completamente local en Apple Silicon con memoria unificada de 16 GB o más, sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de inferencia en hardware concreto:

| Métrica | Valor |
|---|---|
| Throughput Destiny Native 1Q en Apple M4 Pro (24 GB) | 25,23 tok/s |
| Throughput UD-Q2_K_XL en Apple M4 Pro (24 GB, contexto 8K) | 21,32 tok/s |
| Memoria IOGPU de la cuantización 1Q | ~11,7 GiB |
| Tamaño de UD-Q2_K_XL | 11,45 GiB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~11,5-12 GiB para cuantizaciones de 2 bits (UD-Q2_K_XL, 1Q); el resto de cuantizaciones no está detallado, pero el repositorio ocupa 48,2 GB en total.
- Apple Silicon: soportado en Macs con 16 GB, 24 GB y 32 GB de memoria unificada; validado en Apple M4 Pro de 24 GB.
- GPU dedicadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; al ser GGUF, es compatible con llama.cpp en GPU NVIDIA y AMD.
- Cabe en GPU de consumo: sí, en configuraciones con al menos ~12 GB de VRAM para cuantizaciones de 2 bits; las cuantizaciones mayores requerirán más memoria.
- Opciones de despliegue: Destiny.app (macOS notarizado), llama.cpp, Ollama, LM Studio.
- Latencia y throughput: ~25 tok/s en M4 Pro con la cuantización 1Q y ~21 tok/s con UD-Q2_K_XL a contexto 8K.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Destiny Qwen4-35B-A3B (este) | ~34.66B | ~3B | 262K (hasta 1M) | Apache 2.0 | GGUF |
| Qwen3.6-35B-A3B (base) | ~34.66B | ~3B | 262K (hasta 1M) | Apache 2.0 | Safetensors, Transformers |
| Otras alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de razonamiento abierto y citas.
- La model card advierte de que las salidas en finanzas, legal y medicina son solo informativas y requieren revisión humana; no constituyen asesoramiento.
- Los artefactos GGUF no incluyen capacidades de visión, aunque el modelo base las tenga en formato Transformers.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- La cuantización a 2 bits puede degradar la calidad frente a los pesos originales; se recomienda validar en la tarea concreta.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, conviene verificar los términos del modelo base Qwen3.6-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nandai-org/Destiny-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Sitio del autor: https://nandai.org
- Descarga de Destiny para macOS: https://nandai.org/download
- Space de demostración 1Q vs 2Q: https://huggingface.co/spaces/nandai-org/Destiny-1Q-vs-2Q-Live-Showcase
- Mirror público: https://nandai.org/git/destiny-app
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
