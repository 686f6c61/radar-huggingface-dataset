# cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed43

## Resumen

`exp42-ctc-b2-p3ft-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una arquitectura Vision Transformer (ViT) con cabecera CTC, desarrollado por el usuario `cyttic`. Forma parte de los experimentos del autor (serie exp42) sobre lectura de manuscritos históricos, en concreto sobre el corpus Pinkas (registros comunitarios manuscritos hebreos del proyecto de Rabaev, Kurar Barakat y El-Sana, publicado en Zenodo en 2019).

El modelo parte del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed43` y se ajusta finamente con 564 líneas reales del conjunto Pinkas procedentes de 18 páginas de adaptación, con semilla 43. El resultado es un lector especializado en líneas de texto manuscrito, no un modelo generativo de propósito general: no está pensado para chat, generación de texto ni razonamiento.

Su relevancia es acotada y experimental (0 descargas, 0 likes a fecha de la última actualización) y sirve como referencia reproducible para tareas de transcripción de manuscritos con métricas publicadas (CER 0,2302 y WER 0,6665 en 3 páginas de desarrollo). El tamaño de pesos completo es de 87.279.756 parámetros y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de líneas de texto |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de OCR por línea, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precisión original) |
| Idiomas soportados | No disponible en metadatos (el corpus de entrenamiento es Pinkas, manuscrito hebreo histórico) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas típico en OCR manuscrito: un codificador ViT sobre la imagen de la línea de texto y una cabecera de conexión temporal CTC que produce la secuencia de caracteres sin segmentación previa. El nombre del checkpoint (`ctc-b2-k18-s43`) indica batch 2, 18 páginas de adaptación y semilla 43, coherentes con la descripción de la model card.

El entrenamiento parte de `cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed43` y se continúa con 564 líneas reales de 18 páginas de Pinkas. No se documentan en la información disponible el número total de tokens, la composición completa del dataset, ni si hubo RLHF, DPO u otra etapa de alineación; en un modelo CTC de OCR estas etapas no son habituales. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto (OCR) sobre líneas de manuscrito, con decodificación voraz (greedy) tal y como se reporta en la evaluación de desarrollo.
- Salida de secuencia de caracteres mediante CTC, sin necesidad de segmentación manual de palabras.
- Especialización en líneas manuscritas del corpus Pinkas (registros comunitarios hebreos históricos).
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión general ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de registros comunitarios (Pinkas) para su incorporación a catálogos digitales, aprovechando la especialización en ese corpus concreto.
- Proyectos de investigación en humanidades digitales: generación de transcripciones iniciales que después revisan paleógrafos, con métricas de CER/WER ya publicadas para calibrar el esfuerzo de corrección humana.
- Línea base reproducible para experimentos: el checkpoint incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y comparar mejoras sobre el mismo conjunto de desarrollo.
- Evaluación de técnicas de adaptación de dominio: el nombre del modelo (`pinkasadapt`) sugiere su uso como referencia para medir el efecto del ajuste fino con 18 páginas y 564 líneas sobre un modelo base entrenado con datos sintéticos o generados.
- Filtrado y pre-anotación de corpus: uso del modelo para sugerir transcripciones en bruto y priorizar qué páginas requieren revisión humana, dado que el WER de 0,6665 indica alta tasa de error a nivel de palabra.
- Integración en pipelines de OCR de manuscritos: sustitución o comparación frente a lectores genéricos en un flujo por línea, siempre que el dominio de entrada se parezca a las páginas de adaptación.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2302 |
| WER (Word Error Rate) | 0,6665 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 87.279.756 parámetros en fp32 se estiman unos 350 MB solo de pesos, más activaciones y memoria del codificador ViT según la resolución de las líneas.
- Las estimaciones de VRAM son orientativas y no están publicadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y también en GPU de servidor (A100, H100) sin necesidad de paralelismo.
- Opciones de despliegue: no documentadas. Al ser safetensors y un modelo ViT+CTC, requiere un framework de OCR compatible con esa arquitectura; no se menciona integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se listan modelos comparables con métricas sobre el mismo conjunto de desarrollo de Pinkas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: no permite uso comercial y obliga a compartir igual las obras derivadas. Restrictiva para productos comerciales.
- WER elevado (0,6665) y CER moderado (0,2302) sobre solo 3 páginas de desarrollo (108 líneas): el rendimiento puede no generalizar a otras páginas, estilos de escritura o condiciones de captura distintas.
- Entrenamiento con un conjunto pequeño de adaptación (564 líneas, 18 páginas): riesgo alto de sobreajuste a ese dominio concreto.
- Idiomas soportados no declarados en los metadatos; no debe asumirse que funcione fuera del dominio Pinkas.
- Riesgo de alucinación de caracteres en zonas de bajo contraste o degradación, propio de una cabecera CTC sin modelo de lenguaje de corrección.
- El modelo no es generativo ni conversacional; no debe usarse para tareas fuera de OCR de líneas.
- Metadatos pobres (0 descargas, 0 likes, sin información de pipeline ni de idiomas): incertidumbre sobre reproducibilidad y mantenimiento.
- La evaluación con "contraste estirado" sugiere dependencia del preprocesado de imagen; sin ese preprocesado el rendimiento puede degradarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed43
- Checkpoint base citado: `cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed43` (referencia en la model card)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), citado en la model card; no se incluye URL directa en la información disponible.
