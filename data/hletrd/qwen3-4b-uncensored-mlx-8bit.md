# hletrd/Qwen3-4B-Uncensored-MLX-8bit

## Resumen
Qwen3-4B-Uncensored-MLX-8bit es una variante del modelo Qwen3-4B de Alibaba (Qwen), convertida a Apple MLX en formato safetensors y cuantizada a 8 bits por el usuario hletrd, con la intención de eliminar las restricciones de seguridad del modelo original (abliterated/uncensored). Se distribuye en el repositorio de Hugging Face hletrd/Qwen3-4B-Uncensored-MLX-8bit, con un tamaño de 4.3 GB y licencia Apache 2.0.

El modelo base, Qwen3-4B, es un transformer denso de aproximadamente 4.000 millones de parámetros con ventana de contexto amplia (ver artículo de Qwen3), optimizado para generación de texto, razonamiento y ejecución local. Esta versión está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX, por lo que resulta relevante para desarrolladores que quieran hacer inferencia local en Mac sin censura incorporada en las respuestas.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No se han publicado datos detallados de entrenamiento, benchmarks ni evaluaciones de la eliminación de seguridad en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) |
| Parametros totales | No disponible (tamaño sin verificar; Qwen3-4B tiene ~4.000 millones en el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
La ficha del repositorio indica que el modelo deriva de Qwen/Qwen3-4B, un transformer denso cuantizado a 8 bits en formato MLX. El etiquetado "abliterated" y "uncensored" sugiere una modificación post-entrenamiento dirigida a reducir los mecanismos de rechazo del modelo base, pero no se aporta información sobre el método exacto, los datos usados ni el procedimiento de entrenamiento o ajuste aplicado.

No se incluye en la información disponible el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO, ni innovaciones técnicas específicas de esta derivada. Tampoco se ha publicado ninguna evaluación del impacto de la modificación sobre el conocimiento o la calidad del modelo.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Formato optimizado para Apple MLX, la librería de aprendizaje automático de Apple para Apple Silicon.
- Cuantización a 8 bits para reducir el uso de memoria en equipos Mac.
- Soporte de inglés como único idioma declarado.
- Comportamiento sin restricciones ("uncensored"/"abliterated") declarado por el autor, sin evaluación publicada.
- Capacidades concretas de tool calling, agentes, razonamiento multi-paso o "thinking" propias del modelo base no están verificadas en esta derivada con la información disponible.

## Casos de uso
- Prototipado local en Mac: ejecutar generación de texto con MLX en equipos Apple Silicon (M1/M2/M3/M4) aprovechando la cuantización a 8 bits para reducir el consumo de memoria unificado.
- Investigación sobre seguridad y alineamiento: analizar el efecto de técnicas de eliminación de censura comparando respuestas frente a Qwen3-4B original en entornos de laboratorio controlados.
- Generación de texto creativo sin filtros: redacción de ficción o guiones para usuarios que requieran respuestas sin rechazos, asumiendo plenamente las responsabilidades legales y éticas.
- Herramientas de asistente personal offline: integración en aplicaciones macOS que requieran inferencia local sin dependencia de la nube.
- Experimentos académicos de cuantización: comparar la calidad de un modelo de 4.000 millones de parámetros en 8 bits frente a versiones en precisión completa o 4 bits.
- Evaluación de infraestructura MLX: usar el checkpoint como caso de prueba para pipelines de inferencia con `mlx_lm` en entornos de desarrollo de Apple.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 4.3 GB en disco; la cuantización a 8 bits de un modelo de ~4.000 millones de parámetros suele requerir aproximadamente 4-5 GB de memoria unificada en inferencia, cifra no confirmada por el autor.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) compatibles con MLX.
- No está pensado para GPUs NVIDIA; para CUDA sería necesario usar la versión original de Qwen3-4B en formato GGUF/safetensors.
- Opciones de despliegue: librería MLX (`mlx_lm`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-8bit | ~4.000 M (base Qwen3-4B) | No disponible | 8-bit MLX | Apache 2.0 | Gated en HF, solo MLX |
| Qwen/Qwen3-4B (original) | ~4.000 M | No disponible en esta ficha | FP16/BF16 oficial | Apache 2.0 | Publico en HF |
| Otras derivadas uncensored de Qwen3 (p. ej. variantes GGUF) | ~4.000 M | No disponible | 4-8 bits GGUF | Segun autor | Publico en HF (no verificadas en la informacion disponible) |

El modelo base ofrece mayor portabilidad (formatos safetensors y GGUF para CUDA, CPU y otros entornos) y mantiene las protecciones de seguridad. Esta derivada está específicamente orientada a Apple MLX y a usuarios que priorizan respuestas sin censura.

## Limitaciones y advertencias
- La modificación "uncensored" reduce las salvaguardas del modelo base; puede producir contenido dañino, ilegal o sensible. El uso responsabilidad recae en el usuario.
- Acceso restringido (gated): es obligatorio aceptar los términos en Hugging Face antes de descargar.
- Único idioma declarado: inglés (`en`); el rendimiento en castellano no está garantizado.
- Riesgo de alucinación presente, como en cualquier modelo de 4.000 millones de parámetros; no hay evaluaciones publicadas de esta derivada.
- No se han publicado benchmarks que verifiquen la calidad tras la cuantización a 8 bits ni tras la abliteración.
- Licencia Apache 2.0 permite uso comercial, pero el autor no aporta consideraciones sobre implicaciones éticas o legales de la eliminación de censura.
- Formato MLX exclusivo: no es directamente utilizable en CUDA, llama.cpp u otros motores sin reconversión.
- Sin datos sobre longitud de contexto efectiva, lo que limita la planificación de aplicaciones que dependan de ventanas largas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo de Qwen3 referenciado en las etiquetas (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Artículo referenciado en las etiquetas (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Librería MLX: https://github.com/ml-explore/mlx
