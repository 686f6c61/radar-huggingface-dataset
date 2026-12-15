# EltoumKU/qwen35-08b-vision-distill

## Resumen

`EltoumKU/qwen35-08b-vision-distill` es un repositorio de Hugging Face publicado por el usuario EltoumKU que documenta un pipeline de destilación de capacidades visión-lenguaje desde un modelo profesor de gran escala (`deepseek-ai/DeepSeek-V4.1-Flash-1017`, descrito en la model card como un MoE multimodal de 763B parámetros con licencia MIT) hacia un modelo estudiante pequeño (`Qwen/Qwen3.5-0.8B`, 873M parámetros, ya multimodal). El objetivo declarado es obtener un modelo de visión compacto, cuantizado en GGUF, que pueda ejecutarse en un PC o en un teléfono Android mediante llama.cpp.

La model card no presenta un modelo entrenado con resultados finales, sino la metodología, los scripts y las decisiones de diseño de un pipeline de cuatro etapas: generación de trazas con el profesor, construcción de la mezcla de datos, SFT completo del estudiante y conversión a GGUF con proyector multimodal (`mmproj`). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia, idiomas ni pipeline.

Es relevante como referencia metodológica para quien quiera destilar capacidades de visión en modelos sub-1B con presupuesto reducido: la model card argumenta que, al partir de un estudiante que ya tiene codificador visual (ViT de Qwen3-VL), bastan menos de 1M de trazas frente a los 1-5M que requieren los estudiantes que arrancan sin visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo resultante; el estudiante base es Qwen3.5-0.8B con codificador visual Qwen3-VL ViT (`AutoModelForMultimodalLM`) |
| Parametros totales | 873M (estudiante base Qwen3.5-0.8B); el profesor DeepSeek-V4.1-Flash-1017 tiene 763B |
| Parametros activos | No disponible (el profesor es MoE, pero no se detalla el número de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card cita MIT para el profesor DeepSeek-V4.1-Flash-1017, pero no declara licencia del repositorio) |
| Formato de pesos | GGUF (texto) + `mmproj` (proyector de visión); el checkpoint intermedio de entrenamiento no se especifica |

## Arquitectura y entrenamiento

El pipeline de destilación se organiza en cuatro etapas. La etapa 1 (`01_generate_traces.py`) genera respuestas del profesor a partir de pares (imagen, pregunta) usando el enrutador de inferencia de Hugging Face, con caché de imágenes y reanudación. La etapa 2 (`02_build_mix.py`) deduplica, limita el número de muestras por fuente y añade un 14% de datos solo texto, publicando la mezcla en formato TRL. La etapa 3 (`03_train_sft.py`) realiza un ajuste fino supervisado completo (full-FT) de Qwen3.5-0.8B con `SFTTrainer` y pérdida solo en las respuestas del asistente, en una GPU de 24 GB (A10G). La etapa 4 (`04_convert_gguf.sh`) convierte el checkpoint a GGUF de texto y `mmproj` en Q8_0 y Q4_K_M.

Las decisiones técnicas documentadas incluyen: usar SFT sobre trazas del profesor en lugar de destilación on-policy, porque el `DistillationTrainer`/`GKDTrainer` de TRL requiere el profesor en local y el mismo tokenizador, algo inviable con un profesor de 763B con tokenizador distinto; mantener aproximadamente un 14% de datos solo texto y menos de un 0,05% de cadenas de razonamiento largas; limitar cada fuente a unas 20k muestras; y preferir filtrado por dificultad sobre filtrado de calidad. Las semillas de prompts provienen de imágenes reales de `HuggingFaceM4/the_cauldron` y `lmms-lab/LLaVA-Instruct-150K`, con respuestas regeneradas por el profesor. Se cita que el build de llama.cpp debe ser posterior al 2026-02-10 (PR #19468, arquitectura `qwen35`) y que el `mmproj` debe provenir del mismo checkpoint.

## Capacidades

- Generación de texto y respuestas a preguntas sobre imágenes (VQA), heredadas del estudiante multimodal y alineadas con el estilo del profesor.
- Conversión a GGUF con proyector de visión para inferencia en llama.cpp en PC y Android.
- Ajuste supervisado con pérdida solo en el turno del asistente, orientado a calidad de respuesta.
- Mezcla de entrenamiento con componente solo texto (14%) para preservar capacidades textuales.
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento explícito ni soporte de audio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de pipelines de destilación vision-lenguaje: el repositorio sirve como plantilla reproducible para medir el coste por traza del profesor antes de lanzar la generación completa, gracias al piloto de 200 trazas sobre `cauldron:DocVQA`.
- Asistentes de lectura de documentos en dispositivos móviles: el GGUF Q4_K_M (~0.55 GB) permite desplegar un modelo que responde preguntas sobre documentos e imágenes en un teléfono Android con llama.cpp.
- Clasificación y respuesta visual en el borde: al caber en cualquier PC o móvil, es adecuado para aplicaciones de accesibilidad que describen imágenes sin enviar datos a la nube.
- Investigación sobre destilación de estilo y alineación: las respuestas regeneradas por el profesor permiten estudiar la transferencia de estilo y precisión frente a etiquetas heredadas de datasets antiguos.
- Generación de datos sintéticos supervisados: la mezcla en formato TRL publicada como `EltoumKU/qwen35-08b-vision-distill-mix` puede reutilizarse para entrenar otros estudiantes pequeños.
- Prototipado rápido con presupuesto limitado: el coste estimado del pipeline completo (menos de 1 $ el piloto, 3-6 $ de entrenamiento en A10G-large) lo hace viable para laboratorios pequeños.
- Integración en flujos de CI/CD de modelos: los scripts de conversión y prueba de humo automatizan la generación de artefactos GGUF verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card propone como verificación una porción retenida de imágenes no vistas, evaluando las respuestas del estudiante contra las del profesor usando el propio profesor, además de comprobaciones manuales, y advierte de que la perplejidad en wikitext solo detecta regresiones y no calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el tamaño del GGUF es ~0.55 GB en Q4_K_M y ~1 GB en Q8_0, por lo que la huella es muy reducida.
- GPU recomendadas: no se especifican para inferencia; para el entrenamiento (full-FT de 0.8B en bf16) se indica 1×24 GB (A10G).
- Cabe en GPU de consumo: sí, según la model card el resultado cuantizado corre en cualquier PC o teléfono.
- Opciones de despliegue: llama.cpp (build posterior al 2026-02-10, PR #19468, arquitectura `qwen35`), con GGUF de texto y `mmproj` del mismo checkpoint.
- Latencia y throughput: no disponible.
- Costes estimados del pipeline: piloto de 200 trazas por debajo de 1 $ en tokens del proveedor; ejecución completa de 100k trazas ≈ 30-50M tokens de completion; entrenamiento ≈ 1-2 h/época en A10G-large a 1,50 $/h (≈ 3-6 $ por 2 épocas); conversión en CPU-basic (0,01 $/h) en menos de una hora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EltoumKU/qwen35-08b-vision-distill | 873M (estudiante base) | No disponible | Sí (Qwen3-VL ViT) | No disponible | Repositorio con 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B | 873M | No disponible | Sí | No disponible en la información | Modelo base en el Hub |
| unsloth/Qwen3.5-0.8B-GGUF | 873M | No disponible | No disponible | No disponible | Cuantizaciones GGUF de referencia citadas |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 763B (MoE) | No disponible | Sí | MIT | Profesor citado en la model card |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El repositorio no declara licencia; antes de uso comercial debe verificarse la licencia del modelo base Qwen3.5-0.8B y del profesor DeepSeek-V4.1-Flash-1017.
- No hay pesos entrenados publicados ni resultados de evaluación: el contenido es un pipeline y una metodología, no un modelo validado.
- Riesgo de alucinación inherente a modelos de 0.8B y a la destilación de trazas; la model card recomienda evaluación con imágenes no vistas y comprobaciones manuales.
- La evaluación con perplejidad en wikitext no es suficiente para medir calidad de tarea, según la propia model card.
- Dependencia de un build específico de llama.cpp (posterior al 2026-02-10, PR #19468) y de que el `mmproj` provenga del mismo checkpoint.
- Los costes y tamaños son estimaciones que deben medirse en el piloto; la generación de trazas se factura contra créditos de HF.
- No se documentan sesgos, idiomas soportados ni longitud de contexto del modelo resultante.

## Enlaces

- Repositorio del modelo: https://huggingface.co/EltoumKU/qwen35-08b-vision-distill
- Modelo profesor: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo estudiante base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantizaciones GGUF de referencia: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Dataset de mezcla citado: https://huggingface.co/datasets/EltoumKU/qwen35-08b-vision-distill-mix
- Datasets de semillas: `HuggingFaceM4/the_cauldron`, `lmms-lab/LLaVA-Instruct-150K`
- Precios de trabajos de Hugging Face: https://huggingface.co/docs/hub/jobs-pricing
- Referencias citadas: SmolVLM (arXiv 2504.05299), SAIL-VL (arXiv 2501.05952)
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
