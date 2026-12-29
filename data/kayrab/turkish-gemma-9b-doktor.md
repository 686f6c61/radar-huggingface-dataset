# kayrab/Turkish-Gemma-9b-Doktor

## Resumen

Turkish-Gemma-9b-Doktor es un ajuste fino (fine-tuning) del modelo base ytu-ce-cosmos/Turkish-Gemma-9b-v0.1, desarrollado por el usuario kayrab, que adapta un modelo Gemma 2 de 9.241.705.984 parámetros al dominio de la consulta médica en turco. El modelo responde preguntas de pacientes simulando el registro de un médico, entrenado sobre el conjunto de datos kayrab/patient-doctor-qa-tr-297929, compuesto por pares pregunta-respuesta de ámbito sanitario extraídos de plataformas online de salud.

La relevancia del modelo radica en su especialización: parte de un modelo base ya adaptado al turco (Turkish-Gemma-9b-v0.1, derivado de Gemma 2 de Google) y lo instruye para generar respuestas conversacionales en turco sobre síntomas, medicación y orientación sanitaria. Es un modelo de generación de texto con arquitectura Gemma 2 (transformer decoder-only), formato safetensors y compatible con transformers y text-generation-inference.

El uso previsto es exclusivamente de investigación y educación, con una advertencia ética explícita en la model card: no sustituye diagnóstico, tratamiento ni consejo médico profesional y no debe emplearse sin supervisión clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 2 (transformer decoder-only, según modelo base gemma2) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas estándar no documentadas por el autor) |
| Idiomas soportados | Turco (tr) |
| Licencia | Gemma (etiquetada como "other", license_name: gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva del base ytu-ce-cosmos/Turkish-Gemma-9b-v0.1, que a su vez es un ajuste de Gemma 2 de Google. La arquitectura corresponde a un transformer decoder-only de tipo Gemma 2 con 9.241.705.984 parámetros totales. El ajuste fino se llevó a cabo con la herramienta unsloth, según las etiquetas de la model card, sobre el dataset kayrab/patient-doctor-qa-tr-297929, que contiene 297.929 pares de pregunta-respuesta paciente-doktor en turco recopilados de plataformas online de salud.

No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, la aplicación de RLHF/DPO ni innovaciones técnicas adicionales específicas del ajuste. La model card proporciona ejemplos de generación con decodificación voraz (greedy decoding, `max_new_tokens=512`), pero no describe el proceso de entrenamiento ni hiperparámetros.

## Capacidades

- Generación de texto conversacional en turco con registro de médico.
- Respuesta a preguntas de pacientes sobre síntomas, medicación y orientación sanitaria básica.
- Preguntas y respuestas de un solo turno (question-answering); la model card no documenta soporte explícito de conversaciones multi-turno ni manejo de contexto largo.
- Capacidades de razonamiento médico básico: los ejemplos muestran discusión de diagnóstico diferencial (infección viral vs. bacteriana), referencias a constantes analíticas (CBC, leucocitos, neutrófilos) y recomendaciones de consulta especializada.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión ni audio.
- Capacidad multilingüe limitada al turco (lang: tr); no se declara soporte de otros idiomas.

## Casos de uso

- Simulación formativa de consulta médica: estudiantes de medicina o enfermería en Turquía pueden practicar entrevistas clínicas preguntando al modelo sobre casos simulados y comparando sus respuestas con guías docentes, gracias al registro de médico que reproduce en turco.
- Investigación sobre question-answering en dominios sanitarios de bajo recurso: investigadores pueden evaluar el comportamiento de un Gemma 2 ajustado sobre un corpus de 297.929 pares QA en turco, midiendo sesgos, alucinaciones y calidad terminológica.
- Generación de borradores de material educativo sanitario en turco: el modelo puede redactar explicaciones divulgativas sobre enfermedades comunes (prediabetes, infecciones respiratorias), revisadas posteriormente por un profesional.
- Preprocesado de historiales o preguntas frecuentes de pacientes: clasificación y respuesta preliminar de consultas de un centro de salud turco en un entorno de prueba, siempre con revisión humana posterior.
- Punto de partida para ajustes adicionales especializados: al estar alineado en turco sanitario y publicado con licencia Gemma, sirve como base para fine-tuning en subespecialidades (pediatría, cardiología) con datasets propios.
- Evaluación comparativa de modelos médicos en un idioma distinto del inglés: sirve como referencia para medir la transferencia de capacidades clínicas a lenguas de cobertura alta-media como el turco.
- Demostración de despliegue con Hugging Face Endpoints: el tag endpoints_compatible facilita pruebas de API sin infraestructura propia, útil para prototipos de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye tres ejemplos cualitativos de preguntas y respuestas generadas con decodificación voraz, sin métricas cuantitativas (MMLU, HumanEval, GSM8K u otros) ni comparaciones formales.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18,5 GB solo para pesos (9.241.705.984 × 2 bytes), más memoria para KV cache; con cuantización de 4 bits (GGUF/AWQ) bajaría a unos 5-6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: H100 o A100 (80 GB) para FP16 con contexto amplio; RTX 4090 (24 GB) o A40 (48 GB) para FP16 con contexto moderado; RTX 3090/4090 viables si se cuantiza a 8 o 4 bits.
- En GPU de consumo: cabe en RTX 4090/A6000 en FP16 según longitud de contexto; en GPU con 8-12 GB (RTX 3060, RTX 4070) solo con cuantización de 4 bits, no documentada oficialmente.
- Opciones de despliegue: transformers (ferramenta indicada por el autor), text-generation-inference (tag), Hugging Face Endpoints (tag endpoints_compatible). Los tags sugieren compatibilidad con TGI; no se documenta ejecución con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| kayrab/Turkish-Gemma-9b-Doktor | 9.241.705.984 | no disponible | Gemma | Modelo ajustado en dominio médico turco, 956 descargas |
| ytu-ce-cosmos/Turkish-Gemma-9b-v0.1 (base) | no disponible en la ficha | no disponible | Gemma (según base) | Modelo base Gemma 2 en turco |
| Gemma 2 9B (Google, generalista) | ~9.000 M | (aprox. 8k en versión estándar; no disponible en la ficha) | Gemma | Modelo generalista original |
| Modelos médicos especializados en turco | no disponible | no disponible | no disponible | No se han encontrado alternativas comparables en la información disponible |

En la información disponible no consta la existencia de otros modelos médicos ajustados en turco de tamaño equivalente para establecer una comparación cuantitativa. La conclusión cualitativa es que Turkish-Gemma-9b-Doktor es una especialización de un único ajuste sobre un corpus concreto, sin datos de benchmark públicos.

## Limitaciones y advertencias

- El modelo no sustituye al consejo, diagnóstico ni tratamiento médico profesional; la model card exige uso exclusivamente de investigación y educación con supervisión de un profesional sanitario.
- Riesgo elevado de alucinación y de información médica errónea, desactualizada o incompleta: el dataset de entrenamiento se recopiló de plataformas online de salud, con sesgos y posibles errores.
- Los ejemplos de la model card muestran evidentes defectos de calidad: respuestas contradictorias (recomendar parasetamol a una embarazada y luego listar "no usar en embarazo" entre las advertencias), listas interminables de efectos secundarios incompletas o cortadas, y mezcla de etiquetas/estructura.
- El modelo parece responder solo a preguntas simples de un turno; no se documenta manejo de conversaciones multi-turno, tool calling ni razonamiento multi-paso.
- Idioma restringido al turco; el rendimiento en otros idiomas (incluido el español) no está documentado.
- Posible presencia de datos personales residuales en el corpus de entrenamiento (advertencia de la model card): riesgo de privacidad si se usa a gran escala.
- Licencia Gemma: existen restricciones específicas para uso comercial y de redistribución; hay que revisar los términos de Google antes de cualquier uso distinto de la investigación.
- En producción, deben implementarse filtros de seguridad, avisos legales, y derivación a servicios de emergencia (112 en Turquía) ante síntomas graves.
- No hay benchmarks publicados, por lo que el rendimiento comparado con el modelo base o con alternativas no es verificable.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/kayrab/Turkish-Gemma-9b-Doktor
- Modelo base: https://huggingface.co/ytu-ce-cosmos/Turkish-Gemma-9b-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
