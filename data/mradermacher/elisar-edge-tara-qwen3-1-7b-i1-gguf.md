# mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-i1-GGUF

## Resumen

ELISAR-Edge-TARA-Qwen3-1.7B-i1-GGUF es una cuantización en formato GGUF realizada por mradermacher sobre el modelo ajustado sallani/ELISAR-Edge-TARA-Qwen3-1.7B, que a su vez parte de la familia Qwen3 de 1.700 millones de parámetros. El modelo está especializado en ciberseguridad aplicada a sistemas embebidos y automoción, concretamente en análisis de riesgos y amenazas (TARA, Threat Analysis and Risk Assessment) conforme a la norma ISO 21434, además de cubrir dominios IoT e ICS (sistemas de control industrial). La model card lo etiqueta como "uncensored" y "abliterated", lo que indica que se ha eliminado total o parcialmente la alineación de rechazo del modelo base.

El repositorio es una recopilación de cuantizaciones de tipo imatrix (i1) generadas con llama.cpp, con un rango que va desde IQ1_S (0,6 GB) hasta Q6_K (1,5 GB), pensadas para ejecución local en hardware modesto. El modelo base tiene 1.720.574.976 parámetros según los pesos en safetensors, licencia Apache 2.0 y está orientado a conversación y generación de texto en inglés y francés.

La relevancia actual reside en la combinación de un dominio muy vertical (TARA automotriz bajo ISO 21434) con un tamaño reducido que permite desplegarlo en estaciones de trabajo o incluso en dispositivos edge, algo poco habitual en modelos de ciberseguridad especializados, que suelen requerir infraestructura de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste fino con LoRA sobre el modelo base |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas imatrix) |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen3 con 1.700 millones de parámetros, ajustado mediante LoRA sobre el checkpoint sallani/ELISAR-Edge-TARA-Qwen3-1.7B. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; únicamente indica que el ajuste está orientado a dominios de ciberseguridad (ISO 21434, TARA, threat modeling, risk assessment) y que el resultado se ha sometido a un proceso de abliteration que elimina las capas de rechazo del modelo original.

Las cuantizaciones de este repositorio se han generado con llama.cpp usando calibración imatrix (fichero imatrix.gguf incluido en el repo), lo que mejora la perplejidad respecto a cuantizaciones estáticas equivalentes en tamaño. El repositorio incluye además una versión estática de las mismas cuantizaciones en mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-GGUF. No se documentan innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Razonamiento especializado en ciberseguridad: análisis de amenazas, modelado de riesgos y evaluaciones TARA.
- Aplicación de la norma ISO 21434 al ciclo de vida de ciberseguridad automotriz.
- Conocimiento de dominios IoT e ICS para evaluaciones de superficie de ataque.
- Generación de documentación de threat modeling y risk assessment.
- Modo "uncensored"/"abliterated": no aplica rechazos de seguridad del modelo base, lo que amplía el rango de respuestas técnicas pero elimina salvaguardas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Redacción de evaluaciones TARA en proyectos automotrices: el modelo genera borradores de análisis de amenazas, activos, vectores de ataque y niveles de riesgo conforme a ISO 21434, que el ingeniero revisa y valida antes de incorporarlos al expediente de ciberseguridad del vehículo.
- Asistencia en auditorías de ciberseguridad embebida: dado un conjunto de componentes y interfaces de un ECU, el modelo propone superficies de ataque y mitigaciones, acelerando la fase de identificación de amenazas.
- Documentación de conformidad regulatoria: generación de secciones de ciberseguridad en expedientes técnicos para UN R155/R156, partiendo de descripciones de arquitectura del vehículo.
- Formación interna en ciberseguridad automotriz: el modelo actúa como tutor conversacional para equipos que necesitan familiarizarse con TARA, ISO 21434 y vocabulario de threat modeling, ejecutándose localmente sin enviar datos a la nube.
- Análisis de riesgos en entornos ICS/IoT: evaluación de amenazas en plantas industriales o dispositivos conectados, con el modelo desplegado en una estación de trabajo aislada por requisitos de confidencialidad.
- Prototipado de asistentes de seguridad en el edge: al ocupar entre 0,6 y 1,5 GB en GGUF, puede integrarse en herramientas de escritorio o dispositivos con recursos limitados para consultas de ciberseguridad offline.
- Generación de checklists y plantillas de revisión: el modelo produce listas de verificación de controles de seguridad y plantillas de evaluación adaptadas a un sistema concreto descrito por el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,5 GB según la cuantización elegida (IQ1_S a Q6_K), más el overhead del contexto y de la caché KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF como llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en la práctica, un modelo de 1,7B en Q4_K_M sobre una GPU consumer moderna ofrece decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| ELISAR-Edge-TARA-Qwen3-1.7B (i1-GGUF) | 1,7B | no disponible | Ciberseguridad automotriz/IoT/ICS | Apache 2.0 | GGUF |
| Qwen3-1.7B base | 1,7B | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, ~3B activos) | no disponible | Generalista sin censura | no disponible | GGUF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo frente a alternativas especializadas en ciberseguridad.

## Limitaciones y advertencias

- El proceso de abliteration elimina las salvaguardas del modelo base: puede generar contenido dañino, instrucciones de ataque o material no filtrado, lo que exige supervisión humana y un entorno de uso controlado.
- Riesgo de alucinación relevante en un dominio normativo: las referencias a cláusulas de ISO 21434, UN R155 o controles concretos deben verificarse contra el texto oficial; el modelo puede inventar numeración o requisitos.
- Idiomas limitados a inglés y francés; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia para documentos extensos sin verificarla empíricamente.
- El ajuste LoRA sobre un modelo de 1,7B limita la profundidad del conocimiento especializado frente a modelos mayores; es adecuado para borradores y asistencia, no como autoridad final.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la naturaleza "uncensored" trasladan al desplegador toda la responsabilidad legal y de cumplimiento.
- El repositorio ocupa 21,6 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.
- No se documentan sesgos específicos ni evaluaciones de seguridad del ajuste; se desconoce la calidad del dataset LoRA empleado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-GGUF
- Página de overview del autor: https://hf.tst.eu/model#ELISAR-Edge-TARA-Qwen3-1.7B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Perfil GitHub del autor: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
