# julientassy/squiggle-cr-4b-mlx-4bit

## Resumen

Squiggle CR 4B (MLX, 4 bits) es un ajuste fino del modelo Qwen3.5 4B realizado por el usuario julientassy. El modelo está especializado en una única tarea: redactar un informe de consulta médica en francés a partir de un dictado, siguiendo el formato estructurado de la aplicación Squiggle (secciones Motif, Évolution, Traitement, Scolarité y Conclusion). El ajuste se realizó mediante LoRA y posteriormente se fusionó con el modelo base, para luego cuantizarse a 4 bits en formato MLX.

El modelo parte de la arquitectura Qwen3.5, un transformer denso de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), distribuido en un repositorio de 2,4 GB gracias a la cuantización de 4 bits. Está pensado para ejecutarse en hardware Apple mediante la librería MLX, lo que lo hace adecuado para despliegues locales en equipos con chip de Apple Silicon.

Su relevancia es acotada y experimental: se trata de un modelo de nicho, entrenado exclusivamente con datos ficticios, sin datos reales de pacientes, y cuyo uso previsto es una prueba a ciegas dentro de la aplicación Squiggle. Cada informe generado debe ser revisado por un médico. La licencia Apache 2.0 se hereda del modelo base Qwen3.5 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5 4B, un transformer denso de aproximadamente 4,2 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino mediante LoRA, que posteriormente se fusionó con los pesos del modelo original. El resultado se cuantizó a 4 bits en el formato propio de MLX, lo que reduce el tamaño del repositorio a 2,4 GB.

El entrenamiento se centró en una única tarea de generación de texto estructurado: transformar un dictado clínico en un informe de consulta con secciones fijas (Motif, Évolution, Traitement, Scolarité, Conclusion). Según la model card, el ajuste se realizó únicamente con casos inventados, es decir, dictados e informes ficticios, sin ningún dato de pacientes reales. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en francés orientada a la redacción de informes de consulta médica con estructura fija por secciones.
- Transformación de un dictado (entrada en lenguaje natural) en un documento estructurado según el formato de la aplicación Squiggle.
- Generación de texto conversacional básico, heredado del modelo base Qwen3.5 4B.
- Capacidad multilingüe limitada: la model card declara únicamente el francés como idioma soportado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Redacción de informes de consulta a partir de dictados: el modelo recibe la transcripción de un dictado clínico y genera un informe estructurado con las secciones Motif, Évolution, Traitement, Scolarité y Conclusion, que el médico revisa después.
- Prueba a ciegas en la aplicación Squiggle: uso previsto por el autor para evaluar la calidad del ajuste frente a la redacción manual, sin exponer datos reales de pacientes.
- Prototipado de asistentes de documentación clínica en francés: sirve como base para experimentar con pipelines de transcripción más generación de informes en entornos de desarrollo.
- Investigación sobre ajuste fino con LoRA en modelos pequeños: el repositorio documenta un caso concreto de especialización de un modelo de 4B mediante LoRA fusionado y cuantización MLX.
- Despliegue local en Apple Silicon: al estar en formato MLX de 4 bits, puede ejecutarse en equipos Mac con chip de Apple para pruebas de generación de texto en local.
- Evaluación de formatos de salida estructurada: útil para estudiar cómo un modelo pequeño se adapta a plantillas de secciones fijas en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB en cuantización de 4 bits, por lo que la inferencia requiere del orden de 3 a 4 GB de memoria unificada, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: al estar en formato MLX, está orientado a chips de Apple Silicon (series M1, M2, M3, M4 y posteriores). No se documenta soporte para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Mac con Apple Silicon y memoria unificada suficiente (8 GB o más).
- Opciones de despliegue: librería MLX (mlx-lm). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Squiggle CR 4B (MLX, 4 bits) | 4,2 B | No disponible | Frances | Apache 2.0 | safetensors (MLX, 4 bits) |
| Qwen3.5 4B (base) | 4,2 B | No disponible | Multilingue | Apache 2.0 | safetensors |
| Qwen3.5 4B MLX 4 bits (mlx-community) | 4,2 B | No disponible | Multilingue | Apache 2.0 | safetensors (MLX, 4 bits) |

La comparativa se limita a las variantes de la misma familia, ya que no se dispone de datos de benchmarks ni de modelos comparables de la misma categoría especializada en informes clínicos en francés.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como de uso experimental y para una prueba a ciegas, no para producción clínica.
- Entrenado solo con datos ficticios: no ha visto datos reales de pacientes, por lo que su comportamiento ante dictados reales puede degradarse.
- Riesgo de alucinación: al ser un modelo generativo pequeño y especializado, puede inventar contenido clínico o alterar información del dictado; todo informe debe ser revisado por un médico.
- Idioma limitado: la model card declara únicamente francés; el rendimiento en otros idiomas no está garantizado.
- Sin información sobre sesgos: no se documentan evaluaciones de sesgo ni de robustez.
- Contexto no documentado: se desconoce la longitud máxima de contexto soportada.
- Dependencia de MLX: el formato de pesos limita el despliegue a entornos Apple Silicon con la librería MLX.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad clínica del modelo.
- Sin métricas publicadas: no hay benchmarks que respalden la calidad de los informes generados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julientassy/squiggle-cr-4b-mlx-4bit
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Modelo Qwen3.5 4B original: https://huggingface.co/Qwen/Qwen3.5-4B
