# dframes44/Arsenal-core-12B

## Resumen

Arsenal-core-12B es un modelo de lenguaje de 12.247.782.400 parámetros (12,2B) publicado por dframes44 bajo la marca Ghost Labs. Se presenta como un modelo "daily-driver" de ciberseguridad de pila completa, orientado a estaciones de trabajo con 16 GB de RAM y despliegues locales en Ollama o LM Studio. La model card lo describe como un modelo "abliterated", es decir, con los vectores de rechazo ortogonalizados para reducir las negativas en análisis técnico de seguridad.

El modelo se distribuye con pesos completos en BF16 (safetensors) y una cuantización GGUF Q4_K_M de aproximadamente 7,5 GB, lo que permite ejecución en hardware de consumo. La model card menciona un entrenamiento equilibrado en cinco pilares: detección Blue Team/SOC, auditoría de Cloud e IAM, revisión de código AppSec, ingeniería inversa y seguridad ofensiva. La arquitectura se etiqueta como Mistral en los tags del repositorio, con licencia Apache 2.0 y pipeline de text-generation.

La información publicada es escasa: no se detallan la longitud de contexto, los idiomas soportados, el volumen de tokens de entrenamiento ni resultados de benchmarks. El repositorio tiene 433 descargas y ningún "like" en el momento de la consulta, y fue creado el 2 de diciembre de 2026. Es relevante para quienes buscan un modelo local sin restricciones de rechazo para tareas de seguridad, pero debe evaluarse con cautela por la falta de documentación técnica verificable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como Mistral en los tags del repo) |
| Parámetros totales | 12.247.782.400 (12,2B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors) y GGUF Q4_K_M (~7,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un transformer de 12,2B parámetros con pesos en BF16 y una variante GGUF Q4_K_M. Los tags del repositorio lo asocian a la familia Mistral, aunque no se especifica la variante exacta ni la configuración de capas, cabezas de atención o dimensión oculta. Tampoco se documenta la longitud de contexto nativa ni si emplea alguna técnica de atención lineal o decodificación especulativa.

El aspecto técnico más destacado que menciona la model card es la "abliteración" de los vectores de rechazo mediante ortogonalización de direcciones de refusal, lo que elimina o atenúa las negativas del modelo ante solicitudes técnicas de seguridad. El entrenamiento se describe como equilibrado en cinco pilares (Blue Team/SOC, Cloud e IAM, AppSec, ingeniería inversa y seguridad ofensiva), pero no se aportan datos sobre número de tokens, composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. No se dispone de información sobre la innovación técnica del pipeline de entrenamiento.

## Capacidades

- Generación de texto conversacional orientada a dominios técnicos de ciberseguridad.
- Análisis de detección Blue Team y operaciones de SOC.
- Auditoría de configuraciones Cloud e Identity and Access Management (IAM).
- Revisión de código con enfoque AppSec.
- Ingeniería inversa y análisis de binarios o artefactos.
- Seguridad ofensiva: el modelo está "abliterated", por lo que reduce las negativas ante solicitudes de análisis técnico ofensivo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Triaje de alertas en un SOC: el modelo puede redactar resúmenes y recomendaciones de respuesta ante alertas de detección, integrándose en flujos de análisis donde el operador necesita contexto técnico sin fricción de rechazo.
- Auditoría de políticas IAM en cloud: se le pueden pasar definiciones de roles y políticas para que identifique permisos excesivos o configuraciones de riesgo en entornos AWS, GCP o Azure.
- Revisión de código en pipelines de CI/CD: dado su enfoque AppSec, puede analizar diffs y señalar patrones vulnerables (inyección, deserialización insegura, gestión de secretos) antes del merge.
- Análisis de malware y ingeniería inversa asistida: útil para describir comportamiento de muestras, interpretar cadenas y resumir hallazgos de desensamblado en un entorno local aislado.
- Formación y laboratorios de seguridad ofensiva: al estar abliterated, permite explicar técnicas de explotación y post-explotación en entornos de práctica controlados.
- Asistente local en estación de trabajo de 16 GB: con la cuantización Q4_K_M (~7,5 GB) puede ejecutarse en Ollama o LM Studio en portátiles, manteniendo los datos sensibles en local sin enviarlos a la nube.
- Documentación de runbooks y procedimientos: generación y resumen de procedimientos operativos de seguridad a partir de notas técnicas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24-26 GB en BF16 (pesos de 12,2B más overhead de KV cache); aproximadamente 8-9 GB con la cuantización Q4_K_M (~7,5 GB de pesos).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX A6000 para BF16; RTX 4090 (24 GB) para BF16 ajustado o Q8; RTX 3090/4080 para Q4_K_M.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) y en estaciones con 16 GB de RAM mediante CPU o descarga parcial.
- Opciones de despliegue: transformers, llama.cpp, Ollama, LM Studio, text-generation-inference (TGI) y endpoints compatibles según los tags del repo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arsenal-core-12B | 12,2B | no disponible | Ciberseguridad, abliterated | Apache 2.0 | Hugging Face, GGUF |
| Mistral Nemo Instruct | 12B | 128K | Generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct | 14B | 32K | Generalista multilingüe | Apache 2.0 | Hugging Face |
| WhiteRabbitNeo 13B | 13B | no disponible | Ciberseguridad ofensiva/defensiva | no verificada | Hugging Face |

La comparativa se basa en categorías públicas de modelos; no se dispone de datos de rendimiento comparables para Arsenal-core-12B, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de alucinación; al ser un modelo ajustado para seguridad, puede generar detalles técnicos plausibles pero incorrectos en exploits o configuraciones.
- La abliteración reduce los rechazos, lo que implica un mayor riesgo de generar contenido ofensivo o dañino; debe desplegarse con salvaguardas externas en producción.
- No se especifica la longitud de contexto ni los idiomas soportados; el rendimiento fuera del inglés es incierto.
- No hay benchmarks publicados que respalden las capacidades declaradas en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la falta de documentación dificulta la auditoría para entornos regulados.
- El repositorio tiene muy poca tracción (433 descargas, 0 likes) y fue creado recientemente, por lo que la comunidad y el mantenimiento son limitados.
- El tag "abliterated" y el enfoque ofensivo pueden incumplir políticas de uso aceptable en plataformas de inferencia gestionada; conviene revisar los términos de cada proveedor.

## Enlaces

- Hugging Face: https://huggingface.co/dframes44/Arsenal-core-12B
- Repositorio de pesos: https://huggingface.co/dframes44/Arsenal-core-12B/tree/main
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
