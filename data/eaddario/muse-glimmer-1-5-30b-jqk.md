# eaddario/Muse-Glimmer-1.5-30B-JQK

## Resumen

Muse-Glimmer-1.5-30B-JQK es una cuantización experimental en formato GGUF del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario eaddario. El modelo base cuenta con 30 000 millones de parámetros (27 854 794 240 según los metadatos del Hub) y está orientado a flujos agenticos y tareas de programación, con soporte nativo de entradas de imagen y vídeo y una ventana de contexto superior a 1 000 000 de tokens.

La cuantización emplea una metodología propia denominada "degrade-one Delta-KL", que mide la distorsión en divergencia de Kullback-Leibler tensor por tensor para asignar un presupuesto global de bits por peso (bpw) o de tamaño de archivo. Además, introduce dos tipos de cuantización propuestos y todavía no integrados en la rama principal de llama.cpp: IQ_NL (PR #27322) y JQ_K (PR #30715).

El interés de esta publicación es técnico y experimental: permite obtener pesos GGUF ajustados a un presupuesto de VRAM arbitrario, pero requiere un fork específico del runtime y no dispone todavía de validación pública de calidad comparable a cuantizaciones de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base descrito como causal language model con encoder de percepción dedicado; se hereda la arquitectura Muse Glimmer 1.0) |
| Parametros totales | 27 854 794 240 (según metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | Más de 1 000 000 de tokens (según la model card del modelo base) |
| Tipos de cuantizacion | GGUF con tipos propuestos IQ_NL y JQ_K; sonda de medición delta-KL con q2_K (o q4_0 si la longitud de fila no es múltiplo de 256) |
| Idiomas soportados | Inglés (tag `language: en` en la model card; el campo de idiomas del Hub aparece como no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado a partir de F16 convertido desde safetensors) |

## Arquitectura y entrenamiento

No se dispone de detalles técnicos directos del modelo base más allá de la descripción del autor original: un modelo de lenguaje causal de 30 000 millones de parámetros con un encoder de percepción dedicado, construido sobre la arquitectura Muse Glimmer 1.0. La model card cita entrenamiento con contexto extendido, destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia local. No se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El repositorio publica una cuantización, no un entrenamiento. El proceso declarado por el autor de la cuantización es: conversión de safetensors a GGUF en F16, estimación de perplejidad base sobre wikitext-2-raw-v1 con guardado de logits, recolección de una imatrix con `llama-imatrix --dkl-probe` (que mide, tensor a tensor, la distorsión KL respecto al modelo sin cuantizar), y asignación de presupuesto mediante `--target-bpw` o `--target-size`. Todo el proceso se apoya en un fork de llama.cpp y en el dataset de calibración eaddario/imatrix-calibration.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento orientado a tareas agenticas y multiturno, con trazas de razonamiento y secuencias de llamadas a herramientas más concisas según la documentación del modelo base.
- Programación y tareas de codificación multietapa.
- Soporte multimodal nativo de imagen y vídeo en el modelo base (la model card de la cuantización no detalla cómo se preserva el encoder de percepción tras la cuantización).
- Manejo de contexto largo, superior a 1 000 000 de tokens según el autor original.
- No se documenta explícitamente soporte de function calling en esta publicación; debe verificarse en el modelo base.

## Casos de uso

- Asistentes de programación en local: el presupuesto de bits por peso ajustable permite encajar la cuantización en la VRAM exacta disponible de una estación de trabajo, manteniendo el contexto largo para repositorios completos.
- Flujos agenticos de múltiples pasos en escritorio: el modelo base está diseñado para secuencias de tool calls concisas, lo que reduce el coste por tarea en entornos de hardware de consumo.
- Análisis de documentos extensos: con más de 1 000 000 de tokens de contexto, la cuantización sirve para resumir o consultar corpus largos en una sola pasada.
- Investigación en cuantización: el repositorio es útil para reproducir la metodología delta-KL, comparar IQ_NL/JQ_K frente a tipos estándar y medir KL y perplejidad bajo un presupuesto de archivo dado.
- Despliegue en hardware heterogéneo: al aceptar `--target-size`, se puede generar una variante distinta para cada perfil de VRAM (portátil, sobremesa, servidor pequeño) sin reentrenar.
- Evaluación de pipelines multimodales: si el encoder de percepción se preserva, resulta apto para prototipos de comprensión de imagen y vídeo en local, aunque esta capacidad debe validarse empíricamente en la variante cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor describe en la model card que el pipeline de evaluación incluye perplejidad, divergencia KL, ARC (Easy y Challenge), GPQA-Diamond, HellaSwag, MMLU-Redux, TruthfulQA y WinoGrande, pero no incluye cifras en el texto facilitado.

## Requisitos de hardware

- VRAM estimada: no disponible en cifras concretas. Con 27 854 794 240 parámetros, una cuantización a 4 bpw ocuparía aproximadamente entre 14 y 16 GB de pesos, y a 8 bpw en torno a 28 GB; el tamaño exacto debe consultarse en la variante concreta dentro del repositorio (273,6 GB en total, que agrupa varias cuantizaciones).
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, una cuantización baja en bpw es apta para GPU de consumo con 16 GB o más (por ejemplo RTX 4080/4090, RTX 3090); las variantes de mayor bpw requieren A6000, A100 o H100.
- GPU de consumo: previsiblemente sí para las variantes de menor bpw, pero el dato no está confirmado en la información disponible.
- Opciones de despliegue: exclusivamente mediante el fork de llama.cpp referenciado por el autor, porque los tipos IQ_NL y JQ_K no están en la rama principal. No hay soporte anunciado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El modelo base menciona decodificación especulativa para acelerar la inferencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| eaddario/Muse-Glimmer-1.5-30B-JQK | 27,85 B (metadatos) | Más de 1 M tokens (según modelo base) | Apache-2.0 | GGUF experimental, solo con fork de llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B | 27,85 B (metadatos) | Más de 1 M tokens | Apache-2.0 | Modelo base original |
| Cuantizaciones de referencia (Bartowski, Unsloth, ISTA DAS Lab) | No disponible | No disponible | Depende del modelo base | No se especifican variantes para este modelo base |

No se dispone de datos de rendimiento de ninguna de las alternativas para este modelo concreto.

## Limitaciones y advertencias

- El propio autor marca los archivos como experimentales y requiere leer la advertencia antes de usarlos.
- Los tipos de cuantización IQ_NL y JQ_K solo son generables y utilizables con el fork de llama.cpp indicado en el repositorio; no funcionan en versiones estándar del runtime.
- El idioma declarado es únicamente inglés; el comportamiento en castellano no está verificado.
- La conversión de BF16 a F16 puede introducir clipping por desbordamiento o subnormales a cero en pesos pequeños; el autor declara validar el clipping antes de convertir, pero subraya que las diferencias en perplejidad y KL dependen del modelo.
- No hay resultados de benchmarks públicos en la información disponible para esta cuantización, por lo que la degradación de calidad respecto al modelo base no es cuantificable desde los datos dados.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta cuantización; el modelo está optimizado para uso agentico y de código, por lo que conviene validar las salidas en producción.
- Licencia Apache-2.0, permisiva para uso comercial, siempre que se cumplan las condiciones de atribución.
- El repositorio ocupa 273,6 GB, lo que implica descargar múltiples variantes o usar filtros por archivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eaddario/Muse-Glimmer-1.5-30B-JQK
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de calibración de imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Paper de referencia (arXiv 2311.12022): https://arxiv.org/abs/2311.12022
- Pull request IQ_NL en llama.cpp (PR #27322): no disponible como URL directa en la información proporcionada
- Pull request JQ_K en llama.cpp (PR #30715): no disponible como URL directa en la información proporcionada
- Fork de llama.cpp y README con detalles de implementación: mencionados en la model card, sin URL directa en la información proporcionada
