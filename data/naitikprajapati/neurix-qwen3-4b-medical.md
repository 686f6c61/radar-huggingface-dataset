# NaitikPrajapati/neurix-qwen3-4b-medical

## Resumen

Neurix-Qwen3-4B-Medical es un adaptador LoRA publicado en Hugging Face por el usuario NaitikPrajapati, construido sobre el modelo base Qwen/Qwen3-4B-Thinking-2507 de Alibaba. Se trata de un ajuste fino supervisado (SFT) mediante la librería TRL y PEFT 0.22.0, orientado a generación de texto conversacional en el ámbito médico, según se deduce del identificador del repositorio, aunque la model card no documenta explícitamente el dominio de entrenamiento.

El artefacto no contiene pesos completos, sino únicamente los tensores del adaptador LoRA en formato safetensors, con un tamaño de repositorio de 0,1 GB. Para utilizarlo es necesario cargar primero el modelo base Qwen3-4B-Thinking-2507 y aplicar el adaptador con PEFT. El modelo base es un transformer denso de 4.000 millones de parámetros con modo de razonamiento extendido (etiquetas think) y una ventana de contexto de 262.144 tokens según las especificaciones públicas de la familia Qwen3.

La relevancia de esta ficha es limitada como referencia técnica: el repositorio se publicó el 31 de diciembre de 2026 sin descargas ni likes, y la model card conserva la plantilla por defecto sin rellenar, por lo que la mayoría de datos de entrenamiento, evaluación y licencia no están disponibles y deben consultarse en el modelo base. Es un ejemplo de adaptador comunitario de bajo coste para especialización vertical sobre un modelo abierto de 4B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; adaptador LoRA de tamaño no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base (no verificado para el adaptador) |
| Tipos de cuantizacion | No disponible en el adaptador; el base admite GGUF y cuantizaciones de la comunidad |
| Idiomas soportados | No disponibles (el base Qwen3 soporta multilingüismo amplio, incluido español) |
| Licencia | No disponible en el repositorio del adaptador; consultar la del base Qwen3 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0, compatible con transformers y TRL |
| Pipeline | text-generation |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) sobre Qwen3-4B-Thinking-2507, un transformer denso de 4.000 millones de parámetros de la familia Qwen3 de Alibaba. El modelo base incorpora un modo de razonamiento («thinking») que produce cadenas de pensamiento antes de la respuesta final, delimitadas por etiquetas think, y está optimizado para tareas de razonamiento matemático, código y lógica. La arquitectura interna concreta (número de capas, cabezas de atención, dimensiones ocultas) no se detalla en la información disponible del adaptador.

El entrenamiento del adaptador se realizó mediante SFT (Supervised Fine-Tuning) con TRL y PEFT 0.22.0, según las etiquetas del repositorio. No se especifican el dataset utilizado, el número de tokens de entrenamiento, los hiperparámetros (rango LoRA, alpha, tasa de aprendizaje) ni si hubo fases de RLHF o DPO. Tampoco se documenta el dominio médico con datos concretos: la orientación médica solo es inferible del nombre del repositorio. Las fases de entrenamiento del modelo base Qwen3 (pretraining y post-entrenamiento) no se recogen en la información proporcionada.

## Capacidades

- Generación de texto conversacional de un solo turno y multi-turno (etiqueta conversational).
- Razonamiento explícito mediante modo thinking del modelo base (etiquetas think).
- Razonamiento matemático y lógico heredado de Qwen3-4B-Thinking-2507.
- Generación de código y soporte de tool calling del modelo base, si el adaptador no lo degrada.
- Capacidad multilingüe del modelo base, incluido español.
- Especialización potencial en dominio médico por el ajuste fino, aunque sin datos verificables de evaluación clínica.
- No se documentan capacidades de visión, audio ni agentes específicas del adaptador.

## Casos de uso

- Asistente conversacional de orientación sanitaria: el modelo puede mantener diálogos multi-turno sobre síntomas, pruebas diagnósticas o terminología clínica, apoyándose en la ventana de contexto larga del base para incorporar historiales extensos. Requiere validación clínica antes de cualquier uso real.
- Resumen de informes médicos y notas de evolución: dado el contexto de 262.144 tokens del base, puede resumir historiales largos o múltiples documentos clínicos en una sola pasada si se aplica la cuantización adecuada.
- Soporte a la codificación clínica (CIE-10, SNOMED): útil como borrador de asignación de códigos a partir de descripciones textuales, con revisión humana obligatoria.
- Generación de material formativo para profesionales sanitarios: explicaciones de patologías, protocolos y terminología médica en formato conversacional.
- Preprocesamiento de datos clínicos en investigación: extracción y normalización de entidades médicas de textos no estructurados dentro de pipelines de anonimización y estructuración.
- Prototipado rápido en GPU de consumo: al ser un adaptador LoRA sobre un modelo 4B, permite experimentar con ajustes médicos en una RTX 4090 o similar, sin coste de entrenamiento elevado.
- Evaluación comparativa de técnicas PEFT: el repositorio sirve como referencia reproducible de un flujo SFT+LoRA con TRL sobre Qwen3, útil para investigadores que quieran replicar la metodología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, MedQA ni ninguna otra métrica, ni evaluaciones de dominio médico específicas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB en FP16/BF16 para el base de 4B más el adaptador; ~4-5 GB en cuantización 4-bit (GGUF Q4_K_M o AWQ). El adaptador en sí ocupa menos de 0,5 GB.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para despliegue en producción; RTX 3090, 4080 o incluso 4070 Ti para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 sin problemas en BF16; en GPUs de 8-12 GB mediante cuantización.
- Opciones de despliegue: vLLM (con soporte LoRA), TGI, llama.cpp/Ollama (tras fusionar adaptador y convertir a GGUF), transformers + PEFT.
- Latencia y throughput: no disponibles para este adaptador. En el modelo base 4B, en una RTX 4090 con vLLM se esperan cifras del orden de decenas de tokens por segundo, pero no están verificadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurix-Qwen3-4B-Medical (adaptador LoRA) | 4B base + LoRA | 262.144 (base) | No disponible | Community, 0 descargas |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | 262.144 | Apache 2.0 (familia Qwen3) | Oficial, amplia adopción |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama Community License | Oficial, amplia adopción |
| Meditron 7B (EPFL) | 7B | 16.000 | Llama 2 Community License | Académico |

El adaptador no puede compararse en rendimiento con los demás al carecer de benchmarks; la única ventaja verificable es su tamaño reducido y su integración directa con la familia Qwen3.

## Limitaciones y advertencias

- Model card sin completar: la mayoría de secciones están en «[More Information Needed]», por lo que no hay certeza sobre el dataset de entrenamiento, el dominio exacto ni los hiperparámetros.
- Dominio médico no verificado: el nombre sugiere especialización médica, pero no hay evaluaciones clínicas ni datos de MedQA/PubMedQA que lo respalden. Riesgo alto de alucinación en contenido clínico.
- Licencia no disponible: no se puede confirmar el uso comercial; debe comprobarse la licencia del base Qwen3-4B-Thinking-2507 (Apache 2.0 al momento de publicación) y asumir las restricciones del autor del adaptador.
- Riesgo de alucinación general de modelos de 4B: aunque el base emplea razonamiento extendido, el modelo puede producir información plausible pero incorrecta, especialmente en medicina.
- Sesgos: heredados del modelo base y del dataset de SFT (desconocido), sin análisis publicado.
- Sin control de seguridad clínica: no se documentan mitigaciones para contenido médico sensible (diagnóstico, dosificación, emergencias).
- Recomendación: usar solo con supervisión humana y sin indicaciones diagnósticas o terapéuticas directas al paciente.
- Repositorio con 0 descargas y 0 likes: falta validación de la comunidad, lo que aumenta el riesgo de problemas de calidad o de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/NaitikPrajapati/neurix-qwen3-4b-medical
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper citado en el repo (Lacoste et al., 2019, Machine Learning Impact): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- Calculadora de impacto medioambiental referenciada: https://mlco2.github.io/impact
