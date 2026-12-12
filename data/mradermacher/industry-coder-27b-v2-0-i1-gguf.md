# mradermacher/Industry-Coder-27B-v2.0-i1-GGUF

## Resumen

Industry-Coder-27B-v2.0 es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por kataguru y especializado en ingeniería de software industrial. El modelo base ha sido cuantizado por mradermacher en formato GGUF con cuantización de tipo imatrix (i1), lo que facilita su despliegue en hardware de consumo y en entornos de producción con recursos limitados.

El modelo está orientado a tareas de programación en entornos industriales: automatización de PLC, control numérico por computadora (CNC), el estándar IEC 61131-3, TwinCAT y Siemens SCL, además de ciberseguridad y codificación agéntica. Incorpora capacidades multimodales (visión) y etiquetas think para razonamiento explícito, según los tags de la model card.

La relevancia de esta ficha radica en que se trata de una cuantización GGUF de un modelo especializado en un nicho poco cubierto por los modelos generalistas: el código de automatización industrial. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y los cuantizados i1 ofrecen un equilibrio entre tamaño y calidad para despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basado en la familia Qwen, según tags qwen3.8 y qwen3_5); multimodal con visión; soporte de MTP (multi-token prediction) |
| Parámetros totales | 27.320.697.856 (aproximadamente 27,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); también existen cuantizados estáticos en el repo hermano |
| Idiomas soportados | finlandés (fi), inglés (en), estonio (et), húngaro (hu), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de los tags de la model card, que apuntan a una base de la familia Qwen (qwen3.8, qwen3_5) con soporte multimodal (vision) y MTP (multi-token prediction). El modelo es de tipo transformer denso con aproximadamente 27,3 mil millones de parámetros. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Los tags indican especialización en dominios técnicos concretos: software-engineering, plc, cnc, iec-61131-3, twincat, siemens-scl, cybersecurity y agentic-coding. También aparecen los tags uncensored y anti-sycophancy, que sugieren un ajuste orientado a respuestas directas sin rechazos excesivos y sin adulación al usuario. La cuantización i1 con imatrix (weighted/imatrix quants) es la innovación técnica destacable de esta ficha: utiliza una matriz de importancia para preservar los pesos más relevantes durante la cuantización, lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto y razonamiento técnico en dominios de ingeniería industrial.
- Generación y análisis de código para PLC, CNC, IEC 61131-3, TwinCAT y Siemens SCL.
- Codificación agéntica (agentic-coding) y razonamiento multi-paso.
- Capacidades multimodales de visión (tag vision), orientadas a interpretar diagramas, esquemas o capturas técnicas.
- Modo de razonamiento explícito mediante etiquetas think (tag mtp y referencias a razonamiento).
- Soporte multilingüe en finlandés, inglés, estonio, húngaro y turco.
- Capacidades de ciberseguridad (tag cybersecurity).
- Comportamiento anti-sycophancy y sin censura (tags uncensored, anti-sycophancy).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque el tag agentic-coding sugiere compatibilidad con flujos de agentes.

## Casos de uso

- Automatización de PLC en producción: el modelo puede generar y revisar lógica de control en IEC 61131-3 y Siemens SCL, integrándose en el ciclo de desarrollo de plantas industriales donde estos lenguajes son estándar.
- Programación de máquinas CNC: generación de código de control numérico y revisión de programas existentes, aprovechando el entrenamiento específico en el dominio CNC.
- Auditoría de ciberseguridad en entornos OT: análisis de configuraciones y código de automatización para detectar vulnerabilidades, dado el tag cybersecurity y el enfoque en sistemas industriales.
- Asistente de codificación agéntica: integración en pipelines de CI/CD para revisión automática de código, generación de tests y refactorización multi-paso en repositorios de software industrial.
- Documentación técnica multilingüe: generación de manuales y documentación en finlandés, inglés, estonio, húngaro y turco para equipos distribuidos en Europa del Norte y Central.
- Análisis de diagramas y esquemas técnicos: gracias a la capacidad de visión, el modelo puede interpretar capturas de esquemas eléctricos o diagramas de planta y generar descripciones o código asociado.
- Despliegue local en entornos con requisitos de privacidad: al estar disponible en GGUF con cuantizaciones desde 11 GB, puede ejecutarse en estaciones de trabajo sin conexión a la nube, algo crítico en entornos industriales con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - i1-Q2_K: aproximadamente 11 GB.
  - i1-IQ3_S / i1-Q3_K_M: aproximadamente 12,7-13,6 GB.
  - i1-Q4_K_M: aproximadamente 16,9 GB (recomendado por el autor como "fast, recommended").
  - i1-Q5_K_M: aproximadamente 19,6 GB.
  - i1-Q6_K: aproximadamente 22,5 GB.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente. Para Q6_K se recomienda una GPU de 24 GB o superior. Para despliegue en servidor, A100 (40/80 GB) o H100 permiten cargar el modelo en bf16 o cuantizaciones altas con mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 24 GB o más para cuantizaciones Q4-Q6. Las cuantizaciones Q2-Q3 caben en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. El modelo base soporta vLLM (tag vllm) y transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Industry-Coder-27B-v2.0 (esta ficha) | 27,3 B | no disponible | Código industrial (PLC, CNC, IEC 61131-3) | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-Coder-32B | 32,5 B | 128K (típico en la familia) | Código generalista | Apache 2.0 | GGUF, safetensors |
| DeepSeek-Coder-V2-Lite | 16 B (MoE, 2,4 B activos) | 128K | Código generalista | DeepSeek License | safetensors, GGUF |
| CodeLlama-34B | 34 B | 16K | Código generalista | Llama 2 License | GGUF, safetensors |

La comparativa se basa en categorías generales; no se dispone de datos de benchmarks del modelo de esta ficha para comparar rendimiento numérico con las alternativas. La principal diferencia es la especialización vertical en automatización industrial, que no cubren los modelos generalistas de código.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas estándar (MMLU, HumanEval, GSM8K) es desconocido.
- La longitud de contexto no está especificada en la información disponible; esto es crítico para planificar casos de uso con documentos largos.
- El modelo está especializado en un nicho (código industrial) y su rendimiento en tareas generales puede ser inferior al de modelos generalistas del mismo tamaño.
- Los idiomas soportados son finlandés, inglés, estonio, húngaro y turco; el soporte de castellano no está confirmado y probablemente sea limitado.
- El tag uncensored implica que el modelo puede generar contenido sin los filtros habituales; esto requiere supervisión en producción y políticas de uso adecuadas.
- Riesgo de alucinación en código de PLC y CNC: la generación de lógica de control incorrecta en entornos industriales puede tener consecuencias de seguridad; se requiere revisión humana obligatoria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (kataguru/Industry-Coder-27B-v2.0) debe verificarse por si tuviera condiciones adicionales.
- El repositorio ocupa 218,6 GB, lo que requiere planificación de almacenamiento si se descargan múltiples cuantizaciones.
- La fecha de creación indicada (2026-10-31) es futura respecto a la fecha habitual de consulta; verificar la vigencia de los enlaces.

## Enlaces

- Repositorio Hugging Face (cuantizado i1): https://huggingface.co/mradermacher/Industry-Coder-27B-v2.0-i1-GGUF
- Modelo base: https://huggingface.co/kataguru/Industry-Coder-27B-v2.0
- Cuantizados estáticos: https://huggingface.co/mradermacher/Industry-Coder-27B-v2.0-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Industry-Coder-27B-v2.0-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
