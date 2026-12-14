# martian3/DMT-CBT-LoRA

## Resumen

DMT-CBT-LoRA es un adaptador LoRA (PEFT) publicado por el usuario martian3 sobre el modelo base Qwen/Qwen2.5-7B-Instruct, con un segundo modelo base declarado, Qwen/Qwen2.5-VL-7B-Instruct. El adaptador está orientado a investigación en diálogo multimodal y, por los acrónimos de su nombre (DMT, CBT), parece vincularse a psicoterapia asistida (terapia cognitivo-conductual) y a estados alterados o experiencias oníricas, aunque la model card no aporta documentación técnica al respecto en la información disponible.

El repositorio es de tamaño reducido (0,4 GB), coherente con un adaptador LoRA y no con un modelo completo de 7 mil millones de parámetros. Está etiquetado con idioma chino (zh), licencia propia de investigación académica y acceso restringido (gated), lo que limita su uso a quien acepte las condiciones en Hugging Face.

Su relevancia es limitada por el momento: cero descargas y cero likes, sin pipeline declarado ni benchmarks publicados. Es un artefacto de investigación incipiente, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only; modelo base Qwen2.5-7B-Instruct (y Qwen2.5-VL-7B-Instruct como segundo base declarado) |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-7B-Instruct, hasta 131 072 tokens segun el modelo base, no confirmada para el adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | zh (chino) segun las etiquetas |
| Licencia | dmt-cbt-academic-research (licencia propia, uso académico; acceso restringido) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros. Las etiquetas indican también Qwen2.5-VL-7B-Instruct como base, lo que sugiere un componente multimodal, pero la información disponible no especifica qué módulos se adaptaron, el rango del LoRA, ni si el entrenamiento cubrió las capas de visión.

No hay datos publicados sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas. El nombre sugiere un corpus de diálogo terapéutico (CBT) y posiblemente material onírico (DMT), pero esto es inferencia a partir del identificador y no está documentado en la información proporcionada.

## Capacidades

- Generación de texto y diálogo multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct.
- Especialización presunta en conversación de orientación cognitivo-conductual (no verificada por documentación).
- Posible soporte multimodal si el adaptador se aplica sobre Qwen2.5-VL-7B-Instruct (no confirmado).
- Soporte de tool calling y function calling: no disponible de forma específica para el adaptador; el base Qwen2.5-7B-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Multilingüismo: limitado a chino según las etiquetas del repositorio.
- Modo thinking, visión o audio específicos del adaptador: no disponible.

## Casos de uso

- Investigación académica en diálogo terapéutico: el adaptador puede emplearse en estudios controlados sobre generación de respuestas de orientación cognitivo-conductual en chino, siempre bajo la licencia de investigación académica.
- Prototipado de asistentes conversacionales en chino: partiendo del base Qwen2.5-7B-Instruct y aplicando el LoRA, se puede evaluar el cambio de estilo conversacional en entornos de laboratorio.
- Experimentos de evaluación de sesgo y seguridad: útil como objeto de estudio para medir cómo un ajuste fino temático altera la alucinación y la adherencia a guías clínicas.
- Comparación de metodologías PEFT: sirve como caso de adaptador LoRA multimodal para reproducir pipelines de entrenamiento con PEFT y safetensors.
- Docencia y formación: material para cursos sobre ajuste fino de modelos de 7B con recursos modestos (el adaptador ocupa 0,4 GB).
- Investigación en multimodalidad aplicada a diálogo: si se confirma el uso de Qwen2.5-VL-7B-Instruct, permite estudiar respuestas a entradas visuales en contextos conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador añade un coste marginal; el base Qwen2.5-7B-Instruct en FP16 requiere aproximadamente 15-16 GB de VRAM, y en cuantización de 4 bits (GGUF/AWQ) en torno a 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 en contextos moderados.
- GPU de consumo: sí, en RTX 3090/4090 con cuantización 4-8 bits; en GPUs de 8-12 GB solo con cuantización agresiva y contexto reducido.
- Despliegue: vLLM, TGI, llama.cpp y Ollama para el base; la carga del adaptador LoRA en caliente está soportada por vLLM y TGI. PEFT directamente para investigación.
- Latencia y throughput: no disponibles para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DMT-CBT-LoRA (este) | LoRA sobre 7B | no disponible | Diálogo terapéutico/multimodal, zh | Académica propia, gated | Hugging Face, restringido |
| Qwen2.5-7B-Instruct | 7B | 131 072 tokens | Instrucción general | Apache 2.0 (Qwen) | Abierto |
| Qwen2.5-VL-7B-Instruct | 7B | 131 072 tokens (aprox.) | Multimodal visión-lenguaje | Apache 2.0 (Qwen) | Abierto |
| Adaptadores CBT comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre adaptadores LoRA de temática similar para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Licencia de investigación académica: el uso comercial está prohibido o muy restringido según los términos de la licencia dmt-cbt-academic-research.
- Documentación mínima: sin model card detallada, sin datos de entrenamiento ni evaluación; no es auditable.
- Riesgo elevado de alucinación en un dominio sensible como la salud mental; no debe usarse como sustituto de atención clínica.
- Idiomas: solo chino según las etiquetas; el rendimiento en castellano no está garantizado.
- Sesgos: desconocidos, pero probables en un ajuste temático sobre datos no documentados.
- Multimodalidad no confirmada: la coexistencia de dos modelos base genera ambigüedad sobre qué artefacto debe cargarse.
- Cero tracción comunitaria (0 descargas, 0 likes): sin validación externa ni issues reportados.
- Fecha de creación futura (2026-12-14) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/martian3/DMT-CBT-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base multimodal: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
