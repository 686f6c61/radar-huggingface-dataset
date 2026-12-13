# jinlei665/casparse-v12

## Resumen

CA-SparseCross v12 es un conjunto de pesos de investigación publicado por el usuario jinlei665 dentro del proyecto casparse-llm-diffusion. Se trata de un experimento que conecta los estados ocultos de un modelo de lenguaje Qwen3-8B con el bloque DiT de PixArt-α XL/2 (28 capas) mediante un mecanismo de atención cruzada unidireccional con dispersión jerárquica. El objetivo es explorar si las representaciones internas de un LLM pueden condicionar de forma útil un modelo de difusión para la generación de imágenes.

El autor es explícito en la model card: se trata de una versión fallida. La generación de imágenes a partir de ruido puro produce únicamente texturas, sin estructura semántica reconocible, por lo que el peso no tiene valor práctico. El repositorio se publica exclusivamente para permitir la reproducción del experimento y documentar las hipótesis descartadas.

El interés del artefacto es, por tanto, metodológico y no de producto. Documenta un fallo concreto en el puente entre un LLM de 8.000 millones de parámetros y un transformer de difusión, con métricas de error de reconstrucción (ε-MSE) y un informe de análisis de causa raíz. No es un modelo desplegable para aplicaciones de generación de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (DiT de PixArt-α XL/2, 28 capas) condicionada por estados ocultos de Qwen3-8B mediante atención cruzada unidireccional dispersa jerárquica |
| Parametros totales | 543,9 M de parámetros entrenables (1021 tensores en `last.pt`); no incluye los pesos de los modelos base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`last.pt`) con estado y metadatos; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema acopla dos pilares: por un lado, Qwen3-8B actúa como extractor de representaciones, cuyos estados ocultos se inyectan capa a capa en el bloque DiT de PixArt-α XL/2 (28 capas) a través de un mecanismo de atención cruzada unidireccional con dispersión jerárquica. Por otro, el DiT genera la imagen bajo un esquema de difusión estándar. El checkpoint v12 corresponde a la fase 3 del entrenamiento, en la que se descongelan los cuatro últimos bloques del tronco del DiT, con un objetivo min-SNR-γ=5 durante 4000 pasos.

El entrenamiento se realizó sobre 89.000 pares imagen-texto y consumió aproximadamente 6 horas de GPU en una RTX 4090 de 48 GB, acumulando las versiones v4 a v12 del proyecto. El error de reconstrucción en la región de alto ruido (ε-MSE) alcanzó 0,00044, frente a 0,0003 del profesor T5, lo que indica una brecha de calidad frente a la condicionación estándar. El autor documenta en el informe del repositorio las hipótesis descartadas y el análisis de causa raíz del fallo, aunque no se detalla en la información disponible qué componente concreto provoca la degeneración a texturas.

## Capacidades

- No genera imágenes coherentes: a partir de ruido puro produce únicamente texturas sin estructura semántica, según declara el propio autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales como thinking, visión o audio.
- El artefacto sirve para reproducir el pipeline de evaluación y demostración del repositorio asociado (`casparse_eval.py`, `casparse_demo.py`).
- Permite inspeccionar los metadatos de entrenamiento (paso, fase, configuración e historial) incluidos en el checkpoint.

## Casos de uso

- Reproducción de experimentos: cargar `last.pt` en la ruta esperada y ejecutar `casparse_eval.py` para replicar las métricas reportadas por el autor y verificar el fallo documentado.
- Análisis de causa raíz: estudiar el informe del repositorio y los metadatos del checkpoint para entender por qué la condicionación LLM→DiT degenera en texturas, como base para futuras variantes del puente de atención cruzada.
- Docencia e investigación sobre difusión condicionada: usar el caso como ejemplo negativo documentado de acoplamiento entre un LLM y un transformer de difusión, con métricas ε-MSE comparables frente a un profesor T5.
- Desarrollo de metodología de evaluación: reutilizar los scripts de evaluación y demostración como plantilla para medir la calidad de otros puentes de condicionación en pipelines de difusión.
- Auditoría de checkpoints de investigación: inspeccionar la estructura de `last.pt` (1021 tensores, 543,9 M en float32) y sus metadatos para validar protocolos de serialización y trazabilidad de experimentos.
- Estudio de eficiencia de entrenamiento: analizar el coste de 6 horas de GPU en RTX 4090 48 GB sobre 89.000 pares para calibrar presupuestos en réplicas de experimentos similares.

## Benchmarks y rendimiento

| Metrica | CA-SparseCross v12 | Profesor T5 |
|---|---|---|
| ε-MSE en alto ruido | 0,00044 | 0,0003 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible.

## Requisitos de hardware

- El entrenamiento se realizó en una RTX 4090 de 48 GB, por lo que ese perfil de VRAM es el mínimo documentado para reproducir el pipeline.
- El checkpoint entrenable ocupa 543,9 M de parámetros en float32, aproximadamente 2,2 GB, pero requiere cargar además Qwen3-8B, PixArt-α, T5-XXL y el VAE, cuyos pesos no se incluyen y deben descargarse por separado.
- Al sumar los modelos base, se recomienda una GPU con al menos 48 GB de VRAM para inferencia y evaluación; no se dispone de estimaciones para cuantizaciones menores.
- No cabe en GPUs de consumo con 8-16 GB en la configuración documentada, dado que los pesos base no están cuantizados.
- Opciones de despliegue: los scripts del repositorio (`casparse_eval.py`, `casparse_demo.py`) sobre PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CA-SparseCross v12 | 543,9 M entrenables + bases externos | No disponible | Genera solo texturas (fallo declarado) | Apache 2.0 | Hugging Face |
| PixArt-α XL/2 | No disponible en la información | No disponible | Modelo de difusión funcional de referencia | No disponible en la información | Repositorio original |
| Qwen3-8B | 8.000 M | No disponible en la información | LLM funcional de referencia | No disponible en la información | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; los modelos citados se incluyen solo como componentes del sistema y no como alternativas equivalentes.

## Limitaciones y advertencias

- El propio autor declara que el peso no tiene valor práctico: la generación desde ruido puro produce texturas sin estructura semántica.
- No incluye los pesos de Qwen3-8B, PixArt-α, T5-XXL ni el VAE; sin descargarlos según `setup_env.sh` o `scripts/casparse_download_assets.py`, el checkpoint es inutilizable.
- El entrenamiento se limitó a 4000 pasos en la fase 3 y a 89.000 pares imagen-texto, un volumen reducido que puede explicar parte del fallo.
- La brecha de ε-MSE frente al profesor T5 (0,00044 frente a 0,0003) indica una condicionación menos fiable que la estándar.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje desplegable.
- La licencia Apache 2.0 permite uso comercial del checkpoint, pero al no ser funcional para generación, esa permisión carece de aplicación práctica.
- No debe utilizarse en producción ni presentarse como un modelo de generación de imágenes operativo.

## Enlaces

- Hugging Face: https://huggingface.co/jinlei665/casparse-v12
- Repositorio del proyecto: https://github.com/jinlei665/casparse-llm-diffusion
- Informe completo: https://github.com/jinlei665/casparse-llm-diffusion/blob/main/docs/casparse_report.md
