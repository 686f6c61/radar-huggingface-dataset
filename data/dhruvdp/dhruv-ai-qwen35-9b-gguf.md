# dhruvdp/dhruv-ai-qwen35-9b-GGUF

## Resumen

`dhruv-ai-qwen35-9b-GGUF` es una conversión a formato GGUF de un ajuste fino (fine-tuning) del modelo Qwen3.5 de 9B parámetros, publicado por el usuario dhruvdp. El modelo está orientado a tareas de visión y lenguaje (vision-language model) y se distribuye en cuantización Q4_K_M junto con un proyector multimodal (`mmproj`) en F16, lo que permite su uso en `llama.cpp` tanto en modo texto como multimodal.

La relevancia de esta ficha es limitada: se trata de un repositorio con 0 descargas y 0 likes, sin licencia declarada, sin idiomas especificados y sin model card detallada más allá de las instrucciones de uso con Unsloth y `llama.cpp`. El ajuste fino se realizó con Unsloth y la conversión a GGUF también, según indica el autor. No se documentan datos de entrenamiento, benchmarks ni detalles del dataset utilizado.

El interés técnico principal reside en que es un ejemplo de pipeline Unsloth → GGUF para un modelo multimodal de ~9.2B parámetros, con instrucciones concretas para `llama-cli` y `llama-mtmd-cli`, y una advertencia sobre la limitación de Ollama para manejar ficheros `mmproj` separados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, vision-language model); detalles internos no disponibles |
| Parámetros totales | 9.197.093.888 (~9.2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (fichero principal); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5 en su variante de 9B parámetros, según se deduce del nombre del fichero (`Qwen3.5-9B.Q4_K_M.gguf`). Se trata de un vision-language model, ya que el repositorio incluye un fichero `mmproj-Qwen3.5-9B.F16.gguf` que actúa como proyector multimodal para `llama.cpp`. No se proporcionan detalles sobre la arquitectura interna (número de capas, dimensiones, mecanismo de atención, etc.).

El ajuste fino y la conversión a GGUF se realizaron con Unsloth, según la model card. No se especifica el dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se indica si el ajuste fino afectó a la torre de visión o solo al componente de lenguaje. La model card menciona que "This was trained 2x faster with Unsloth", lo que sugiere un entrenamiento acelerado con dicha librería, pero sin más detalle técnico.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Capacidades de visión y lenguaje: el repositorio incluye proyector multimodal (`mmproj`), lo que habilita entrada de imagen junto a texto mediante `llama-mtmd-cli`.
- Compatible con `llama.cpp` y `llama-cpp` (tags del repositorio).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla de chat vía `--jinja` en `llama-cli` y `llama-mtmd-cli`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni thinking mode.

## Casos de uso

- **Asistente conversacional multimodal local**: usar `llama-mtmd-cli -hf dhruvdp/dhruv-ai-qwen35-9b-GGUF --jinja` para mantener conversaciones con entrada de imagen y texto en un entorno local sin GPU de gran tamaño, gracias a la cuantización Q4_K_M.
- **Descripción y análisis de imágenes en local**: el proyector `mmproj` en F16 permite pasar imágenes al modelo para tareas de captioning, VQA o extracción de información visual, integrándolo en scripts de `llama.cpp`.
- **Prototipado de aplicaciones de visión en portátil**: al caber en GPUs de consumo con Q4_K_M, es adecuado para desarrolladores que quieran probar un VLM de ~9B en una RTX 4090 o similar antes de escalar a modelos mayores.
- **Integración en pipelines de inferencia con `llama.cpp`**: el formato GGUF y la compatibilidad con `llama-cpp` permiten incrustar el modelo en servicios propios mediante bindings de `llama.cpp` (Python, Rust, etc.).
- **Evaluación comparativa de ajustes finos**: al ser un fine-tuning de Qwen3.5-9B, sirve como referencia para comparar el efecto del ajuste fino frente al modelo base en tareas de visión y conversación.
- **Uso en entornos con requisitos de privacidad**: al ejecutarse en local con `llama.cpp`, no requiere enviar imágenes ni texto a servicios externos, lo que encaja en escenarios con datos sensibles.
- **Generación de texto conversacional en CPU**: la cuantización Q4_K_M permite ejecución en CPU con `llama-cli`, útil para pruebas sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con Q4_K_M, el fichero principal ocupa aproximadamente 5-6 GB (el repo completo son 6.8 GB incluyendo el `mmproj` F16). Se estima un consumo de VRAM en torno a 6-8 GB para el modelo de texto y algo más al cargar el proyector multimodal, aunque no hay cifras oficiales.
- **GPU recomendadas**: no disponibles en la documentación. Por tamaño, cabría en GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- **¿Cabe en consumer GPU?**: sí, previsiblemente en GPUs con 8 GB o más de VRAM usando Q4_K_M; no se confirma oficialmente.
- **Opciones de despliegue**: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`), y potencialmente Ollama, aunque la model card advierte que Ollama no soporta ficheros `mmproj` separados y propone crear un modelo unificado en bf16 a partir del modelo fusionado.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base Qwen3.5-9B en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dhruv-ai-qwen35-9b-GGUF | ~9.2B | no disponible | no disponible | GGUF | Fine-tuning de Qwen3.5-9B con Unsloth; VLM |
| Qwen3.5-9B (base) | ~9.2B | no disponible | no disponible | safetensors/GGUF | Modelo base del que deriva |
| Otros VLM ~9B (p. ej. Qwen2.5-VL-7B) | ~7B | no disponible | no disponible | safetensors/GGUF | Alternativa de la misma categoría; datos no verificados aquí |

No se han encontrado en la información disponible comparativas oficiales con modelos similares.

## Limitaciones y advertencias

- **Licencia no declarada**: el repositorio no especifica licencia, lo que impide determinar si el uso comercial está permitido. Es un riesgo importante para producción.
- **Sin idiomas declarados**: no se indica qué idiomas soporta el ajuste fino; no se puede asumir multilingüismo.
- **Sin benchmarks**: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni tareas de visión.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- **Riesgo de alucinación**: como todo LLM/VLM, puede generar contenido incorrecto; no hay evaluación específica del ajuste fino.
- **Limitación de Ollama para visión**: la model card advierte explícitamente que Ollama no soporta ficheros `mmproj` separados, lo que complica el despliegue multimodal con esa herramienta.
- **Contexto desconocido**: no se especifica la longitud de contexto, lo que dificulta planificar casos de uso con conversaciones largas.
- **Detalles de entrenamiento ausentes**: no se conoce el dataset, el número de tokens ni si el ajuste fino preserva las capacidades originales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dhruvdp/dhruv-ai-qwen35-9b-GGUF
- Unsloth (repositorio): https://github.com/unslothai/unsloth
