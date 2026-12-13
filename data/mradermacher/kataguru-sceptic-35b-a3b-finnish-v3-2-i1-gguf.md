# mradermacher/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-i1-GGUF

## Resumen

Kataguru-Sceptic-35B-A3B-Finnish-v3.2 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por kataguru, especializado en programación industrial y automatización, con soporte nativo de finlandés e inglés. La versión aquí descrita es una recuantización en formato GGUF realizada por mradermacher, que facilita su despliegue en entornos de inferencia local mediante llama.cpp y herramientas compatibles. El modelo base cuenta con 35.505.251.456 parámetros totales y una arquitectura etiquetada como qwen3_5_moe, lo que sugiere una variante MoE derivada de la familia Qwen.

El interés de este modelo radica en su enfoque vertical: no se trata de un modelo generalista, sino de uno orientado a dominios técnicos concretos como PLC, CNC, G-code, IEC 61131-3, TwinCAT, Beckhoff, Siemens SCL, OPC-UA, EtherCAT, Profinet y seguridad funcional, además de lenguajes de sistemas como Rust, C++ y Python. Incorpora capacidades declaradas de tool calling, function calling, razonamiento agéntico, RAG, traducción, visión multimodal, matemáticas y razonamiento STEM, junto con una orientación "uncensored".

La relevancia actual del modelo reside en la combinación de un contexto industrial muy específico con un tamaño que, gracias a la cuantización GGUF, puede ejecutarse en hardware de consumo. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para integraciones en entornos de ingeniería y automatización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta qwen3_5_moe) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en, fi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE), según la etiqueta qwen3_5_moe de la model card, lo que implica que solo una fracción de los 35.500 millones de parámetros se activa por token, reduciendo el coste computacional en inferencia frente a un modelo denso del mismo tamaño. No se dispone de información detallada sobre el número de expertos, la dimensión de las capas, el número de tokens de entrenamiento ni la composición exacta del dataset.

La model card indica que el modelo ha sido entrenado con orientación a dominios industriales y de programación, e incluye etiquetas que apuntan a un proceso de alineación conversacional y a la incorporación de capacidades multimodales (vision, vision-language). No se especifica si se emplearon técnicas de RLHF, DPO u otras variantes de ajuste por preferencias, ni se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La versión descrita es una recuantización imatrix/weighted realizada por mradermacher a partir del modelo base en bf16.

## Capacidades

- Generación de texto conversacional en inglés y finlandés.
- Programación industrial: PLC, CNC, G-code, IEC 61131-3, Structured Text, TwinCAT, Beckhoff, Siemens SCL.
- Protocolos industriales: OPC-UA, EtherCAT, Profinet.
- Seguridad funcional (functional safety) en contextos de automatización.
- Programación de sistemas en Rust, C++ y Python.
- Tool calling y function calling.
- Razonamiento agéntico y multi-step reasoning.
- RAG (generación aumentada por recuperación).
- Traducción (pipeline declarado: translation).
- Capacidades multimodales y de visión (vision, vision-language).
- Razonamiento STEM y matemáticas.
- Modo "uncensored" según etiquetas del autor.
- Etiquetas think mencionadas en la model card.

## Casos de uso

- Generación de código PLC y Structured Text: el modelo puede producir bloques de código IEC 61131-3 para TwinCAT o Beckhoff a partir de descripciones funcionales, adecuado por su entrenamiento específico en estos lenguajes.
- Programación de CNC y G-code: útil para generar o revisar trayectorias y programas de mecanizado, dado su enfoque en fabricación industrial.
- Asistencia en configuración de protocolos industriales: puede ayudar a redactar configuraciones de OPC-UA, EtherCAT o Profinet y a diagnosticar errores de integración.
- Traducción técnica inglés-finlandés: su pipeline de translation y el soporte de ambos idiomas lo hacen adecuado para documentación técnica y manuales de automatización.
- Agentes de soporte en ingeniería: gracias a tool calling y function calling, puede integrarse en asistentes que consulten documentación, repositorios de código o sistemas de tickets.
- Revisión de código de sistemas en Rust, C++ y Python: puede auditar y sugerir mejoras en código de bajo nivel, apoyándose en sus capacidades de programación de sistemas.
- RAG sobre documentación industrial: puede indexar manuales de PLC, normativas de seguridad funcional y datasheets para responder consultas con contexto recuperado.
- Análisis de documentación técnica multimodal: sus capacidades de visión permiten procesar esquemas, diagramas de cableado o capturas de HMI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: desde ~13,3 GB (i1-Q2_K) hasta ~29,3 GB (i1-Q6_K); las opciones intermedias más recomendadas son i1-Q4_K_M (~21,8 GB) e i1-Q4_K_S (~20,5 GB).
- GPU recomendadas: para cuantizaciones altas (Q5, Q6) se requiere una GPU con 24-32 GB de VRAM, como RTX 3090, RTX 4090 o A100 40 GB; para cuantizaciones bajas (Q2, Q3) basta con 16 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantizaciones hasta Q4_K_M o Q5_K_S; en GPUs de 16 GB con Q2_K o IQ3.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Finnish-v3.2 | 35,5B (MoE) | no disponible | Apache 2.0 | Industrial, fi/en, multimodal |
| Qwen2.5-Coder-32B | 32B (denso) | 128K (típico en la familia) | Apache 2.0 | Código generalista |
| DeepSeek-Coder-V2-Lite | 16B (MoE) | 128K (típico) | DeepSeek License | Código generalista |
| CodeLlama-34B | 34B (denso) | 16K | Llama 2 License | Código generalista |

La comparativa se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa. El principal diferenciador de Kataguru es su especialización en automatización industrial y el soporte de finlandés, frente al enfoque generalista de las alternativas.

## Limitaciones y advertencias

- No se han publicado benchmarks que permitan validar las capacidades declaradas; el rendimiento real en tareas industriales no está cuantificado.
- Riesgo de alucinación en código PLC o G-code: errores en estos dominios pueden tener consecuencias físicas o de seguridad; se requiere revisión humana obligatoria.
- Idiomas limitados a inglés y finlandés; el soporte de castellano no está garantizado.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia sin verificación.
- La etiqueta "uncensored" implica posible ausencia de filtros de seguridad, lo que exige moderación adicional en producción.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial crítico.
- Las capacidades multimodales y de visión están declaradas en las etiquetas, pero no se detalla su alcance ni calidad.
- El tamaño del repo (279,4 GB) refleja el conjunto completo de cuantizaciones; la descarga debe hacerse archivo por archivo.

## Enlaces

- [Hugging Face - mradermacher/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-i1-GGUF](https://huggingface.co/mradermacher/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-i1-GGUF)
- [Modelo base - kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2](https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2)
- [Cuantizaciones estáticas - mradermacher/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-GGUF](https://huggingface.co/mradermacher/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-GGUF)
- [Página de descargas del autor](https://hf.tst.eu/model#Kataguru-Sceptic-35B-A3B-Finnish-v3.2-i1-GGUF)
- [FAQ y peticiones de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Guía de uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Notas sobre tipos de cuantización (Artefact2)](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
