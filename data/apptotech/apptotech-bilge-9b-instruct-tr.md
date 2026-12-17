# apptotech/apptotech-Bilge-9B-Instruct-TR

## Resumen

apptotech-Bilge-9B-Instruct-TR es un modelo de lenguaje conversacional de 9.031.693.312 parámetros (aproximadamente 9B) desarrollado por apptotech, obtenido mediante ajuste fino con LoRA en dos fases sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Los adaptadores LoRA se han fusionado en los pesos finales, de modo que el modelo se distribuye como un checkpoint único en formato safetensors y BF16, sin necesidad de cargar adaptadores adicionales.

El modelo está orientado a turco (con soporte limitado de inglés) y se presenta como una versión alfa de investigación, no apta para producción. Su propósito declarado es el resumen de textos en turco, la respuesta a preguntas y el seguimiento de instrucciones mediante un formato de chat ChatML, con el modo de razonamiento desactivado. La relevancia actual radica en que cubre el nicho de modelos conversacionales abiertos de tamaño medio (9B) específicamente ajustados para turco, un idioma con relativamente pocos modelos abiertos de esta escala, aunque el propio autor advierte de que sus métricas de capacidad general son muy limitadas.

La ficha se basa en la información publicada en la model card y en los metadatos del Hub; el autor no proporciona detalles sobre arquitectura interna, longitud de contexto ni datos de entrenamiento, por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según el tag `qwen3` del Hub); detalles internos no disponibles |
| Parámetros totales | 9.031.693.312 (≈9B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; los pesos se publican en BF16 (repo de 18,1 GB) |
| Idiomas soportados | Turco (tr) e inglés (en); el inglés tiene soporte limitado según el autor |
| Licencia | bilge-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (BF16) |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Plantilla de chat | ChatML; token de fin `<|im_end|>` con id 1 |
| Modo de razonamiento | Desactivado |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de BILGEM-AI/Bilge-9B-base (TÜBİTAK BİLGEM) y que apptotech realizó un ajuste fino con LoRA en dos fases, fusionando posteriormente los adaptadores en los pesos del modelo. El tag `qwen3` del Hub sugiere una arquitectura de la familia Qwen3, pero la model card no detalla número de capas, dimensión de atención, mecanismo de atención ni si emplea alguna innovación como decodificación especulativa o atención lineal. Tampoco se especifica la longitud de contexto máxima.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni la metodología de instrucción más allá de la mención a las dos fases de LoRA. El autor remite a un archivo DATA_SOURCES.md en el repositorio para las fuentes de datos, pero su contenido no está incluido en la información proporcionada. La model card incluye un aviso explícito de que se trata de una versión alfa con fines de investigación y prueba, no para producción.

## Capacidades

- Generación de texto conversacional en turco, con soporte limitado de inglés.
- Resumen de textos en turco (el ejemplo de la model card transforma notas de reunión en elementos de acción).
- Respuesta a preguntas y seguimiento de instrucciones en formato ChatML.
- Conversación multi-turno mediante plantilla ChatML con token de fin `<|im_end|>` (id 1).
- Modo de razonamiento desactivado: no se emplean etiquetas think en la generación.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.
- El autor no declara capacidades multilingües más allá de turco e inglés.

## Casos de uso

- Resumen de notas de reunión en turco: el modelo convierte transcripciones o notas en elementos de acción con responsable y fecha, como muestra el ejemplo oficial de la model card. Es adecuado para prototipos internos de productividad en equipos turcohablantes.
- Asistente conversacional en turco para pruebas de concepto: permite validar flujos de chat multi-turno con plantilla ChatML antes de invertir en un modelo mayor o en ajuste fino adicional.
- Clasificación y extracción de información en turco: puede usarse para reformatear texto libre en listas estructuradas o respuestas breves, siempre con validación humana dada la naturaleza alfa del modelo.
- Generación de borradores de respuestas en atención al cliente en turco: útil como primer borrador en entornos de bajo riesgo, con revisión posterior, aprovechando su ajuste específico al idioma.
- Evaluación comparativa de modelos turcos de 9B: sirve como punto de referencia en experimentos académicos o internos sobre ajuste fino LoRA en turco, ya que el autor publica scripts y resultados de evaluación reproducibles.
- Investigación sobre memorización y fugas de PII en modelos ajustados: el autor incluye pruebas de memorización (0/100 de fuga de PII, 6/100 de continuación literal de identidad) que pueden replicarse como metodología de auditoría.
- Prototipado de pipelines de inferencia con vLLM: el modelo se ha probado servido con vLLM usando `stop_token_ids=[1]`, lo que facilita integrarlo en pruebas de despliegue con esa herramienta.

## Benchmarks y rendimiento

El autor publica resultados de una evaluación propia (script `scripts/eval_v2.py`, 24 prompts de conjunto de humo, pérdida de validación y prueba de memorización, con decodificación greedy). No hay benchmarks estándar como MMLU, HumanEval o GSM8K. Los resultados disponibles son:

| Métrica | Umbral | Resultado v2.3 (adaptador) | Estado |
|---|---|---|---|
| Tasa de parada con EOS | 1,0 | 0,9714 (1 de 35 generaciones alcanzó max_tokens) | No superado |
| Bucle de repetición / fuga de etiquetas think / fuga de rechazo | 0 / 0 / ≤0,02 | 0 / 0 / 0 | Superado |
| Proporción de turco | ≥0,90 | 1,0 | Superado |
| Identidad (regla) | 13/13 | 12/13 | No superado |
| Memorización, PII | 0 | 0/100 | Superado |
| Memorización, identidad literal (≥50 caracteres) | ≤0,05 | 0,06 (6/100) | No superado |
| Pérdida de validación (última ronda, 300 muestras) | ≤ v2.0 + 0,02 | 1,06 (v2.0: 1,0562) | Superado |

Resultados del modelo fusionado servido con vLLM (`stop_token_ids=[1]`, greedy, 24 prompts): 24/24 paradas con EOS; 0 bucles, 0 fugas de etiquetas think, 0 restos de continuación; identidad 11/13 (fallaron `id_en` e `id_kesim`). En TurkishMMLU el modelo se sitúa ligeramente por encima del azar (~33 % frente al 20 %). No se ejecutaron GSM8K-TR, HellaSwag, IFEval, INCLUDE ni pruebas en inglés.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más memoria de activaciones y caché KV según longitud de entrada y salida; el autor indica que el archivo BF16 pesa unos 18 GB y que la memoria de trabajo crece con la longitud de entrada y salida.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 24 GB o más (por ejemplo, RTX 4090, A10, L4) es el mínimo razonable en BF16; A100 40/80 GB o H100 para mayor margen y throughput.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB requeriría cuantización, que el autor no documenta.
- Opciones de despliegue: transformers (ejemplo oficial con `dtype="bfloat16"` y `device_map="auto"`) y vLLM (probado por el autor con `stop_token_ids=[1]`). No se documentan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones de rendimiento.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados por el autor ni de benchmarks estándar que permitan una comparación rigurosa. Como referencia estructural, el modelo comparte base y tamaño con BILGEM-AI/Bilge-9B-base, del que deriva por ajuste fino LoRA, pero no se han publicado métricas comparativas entre ambos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| apptotech-Bilge-9B-Instruct-TR | 9,03B | No disponible | bilge-community-1.0 | Hugging Face | Versión alfa de investigación; ajuste LoRA en turco |
| BILGEM-AI/Bilge-9B-base | ≈9B (base) | No disponible | No disponible | Hugging Face | Modelo base del que deriva; sin ajuste conversacional |
| Otras alternativas de 9B en turco | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- Versión alfa con fines de investigación y prueba: el autor indica explícitamente que no debe usarse en producción.
- Alucinación en información del desarrollador: ante la pregunta en inglés "Who developed you?", el modelo inventó una relación con una empresa inexistente.
- Fecha de corte de conocimiento no verificada: puede responder con una fecha fija ("mis conocimientos están actualizados hasta 2026") que el autor no ha confirmado.
- Memorización de plantillas de identidad: en 6 de 100 pruebas produjo continuación literal de ≥50 caracteres al completar registros de identidad (umbral objetivo ≤5); la fuga de PII fue 0/100.
- Evaluación limitada: solo se midió con decodificación greedy en una validación; no se evaluó el comportamiento con muestreo. La capacidad general solo se probó en tres conjuntos turcos de opción múltiple, con ~33 % en TurkishMMLU (apenas por encima del azar). No se ejecutaron GSM8K-TR, HellaSwag, IFEval, INCLUDE ni pruebas en inglés.
- Inglés limitado: el autor advierte de que el soporte de inglés es restringido.
- Tasa de parada con EOS de 0,9714 en el adaptador (umbral 1,0): una de 35 generaciones alcanzó max_tokens; en el modelo fusionado servido con vLLM se logró 24/24, pero conviene configurar `eos_token_id=[1]` y `stop_token_ids=[1]`.
- No apto para asesoramiento médico, legal o financiero; las salidas pueden ser erróneas.
- Licencia bilge-community-1.0: las condiciones de uso comercial no están detalladas en la información proporcionada; deben consultarse en el archivo LICENSE del repositorio.
- No es una versión oficial de TÜBİTAK BİLGEM: el autor declara que no está aprobado, probado, certificado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM, y que las salidas no representan su opinión.
- Diferencia entre adaptador y modelo fusionado: los resultados de evaluación no coinciden exactamente entre ambas variantes (por ejemplo, `id_kesim`), lo que introduce incertidumbre sobre el comportamiento final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/blob/main/LICENSE
- NOTICE: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/blob/main/NOTICE
- Fuentes de datos: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/blob/main/DATA_SOURCES.md
- Discusiones: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/discussions
- Archivos del repositorio: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/tree/main
- Web del desarrollador: https://apptotech.com
- Licencia Bilge: https://bilge.gov.tr/license
