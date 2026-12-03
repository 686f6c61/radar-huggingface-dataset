# mradermacher/PITA-Gemma-4-31B-it-GGUF

## Resumen

PITA-Gemma-4-31B-it es un modelo de lenguaje especializado en salud mental, trabajo social, intervención en crisis y apoyo psicológico, desarrollado originalmente por JohnWang10086 a partir de la familia Gemma. La versión aquí descrita es una cuantización GGUF estática realizada por mradermacher, pensada para facilitar el despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo cuenta con 30.697.345.596 parámetros totales (aproximadamente 31B) y está etiquetado para tareas de triaje clínico, consejería y soporte psicológico. Su licencia es Apache 2.0, lo que permite uso comercial, y declara soporte únicamente para inglés. El repositorio GGUF ocupa 211,9 GB e incluye 11 variantes de cuantización desde Q2_K hasta Q8_0, además de una versión IQ4_XS.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de dominio sanitario especializado sin necesidad de infraestructura de GPU de gran escala, aunque con las cautelas propias de cualquier sistema de IA aplicado a contextos clínicos y de crisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Gemma; detalles no publicados en la informacion disponible) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); versiones ponderadas/imatrix en repositorio i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. El modelo base es JohnWang10086/PITA-Gemma-4-31B-it, del que se infiere una arquitectura transformer heredada de la familia Gemma, pero no se confirman detalles como número de capas, dimensiones ocultas, mecanismos de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas del modelo (mental-health, social-work, crisis-hotline, counseling, psychological-support, clinical-nlp, triage) sugieren un ajuste fino orientado a dominios clínicos y de intervención social, pero no se especifican los datos ni la metodología empleados. La cuantización GGUF fue realizada por mradermacher con quantize_version 2 y convert_type hf, generando pesos estáticos a partir del modelo original en transformers.

## Capacidades

- Generación de texto conversacional orientada a diálogo de apoyo psicológico y consejería.
- Capacidades de triaje clínico y clasificación de situaciones de crisis (según etiquetas del modelo).
- Soporte para conversaciones multi-turno en contextos de atención a la salud mental.
- Especialización declarada en trabajo social y soporte psicológico.
- Capacidad de respuesta en inglés únicamente.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Triaje inicial en líneas de crisis: el modelo puede clasificar y priorizar consultas entrantes según su gravedad, apoyándose en su ajuste específico para triage y crisis-hotline, aunque siempre bajo supervisión humana.
- Primer contacto en servicios de atención psicológica: generación de respuestas empáticas y estructuradas en conversaciones multi-turno para orientar al usuario hacia recursos adecuados.
- Formación y simulación de consejeros: uso del modelo como interlocutor simulado en entornos de entrenamiento para profesionales de trabajo social y psicología.
- Apoyo a la documentación clínica: resumen y estructuración de notas de sesión o registros de intervención en inglés, aprovechando su especialización en clinical-nlp.
- Chatbot de acompañamiento emocional: despliegue en aplicaciones de bienestar con cuantizaciones Q4_K_M o Q5_K_M para equilibrio entre calidad y requisitos de hardware.
- Investigación en NLP clínico: evaluación de modelos especializados frente a modelos generalistas en tareas de detección de riesgo y respuesta empática.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF, puede ejecutarse en estaciones de trabajo con GPU de consumo para prototipos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de archivo como referencia mínima, más overhead de contexto y KV cache):
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
- GPU recomendadas: no disponible de forma explícita; por tamaño, las cuantizaciones Q4 requieren GPUs con 24 GB o más (RTX 3090/4090, A10, L4) o reparto entre GPU y CPU; Q8_0 requiere ~32 GB o más (A100 40GB, RTX A6000).
- Cabe en GPU de consumo: sí, las cuantizaciones Q2_K a Q4_K_M en GPUs de 16-24 GB; las de mayor tamaño pueden requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los quants ponderados/imatrix están en el repositorio i1-GGUF de mradermacher.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que, por tamaño (~31B) y licencia Apache 2.0, es comparable en categoría a otros modelos abiertos de rango 30B, pero no se aportan datos de rendimiento que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| PITA-Gemma-4-31B-it | ~30,7B | no disponible | Apache 2.0 | Salud mental / trabajo social |
| Alternativas de rango 30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en salud mental: no debe utilizarse como sustituto de profesionales sanitarios ni para diagnóstico o tratamiento autónomo.
- Riesgo elevado de alucinación en contextos clínicos; requiere supervisión humana y protocolos de escalado en situaciones de crisis.
- Solo soporta inglés; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad, lo que incrementa la incertidumbre para uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del despliegue en contextos sanitarios recae en el integrador.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de las respuestas, especialmente en matices emocionales y clínicos.
- No se dispone de información sobre longitud de contexto, lo que limita la planificación de conversaciones largas.
- El repositorio tiene pocas descargas (3041) y un solo like, lo que sugiere escasa validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PITA-Gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/JohnWang10086/PITA-Gemma-4-31B-it
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/PITA-Gemma-4-31B-it-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#PITA-Gemma-4-31B-it-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
