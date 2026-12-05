# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v3

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v3 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Adel9st y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en ciberseguridad ofensiva (red-team, pentesting, auditoría de código) con un enfoque particular en el idioma turco, aunque también declara soporte para inglés. El modelo conserva la arquitectura multimodal image-text-to-text del Qwen3.5 original, lo que le permite procesar tanto texto como imágenes.

Con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones), el modelo se posiciona en la gama media de tamaño, lo que lo hace desplegable en GPUs de consumo con cuantización adecuada. Incorpora capacidades declaradas de razonamiento con etiquetas think, tool calling y generación de código, orientadas a tareas de seguridad ofensiva. El acceso al repositorio está restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de su descarga.

La relevancia de este modelo radica en su especialización vertical: la mayoría de los modelos generalistas no están optimizados para terminología de seguridad ofensiva en turco ni para flujos de trabajo de pentesting. Sin embargo, la ausencia de datos públicos de benchmarks y el carácter restringido del acceso limitan su evaluación objetiva en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (formato publicado en el repo); otras no disponibles |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer multimodal que acepta entradas de imagen y texto (pipeline image-text-to-text). No se dispone de información detallada sobre el proceso de ajuste fino: no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. Los tags del repositorio indican el uso de las etiquetas think para razonamiento y soporte de tool calling, lo que sugiere que el fine-tune preserva o refuerza estas capacidades del modelo base.

La especialización declarada en ciberseguridad ofensiva y en turco implica presumiblemente un dataset de instrucciones y ejemplos orientados a pentesting, auditoría de código y red-team, aunque no se publican detalles sobre su construcción. Tampoco se documentan innovaciones técnicas propias del fine-tune más allá de las heredadas del Qwen3.5 base (como el modo de razonamiento con etiquetas think).

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think).
- Generación y auditoría de código orientada a seguridad ofensiva.
- Soporte de tool calling / function calling.
- Capacidades multimodales image-text-to-text (procesa imágenes junto con texto).
- Especialización en terminología y flujos de ciberseguridad ofensiva (pentesting, red-team).
- Soporte multilingüe limitado a inglés (en) y turco (tr).
- Capacidades de agente y razonamiento multi-paso (declaradas vía tags: reasoning, tool-calling).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue vía Ollama (tag ollama).

## Casos de uso

- Auditoría de código en turco: el modelo puede revisar fragmentos de código y señalar vulnerabilidades comunes (inyección SQL, XSS, desbordamientos) explicando el riesgo en turco, gracias a su especialización en seguridad ofensiva y su soporte del idioma.
- Red-team asistido: generación de hipótesis de ataque y vectores de explotación para ejercicios de penetración controlados, aprovechando su ajuste en terminología ofensiva.
- Formación en ciberseguridad: creación de material didáctico y escenarios de práctica en turco para equipos de seguridad, con explicaciones de técnicas de ataque y defensa.
- Automatización de triaje de vulnerabilidades: integración vía tool calling para consultar bases de datos de CVEs y priorizar hallazgos en un pipeline de seguridad.
- Análisis de capturas de pantalla y diagramas: al ser multimodal, puede interpretar imágenes de interfaces, paneles de configuración o diagramas de red para identificar configuraciones inseguras.
- Asistente de pentesting multi-paso: razonamiento encadenado (etiquetas think) para planificar fases de reconocimiento, explotación y post-explotación en un entorno autorizado.
- Documentación de informes de seguridad: redacción de hallazgos y recomendaciones en turco e inglés para informes de auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 18-19 GB (9,4 mil millones de parámetros × 2 bytes), sin contar overhead de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 6-7 GB.
- GPU recomendadas: A100 (40/80 GB), H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con FP16, y en GPUs de 8-12 GB con cuantización GGUF Q4/Q5.
- Opciones de despliegue: transformers, llama.cpp (formato GGUF publicado), Ollama (tag ollama), vLLM y TGI (compatibilidad con endpoints declarada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v3 | 9,4B | no disponible | Apache 2.0 | Ciberseguridad ofensiva, turco/inglés | Gated en HF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Generalista multimodal | Público en HF |
| Modelos generalistas de ~9B (p. ej. Llama 3.1 8B) | 8B | 128K (Llama 3.1) | Llama license | Generalista | Público en HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en entornos corporativos.
- Sin benchmarks publicados: no hay evidencia objetiva de rendimiento que permita validar las capacidades declaradas.
- Riesgo de alucinación: como todo modelo generativo, puede producir comandos, payloads o CVE inexistentes; en contextos de seguridad esto es especialmente peligroso y requiere validación humana.
- Uso dual: la especialización en seguridad ofensiva implica riesgo de uso malicioso; debe emplearse únicamente en entornos autorizados y con supervisión.
- Cobertura lingüística limitada: solo inglés y turco; el rendimiento en castellano no está garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset de ajuste fino no es público, lo que impide auditar su composición.
- Contexto desconocido: al no publicarse la longitud de contexto, no se puede garantizar el manejo de documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
