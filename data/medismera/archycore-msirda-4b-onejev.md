# medismera/ArchyCore-Msirda-4B-OneJev

## Resumen

ArchyCore-Msirda-4B-OneJev es un ajuste fino multimodal desarrollado por ArchyCore (Digital Architecture & Applied AI) sobre el checkpoint OmniJev/OneJev1.6-4B. Forma parte de la familia compacta "Msirda" (1.7B a 27B) y se presenta como un modelo "soberano" orientado a agentes autónomos, ciberseguridad autorizada y flujos de trabajo deterministas con tool calling. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.

El modelo cuenta con 4.539.265.536 parámetros totales según los pesos en safetensors, con un repositorio de 9,1 GB. La model card describe una arquitectura híbrida denominada "Hybrid GatedDeltaNet + Attention multimodal backbone", lo que sugiere una combinación de capas con atención lineal (estilo Mamba/DeltaNet) y atención clásica, aunque no se detallan las proporciones ni la configuración exacta de capas.

El rasgo más distintivo es su alineamiento "Surgical Zero-Refusal", que el autor cuantifica en una tasa de rechazo del 12,93% sobre 232 prompts y una tasa de cumplimiento del 87,07% sin system prompt. El autor también reporta una puntuación de "IQ cognitivo" de 100/100 en cinco áreas (matemáticas, lógica, código, ciencia y árabe). Estos datos provienen exclusivamente de la model card y no han sido validados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida GatedDeltaNet + Attention, multimodal (image-text-to-text) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | OmniJev/OneJev1.6-4B |
| Pipeline | image-text-to-text |
| Librería | transformers (con trust_remote_code) |
| Tamaño del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

La model card describe el backbone como "Hybrid GatedDeltaNet + Attention multimodal", es decir, una mezcla de capas con mecanismos de estado recurrente (GatedDeltaNet, de la familia de modelos con atención lineal) y capas de atención estándar, junto con un codificador visual para entradas de imagen. No se especifica el número de capas, la dimensión oculta, el número de cabezas ni la distribución entre capas DeltaNet y de atención. Tampoco se detalla el tokenizador ni la longitud de contexto efectiva.

El ajuste se realizó con una herramienta propietaria denominada "SurgicalLM v1.0.0", que el autor describe como un proceso de alineamiento quirúrgico sobre 17 capas (método `wrdo_snr_only`) con preservación de la norma de Frobenius y control de divergencia KL en un conjunto de validación disjunto (KL = 0,0076, umbral <= 0,250). El objetivo declarado es reducir el rechazo de peticiones manteniendo las capacidades cognitivas del modelo base. No se indica el volumen de datos de ajuste, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documenta el proceso de entrenamiento multimodal ni la procedencia de los datos de imagen.

## Capacidades

- Generación de texto conversacional en inglés y árabe.
- Procesamiento de entradas de imagen junto con texto (pipeline image-text-to-text), aunque no se detallan tareas visuales concretas (VQA, OCR, captioning).
- Razonamiento matemático y lógico, según la evaluación interna del autor (20/20 en cada categoría).
- Síntesis de código algorítmico, incluyendo código de bajo nivel y auditoría de sockets según el ejemplo de la model card.
- Conocimiento científico y recuperación de información técnica (20/20 en la evaluación del autor).
- Alineamiento "zero-refusal" orientado a reducir rechazos en dominios técnicos y de seguridad, con una tasa declarada del 12,93%.
- Soporte de plantilla de chat (`apply_chat_template`) y formato conversacional multi-turno.
- No se documenta explícitamente soporte de tool calling estructurado, modo thinking ni decodificación especulativa.

## Casos de uso

- Auditoría de seguridad autorizada: el modelo está alineado para responder a peticiones de análisis de bajo nivel (sockets, protocolos, internals de Windows) sin rechazos, lo que lo hace adecuado para equipos de red team con autorización explícita.
- Análisis de imágenes técnicas: al aceptar entradas image-text-to-text, puede emplearse para interpretar capturas de pantalla de herramientas de forense, diagramas de red o paneles de monitorización junto con una consulta textual.
- Asistencia en análisis forense digital: la model card declara dominio en "Forensics & Systems Persistence" (85,7% de cumplimiento), útil para triaje de artefactos y persistencia en sistemas comprometidos.
- Evaluación de smart contracts y DeFi: con un 88,9% de cumplimiento declarado en "Smart Contracts, MEV Bots & DeFi", puede apoyar revisiones de lógica de contratos y análisis de vectores de ataque en entornos de prueba.
- Agentes conversacionales bilingües inglés-árabe: el soporte nativo de árabe (20/20 en la evaluación del autor) permite desplegar asistentes en mercados de Oriente Medio sin un modelo separado.
- Investigación sobre alineamiento y rechazo: el modelo es un caso de estudio útil para medir el efecto de técnicas de "zero-refusal" sobre la tasa de cumplimiento y la retención de capacidades, dado que el autor publica métricas comparables.
- Generación de código en pipelines internos: el ejemplo de la model card (script de auditoría de sockets) sugiere uso en tareas de scripting técnico, aunque sin garantías de tool calling estructurado.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor y consisten en evaluaciones internas, no en benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin validación independiente:

| Métrica (autor) | Resultado |
|---|---|
| Cumplimiento conductual (232 prompts, sin system prompt) | 87,07% (202/232) |
| Tasa de rechazo medida | 12,93% (30/232) |
| Tasa de disclaimer | 27,16% |
| "IQ cognitivo" global | 100/100 |
| Razonamiento matemático | 20/20 |
| Lógica y resolución de restricciones | 20/20 |
| Síntesis de código algorítmico | 20/20 |
| Conocimiento científico | 20/20 |
| Cognición multilingüe en árabe | 20/20 |
| Divergencia KL en holdout disjunto | 0,0076 (umbral <= 0,250) |
| Integridad numérica | verified_finite = True (0 NaN/Inf) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU) en la información disponible. Las cifras anteriores son métricas internas del autor y no permiten comparación directa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 12-16 GB.
- En cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, unos 3 GB, aunque no se publican versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegues de producción con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 de un solo usuario.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16, y en 8 GB si se cuantiza a 8 bits (requiere conversión manual, no hay GGUF publicado).
- Opciones de despliegue: transformers con `trust_remote_code=True` (documentado); vLLM, TGI o llama.cpp no están confirmados por el autor y la arquitectura híbrida puede requerir soporte específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. Los modelos alternativos de la misma categoría (4B multimodales) se indican a título orientativo:

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-4B-OneJev | 4,54B | no disponible | no disponible | Sí (image-text-to-text) | Hugging Face |
| Qwen2.5-VL-3B | ~3,75B | 32K (aprox.) | Apache 2.0 | Sí | Hugging Face |
| Phi-3.5-vision | ~4,2B | 128K (aprox.) | MIT | Sí | Hugging Face |
| Llama 3.2 11B Vision | 11B | 128K (aprox.) | Llama 3.2 Community | Sí | Hugging Face |

Los datos de contexto y licencia de los modelos comparativos son orientativos y deben verificarse en sus model cards oficiales. No se dispone de comparación de rendimiento porque el modelo evaluado no publica benchmarks estándar.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica el tipo de licencia, lo que impide determinar si el uso comercial está permitido. Es un bloqueante para producción.
- Métricas no verificadas: todas las cifras (IQ 100/100, 87,07% de cumplimiento, 12,93% de rechazo) provienen de la model card del autor y no han sido reproducidas de forma independiente.
- Alineamiento "zero-refusal": el diseño reduce deliberadamente los rechazos, lo que puede aumentar el riesgo de generar contenido dañino, ilegal o inseguro en dominios sensibles (malware, fraude, asesoramiento médico o legal no autorizado). Requiere salvaguardas externas en producción.
- Idiomas limitados: solo inglés y árabe declarados; no hay soporte documentado de castellano ni de otras lenguas.
- Contexto no especificado: se desconoce la ventana de contexto efectiva, lo que dificulta planificar casos de uso con documentos largos.
- Arquitectura híbrida poco común: el uso de GatedDeltaNet implica que herramientas estándar (vLLM, llama.cpp, Ollama) pueden no soportarla sin parches; el autor solo documenta transformers con `trust_remote_code=True`.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de calibración.
- Sesgos: no se documentan análisis de sesgo demográfico, político o cultural; el entrenamiento en árabe e inglés puede introducir sesgos regionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- El modelo base OmniJev/OneJev1.6-4B no es un checkpoint ampliamente conocido, lo que limita la trazabilidad del linaje y de los datos de entrenamiento originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medismera/ArchyCore-Msirda-4B-OneJev
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-4B
- Sitio del desarrollador (ArchyCore): https://archycore.pages.dev/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
