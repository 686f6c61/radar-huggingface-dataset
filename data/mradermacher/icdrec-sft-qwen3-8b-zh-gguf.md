# mradermacher/ICDRec-SFT-Qwen3-8B-zh-GGUF

## Resumen

ICDRec-SFT-Qwen3-8B-zh-GGUF es la versión cuantizada en formato GGUF del modelo Johnnyfans/ICDRec-SFT-Qwen3-8B-zh, un ajuste fino (SFT) sobre la base Qwen3-8B orientado a la recomendación de códigos de diagnóstico clínico (ICD, International Classification of Diseases). El modelo original parte de la arquitectura Qwen3 de 8.190.735.360 parámetros y ha sido especializado mediante supervised fine-tuning para tareas de codificación médica en chino, aunque la model card declara únicamente el idioma inglés en sus metadatos.

La contribución de esta ficha concreta es la de mradermacher, que publica un conjunto de cuantizaciones estáticas en GGUF (desde Q2_K hasta f16) para facilitar el despliegue en entornos con recursos limitados mediante llama.cpp y derivados. No se trata de un modelo nuevo, sino de una redistribución optimizada del ajuste fino original.

Es relevante para desarrolladores que necesiten ejecutar localmente un modelo especializado en clasificación de diagnósticos médicos sin depender de infraestructura GPU de gran escala, aunque con las cautelas propias de un dominio clínico y de una licencia no declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3), ajuste fino supervisado (SFT) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (declarado en la model card); el sufijo "zh" del nombre sugiere orientación al chino, no confirmada en metadatos |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Tamano del repo | 73.4 GB |
| Libreria | transformers |
| Descargas | 240 |
| Fecha de creacion | 2025-09-16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer decoder-only denso de aproximadamente 8.190 millones de parámetros. Sobre esta base, el autor original (Johnnyfans) aplicó un proceso de supervised fine-tuning (SFT) orientado a la tarea de recomendación de códigos ICD, según se deduce del nombre del checkpoint (ICDRec-SFT). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas posteriores de RLHF o DPO.

La versión aquí descrita es una conversión a GGUF realizada por mradermacher mediante cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado cuantizaciones ponderadas/imatrix para este modelo en el momento de la ficha. No hay información pública sobre innovaciones técnicas específicas del ajuste fino (por ejemplo, decodificación especulativa o atención lineal) más allá de lo que aporta la arquitectura Qwen3 de base.

## Capacidades

- Generación de texto conversacional en el dominio médico-administrativo, orientada a la sugerencia de códigos de diagnóstico ICD.
- Clasificación y mapeo de descripciones clínicas a códigos estandarizados (ICD), según el propósito declarado por el nombre del checkpoint.
- Ajuste fino supervisado sobre Qwen3-8B, por lo que hereda las capacidades generales de generación y razonamiento del modelo base, aunque el SFT puede haber estrechado su comportamiento hacia la tarea objetivo.
- Soporte de tool calling / function calling: no confirmado para este ajuste fino; heredable potencialmente de Qwen3 pero no verificado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: la model card declara únicamente inglés; el sufijo "zh" sugiere entrenamiento en chino, pero no está documentado.
- Modo thinking (etiquetas think): no confirmado para este checkpoint.

## Casos de uso

- Codificación clínica automatizada: dado un informe o descripción de diagnóstico en texto libre, el modelo puede sugerir el código ICD correspondiente, reduciendo el trabajo manual de codificadores médicos. Es adecuado por su ajuste fino específico sobre la tarea ICDRec.
- Asistencia a la facturación sanitaria: integración en pipelines que traducen episodios clínicos a códigos de facturación, con revisión humana posterior dado el riesgo del dominio.
- Preprocesamiento de historiales electrónicos: normalización de textos clínicos a vocabulario controlado ICD antes de su carga en sistemas de información hospitalaria.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (5,1 GB) y Q5_K_M (6,0 GB) permiten ejecución en GPU de consumo o CPU mediante llama.cpp, útil para prototipos y pruebas locales sin infraestructura cloud.
- Investigación en NLP clínico: evaluación de modelos pequeños especializados frente a LLM generalistas en tareas de codificación médica, usando las distintas cuantizaciones para estudiar el impacto de la precisión numérica.
- Herramientas de apoyo a la decisión en entornos con conectividad restringida: al poder ejecutarse offline en formato GGUF, encaja en escenarios hospitalarios con requisitos de privacidad que impiden enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~3,4 GB; Q4_K_M ~5,1 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8; A100/H100 solo necesarias para f16 o para alto throughput en producción.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q8_0 en tarjetas con 8-12 GB de VRAM; f16 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; también puede usarse con vLLM si se convierte o se sirve el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ICDRec-SFT-Qwen3-8B-zh (este) | 8,19 B | no disponible | no disponible | GGUF / safetensors | Ajuste fino especializado en ICD |
| Qwen3-8B (base) | ~8,2 B | no disponible | no disponible en esta ficha | safetensors / GGUF | Modelo generalista del que deriva |
| Meditron-7B | ~7 B | no disponible | no disponible | safetensors | LLM médico generalista, no específico de ICD |
| BioMistral-7B | ~7 B | no disponible | no disponible | safetensors / GGUF | LLM biomédico generalista |

La comparativa se limita a alternativas de tamaño similar en el ámbito médico; no se dispone de datos de rendimiento comparativo para este checkpoint concreto.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; debe consultarse el modelo base antes de cualquier despliegue productivo.
- El dominio es clínico: errores en la asignación de códigos ICD pueden tener consecuencias administrativas, de facturación o incluso clínicas; se requiere revisión humana obligatoria.
- Riesgo de alucinación inherente a los LLM: el modelo puede generar códigos ICD inexistentes o mal mapeados, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- La model card declara solo inglés, pero el nombre del checkpoint indica orientación al chino; el comportamiento real multilingüe no está documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente al modelo base Qwen3-8B ni frente a especialistas médicos.
- Las cuantizaciones estáticas (sin imatrix) pueden degradar más la calidad que las ponderadas equivalentes; el autor indica que no hay planes inmediatos de publicarlas.
- El tamaño del repo (73,4 GB) incluye todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- No hay información sobre sesgos específicos del ajuste fino ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/ICDRec-SFT-Qwen3-8B-zh-GGUF
- Modelo base: https://huggingface.co/Johnnyfans/ICDRec-SFT-Qwen3-8B-zh
- Página de descargas del autor: https://hf.tst.eu/model#ICDRec-SFT-Qwen3-8B-zh-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
