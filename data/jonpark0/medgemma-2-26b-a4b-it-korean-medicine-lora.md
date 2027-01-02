# jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora

## Resumen

`jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `google/medgemma-2-26B-A4B-it` para tareas de medicina tradicional coreana (한의학, hani-ui-hak): preguntas y respuestas sobre literatura clásica, traducción de textos antiguos, definiciones de terminología, composición de fórmulas, indicaciones y sinónimos de hierbas medicinales. Lo publica el usuario individual `jonpark0` (el preprint asociado cita como autor a Park, Yeochoon) y su uso declarado es la investigación sin ánimo de lucro.

El adaptador se entrenó durante 1 época sobre 32.000 ejemplos en coreano procedentes de datos públicos del Instituto de Medicina Coreana (Korea Institute of Oriental Medicine), términos y ontologías con licencia Apache 2.0, y se evaluó con KMMLU-Pro-2026 y con un conjunto de 600 preguntas no vistas. El incremento más notable se da en traducción de textos clásicos (F1 de 34,1 a 75,6) y en sinónimos de materias medicinales (F1 de 23,6 a 57,6), mientras que en preguntas de licencia médica convencional el rendimiento apenas cambia o incluso baja ligeramente. El propio autor advierte que el modelo no debe emplearse para diagnóstico ni prescripción reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de PEFT sobre un transformer multimodal con mezcla de expertos (base `google/medgemma-2-26B-A4B-it`) |
| Parametros totales | 26B en el modelo base; el adaptador LoRA contiene 37.171.200 parámetros (205 capas adaptadas) |
| Parametros activos | 4B indicados por el sufijo A4B del nombre del base (dato del nombre; no se da en la card) |
| Longitud de contexto | no disponible (la card indica un máximo de 768 tokens durante el entrenamiento, no la ventana del base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (`ko`) |
| Licencia | `other` / `health-ai-developer-foundations` (https://developers.google.com/health-ai-developer-foundations/terms) |
| Formato de pesos | `safetensors` (adaptador PEFT/LoRA), tamaño del repo ~0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE multimodal; la card detalla explícitamente que solo se entrenaron las capas lineales de atención y MLP del modelo de lenguaje, que no hay capas adaptadas en los codificadores de imagen ni de audio (LoRA únicamente en el componente de lenguaje, indicado en la card como 상세 상세 "이미지·음성 인코더 층은 없습니다") y que los pesos de los expertos del MoE no se actualizaron. En este sentido, el LoRA deja intacta la arquitectura base y solo modifica los pesos de proyección lineales.

Hiperparámetros de entrenamiento:

| Hiperparametro | Valor |
|---|---|
| Rango (r) | 32 |
| Alpha | 32 |
| Dropout | 0,05 |
| Tasa de aprendizaje | 1e-4 con decaimiento coseno |
| Batch size | 16 |
| Longitud máxima | 768 tokens |
| Épocas | 1 |
| Capas LoRA | 205 |
| Parámetros LoRA | 37.171.200 |

Datos de entrenamiento (32.000 ejemplos): las indicaciones más explícitas del dataset `jonpark0/korean-medicine-sft-ko` son:

- 문답 (preguntas y respuestas): 16.000 ejemplos, extraídos de textos clásicos y libros de texto modernos (fuente: 한국한의학연구원 고문헌 정보 서비스, porras de datos públicos).
- 번역 (traducción de textos clásicos): 5.440 ejemplos.
- 편장 요약 (resúmenes capítulo a capítulo): 1.449 ejemplos.
- Términos y ontologías con licencia Apache 2.0: 9.111 ejemplos (definiciones, composición de fórmulas, indicaciones y sinónimos de hierbas).
- Preguntas de examen dejadas fuera del entrenamiento deliberadamente.

## Capacidades

- Generación de texto en coreano sobre preguntas y respuestas de medicina tradicional coreana (문답).
- Traducción de textos clásicos coreanos (고문헌) a coreano moderno.
- Definiciones terminológicas y glosario de medicina tradicional coreana.
- Composición de fórmulas medicinales (처방 구성).
- Indicaciones (주치) y sinónimos de plantas medicinales (본초 이명).
- Resumen de capítulos/epígrafes de textos clínicos.
- Soporte de *attention* y MLP; el resto de capacidades heredadas del modelo base Google MedGemma-2-26B-A4B-it.
- Capacidades multimodales heredadas del base (imagen, audio) sin adaptación específica para ellas.
- No se documenta soporte explícito de *tool calling*, razonamiento multi-paso ni agentes.

## Casos de uso

- Recuperación y resumen de literatura clásica: el modelo puede recibir fragmentos de textos médicos clásicos y devolver resúmenes en coreano moderno, fila por fila, con mejor F1 que el base solo (de 34,1 a 75,6 en traducción).
- Glosario terminológico en aplicaciones clínicas: definiciones de términos médicos y sinónimos de hierbas medicinales, con un salto de F1 de 13,2 a 26,1 en definiciones y de 23,6 a 57,6 en sinónimos.
- Soporte a la docencia: preguntas de repaso tipo 문답 para estudiantes de medicina tradicional, con la salvedad de que el rendimiento es aún moderado (F1 18,6 a 40,0) y no debe usarse como respuesta definitiva.
- Asistencia a la búsqueda de formulaciones: dado un conjunto de síntomas, el modelo puede proponer componentes de fórmulas clásicas con F1 de 39,2, útil como hipótesis a validar por un experto.
- Investigación y anotación de corpus: generación de anotaciones preliminares terminológicas a partir de los datos de ontologías empaquetados, acelerando el etiquetado humano.
- *Prototipado* de asistentes conversacionales especializados: como adaptador ligero (~0,1 GB) se puede cargar sobre el modelo base en entornos de investigación para pruebas de diálogo, sin modificar los pesos de expertos.

## Benchmarks y rendimiento

La model card publica comparativa con KMMLU-Pro-2026 (opción múltiple) y métricas F1 por carácter sobre 600 preguntas no vistas. 12 de las 600 preguntas contienen respuestas presentes en el entrenamiento (anejo de 7 문답, 5 términos), que el autor advierte explícitamente.

| Tarea | Antes del LoRA | Después del LoRA | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: 한의사+한약사 (amedicina coreana + farmacia coreana) | 66,9% | 68,1% | +1,2 |
| KMMLU-Pro-2026: 한의사 (médico de medicina coreana) | 63,0% | 62,3% | -0,7 |
| KMMLU-Pro-2026: 한약사 (farmacéutico coreano) | 71,4% | 74,7% | +3,3 |
| KMMLU-Pro-2026: 의사 (médico general) | 85,0% | 82,7% | -2,3 |
| KMMLU-Pro-2026: 약사 (farmacéutico general) | 77,9% | 77,6% | -0,3 |
| F1: 문답 de literatura de medicina coreana | 18,6 | 40,0 | +21,4 |
| F1: traducción de textos clásicos | 34,1 | 75,6 | +41,4 |
| F1: definición de términos | 13,2 | 26,1 | +12,9 |
| F1: composición de fórmulas | 14,9 | 39,2 | +24,3 |
| F1: indicaciones | 16,6 | 21,3 | +4,7 |
| F1: sinónimos de hierbas | 23,6 | 57,6 | +34,0 |

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador: ~0,1 GB para los pesos LoRA; se debe cargar sobre el `google/medgemma-2-26B-A4B-it` base, de 26B parámetros totales y 4B activos. En cuantización 4 bits, el base rondaría decenas de GB; no se confirma el tamaño exacto en la card.
- GPU recomendadas: no disponible; por el tamaño del base, serían necesarias GPUs de nivel de centro de datos (H100, L40, multi-A100) o cuantización agresiva para GPUs de 24 GB (RTX 4090).
- En GPU de consumo: el adaptador parece compatible con RTX 4090 si el modelo base cuantizado cabe en 24 GB, no disponible si no; la card no aporta datos.
- Opciones de despliegue: `peft` (biblioteca declarada), compatible con vLLM, llama.cpp/Ollama solo si el loRA/peft es convertible al formato GGUF para el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| `jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora` | 26B (4B activos), LoRA 37M | no disponible | health-ai-developer-foundations | ko | Adaptador de dominio sobre MedGemma-2-26B |
| `google/medgemma-2-26B-A4B-it` | 26B (4B activos) | no disponible | health-ai-developer-foundations | no disponible | Modelo base sin adaptación; aquí es el punto de partida |
| Otros modelos de medicina coreana | no disponible | no disponible | no disponible | no disponible | La card cita una evaluación comparativa de 7 modelos en el preprint de Zenodo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte explícitamente "tenga cuidado con diagnósticos y prescripciones; no use esto para decisiones médicas reales; puede responder con información errónea como si fuera cierta".
- El rendimiento cualitativo sigue siendo bajo: F1 de 40,0 en preguntas/respuestas, 26,1 en definiciones y 21,3 en indicaciones; no apto para uso clínico ni de producción sin validación humana.
- Sesgos y dominio: entrenado solo con datos de medicina tradicional coreana; en conocimiento médico general el rendimiento empeora ligeramente (한의사 -0,7; 의사 -2,3; 약사 -0,3).
- Idioma: coreano únicamente; no se documenta soporte multilingüe.
- Licencia: `health-ai-developer-foundations`; revisar los términos de uso que afectan al uso comercial. El autor declara uso únicamente para investigación sin ánimo de lucro.
- Los pesos de los expertos del MoE no se adaptaron; las capacidades de imagen y audio del base no se han entrenado en esta adaptación.
- Contaminación: 12 de las 600 preguntas de evaluación tienen respuesta en el entrenamiento; los F1 declarados pueden estar ligeramente sobreestimados.
- El modelo base `google/medgemma-2-26B-A4B-it` no está detallado en la información proporcionada (contexto, cuantizaciones, licencia del base, etc.), lo que condiciona el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Colección de LoRA de medicina coreana: https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Informe técnico (Zenodo, DOI): https://doi.org/10.5281/zenodo.25782961
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
