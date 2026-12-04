# chaituuuuu/radar-verifier-qwen3-4b-sft

## Resumen

RADAR verifier (etapa SFT) es un adaptador LoRA sobre Qwen/Qwen3-4B entrenado para verificar si un error candidato detectado en un informe radiológico de tomografía computarizada (TC) es real. Forma parte del sistema RADAR, un comprobador de seguridad previo a la firma de informes de radiología desarrollado por el IIIT Hyderabad en colaboración con el Departamento de Radiología del Yashoda Hospitals, presentado en NLP for Healthcare 2026. Dado un borrador de informe, el historial del paciente y una propuesta de error generada por las reglas y los detectores aprendidos de RADAR, el modelo responde en JSON si el candidato constituye un error real y cita la evidencia textual de forma literal.

El modelo se distribuye como adaptador PEFT (LoRA en 4 bits NF4, es decir, QLoRA) sobre una base densa de 4.000 millones de parámetros con contexto nativo de 32.768 tokens, lo que permite incluir en el prompt tanto el informe como el registro FHIR del paciente y la evidencia del grafo de conocimiento. El repositorio ocupa aproximadamente 0,1 GB, con licencia Apache 2.0 y entrenamiento exclusivamente sobre datos sintéticos, sin datos de pacientes reales.

Su relevancia radica en que aborda una tarea de verificación acotada y con formato de salida estricto, donde un modelo pequeño ajustado supera a verificadores anteriores en métricas de discriminación (AUROC de 0,995 en todos los candidatos y 0,987 en omisiones de la impresión diagnóstica). No es un modelo de propósito general ni un corrector autónomo: es el cuarto nivel (L4) de una cadena de detección dentro de RADAR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B); el adaptador LoRA añade un numero no disponible de parametros |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-4B) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 (QLoRA); el adaptador se distribuye en safetensors y se puede fusionar o cargar sobre la base en otras precisiones |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer decoder-only denso de 4.000 millones de parámetros con atención por causalidad estándar y ventana de contexto de 32.768 tokens. Sobre él se entrena un adaptador LoRA en cuantización de 4 bits NF4 (QLoRA), lo que permite ajustar el modelo en una única GPU de consumo. La etapa 1 (SFT) usa 8.556 ejemplos emparejados: cada error inyectado se presenta junto a su gemelo limpio, con el registro FHIR del paciente y la evidencia del grafo de conocimiento incluidos en el prompt; se entrena 1 época con tasa de aprendizaje 1e-4 durante 210 minutos en una RTX 2080 Ti de 11 GB.

La etapa 2 (GRPO) se describe en la model card aunque este repositorio contiene únicamente el resultado de la etapa SFT, sin el refinamiento por GRPO. El entrenamiento de GRPO emplea 150 pasos con 4 prompts y 4 muestras por prompt, tasa de aprendizaje 2e-6, y una función de recompensa que penaliza con 1,5 un error no detectado y con 1,0 una falsa alarma, otorgando bonificaciones por JSON válido y por citas textuales literales. Los datos de entrenamiento son exclusivamente sintéticos (aryanchugh/radar-synthetic-ct-reports), sin datos de pacientes. El formato de prompt no es libre: lo construye el módulo radar/l4/prompt.py del código de RADAR y debe usarse en lugar de redactar prompts manualmente.

## Capacidades

- Verificación binaria de errores candidatos en informes de TC: responde en JSON si el candidato es un error real.
- Extracción de evidencia literal: cita textualmente el fragmento del informe o del registro que justifica el veredicto.
- Razonamiento sobre registros clínicos estructurados: integra el registro FHIR del paciente y la evidencia del grafo de conocimiento en el prompt.
- Detección de omisiones en la impresión diagnóstica y de cambios respecto a estudios previos (interval change).
- Salida estructurada JSON, requisito para su integración en la cadena de RADAR.
- Capacidad multilingüe limitada al inglés según la model card.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio documentadas en la información disponible.
- No es un corrector autónomo: solo evalúa candidatos propuestos por los detectores de RADAR.

## Casos de uso

- Comprobación previa a la firma en radiología: el modelo evalúa cada error candidato que los detectores de RADAR proponen sobre un borrador de informe de TC y devuelve un veredicto JSON con la cita de evidencia, de modo que el radiólogo solo revisa las alertas confirmadas.
- Reducción de falsas alarmas en sistemas de alertas clínicas: al filtrar candidatos con un AUROC de 0,995 en el conjunto sintético de desarrollo, actúa como segunda etapa que descarta propuestas débiles antes de mostrarlas al clínico.
- Detección de omisiones en la impresión diagnóstica: con un AUROC de 0,987 en esta categoría, verifica si hallazgos presentes en el cuerpo del informe faltan en la conclusión.
- Seguimiento de cambios intervalares: compara el borrador con estudios previos recogidos en el registro del paciente para confirmar cambios significativos (AUROC de 0,750 en la etapa SFT).
- Integración en pipelines de control de calidad de datos sintéticos: al entrenarse solo con informes sintéticos, puede usarse para validar la coherencia de corpus sintéticos de radiología antes de publicarlos o usarlos en investigación.
- Investigación en NLP clínico: sirve como componente reproducible (adaptador de 0,1 GB) para experimentar con verificación de errores en informes radiológicos sin acceso a datos reales de pacientes.
- Auditoría de sistemas de generación de informes: conectado a un generador de borradores, el verificador marca discrepancias entre el texto generado y el registro del paciente antes de cualquier revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre candidatos sintéticos de desarrollo:

| Metrica | Verificador anterior | v2 SFT | v2 + GRPO |
|---|---|---|---|
| AUROC, todos los candidatos | 0,974 | 0,995 | 0,996 |
| AUROC, omisiones en la impresión | 0,868 | 0,983 | 0,987 |
| AUROC, cambio intervalar | 0,509 | 0,750 | 0,839 |
| Precision del veredicto (greedy) | no disponible | 0,92 | 0,98 |

Dentro del sistema RADAR completo con el árbitro conformal (α = 0,1), se reporta una sensibilidad estricta de 0,933 con intervalo de confianza [0,918, 0,946] a 6,3 falsas alertas por cada 100 informes limpios. Este repositorio contiene solo la etapa SFT, por lo que los valores de la columna "v2 + GRPO" no corresponden a estos pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se carga sobre Qwen3-4B; en 4 bits NF4 el modelo completo ocupa aproximadamente 2,5-3 GB, y en fp16 unos 8 GB.
- El entrenamiento SFT se realizó en una única RTX 2080 Ti de 11 GB, lo que confirma que el ajuste cabe en GPU de consumo.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos 8 GB de VRAM puede ejecutar la inferencia en fp16 y con 4-6 GB en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 2080 Ti, RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4090 y equivalentes.
- Opciones de despliegue: transformers con peft (ruta documentada en la model card), vLLM tras fusionar el adaptador con la base, llama.cpp u Ollama si se convierte a GGUF, y TGI con soporte de adaptadores.
- Latencia y throughput: no disponible en la información proporcionada; el único dato de cómputo es el tiempo de entrenamiento (210 minutos en una RTX 2080 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADAR verifier (este) | 4B (base) + LoRA | 32.768 | Verificacion de errores en informes de TC | Apache 2.0 | Hugging Face, adaptador PEFT |
| Qwen3-4B base | 4B | 32.768 | Generacion general | Apache 2.0 | Hugging Face |
| Verificador anterior de RADAR | no disponible | no disponible | Verificacion de errores en informes de TC | no disponible | interno, no publicado |

No se dispone de datos publicados de otros verificadores clínicos comparables en la información proporcionada, por lo que la comparativa con alternativas externas al proyecto queda como no disponible.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con informes sintéticos; no validado con datos hospitalarios reales y no apto para uso clínico.
- Solo verifica candidatos generados por los detectores de RADAR; no funciona como corrector independiente de informes.
- El formato de prompt es específico del proyecto (radar/l4/prompt.py); usarlo de otra forma degrada la calidad de la salida.
- Este repositorio contiene únicamente la etapa SFT: no incorpora el refinamiento GRPO ni alcanza los valores de la columna "v2 + GRPO".
- El rendimiento en cambios intervalares es el punto más débil (AUROC de 0,750 en SFT), muy por debajo del resto de categorías.
- Riesgo de alucinación en las citas de evidencia: aunque el entrenamiento bonifica citas literales, no hay garantía de que el texto citado exista en el informe.
- Idiomas: solo inglés declarado; no hay soporte documentado de castellano.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de validación clínica hace inadecuado cualquier despliegue en producción sanitaria sin evaluación propia.
- Sesgos: no documentados en la información disponible; al entrenarse con datos sintéticos, puede no reflejar la distribución real de errores y de redacción de los informes hospitalarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaituuuuu/radar-verifier-qwen3-4b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/aryanchugh/radar-synthetic-ct-reports
- Paper, blog, repositorio de código y demo: no disponible en la información proporcionada.
