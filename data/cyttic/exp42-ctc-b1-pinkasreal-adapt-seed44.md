# cyttic/exp42-ctc-b1-pinkasreal-adapt-seed44

## Resumen

El modelo `cyttic/exp42-ctc-b1-pinkasreal-adapt-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en manuscritos hebreos históricos, concretamente en los registros del Pinkas (libros de actas de las comunidades judías europeas de la Edad Moderna). Lo desarrolla el autor identificado como `cyttic` en el contexto de un experimento denominado "exp42" (piloto Pinkas), y se presenta como un lector CTC basado en arquitectura ViT (Vision Transformer) entrenado desde cero sobre líneas reales de texto manuscrito.

El modelo resuelve un problema muy concreto: la transcripción automática de líneas de escritura manuscrita hebrea en documentos históricos del corpus Pinkas, un dominio con caligrafía variable, abreviaturas y estado de conservación heterogéneo. Se ha ajustado sobre 564 líneas reales correspondientes a 18 páginas adaptadas del dataset, con un conjunto de desarrollo de 3 páginas (108 líneas) sobre el que reporta CER 0,3699 y WER 0,8725 en decodificación greedy con contraste estirado.

Su relevancia es acotada pero clara: es un artefacto de investigación reproducible (semilla 44, licencia MIT, pesos safetensors y predicciones de desarrollo publicadas) que sirve como línea base para OCR de manuscritos hebreos del corpus Pinkas y como punto de partida para experimentos de adaptación de dominio. No es un modelo de lenguaje generativo ni un asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabecera CTC para reconocimiento de líneas de texto manuscrito |
| Parámetros totales | 87.279.756 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión por línea, no de contexto textual) |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | Hebreo manuscrito (dominio Pinkas); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un ViT que procesa imágenes de líneas de texto y emite una secuencia de caracteres mediante una cabecera CTC (Connectionist Temporal Classification), lo que evita la necesidad de alineación carácter a carácter durante el entrenamiento. El modelo se ha entrenado "from scratch" (sin inicialización desde un checkpoint previo), con semilla 44, sobre 564 líneas reales de 18 páginas adaptadas del corpus Pinkas. El pipeline de preprocesado aplicado en desarrollo incluye estirado de contraste (contrast-stretched) y decodificación greedy.

Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de aumento de datos, curriculum o ajuste fino supervisado adicional. Tampoco se especifican innovaciones técnicas más allá del uso estándar de CTC sobre ViT.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en imágenes de líneas de documentos históricos del corpus Pinkas.
- Transcripción a nivel de línea con salida de secuencia de caracteres mediante decodificación CTC (greedy en la evaluación reportada).
- Adaptación a dominio específico: el ajuste se realiza sobre páginas "adapt" del corpus, lo que sugiere especialización en un subconjunto concreto de estilos caligráficos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multilingüe: está entrenado exclusivamente sobre hebreo manuscrito del dominio Pinkas.
- No dispone de modo "thinking", visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo puede transcribir líneas de registros Pinkas para alimentar bases de datos de investigación genealógica e histórica, aprovechando su especialización en esa caligrafía concreta.
- Línea base para experimentos de OCR de manuscritos hebreos: al publicar pesos, semilla y predicciones de desarrollo, permite comparar nuevas técnicas (nuevos preprocesados, aumentos de datos, arquitecturas) contra un punto de referencia reproducible con CER 0,3699.
- Etiquetado asistido (human-in-the-loop): las transcripciones generadas pueden servir como propuesta inicial que un paleógrafo corrige, reduciendo el coste de transcripción manual en corpus de gran volumen.
- Investigación en reconocimiento de escritura histórica: sirve para estudiar el efecto de la adaptación de dominio y del preprocesado de contraste en modelos CTC sobre ViT.
- Búsqueda y recuperación documental: una vez transcritas las líneas, se pueden indexar para búsqueda por nombre, fecha o topónimo en archivos comunitarios.
- Docencia y formación en humanidades digitales: el modelo y sus predicciones publicadas permiten ilustrar el flujo completo de un proyecto de OCR histórico (dataset, entrenamiento, métricas CER/WER, análisis de errores).

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Decodificación |
|---|---|---|---|
| CER | 0,3699 | Dev: 3 páginas, 108 líneas, contraste estirado | Greedy |
| WER | 0,8725 | Dev: 3 páginas, 108 líneas, contraste estirado | Greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros en safetensors (precisión original), el peso ocupa aproximadamente 0,35 GB; en FP32 serían unos 0,35 GB y en FP16 unos 0,17 GB, más el coste de activaciones de las imágenes de línea.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia por lotes pequeños; una RTX 3060, RTX 4090 o A100 funcionan sobradamente.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (GTX 1650 en adelante, orientativo).
- Opciones de despliegue: al ser un ViT+CTC, no es compatible con vLLM, llama.cpp, Ollama ni TGI (orientados a LLM); requiere un script de inferencia propio con PyTorch y transformers o un runtime de visión personalizado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-adapt-seed44 | 87,3 M | No aplica | OCR de líneas hebreas (Pinkas) | MIT | Hugging Face |
| TrOCR (variantes base/large) | 62 M - 558 M | No aplica | OCR de líneas (inglés, impreso/manuscrito) | MIT | Hugging Face |
| Modelos OCR históricos específicos de hebreo | No disponible | No aplica | OCR de manuscritos hebreos | Variable | No disponible |

No se dispone de comparativas publicadas con alternativas específicas para OCR de manuscritos hebreos del corpus Pinkas en la información proporcionada; los datos de TrOCR se incluyen solo como referencia de categoría y deben verificarse en sus model cards.

## Limitaciones y advertencias

- Rendimiento limitado: CER 0,3699 y WER 0,8725 en desarrollo indican que aproximadamente un 37 % de caracteres y un 87 % de palabras contienen errores; no es apto para transcripción automática sin revisión humana.
- Conjunto de evaluación muy pequeño (108 líneas, 3 páginas), por lo que las métricas tienen alta varianza y no garantizan generalización a otras páginas o manuscritos.
- Entrenado desde cero y sobre un dominio muy estrecho (18 páginas adaptadas del corpus Pinkas); probablemente no generaliza a otras caligrafías hebreas ni a otros períodos.
- No se documentan sesgos específicos, pero al ser un corpus histórico comunitario puede reflejar particularidades ortográficas y de abreviaturas del subconjunto elegido.
- Riesgo de alucinación de caracteres: la decodificación CTC greedy puede producir secuencias plausibles pero incorrectas en zonas de baja legibilidad.
- Licencia MIT permite uso comercial, pero el dataset de origen (Pinkas Dataset, Zenodo 2019) es CC-BY-4.0 y exige atribución; verificar el cumplimiento al redistribuir derivados.
- No dispone de model card extendida ni de documentación sobre preprocesado exacto de inferencia más allá de "contrast-stretched" y decodificación greedy.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-adapt-seed44
- Dataset de origen (Pinkas Dataset, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; no se proporciona URL directa en la información disponible)
- Repositorio del autor: no disponible
- Paper o blog asociado: no disponible
- Demo: no disponible
