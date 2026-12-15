# baseloop/voxxloop-qwen3.5-4b-mlx-4bit

## Resumen

`baseloop/voxxloop-qwen3.5-4b-mlx-4bit` es una conversión cuantizada a 4 bits del modelo Qwen3.5-4B de Alibaba Cloud, empaquetada en formato MLX para su ejecución local en Apple Silicon. La publica el usuario `baseloop` como artefacto de soporte para su aplicación voxxloop, una herramienta de escritorio para macOS que limpia dictados (elimina muletillas, corrige puntuación y mantiene la redacción original) sin enviar datos a la nube.

El modelo es solo de texto: se ha eliminado el codificador de visión del Qwen3.5-4B original y no se ha reentrenado. La cuantización se realizó con `mlx-lm` 0.32.2 a 4 bits con tamaño de grupo 64, lo que reduce el repositorio a 2,4 GB. La licencia se mantiene como Apache 2.0, igual que el modelo base. Es relevante para desarrolladores que necesiten un modelo pequeño, multilingüe y ejecutable offline en portátiles Apple para tareas de post-procesado de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, sin codificador de visión) |
| Parámetros totales | 4B (según el modelo base Qwen3.5-4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits, group size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo deriva directamente de `Qwen/Qwen3.5-4B` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) de Alibaba Cloud. La conversión se limita a: (1) transformar los pesos al formato MLX mediante `mlx-lm` 0.32.2, (2) eliminar el codificador de visión para dejar únicamente el componente de texto y (3) aplicar cuantización de 4 bits con tamaño de grupo 64. No hay reentrenamiento ni ajuste fino posterior.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. El script de conversión está publicado en el repositorio de voxxloop (`app/Tools/ModelConversion/convert-qwen35-4b.sh`) y el archivo `conversion.json` incluye los SHA-256 de los ficheros para verificación de integridad tras la descarga.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`).
- Limpieza y post-procesado de dictados: eliminación de muletillas, corrección de puntuación y conservación de la redacción.
- Ejecución local en macOS sobre Apple Silicon mediante `mlx-lm` y `mlx-swift-lm`.
- Modo de razonamiento desactivable: la aplicación voxxloop lo invoca con las etiquetas think desactivadas.
- Capacidades multilingües: no confirmadas en la información disponible (los idiomas del modelo base no se detallan en la ficha).
- Sin capacidades de visión (el codificador de visión fue eliminado en la conversión).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Limpieza de dictados en macOS: el modelo recibe transcripciones de voz y devuelve el texto con muletillas eliminadas y puntuación corregida, ejecutándose íntegramente en el Mac sin conexión externa, lo que garantiza privacidad de los datos del usuario.
- Procesado offline de notas de voz: integrado en aplicaciones de productividad que transcriben reuniones o notas personales y necesitan un post-procesado ligero sin depender de APIs en la nube.
- Corrección de texto en editores locales: utilizable como paso de normalización en pipelines de escritura asistida que corrigen puntuación y fraseo manteniendo la intención original.
- Prototipado de asistentes conversacionales en Apple Silicon: su tamaño de 2,4 GB y su formato MLX permiten iterar rápidamente en portátiles con chip M1/M2/M3 sin GPU dedicada.
- Aplicaciones de accesibilidad: asistencia a usuarios que dictan texto y necesitan una capa de limpieza automática antes de insertar el contenido en documentos o correos.
- Evaluación de modelos cuantizados en 4 bits: sirve como referencia para medir la degradación de calidad respecto al Qwen3.5-4B original en tareas de reescritura y normalización de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2,4 GB en disco; en inferencia a 4 bits se espera un consumo en torno a 2,5-3,5 GB de memoria unificada, aunque no se ha publicado una medición oficial.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y superiores) con al menos 8 GB de memoria unificada; no está pensado para GPUs NVIDIA/AMD por usar el backend MLX.
- Compatibilidad con consumer GPU: sí, en equipos Apple con 8 GB o más de RAM unificada.
- Opciones de despliegue: `mlx-lm` (Python) y `mlx-swift-lm` (Swift). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato MLX no es compatible con esos runtimes sin conversión adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baseloop/voxxloop-qwen3.5-4b-mlx-4bit | 4B | No disponible | 4 bits, group size 64 | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Original (sin cuantizar) | Apache 2.0 | Safetensors estándar |
| Otros modelos 4B en MLX 4 bits | 4B | No disponible | 4 bits | Variable | MLX safetensors |

La alternativa directa es el propio Qwen3.5-4B sin cuantizar, que conserva el codificador de visión y no requiere MLX, pero ocupa considerablemente más memoria y disco. Otras conversiones MLX 4-bit de modelos de 4B son comparables en tamaño y despliegue, aunque no se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo texto: el codificador de visión fue eliminado, por lo que no puede procesar imágenes.
- La cuantización a 4 bits puede introducir degradación en tareas de razonamiento complejo o generación de código respecto al modelo original.
- No se han publicado benchmarks que permitan verificar la calidad tras la cuantización.
- Los idiomas soportados no están documentados en la ficha; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los archivos `LICENSE` y `NOTICE` del proyecto.
- El modelo está orientado a la aplicación voxxloop y se invoca con un prompt corto específico y el modo de razonamiento desactivado; su comportamiento fuera de ese contexto no está validado.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en textos ambiguos o con jerga técnica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baseloop/voxxloop-qwen3.5-4b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio voxxloop: https://github.com/baseloop-gmbh/voxxloop
- Script de conversión: https://github.com/baseloop-gmbh/voxxloop/blob/main/app/Tools/ModelConversion/convert-qwen35-4b.sh
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
