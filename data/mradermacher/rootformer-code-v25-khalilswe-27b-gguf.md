# mradermacher/rootformer-code-v25-khalilswe-27b-GGUF

## Resumen

Rootformer Code v25 Khalilswe 27B es un modelo de lenguaje especializado en código y tareas de ingeniería de software, desarrollado por el usuario enver y cuantizado en formato GGUF por mradermacher. El modelo base cuenta con 27.320.697.856 parámetros y está orientado a tareas de tipo agente (agentic coding), resolución de issues en repositorios reales (SWE-bench), predicción de código y gramática árabe clásica. Se distribuye bajo licencia Apache 2.0 y soporta inglés y árabe.

La ficha que nos ocupa corresponde a la versión cuantizada publicada por mradermacher, que ofrece un conjunto de cuantizaciones estáticas en formato GGUF (desde Q2_K hasta Q8_0, además de IQ4_XS) para facilitar la inferencia local en hardware de consumo. El repositorio incluye también ficheros mmproj, lo que indica soporte multimodal (proyección de visión) en el modelo base.

La relevancia de este modelo radica en su doble enfoque: por un lado, compite en la categoría de modelos de código de tamaño medio (27B) pensados para agentes autónomos de software; por otro, incorpora capacidades específicas para árabe clásico y gramática árabe, un nicho poco cubierto por los modelos generalistas. Los tags de la model card mencionan linajes Qwen3.5/Qwen3.8 y arquitecturas Rootformer, aunque no se detalla la arquitectura exacta en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags mencionan qwen3_5, qwen3.8 y rootformer) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. Los tags de la model card hacen referencia a "qwen3_5", "qwen3.8" y "rootformer", lo que sugiere un linaje basado en la familia Qwen 3.5/3.8 con modificaciones propias del proyecto Rootformer, pero no se confirma si se trata de un transformer denso, un MoE o una arquitectura híbrida. El número de parámetros totales (27,3B) y la presencia de ficheros mmproj apuntan a un modelo multimodal con torre de visión, aunque no se detalla su composición.

Tampoco se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similar. Los tags indican especialización en SWE-bench, swe-bench-verified, agentic coding, predicción de código (next-codewazn-prediction) y gramática árabe clásica (classical-arabic-grammar, arabic-grammarian-algorithms, qata-al-waswasa), lo que sugiere un ajuste fino orientado a estas tareas, pero sin datos cuantitativos sobre el proceso.

## Capacidades

- Generación de código y resolución de problemas de ingeniería de software, con especial énfasis en tareas de tipo SWE-bench y SWE-bench Verified.
- Razonamiento agéntico multi-paso para navegación de repositorios, edición de ficheros y ejecución de comandos.
- Soporte de tool calling / function calling (tag "agent", "agentic").
- Capacidades multimodales: la presencia de ficheros mmproj indica entrada de imágenes, aunque no se detalla el alcance.
- Procesamiento de inglés y árabe, con especialización declarada en gramática árabe clásica y algoritmos de gramático árabe.
- Predicción de código (next-code prediction) y tareas de completado en entornos de desarrollo.
- Compatibilidad con vLLM y endpoints compatibles (tags "vllm", "endpoints_compatible").
- Modo conversacional (tag "conversational").

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un issue de GitHub junto con el contexto del repositorio y proponer un parche, aprovechando su ajuste específico en SWE-bench y su capacidad agéntica para navegar ficheros y ejecutar pruebas.
- Asistente de código en IDE: integrado mediante tool calling, puede completar código, sugerir refactorizaciones y explicar fragmentos, con soporte para inglés y árabe en comentarios y documentación.
- Agente autónomo de CI/CD: dado su soporte de agentes multi-paso y tool calling, puede encadenar acciones como leer logs de fallo, localizar el test roto y proponer una corrección, integrándose en pipelines de integración continua.
- Procesamiento de documentación técnica en árabe: su especialización en gramática árabe clásica y algoritmos gramaticales permite tareas de análisis morfológico, corrección y generación de texto técnico en árabe.
- Análisis multimodal de diagramas y capturas: gracias a los ficheros mmproj, puede interpretar imágenes (por ejemplo, diagramas de arquitectura o capturas de errores) y generar código o explicaciones a partir de ellas.
- Generación de tests y documentación: puede producir pruebas unitarias y docstrings a partir de código existente, útil en tareas de mantenimiento de bases de código grandes.
- Educación y tutoría en programación: con modo conversacional y soporte bilingüe, puede explicar conceptos de ingeniería de software y gramática árabe a estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño de fichero GGUF): Q2_K ~11,4 GB; Q3_K_S ~12,4 GB; Q3_K_M ~13,8 GB; Q3_K_L ~15,1 GB; IQ4_XS ~15,8 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,1 GB; Q5_K_S ~19,1 GB; Q5_K_M ~19,8 GB; Q6_K ~22,6 GB; Q8_0 ~29,2 GB. Añadir ~0,7-1,0 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: para Q4_K_M (~17 GB) se necesita una GPU con al menos 20-24 GB de VRAM, como RTX 3090, RTX 4090, A10G o L4 (esta última insuficiente para Q4_K_M, válida para Q2_K/Q3_K_S). Para Q8_0 (~29 GB) se recomienda A100 40GB, H100 o RTX 6000 Ada.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_S o Q4_K_M; en GPUs de 12-16 GB solo con Q2_K o Q3_K_S, con pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base en safetensors; los GGUF requieren llama.cpp o servidores compatibles), TGI si se convierte el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rootformer Code v25 Khalilswe 27B (esta ficha) | 27,3B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en código, SWE-bench y árabe clásico |
| Qwen2.5-Coder-32B | 32B | 128K (según model card pública) | Apache 2.0 | safetensors, GGUF | Referencia en código open source; no especializado en árabe clásico |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2,4B activos) | 128K (según model card pública) | DeepSeek License | safetensors, GGUF | MoE eficiente en inferencia; sin enfoque en árabe |
| CodeLlama-34B | 34B | 16K (según model card pública) | Llama 2 License | safetensors, GGUF | Licencia más restrictiva; sin capacidades agénticas modernas |

Nota: los datos de los modelos comparativos provienen de conocimiento general y no de la información proporcionada en esta ficha; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos específicos del modelo; al estar entrenado con datos de código y árabe, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación en generación de código y en tareas de gramática árabe, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S) donde la calidad se degrada notablemente.
- La longitud de contexto no está documentada, lo que impide garantizar el manejo de repositorios grandes o conversaciones largas.
- Solo se declaran inglés y árabe como idiomas soportados; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (enver/rootformer-code-v25-khalilswe-27b) debe verificarse por si impone restricciones adicionales; la información disponible solo confirma Apache 2.0 para esta cuantización.
- Las cuantizaciones estáticas de mradermacher no incluyen versiones ponderadas por imatrix (según la propia model card), lo que puede suponer una ligera pérdida de calidad frente a cuantizaciones imatrix.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento real.
- Los tags mencionan linajes Qwen3.5/Qwen3.8 sin confirmación oficial; la arquitectura exacta y el proceso de entrenamiento no están documentados en la información disponible.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mradermacher/rootformer-code-v25-khalilswe-27b-GGUF
- Modelo base: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- Página de descargas de mradermacher: https://hf.tst.eu/model#rootformer-code-v25-khalilswe-27b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
