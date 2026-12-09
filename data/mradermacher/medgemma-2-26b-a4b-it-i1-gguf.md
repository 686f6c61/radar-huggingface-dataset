# mradermacher/medgemma-2-26B-A4B-it-i1-GGUF

## Resumen

MedGemma 2 26B A4B IT es un modelo multimodal especializado en el ámbito médico, desarrollado originalmente por Google. Esta ficha concreta corresponde a la versión cuantizada en formato GGUF publicada por el usuario mradermacher bajo el identificador `mradermacher/medgemma-2-26B-A4B-it-i1-GGUF`. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 25.233.142.046 parámetros totales, lo que lo sitúa en la categoría de modelos de gran tamaño con activación dispersa, pensados para inferencia eficiente en hardware de gama alta.

La relevancia de esta publicación radica en que pone a disposición de la comunidad un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K) generadas con calibración imatrix, lo que permite ejecutar un modelo médico de más de 25.000 millones de parámetros en configuraciones de memoria reducidas. El repositorio ocupa 137,5 GB y contiene múltiples variantes de cuantización, orientadas a despliegues locales mediante llama.cpp y herramientas compatibles.

No obstante, la información pública disponible sobre esta ficha es muy limitada: no se especifican la licencia, los idiomas soportados ni los detalles de entrenamiento en la model card del repositorio. Los datos técnicos que se presentan a continuación proceden del recuento real de parámetros del safetensors y de la referencia al modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según modelo base de Google |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es `google/medgemma-2-26B-A4B-it`, un modelo médico multimodal de Google construido sobre una arquitectura de mezcla de expertos con aproximadamente 25.230 millones de parámetros totales. La nomenclatura "A4B" sugiere un diseño con alrededor de 4.000 millones de parámetros activos por token, aunque este dato no se confirma en la información disponible. Al tratarse de una variante "it" (instruction-tuned), se infiere un ajuste por instrucciones orientado a tareas conversacionales y clínicas.

Las cuantizaciones de este repositorio se han generado con calibración imatrix (importance matrix), una técnica que pondera la importancia de cada peso durante la cuantización para minimizar la pérdida de calidad en comparación con la cuantización uniforme. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset médico, ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en el dominio médico, según el ajuste de instrucciones del modelo base.
- Procesamiento multimodal: el modelo base es un modelo médico con capacidades de visión, aunque no se detalla su alcance en la información disponible.
- Razonamiento clínico y respuesta a preguntas médicas, derivado del entrenamiento especializado del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente clínico de apoyo a la decisión: el modelo puede responder consultas médicas estructuradas y razonar sobre casos clínicos, aprovechando su ajuste por instrucciones y su especialización en el dominio sanitario.
- Triaje conversacional en atención primaria: con una cuantización Q4_K_M o Q5_K_M, puede desplegarse en un servidor con GPU única para gestionar conversaciones multi-turno de orientación inicial, siempre con supervisión profesional.
- Análisis de informes y literatura médica: el modelo base multimodal permite procesar texto clínico extenso y, potencialmente, imágenes asociadas, útil para resumir historiales o extraer entidades relevantes.
- Educación médica y simulación de casos: las cuantizaciones de menor tamaño (IQ2, Q3) permiten ejecutar el modelo en estaciones de trabajo para generar escenarios de práctica y preguntas de evaluación.
- Investigación en procesamiento de lenguaje clínico: la disponibilidad de múltiples cuantizaciones facilita experimentos de evaluación comparativa de calidad frente a tamaño en entornos con recursos limitados.
- Despliegue en entornos con privacidad estricta: al ejecutarse localmente mediante llama.cpp, los datos de pacientes no salen del perímetro de la organización, lo que resulta adecuado para cumplimiento normativo.
- Prototipado rápido de aplicaciones médicas: la variedad de cuantizaciones permite iterar desde pruebas en CPU hasta producción en GPU sin cambiar de modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Una Q4_K_M de un modelo de ~25.000 millones de parámetros requiere aproximadamente 15-16 GB de VRAM; Q6_K rondaría los 21-22 GB; las variantes IQ2/IQ3 podrían situarse en el rango de 8-12 GB.
- GPU recomendadas: para cuantizaciones altas (Q5_K_M, Q6_K), se recomienda una RTX 4090 (24 GB) o una A100/H100 para despliegues concurrentes. Para cuantizaciones medias (Q4_K_M), una RTX 3090 o RTX 4090 es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB para cuantizaciones Q4 y superiores; las variantes IQ2/IQ3 podrían ejecutarse en GPUs de 12 GB con offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it (este, GGUF) | 25,2 B (MoE) | no disponible | no disponible | GGUF | Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | 25,2 B (MoE) | no disponible | no disponible | safetensors | Hugging Face |
| Alternativas médicas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; es imprescindible consultar la licencia del modelo base de Google antes de cualquier uso comercial.
- Al ser un modelo médico, existe riesgo elevado de alucinación en recomendaciones clínicas; no debe utilizarse como sustituto del juicio profesional sanitario.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q3) pueden degradar notablemente la calidad de las respuestas, especialmente en tareas de razonamiento médico complejo.
- No se especifican los idiomas soportados; el rendimiento en castellano no está garantizado ni documentado.
- No se dispone de información sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad clínica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de las cuantizaciones publicadas.
- La fecha de creación (2026-12-09) y la ausencia de pipeline declarado generan incertidumbre sobre el mantenimiento y la verificación del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
