# downieda/vetted-lm

## Resumen

Vetted-LM es un modelo de clasificación y explicación de ofertas de empleo fraudulentas, desarrollado por el equipo Heckers (Kushagra Gupta y Tisha Jain) para el AI BuildFest 2026 (PS-01: detección inteligente de oportunidades de empleo y prácticas fraudulentas). Se trata de un ajuste fino supervisado del modelo base Qwen/Qwen3-4B-Base mediante la plataforma Adaption AutoScientist, y su salida no es una simple etiqueta binaria, sino un objeto JSON con un veredicto (`likely_scam`, `suspicious` o `looks_legit`), una puntuación de riesgo de 0 a 100 y una lista de señales de alarma que citan literalmente fragmentos del anuncio, cada una con una justificación breve y un consejo práctico.

El problema que aborda es concreto: los anuncios de empleo falsos, especialmente los dirigidos a candidatos en India (tarifas de registro, "tareas de Telegram", cartas de oferta falsificadas, roles de "procesador de pagos" usados como mulas de dinero). El modelo incorpora un mecanismo de verificación que comprueba cada cita contra el texto original del anuncio, de modo que no puede citar evidencia inexistente, lo que reduce el riesgo de alucinación en la justificación.

Es relevante ahora porque combina un modelo base pequeño y abierto (4B parámetros, licencia Apache 2.0) con un pipeline de datos generado y curado mediante herramientas de Adaption, y porque su enfoque explicable (citas verificadas) es directamente desplegable en flujos de moderación de portales de empleo. En el momento de redactar esta ficha, el autor indica que los pesos y los resultados de evaluación se publicarán cuando finalice la ejecución de AutoScientist, por lo que la disponibilidad efectiva de los pesos no está confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Base); ajuste fino supervisado con Adaption AutoScientist |
| Parametros totales | 4 000 millones (4B), segun el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Qwen3-4B-Base; el autor no la especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el autor indica que los pesos se publicaran al finalizar la ejecucion de AutoScientist) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de 4B parámetros, y se ajusta mediante Adaption AutoScientist, la plataforma del autor para generar datos y entrenar adaptaciones. La model card describe el conjunto de entrenamiento con 4 471 filas, construido exclusivamente con herramientas de Adaption: por un lado, EMSCAD (17 880 anuncios reales, licencia CC0), mejorado con Adaptive Data, descartando las filas en las que la reescritura cambiaba la etiqueta humana; por otro, patrones de estafa de India 2026 (tarifas de registro, empleos de tareas en Telegram, cartas de oferta falsas, roles de "procesador de pagos" para mulas de dinero) junto con negativos legítimos difíciles, generados con Invent-a-Dataset.

La innovación destacable no está en la arquitectura, sino en el formato de salida y en la verificación: el modelo devuelve JSON estructurado con veredicto, puntuación de riesgo y señales de alarma, y cada cita se contrasta contra el texto del anuncio para impedir que el modelo cite evidencia que no existe. No se documentan en la información disponible detalles sobre número total de tokens de entrenamiento, composición exacta del dataset final, ni si se aplicaron etapas de RLHF o DPO; el autor tampoco publica aún los resultados de evaluación.

## Capacidades

- Clasificación de anuncios de empleo y prácticas en tres categorías: `likely_scam`, `suspicious` y `looks_legit`.
- Puntuación de riesgo de 0 a 100 asociada al veredicto.
- Generación de señales de alarma con citas literales del anuncio ("word for word"), cada una con una razón de una línea y un consejo práctico.
- Verificación de citas contra el texto original, lo que impide citar evidencia inexistente.
- Salida estructurada en JSON, apta para integración en pipelines.
- Capacidades multilingües: no disponible; el modelo está entrenado y declarado solo para inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Moderación de un portal de empleo: el modelo recibe el texto del anuncio y devuelve un veredicto con puntuación de riesgo, lo que permite priorizar la revisión humana de los anuncios marcados como `likely_scam` o `suspicious`.
- Filtro previo en un marketplace de prácticas: integrado en el formulario de publicación, bloquea o advierte automáticamente sobre patrones conocidos (tarifas de registro, tareas en Telegram) antes de que el anuncio sea visible.
- Asistencia al candidato: un chatbot o extensión de navegador puede analizar una oferta recibida por correo y devolver las señales de alarma citadas textualmente, con consejos prácticos, para que el usuario decida con información.
- Análisis de bandeja de entrada: procesamiento por lotes de ofertas recibidas para etiquetar y clasificar automáticamente las sospechosas, con la puntuación de riesgo como criterio de ordenación.
- Investigación y periodismo de datos: extracción de patrones de fraude a partir de las citas y señales de alarma generadas sobre corpus de anuncios, para estudios sobre estafas laborales.
- Cumplimiento y auditoría: registro de veredictos y citas verificadas como evidencia documental en procesos de revisión de contenidos o reclamaciones de usuarios.
- Formación y concienciación: generación de ejemplos explicados de anuncios fraudulentos con las señales de alarma resaltadas, para materiales de formación de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica en la model card que los pesos y los resultados de evaluación se añadirán cuando finalice la ejecución de AutoScientist, y advierte que las puntuaciones sobre conjuntos de prueba sintéticos serán optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 4B parámetros en precisión completa requiere del orden de 8-16 GB de VRAM, y en cuantización de 4 bits puede situarse en torno a 3-4 GB, pero el autor no publica cifras ni formatos de cuantización.
- GPU recomendadas: no disponible; por tamaño del modelo base, cabría esperar GPUs de consumo como RTX 3060/4060/4090 y GPUs de datacenter (A100, H100) para despliegues con concurrencia, pero no hay datos del autor.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del modelo base (4B) lo hace plausible, pero la disponibilidad de pesos no está confirmada.
- Opciones de despliegue: no disponible; el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características estructurales frente a alternativas de la misma categoría (modelos pequeños ajustados para clasificación de texto).

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Vetted-LM | 4B | no disponible | Deteccion explicable de ofertas de empleo fraudulentas (JSON con citas verificadas) | Apache 2.0 | No confirmada (pendiente de publicacion) |
| Qwen3-4B-Base | 4B | no disponible en esta ficha | Modelo base generalista | Apache 2.0 | Publico en Hugging Face |
| Clasificadores BERT/RoBERTa ajustados para fraude | 100-400M tipicamente | 512 tokens tipicamente | Clasificacion binaria o multiclase, sin explicacion citada | Variable (MIT, Apache 2.0) | Publicos en Hugging Face |

La diferencia principal frente a clasificadores pequeños es el formato de salida explicable con citas verificadas y la puntuación de riesgo; frente al modelo base, la especialización en la tarea. No hay datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Carácter advisory: el modelo señala riesgo, no prueba fraude; no debe usarse como decisión automática sin revisión humana.
- Entrenado solo con anuncios en inglés; su rendimiento fuera de ese idioma no está documentado.
- Parte de los datos de entrenamiento es sintética (Invent-a-Dataset), por lo que las puntuaciones sobre conjuntos de prueba sintéticos son optimistas; el autor remite al repositorio para resultados sobre anuncios reales.
- Enfoque geográfico: los patrones de estafa incorporados son específicos de India 2026, lo que puede limitar la generalización a otros mercados.
- Riesgo de alucinación: mitigado por la verificación de citas, pero no eliminado; el veredicto y la puntuación de riesgo no tienen garantía de verificación equivalente.
- Sesgos conocidos: no disponible.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos de entrenamiento (EMSCAD es CC0; el resto de datos generados por Adaption no detalla términos).
- Disponibilidad: en el momento de la ficha, los pesos y la evaluación no están publicados, por lo que no es desplegable en producción.
- Madurez: proyecto de hackathon (AI BuildFest 2026) con 0 descargas y 0 likes en Hugging Face; sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/downieda/vetted-lm
- Demo: https://kushagragupta2005.github.io/vetted/
- Código, pipeline y registros de Adaption: https://github.com/kushagragupta2005/vetted
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset EMSCAD (referenciado): https://huggingface.co/datasets/victor/real-or-fake-fake-jobposting-prediction
