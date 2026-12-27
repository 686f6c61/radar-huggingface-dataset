# mradermacher/ferdowsi-2b-v1-i1-GGUF

## Resumen

ferdowsi-2b-v1-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base ClueyLabs/ferdowsi-2b-v1, un modelo bilingüe persa-inglés de aproximadamente 1.942 millones de parámetros (etiquetado como "2B"). El modelo original está orientado a conversación, tool calling y razonamiento con modo thinking, y se distribuye bajo licencia Apache 2.0.

Esta variante concreta emplea cuantización con imatrix (ponderada por importancia), lo que permite reducir el peso de los pesos del modelo hasta ~0,9 GB en configuraciones IQ1/IQ2 y mantener ~1,4 GB en Q4_K_M, facilitando su ejecución en hardware de consumo. El repositorio incluye más de veinte tipos de cuantización (IQ1_S hasta Q6_K), cubriendo desde escenarios de memoria muy limitada hasta calidad casi lossless.

Su relevancia radica en ofrecer un modelo pequeño y bilingüe con capacidades de tool calling y modo thinking, ejecutable localmente con llama.cpp o vLLM, y con soporte de persa (farsi) que escasea en modelos abiertos de este tamaño. La model card indica que el modelo base se etiqueta como "research-preview".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tags del modelo) |
| Parámetros totales | 1.942.653.248 (~1,94B) |
| Parámetros activos | No aplica (no es MoE, no disponible confirmación) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix i1) |
| Idiomas soportados | Persa (fa), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base ClueyLabs/ferdowsi-2b-v1 pertenece a la familia Qwen3.5 según las etiquetas del repositorio, lo que sugiere una arquitectura transformer decoder-only con atención estándar y mecanismos de razonamiento (modo thinking) y tool calling. No se dispone en la información proporcionada de detalles sobre número de capas, dimensión de embeddings, cabezas de atención ni tipo de atención (lineal o completa).

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. La model card únicamente indica que el modelo es bilingüe persa-inglés, está orientado a conversación, tool calling y razonamiento con etiquetas think, y que se publica como "research-preview". La cuantización i1 de mradermacher utiliza pesos ponderados por matriz de importancia (imatrix), lo que mejora la fidelidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto en persa (farsi) e inglés con calidad conversacional.
- Razonamiento con modo thinking (etiquetas think), según los tags del modelo base.
- Tool calling / function calling, útil para integración con agentes.
- Razonamiento multi-paso y soporte para flujos de agente.
- Capacidades bilingües persa-inglés, orientadas a usuarios iraníes y contextos persa-hablantes.
- Etiquetado como "vision model" en la model card (los ficheros mmproj, si existen, residen en el repositorio estático), aunque no se confirma si el modelo base incorpora visión real.
- Compatible con endpoints (tag endpoints_compatible) y con vLLM y transformers.

## Casos de uso

- Atención al cliente en persa: el modelo puede gestionar conversaciones multi-turno en farsi e inglés, adecuado para negocios que atienden a usuarios iraníes y necesitan un modelo local sin depender de APIs externas.
- Asistentes locales con tool calling: integración en agentes que llaman funciones (búsqueda, cálculo, APIs) mediante el soporte de function calling del modelo base, ejecutándose en hardware de consumo.
- Generación de código y asistencia técnica bilingüe: útil en equipos que documentan o programan en inglés pero se comunican en persa, con capacidad de modo thinking para tareas de razonamiento.
- Procesamiento de documentos en farsi: resumen, extracción y clasificación de texto persa en pipelines locales, aprovechando el bajo requisito de memoria (1,3-1,6 GB en Q4/Q5).
- Prototipado de investigación en NLP persa: modelo pequeño y abierto (Apache 2.0) útil para experimentos de fine-tuning y evaluación en tareas persa-inglés.
- Despliegue en entornos con recursos limitados: al caber en cuantizaciones de ~1 GB, puede ejecutarse en portátiles, mini-PCs y dispositivos edge con llama.cpp u Ollama.
- Chatbot embebido en aplicaciones móviles o de escritorio: por su tamaño reducido, es viable integrarlo en aplicaciones locales con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,9-1,0 GB en IQ1/IQ2; ~1,1-1,3 GB en IQ3/Q3; ~1,3-1,4 GB en Q4_K_S/Q4_K_M; ~1,5-1,7 GB en Q5/Q6. Añadir ~0,5-1 GB adicional para contexto y overhead.
- GPU recomendadas: cualquier GPU consumer con ≥2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.) es suficiente en cuantizaciones Q4; para mayor calidad, RTX 3060/4060 con 6-8 GB permiten contexto más largo. En entornos server, A100/H100 son innecesarios pero funcionales.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 4 GB o más usando cuantizaciones Q4. También en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según tags del modelo base), transformers (con safetensors del modelo base), TGI no confirmado.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (~2B), se espera alta velocidad en GPU consumer, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ferdowsi-2b-v1 (este) | ~1,94B | No disponible | fa, en | Apache 2.0 | GGUF (i1 y estático), safetensors base |
| Qwen2.5-1.5B | 1,5B | 32K (según versión) | multilingüe amplio | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-3B | 3B | 32K (según versión) | multilingüe amplio | Apache 2.0 | GGUF, safetensors |
| Gemma 2 2B | 2,6B | 8K | multilingüe | Gemma terms | GGUF, safetensors |

La ventaja diferencial de ferdowsi-2b-v1 es su enfoque específico en persa e inglés, con soporte de tool calling y modo thinking, frente a modelos generalistas como Qwen2.5 o Gemma 2 que cubren más idiomas pero no están optimizados para persa. No se dispone de datos de rendimiento comparativos publicados.

## Limitaciones y advertencias

- Etiquetado como "research-preview": no se garantiza estabilidad ni calidad de producción.
- Riesgo de alucinación inherente a un modelo de ~2B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Cobertura lingüística limitada a persa e inglés; otros idiomas pueden degradarse notablemente.
- Longitud de contexto no documentada; conviene verificar experimentalmente antes de desplegar en producción.
- La model card menciona "vision model" pero no se confirma que el modelo base tenga visión funcional; los mmproj, si existen, están en el repositorio estático.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base es "research-preview" y no se han publicado evaluaciones de sesgos ni de seguridad.
- Las cuantizaciones IQ1/IQ2 son de calidad muy baja (la propia model card advierte "for the desperate"); para producción se recomienda Q4_K_M o superior.
- No hay datos de entrenamiento ni de benchmarks publicados, lo que dificulta evaluar su fiabilidad frente a alternativas.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/ferdowsi-2b-v1-i1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ferdowsi-2b-v1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#ferdowsi-2b-v1-i1-GGUF
- FAQ / solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- README de ejemplo sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
