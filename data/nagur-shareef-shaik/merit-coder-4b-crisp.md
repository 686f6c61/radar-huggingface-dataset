# nagur-shareef-shaik/MERIT-Coder-4B-CRISP

## Resumen

MERIT-Coder-4B-CRISP es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B orientado a codificación clínica y medical risk adjustment. Lo desarrolla nagur-shareef-shaik y está entrenado sobre datos de MIMIC-IV, un corpus de historia clínica electrónica de acceso restringido, para tareas como asignación de códigos ICD-10 y cálculo de ajuste de riesgo según el modelo CMS-HCC. El entrenamiento emplea GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, sobre una base de 4.205.751.296 parámetros.

El modelo resuelve un problema muy concreto del sector salud y de las aseguradoras: traducir notas clínicas y registros de paciente en códigos diagnósticos y categorías de riesgo de forma automática. Es relevante porque combina un modelo base compacto (4B) con un dominio regulado y de alto impacto económico, donde la trazabilidad y la precisión de la codificación importan más que la generación creativa.

Su disponibilidad es muy limitada: el repositorio tiene acceso restringido (gated), requiere aceptar condiciones en Hugging Face y la licencia es PhysioNet Credentialed Health Data 1.5.0, lo que condiciona fuertemente su uso comercial y su despliegue fuera de entornos acreditados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), fine-tuning del modelo base Qwen/Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | physionet-credentialed-health-data-1.5.0 (acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parámetros, y se especializa mediante fine-tuning supervisado y GRPO sobre datos clínicos derivados de MIMIC-IV. La información disponible no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque los tags confirman el uso de MIMIC-IV, GRPO y tareas de ICD-10 y CMS-HCC.

La innovación principal no es arquitectónica sino de dominio: el ajuste está orientado a la codificación clínica y al ajuste de riesgo, con un pipeline conversacional y compatibilidad declarada con vLLM para inferencia. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en inglés, orientada a dominios clínicos.
- Codificación clínica: asignación de códigos ICD-10 a partir de texto de historia clínica.
- Ajuste de riesgo: cálculo de categorías CMS-HCC para risk adjustment.
- Procesamiento de registros de MIMIC-IV y notas clínicas estructuradas o semiestructuradas.
- Entrenamiento con GRPO, lo que sugiere optimización orientada a recompensas en tareas de codificación.
- Compatibilidad con endpoints y despliegue vía vLLM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los tags.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Codificación automática de diagnósticos: el modelo puede recibir una nota clínica o un resumen de alta y proponer los códigos ICD-10 correspondientes, reduciendo el trabajo manual de codificadores certificados en departamentos de documentación clínica.
- Cálculo de ajuste de riesgo para aseguradoras: a partir de los diagnósticos codificados, el modelo puede asistir en la asignación de categorías CMS-HCC para estimar el riesgo de poblaciones aseguradas y ajustar primas.
- Auditoría de codificación: revisión de codificaciones existentes comparando el texto clínico con los códigos asignados para detectar infra o sobrecodificación, un problema habitual en risk adjustment.
- Investigación clínica retrospectiva: extracción y normalización de diagnósticos de cohortes MIMIC-IV para estudios observacionales, aprovechando que el modelo fue entrenado sobre ese corpus.
- Apoyo a la documentación médica: generación de resúmenes estructurados de encuentros clínicos con los códigos y categorías de riesgo asociados, integrable en flujos de trabajo hospitalarios.
- Preprocesamiento para pipelines de facturación sanitaria: conversión de texto libre en códigos y categorías consumibles por sistemas de facturación y reclamaciones, con validación humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,4 GB solo para pesos, más overhead de KV cache; en la práctica, 10-12 GB en GPU.
- Cuantización a 8 bits: alrededor de 4,5-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con vLLM; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso GPUs de 12 GB con cuantización.
- Opciones de despliegue: vLLM (declarado compatible), transformers; llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MERIT-Coder-4B-CRISP | 4,2B | no disponible | Codificación clínica / CMS-HCC | PhysioNet Credentialed 1.5.0 | Gated |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | Propósito general | según modelo base | Pública |
| Modelos clínicos abiertos tipo Meditron / BioMistral | variable | no disponible | Clínico general | variable | Pública |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica benchmarks. Frente al modelo base, MERIT-Coder-4B-CRISP añade especialización en ICD-10 y CMS-HCC, pero pierde disponibilidad abierta y multilingüismo.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es un modelo de descarga libre.
- Licencia PhysioNet Credentialed Health Data 1.5.0: el uso está sujeto a las condiciones de datos clínicos acreditados de PhysioNet, con fuertes restricciones para uso comercial y para el tratamiento de datos de pacientes reales.
- Entrenado sobre MIMIC-IV: puede heredar sesgos de la población del Beth Israel Deaconess Medical Center y no generalizar a otras poblaciones o sistemas de codificación.
- Riesgo de alucinación en códigos ICD-10 y categorías HCC: un código inventado o mal asignado tiene consecuencias económicas y clínicas; se requiere validación humana.
- Solo inglés: no soporta castellano ni otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en codificación ni de comparación con codificadores humanos o modelos especializados.
- Contexto máximo no documentado: no se puede garantizar el procesamiento de notas clínicas largas.
- Uso clínico directo no recomendado sin supervisión: no es un dispositivo médico ni sustituye a codificadores certificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nagur-shareef-shaik/MERIT-Coder-4B-CRISP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- PhysioNet (licencia y acceso a MIMIC-IV): https://physionet.org/
- Documentación de CMS-HCC: https://www.cms.gov/medicare/payment/medicare-advantage-rates-statistics/risk-adjustment
- Repositorio vLLM: https://github.com/vllm-project/vllm
