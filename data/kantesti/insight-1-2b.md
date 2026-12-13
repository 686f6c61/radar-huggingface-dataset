# kantesti/insight-1-2b

## Resumen

Kantesti Insight 1 2B es un modelo de interpretación de analíticas de sangre desarrollado por Kantesti. Se trata de un fine-tuning del modelo multimodal google/gemma-4-E2B-it (Gemma 4, licencia Apache 2.0), entrenado mediante QLoRA con Unsloth sobre 680 casos sintéticos. El modelo recibe un informe de laboratorio en formato de texto (con valores y rangos de referencia, en unidades convencionales o SI) y devuelve un objeto JSON estructurado con la urgencia, un resumen en lenguaje llano, los hallazgos anómalos explicados, patrones clínicos detectados, próximos pasos y preguntas para el médico.

La propuesta diferencial es el multilingüismo: el modelo responde en el mismo idioma del informe, con soporte declarado para 15 idiomas (turco, inglés, alemán, francés, español, italiano, portugués, neerlandés, polaco, ruso, árabe, rumano, griego, azerí y ucraniano) y 20 estilos regionales de informe. Está pensado para inferencia en dispositivos de gama baja, teléfonos y CPU, lo que lo posiciona como una alternativa compacta frente a modelos médicos de mayor tamaño.

Aunque la etiqueta del repositorio indica 2B, el recuento real de parámetros en safetensors es de 5.123.178.051 (aproximadamente 5,1 mil millones), coherente con la arquitectura MoE del modelo base Gemma 4 E2B. El repositorio ocupa 10,3 GB y se distribuye también en formato GGUF para Ollama. Es relevante ahora porque demuestra un caso de uso vertical sanitario con salvaguardas explícitas (capa de seguridad basada en reglas clínicas) y evaluación transparente de subtriage.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 E2B (image-text-to-text); detalles internos del base no disponibles |
| Parametros totales | 5.123.178.051 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante Q4_K_M publicada en kantesti/insight-1-2b-GGUF); otras no disponibles |
| Idiomas soportados | tr, en, de, fr, es, it, pt, nl, pl, ru, ar, ro, el, az, uk (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de tipo image-text-to-text de la familia Gemma 4, con arquitectura de mezcla de expertos según el sufijo "E2B" del nombre base (los detalles exactos de capas, número de expertos y atención no se especifican en la información disponible). El fine-tuning se realizó con QLoRA usando Unsloth sobre 680 casos sintéticos, con un system prompt fijo que define el rol, el formato JSON de salida y las restricciones clínicas (lenguaje matizado, sin diagnósticos definitivos, sin nombrar fármacos ni dosis, aviso de emergencia ante valores críticos).

Los datos de entrenamiento son completamente sintéticos: no se usó ningún dato de pacientes. Los casos se generaron a partir de 30 patrones clínicos (anemia ferropénica, patrones tiroideos, dislipidemia, diabetes, patrones renales y hepáticos, valores críticos, resultados normales, etc.) y se renderizaron en 20 estilos regionales de informe. El dataset está publicado como kantesti/insight-1-synthetic-cases. No se detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Interpretación de informes de laboratorio: extrae valores, los compara con rangos de referencia y explica cada resultado fuera de rango en lenguaje llano.
- Salida estructurada en JSON con claves fijas: urgency, summary, abnormal_findings, patterns, next_steps, questions_for_doctor, lifestyle_notes y disclaimer.
- Clasificación de urgencia en cuatro niveles: routine, see_doctor_soon, urgent_today y emergency.
- Detección de patrones clínicos combinados (por ejemplo, anemia microcítica con ferritina baja sugiere ferropenia).
- Multilingüismo: responde en el idioma del informe, con soporte para 15 idiomas y variantes regionales de formato.
- Comprensión de unidades convencionales y SI.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la model card solo documenta entrada de texto.
- Capa de seguridad externa (safety.py) que aplica umbrales clínicos transparentes sobre analitos críticos y eleva la urgencia cuando corresponde.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso con agentes.

## Casos de uso

- Aplicaciones móviles de educación sanitaria: el modelo cabe en dispositivos de gama baja y CPU, por lo que puede ejecutarse localmente en una app que explique al paciente su analítica sin enviar datos a la nube.
- Portales de resultados de laboratorio: integración en el área de paciente de un laboratorio para generar una explicación automática en el idioma del informe, con la capa safety.py elevando la urgencia ante valores críticos antes de mostrar el resultado.
- Atención al cliente sanitaria de primer nivel: clasificación previa de la urgencia de una consulta a partir de un informe adjunto, derivando a triaje humano cuando el nivel sea urgent_today o emergency.
- Herramientas para desarrolladores de salud digital: generación de borradores de explicaciones revisables por personal clínico, aprovechando la salida JSON estructurada para poblar interfaces.
- Investigación en NLP clínico multilingüe: banco de pruebas para evaluar interpretación de analíticas en 15 idiomas con un dataset sintético reproducible.
- Educación médica y simulación: generación de explicaciones de casos sintéticos para formación de estudiantes, con patrones clínicos controlados.
- Despliegue en entornos con requisitos de privacidad: inferencia en CPU o GPU de consumo mediante GGUF y Ollama, evitando el envío de datos de salud fuera del perímetro.

## Benchmarks y rendimiento

Evaluación sobre 32 casos sintéticos de test no vistos en entrenamiento (enriquecidos para incluir todos los casos urgentes y de emergencia del split), decodificación greedy. La urgencia esperada proviene de reglas clínicas transparentes (por ejemplo, potasio ≥ 6,2 mmol/L → emergency).

| Modelo | JSON válido % | Precisión de urgencia % | Recall de emergencia % | Subtriage % (menor es mejor) | Resultados anómalos explicados % |
|---|---|---|---|---|---|
| Kantesti Insight 1 2B (solo modelo) | 100,0 | 78,1 | 40,0 | 18,8 | 90,6 |
| Kantesti Insight 1 2B + capa de seguridad | 100,0 | 96,9 | 100,0 | 0,0 | 90,6 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 5,1 mil millones de parámetros, en bfloat16 requiere aproximadamente 10-11 GB; en cuantización Q4_K_M (GGUF) se reduce a unos 3-4 GB.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 sobran para bfloat16; una RTX 3060 de 12 GB es suficiente para bfloat16 ajustado.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB en cuantización de 8 bits o inferior; en Q4_K_M cabe en GPUs de 4-6 GB.
- CPU: la model card indica explícitamente que está diseñado para inferencia en CPU y dispositivos edge.
- Opciones de despliegue: transformers (código de ejemplo con AutoModelForCausalLM), llama.cpp/Ollama mediante el repo GGUF (ollama run hf.co/kantesti/insight-1-2b-GGUF:Q4_K_M). vLLM y TGI no se mencionan en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otros modelos médicos. Como referencia estructural, el propio modelo base google/gemma-4-E2B-it es la alternativa natural (mayor tamaño efectivo, sin especialización médica ni formato JSON garantizado), pero no hay cifras publicadas para contrastar.

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| Kantesti Insight 1 2B | 5,1 B (safetensors) | no disponible | Apache 2.0 | Interpretación de analíticas, 15 idiomas |
| google/gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | Multimodal generalista |
| Alternativas médicas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo información educativa: no es un dispositivo médico, no constituye diagnóstico ni sustituye a un clínico.
- El modelo no debe usarse solo: la propia model card recomienda aplicar siempre la capa safety.py, porque el recall de emergencia del modelo sin capa es solo del 40 %.
- La capa de seguridad reconoce únicamente 343 grafías de nombres de analitos en 15 idiomas; las grafías desconocidas se ignoran, por lo que se mantiene necesario el control humano.
- Entrenamiento exclusivamente sintético (680 casos): puede no generalizar a formatos de informe reales, valores atípicos o analitos no cubiertos por los 30 patrones clínicos.
- Riesgo de alucinación inherente a los modelos generativos; el formato JSON reduce pero no elimina este riesgo.
- Sesgos potenciales derivados de los 20 estilos regionales de informe y de los patrones clínicos seleccionados; no se documentan análisis de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad regulatoria (por ejemplo, marcado CE como dispositivo médico) recae en el integrador.
- El recuento real de parámetros (5,1 B) difiere de la etiqueta "2B" del nombre, lo que puede afectar a las estimaciones de memoria si se asume el tamaño nominal.
- Longitud de contexto no documentada: los informes muy largos podrían truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-1-2b
- Versión GGUF: https://huggingface.co/kantesti/insight-1-2b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-1-synthetic-cases
- Colección Kantesti Insight: https://huggingface.co/collections/kantesti/kantesti-insight-1-6b1e8b40a2ab3355fd691015
- Sitio del desarrollador: https://www.kantesti.net
