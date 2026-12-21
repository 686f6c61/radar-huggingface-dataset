# GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA

## Resumen

Qwen3.8-27B-CyberSecurity-LoRA es un adaptador PEFT LoRA de rango 16 entrenado por GCSA-AiLab sobre el modelo base Qwen/Qwen3.8-27B (y su variante GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive). El adaptador está orientado a tareas defensivas de ciberseguridad: análisis de logs redactados, construcción de cronologías de eventos, citación de evidencias y marcado de información ausente en auditorías. El paquete contiene únicamente los pesos del adaptador (79.691.776 parámetros, repositorio de 0,3 GB en safetensors), por lo que requiere descargar por separado un modelo base compatible.

El modelo base Qwen3.8-27B es un modelo denso de 27.000 millones de parámetros y 64 capas que combina bloques híbridos: tres capas Gated DeltaNet por cada capa de atención con compuerta, con soporte de predicción multi-token (MTP) y comprensión nativa de imagen y vídeo. Su ventana de contexto es de 262.144 tokens de forma nativa, ampliable hasta 1.000.000 con YaRN. El adaptador se distribuye como checkpoint interno de GCSA, con documentación multilingüe (inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués) que describe configuración, estadísticas de entrenamiento y archivos archivados.

La relevancia de esta ficha radica en que permite evaluar de forma controlada el efecto de un LoRA especializado en ciberseguridad defensiva: el autor propone comparar el modelo base con y sin adaptador usando los mismos logs redactados y reglas de auditoría, midiendo diferencias en cronologías, citas de evidencia y detección de información faltante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer denso híbrido (Gated DeltaNet + atención con compuerta, 64 capas, MTP) |
| Parametros totales | 79.691.776 parámetros del adaptador (rango 16); el modelo base tiene 27B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN (según el modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | No disponibles (la model card está traducida a 8 idiomas, pero no declara idiomas soportados por el modelo) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador es un PEFT LoRA de rango 16 con 79.691.776 parámetros entrenables, aplicado sobre un modelo base denso de 27B y 64 capas. La arquitectura del base combina tres capas Gated DeltaNet por cada capa de atención con compuerta, e incorpora predicción multi-token (MTP), una técnica que permite predecir varios tokens por paso de decodificación y que suele asociarse a mejoras de throughput en inferencia. El base procesa entradas de texto, imagen y vídeo y produce texto, código o peticiones de llamada a herramientas.

El adaptador se ha entrenado mediante aprendizaje por refuerzo (tag `reinforcement-learning`) sobre el modelo base Qwen3.8-27B y su variante GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del algoritmo de RL o de posibles fases de SFT/DPO. El autor indica que los documentos por idioma del repositorio recogen la configuración, las estadísticas de entrenamiento y los archivos archivados, pero esos datos no están incluidos en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento ajustable por petición (según el modelo base).
- Comprensión nativa de imagen y vídeo: lectura de diagramas técnicos, documentos y preguntas sobre vídeos.
- Generación de código y peticiones de llamada a herramientas (tool calling / function calling).
- Planificación de tareas multi-paso con revisión de pasos a partir de resultados de herramientas.
- Especialización defensiva en ciberseguridad: análisis de logs redactados, construcción de cronologías de eventos, citación de evidencias y marcado de información ausente bajo reglas de auditoría.
- Capacidades multilingües: no declaradas explícitamente en la información disponible.
- Etiquetas think: no se mencionan en la información proporcionada.

## Casos de uso

- Análisis de logs de seguridad: el adaptador puede procesar logs redactados y producir una cronología de eventos con citas de evidencia, lo que facilita la reconstrucción de incidentes en equipos SOC.
- Auditoría de cumplimiento: con reglas de auditoría como entrada, el modelo puede señalar qué información falta en un conjunto de logs, ayudando a identificar registros incompletos antes de una revisión formal.
- Comparación controlada de adaptadores: el caso de uso explícito del autor es evaluar el efecto del LoRA comparando el base con y sin adaptador sobre las mismas entradas, midiendo calidad de cronologías y citas.
- Triaje de alertas: el modelo puede resumir y priorizar alertas a partir de registros técnicos, aprovechando la ventana de contexto de 262.144 tokens para incluir múltiples fuentes en una sola petición.
- Asistencia en respuesta a incidentes: planificación multi-paso con tool calling para consultar sistemas internos y ajustar los siguientes pasos según los resultados devueltos.
- Documentación técnica de seguridad: lectura de diagramas y documentos (capacidad de imagen del base) para generar explicaciones o resúmenes de arquitecturas y flujos de datos.
- Análisis de vídeo de vigilancia o demostraciones: el base acepta vídeo como entrada, lo que permite preguntas sobre grabaciones o tutoriales técnicos en el contexto de formación en seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base de 27B. Como referencia orientativa, un modelo denso de 27B en fp16 requiere del orden de 54 GB de VRAM solo para pesos, y en cuantizaciones de 4 bits del orden de 14-16 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el adaptador en sí ocupa 0,3 GB, pero el base de 27B condiciona el requisito.
- Opciones de despliegue: el adaptador usa la librería `peft`, por lo que se carga sobre el base con PEFT/Hugging Face Transformers; no se especifican opciones de servidor (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos del adaptador; es imprescindible descargar un modelo base compatible (Qwen/Qwen3.8-27B o la variante GCSA), lo que multiplica los requisitos de hardware y almacenamiento.
- La licencia no está declarada en la información disponible, por lo que no puede confirmarse el uso comercial sin consultar el repositorio del modelo base y del adaptador.
- No se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- No hay benchmarks publicados que cuantifiquen la mejora del adaptador frente al base.
- Al ser un adaptador entrenado con RL sobre datos de ciberseguridad, existe riesgo de sobreajuste al formato de las tareas de entrenamiento y de alucinación en citas de evidencia si los logs de entrada son ambiguos.
- El aviso del autor sobre comparar con y sin adaptador sugiere que el efecto del LoRA debe validarse empíricamente antes de usarlo en producción.
- El modelo base es de 27B, lo que limita su despliegue en GPUs de consumo sin cuantización agresiva.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Variante GCSA del base: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Guía en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.en.md
- Guía en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.zh-CN.md
- Guía en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.zh-TW.md
- Guía en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.ja.md
- Guía en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.ko.md
- Guía en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.fr.md
- Guía en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.pt.md
