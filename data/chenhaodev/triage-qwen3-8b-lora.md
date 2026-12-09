# chenhaodev/triage-qwen3-8b-lora

## Resumen

triage-qwen3-8b-lora es un adaptador LoRA (QLoRA de 4 bits) entrenado sobre el modelo base Qwen/Qwen3-8B por el autor chenhaodev. Su propósito es especializar el modelo en triaje telefónico médico de adultos: recibe una queja o llamada de un paciente en lenguaje natural (prioritariamente en chino) y devuelve un nivel de triaje (emergencia, urgente o no agudo), una sospecha diagnóstica y una recomendación de actuación. El adaptador se distribuye como pesos PEFT en safetensors, con un tamaño de repositorio de 0,2 GB.

La relevancia del modelo reside en su enfoque de destilación de conocimiento: parte de un manual de protocolos de triaje telefónico de 481 páginas, del que extrae 887 registros estructurados síntoma-triaje-actuación, y utiliza un modelo profesor servido con vLLM para reescribirlos como quejas de pacientes en primera persona. Sobre esos datos se aplica un ajuste supervisado con Unsloth y QLoRA de 4 bits. El resultado es un asistente de dominio muy acotado, pensado como apoyo a personal de triaje y no como sustituto del juicio clínico.

Es un adaptador pequeño y de nicho, con solo 35 descargas y 1 like en el momento de la consulta, y el propio autor advierte que no dispone de evaluación sobre conjunto reservado. Por tanto, debe considerarse una prueba de concepto reproducible más que un componente listo para producción. La licencia Apache 2.0 del adaptador facilita su experimentación, aunque el corpus original no se distribuye por motivos de derechos de autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-8B); QLoRA de 4 bits en entrenamiento, r=16, alpha=16, use_rslora |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base Qwen3-8B tiene 8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de inferencia usa max_seq_length=2048 |
| Tipos de cuantizacion | Entrenamiento en 4 bits (QLoRA); el autor menciona como mejora futura exportar pesos de 16 bits para vLLM |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8 mil millones de parámetros. El entrenamiento emplea QLoRA de 4 bits con rango 16, alpha 16 y la variante use_rslora, mediante la librería Unsloth. El conjunto de datos se construye en dos fases: primero se parsea un manual de protocolos de triaje telefónico de adultos de 481 páginas con estructura de tabla a tres columnas, obteniendo 887 registros de síntoma, nivel de triaje y actuación; después un modelo profesor local servido con vLLM reescribe cada registro como una queja realista en primera persona en chino, preservando toda la información médica. La distribución de niveles queda en 236 casos de emergencia, 375 urgentes y 276 no agudos.

El ajuste supervisado se ejecuta sobre 842 ejemplos de entrenamiento y 45 de validación, durante 5 épocas y 530 pasos, con una pérdida que desciende de 3,88 a 0,156. En inferencia se recomienda desactivar el modo de razonamiento (enable_thinking=False) para obtener directamente el juicio de triaje, y se sugiere temperatura 0,7, top_p 0,8 y top_k 20 con un máximo de 200 tokens nuevos. El repositorio incluye scripts propios para el parseo de protocolos, la destilación con el profesor, la preparación de datos, el entrenamiento LoRA y la construcción de una base de conocimiento FAISS para recuperación aumentada.

## Capacidades

- Generación de texto conversacional orientada a dominios clínicos de triaje telefónico.
- Clasificación de urgencia en tres niveles: emergencia, urgente y no agudo.
- Emisión de una sospecha diagnóstica o consideración clínica junto al nivel de triaje.
- Recomendación de actuación o disposición inicial del paciente.
- Comprensión de quejas en primera persona en chino, con soporte declarado también para inglés.
- Modo sin razonamiento explícito (enable_thinking=False) para respuestas directas y breves.
- Integración con una base de conocimiento FAISS incluida en el repositorio para recuperación de protocolos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Apoyo a enfermería de triaje telefónico: el adaptador recibe la queja del paciente y devuelve nivel de urgencia, sospecha y actuación, sirviendo como segunda opinión estructurada antes de la decisión humana.
- Formación de personal de triaje: se pueden introducir casos sintéticos y comparar la salida del modelo con el protocolo de referencia para entrenar criterio clínico en entornos controlados.
- Prototipado de asistentes de línea de salud: con 0,2 GB de adaptador y el base de 8B, es viable montar una demo interna con Unsloth o vLLM sin infraestructura pesada.
- Investigación en destilación de conocimiento médico: el repositorio incluye el pipeline completo de parseo, destilación y SFT, reutilizable para otros manuales de protocolos.
- Construcción de sistemas de recuperación aumentada: los scripts build_rag.py y search_rag.py permiten combinar la generación con búsqueda FAISS sobre protocolos, reduciendo respuestas fuera de guía.
- Evaluación comparativa de adaptadores LoRA en dominio sanitario: sirve como línea base para medir el efecto de distintos corpus o configuraciones de QLoRA.
- Generación de material de simulación clínica: el modelo profesor y las plantillas permiten crear escenarios de llamada realistas para pruebas de usabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no existe evaluación sobre conjunto reservado y que la pérdida de entrenamiento no representa el rendimiento real.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,2 GB; el modelo base Qwen3-8B en 4 bits requiere del orden de 5-6 GB de VRAM para pesos, más overhead de contexto y activaciones.
- GPU recomendadas: A100 o H100 para despliegue con vLLM a 16 bits; RTX 4090 (24 GB) o RTX 3090 para inferencia en 4 bits con Unsloth.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más usando cuantización de 4 bits; el ejemplo del autor usa load_in_4bit=True.
- Opciones de despliegue: Unsloth (usado en el ejemplo), vLLM (mencionado como mejora futura con pesos de 16 bits), llama.cpp u Ollama no están documentados para este adaptador.
- Latencia y throughput: no disponibles; el autor fija max_new_tokens=200 y una configuración de muestreo concreta, pero no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| triage-qwen3-8b-lora | Adaptador sobre 8B | No disponible (ejemplo a 2048) | Triaje telefónico médico | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la informacion | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Alternativas de triaje médico especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada, por lo que la comparación se limita al modelo base.

## Limitaciones y advertencias

- El autor declara que el modelo es solo para investigación y apoyo, no constituye consejo médico y no sustituye a profesionales ni a la valoración de emergencia.
- No hay evaluación sobre conjunto reservado; la pérdida de entrenamiento (3,88 a 0,156) no es indicativa de calidad clínica.
- Riesgo de alucinación en sospechas diagnósticas y recomendaciones, especialmente ante síntomas no cubiertos por los 887 registros del manual.
- Sesgo de dominio y de idioma: entrenado sobre un único manual de triaje de adultos y con datos en chino; el soporte de inglés está declarado pero no evaluado.
- El corpus de entrenamiento deriva de una obra con derechos de autor y no se distribuye; la reproducibilidad exige gestionar la licencia del texto original.
- El conjunto de validación es muy pequeño (45 ejemplos), lo que limita la fiabilidad de cualquier métrica de generalización.
- Uso comercial: la licencia Apache 2.0 cubre el adaptador, pero el uso clínico real exige cumplimiento normativo sanitario y validación externa.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenhaodev/triage-qwen3-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de scripts: incluido en el propio repositorio del modelo (carpeta scripts/)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
