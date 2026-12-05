# masahiroid/Sico-GUI-4B-4bit-mlx

## Resumen

Sico-GUI-4B-4bit-mlx es una conversión no oficial al formato MLX en cuantización de 4 bits (group size 64) del modelo microsoft/Sico-GUI-4B, publicada por el usuario masahiroid. Se trata de un modelo multimodal de tipo image-text-to-text orientado a la comprensión de interfaces gráficas de usuario (GUI), es decir, a interpretar capturas de pantalla y responder preguntas sobre los elementos que aparecen en ellas. La conversión está pensada específicamente para ejecutarse en Macs con Apple Silicon de 16 GB de memoria unificada, de los cuales aproximadamente 8 GB quedan disponibles para la GPU.

El modelo base pertenece a la familia Qwen (la etiqueta de arquitectura indica qwen3_5) y cuenta con 4.205.751.296 parámetros reales según los pesos en safetensors, aunque la model card del autor indica 4,54B, probablemente contando el total incluyendo componentes de visión. El repositorio ocupa 2,4 GB gracias a la cuantización de 4 bits, lo que lo hace viable en hardware de consumo de gama alta de Apple.

Su relevancia actual radica en que permite desplegar localmente un modelo especializado en agentes de automatización de GUI (GUI agents) sin depender de servicios en la nube, con licencia MIT que facilita el uso comercial. La información disponible sobre el modelo base es limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_5), image-text-to-text |
| Parámetros totales | 4.205.751.296 (4,21B según safetensors); la model card indica 4,54B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits, group size 64 (formato MLX) |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer multimodal de la familia Qwen (la etiqueta indica qwen3_5), diseñado para entrada image-text-to-text: recibe una imagen (por ejemplo, una captura de pantalla de una interfaz) junto con texto y genera una respuesta textual. La conversión de masahiroid aplica cuantización de 4 bits con group size 64 sobre los pesos originales en safetensors, empaquetándolos en el formato MLX para su ejecución nativa en Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La model card de la conversión no documenta innovaciones técnicas más allá de la propia cuantización y del proceso de auditoría de seguridad realizado con la herramienta model-audit-lite, que verificó ausencia de pesos en formato pickle, código empaquetado, checksums SHA-256, plantilla de chat idéntica al modelo fuente y sondas de seguridad en japonés.

## Capacidades

- Comprensión de imágenes de interfaces gráficas: el pipeline image-text-to-text permite interpretar capturas de pantalla y responder preguntas sobre sus elementos.
- Generación de texto conversacional en inglés y japonés.
- Preguntas y respuestas sobre el contenido visual de una GUI (identificación de botones, campos, menús, etc.).
- Soporte de plantilla de chat para conversaciones multi-turno (apply_chat_template).
- Ejecución local en Apple Silicon mediante la librería mlx-lm.
- No se documenta soporte explícito de tool calling, function calling, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede analizar capturas de pantalla de una aplicación y responder qué elementos están presentes, sirviendo como componente de verificación visual en pipelines de QA.
- Asistentes de accesibilidad: describir el contenido de una pantalla a usuarios con discapacidad visual, identificando botones, campos de texto y menús en inglés o japonés.
- Agentes de automatización de escritorio: integrado en un bucle de agente que captura la pantalla, consulta al modelo sobre el siguiente elemento a pulsar y ejecuta la acción, aprovechando su orientación a GUI.
- Soporte técnico guiado: un usuario comparte una captura de su pantalla y el modelo identifica el problema o el paso siguiente en la interfaz, con conversación multi-turno.
- Prototipado local sin nube: desarrolladores que necesitan probar un modelo de comprensión de GUI en un Mac de 16 GB sin enviar capturas a servicios externos, gracias a los 2,4 GB del repositorio cuantizado.
- Documentación automática de interfaces: generar descripciones textuales de pantallas de una aplicación para manuales o bases de conocimiento, en inglés o japonés.
- Investigación en agentes GUI: usar la conversión MLX como banco de pruebas ligero para experimentos con modelos de la familia Qwen orientados a interacción con interfaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la model card indica que está dimensionado para Macs de 16 GB, con unos 8 GB usables por la GPU; el repositorio pesa 2,4 GB en cuantización de 4 bits.
- GPU recomendadas: Apple Silicon (serie M1, M2, M3, M4) con al menos 16 GB de memoria unificada. No está pensado para GPU NVIDIA, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en Macs con Apple Silicon de 16 GB o más; no es compatible de forma nativa con GPU de consumo NVIDIA ni AMD.
- Opciones de despliegue: mlx-lm (CLI mlx_lm.generate y API Python load/generate). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/Sico-GUI-4B-4bit-mlx | 4,21B (4,54B según card) | no disponible | MLX 4 bits | MIT | Hugging Face |
| microsoft/Sico-GUI-4B (base) | 4,54B según card | no disponible | safetensors originales | MIT | Hugging Face |
| Otros modelos GUI de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: el autor no pertenece a Microsoft; posibles divergencias respecto al modelo base no están garantizadas por los autores originales.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está documentado.
- Solo formato MLX: no es utilizable directamente en ecosistemas CUDA, vLLM, llama.cpp u Ollama.
- La cuantización de 4 bits puede degradar la precisión respecto al modelo base en tareas de percepción visual fina.
- Riesgo de alucinación inherente a los modelos de lenguaje y multimodal; no se documentan evaluaciones de fiabilidad en producción.
- Sin datos publicados de benchmarks, contexto máximo ni sesgos conocidos.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base microsoft/Sico-GUI-4B antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/Sico-GUI-4B-4bit-mlx
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Herramienta de auditoría: https://github.com/masahiroid/model-audit-lite
- README en japonés: https://huggingface.co/masahiroid/Sico-GUI-4B-4bit-mlx/blob/main/README.ja.md
- Informe de seguridad: https://huggingface.co/masahiroid/Sico-GUI-4B-4bit-mlx/blob/main/SECURITY.md
- Informe de auditoría: https://huggingface.co/masahiroid/Sico-GUI-4B-4bit-mlx/blob/main/audit/report.md
