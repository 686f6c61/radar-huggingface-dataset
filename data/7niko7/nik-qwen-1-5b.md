# 7Niko7/nik-qwen-1.5b

## Resumen

nik-qwen-1.5b es un modelo de lenguaje conversacional de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) derivado de la familia Qwen2.5 y publicado por el usuario 7Niko7 en Hugging Face. Se trata de un ajuste fino (finetuning) del modelo base Qwen2.5-1.5B-Instruct, convertido a formato GGUF mediante Unsloth para su uso con llama.cpp y Ollama.

El modelo se distribuye exclusivamente en cuantización Q4_K_M (archivo `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`) dentro de un repositorio de 1,0 GB, lo que indica un enfoque centrado en inferencia local en hardware de consumo. Incluye un Modelfile de Ollama para despliegue directo y etiquetas de endpoints compatibles, lo que facilita su integración en flujos de trabajo existentes.

Su relevancia es limitada por el momento: el repositorio no registra descargas ni likes, no dispone de model card detallada sobre el proceso de entrenamiento y no especifica licencia ni idiomas soportados. Es un artefacto de experimentación personal más que un modelo de producción validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, según tags `qwen2`) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de la familia Qwen2, con 1.543.714.304 parámetros según los metadatos del Hub. El autor indica que fue ajustado finamente y convertido a GGUF utilizando Unsloth, una herramienta orientada a reducir el coste de memoria y acelerar el entrenamiento de modelos de lenguaje. El archivo publicado toma como referencia el checkpoint `Qwen2.5-1.5B-Instruct`, lo que sugiere que el ajuste fino parte de esa base instruct.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor menciona que el entrenamiento fue "2x más rápido con Unsloth", pero no detalla hiperparámetros, épocas ni datos utilizados. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato multi-turno (tag `conversational`).
- Razonamiento básico y respuesta a instrucciones, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Compatibilidad con llama.cpp mediante `llama-cli -hf 7Niko7/nik-qwen-1.5b --jinja`, con soporte de plantillas Jinja para chat.
- Despliegue en Ollama mediante el Modelfile incluido en el repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no documentado explícitamente en la model card, aunque el modelo base Qwen2.5-Instruct lo incluye; no verificable en este ajuste.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en portátil o mini-PC: el modelo cabe en cuantización Q4_K_M (en torno a 1 GB de pesos) y puede ejecutarse con llama.cpp u Ollama en CPU o GPU integrada, ofreciendo respuestas de chat sin conexión a servicios en la nube.
- Prototipado rápido de aplicaciones de chat: al ser compatible con el formato GGUF y con la CLI de llama.cpp con `--jinja`, permite validar prompts y plantillas de conversación en minutos sin infraestructura adicional.
- Evaluación comparativa de ajustes finos: investigadores que quieran medir el efecto de un ajuste fino sobre Qwen2.5-1.5B-Instruct pueden usar este checkpoint como referencia frente al base en tareas de generación corta.
- Generación de texto en entornos con restricciones de memoria: con un repositorio de 1 GB y cuantización 4 bits, encaja en dispositivos con 4-8 GB de RAM, útil para demos en dispositivos embebidos o contenedores ligeros.
- Base para nuevos ajustes finos: al estar en GGUF, puede servir como referencia de conversión; para reentrenamiento sería necesario recuperar los pesos originales en safetensors del Qwen2.5-1.5B-Instruct y aplicar LoRA con Unsloth.
- Integración en pipelines de agentes de bajo coste: si se confirma soporte de tool calling heredado del base, podría emplearse en tareas de enrutamiento de herramientas o extracción estructurada en aplicaciones de bajo presupuesto, siempre que se valide su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para los pesos Q4_K_M; con overhead de contexto y KV cache, aproximadamente 1,5-2,5 GB para ventanas de unos pocos miles de tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en datacenter, A100, H100 o L4 son sobredimensionadas para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU modernas de 4 GB o más, y en CPU con 8 GB de RAM mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-mtmd-cli` según la model card), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o koboldcpp, aunque no están documentados explícitamente por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nik-qwen-1.5b | 1.543.714.304 | No disponible | GGUF | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32 768 tokens (según documentación oficial del base) | safetensors, GGUF | Apache 2.0 (según el base) | Hugging Face, ampliamente distribuido |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5 B | 32 768 tokens (según documentación del base) | safetensors, GGUF | MIT | Hugging Face |
| Llama 3.2 1B Instruct | ~1,24 B | 128 000 tokens (según documentación oficial) | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, Meta |

Nota: los datos de los modelos comparables provienen de la documentación pública de sus desarrolladores; los campos "no disponible" del modelo principal reflejan la ausencia de información en la model card.

## Limitaciones y advertencias

- La licencia no se especifica en el repositorio, lo que impide determinar si el uso comercial está permitido sin consultar la licencia del modelo base Qwen2.5-1.5B-Instruct (Apache 2.0) y al autor.
- No se documentan los idiomas soportados ni la composición del dataset de ajuste fino, por lo que el comportamiento multilingüe es incierto.
- La longitud de contexto efectiva no está publicada; asumir los 32 768 tokens del base sin validación podría provocar degradación.
- Riesgo de alucinación típico de los modelos de 1,5 B y, además, no cuantificado tras el ajuste fino.
- El modelo no tiene descargas ni validación de la comunidad; no hay evidencia pública de calidad o estabilidad.
- No se confirma soporte explícito de tool calling o function calling en este checkpoint ajustado, aunque el base lo incluya.
- Solo se publica cuantización Q4_K_M; para menor pérdida de precisión habría que reconvertir desde safetensors del base, ausentes en este repositorio.
- El tag `region:us` y la fecha de creación (2026-12-27) indican un repositorio reciente y sin historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/7Niko7/nik-qwen-1.5b
- Unsloth (herramienta de ajuste fino y conversión a GGUF): https://github.com/unslothai/unsloth
- Modelo base (referencia, no enlazado por el autor): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
