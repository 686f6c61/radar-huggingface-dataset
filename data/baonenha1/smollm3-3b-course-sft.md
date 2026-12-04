# Baonenha1/SmolLM3-3B-Course-SFT

## Resumen

SmolLM3-3B-Course-SFT es un adaptador LoRA de rango 8 publicado por el usuario Baonenha1 como proyecto del curso Smol Course. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que debe cargarse sobre el modelo base HuggingFaceTB/SmolLM3-3B-Base. El objetivo del entrenamiento es el ajuste supervisado (SFT) orientado a la resolución de problemas matemáticos de nivel escolar, usando el dataset openai/gsm8k como fuente de instrucciones.

El adaptador congela los pesos del modelo base y entrena únicamente las proyecciones query y value de la atención con LoRA de rango 8, sumando un total de 1.916.928 parámetros entrenables. La pérdida de validación media sobre 16 prompts reservados descendió de 1,00029 a 0,50078 tras el entrenamiento, lo que indica una adaptación clara a la distribución de entrenamiento, aunque el propio autor advierte que el conjunto de validación mide únicamente esa adaptación.

Por su naturaleza de proyecto didáctico, el artefacto es relevante como ejemplo reproducible de un pipeline de SFT con PEFT y Transformers sobre un modelo de 3B, no como modelo de producción. El repositorio ocupa 0,0 GB, no declara idiomas soportados y acumula 26 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer SmolLM3-3B-Base; rango 8 en proyecciones query y value |
| Parametros totales | 1.916.928 parametros entrenables en el adaptador; pesos del modelo base requeridos aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens de longitud maxima de secuencia durante el entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B-Base, un transformer de 3.000 millones de parámetros. La intervención LoRA tiene rango 8 y se limita a las proyecciones query y value de las capas de atención, con 1.916.928 parámetros entrenables en total. El objetivo de entrenamiento es entropía cruzada media calculada únicamente sobre los tokens de respuesta del asistente, lo que concentra la señal de aprendizaje en la generación y no en el prompt.

El dataset es openai/gsm8k. Un barajado con semilla fija selecciona 512 prompts distintos para entrenamiento y 16 prompts separados para validación, con una longitud máxima de secuencia de 384 tokens. La pérdida de validación media pasó de 1,00029 a 0,50078. El entrenamiento se ejecutó con Python, PyTorch, Transformers 4.57.6, PEFT 0.17.1, PyArrow y Accelerate; los metadatos y las pérdidas por micro-lote están en el fichero training.json del repositorio. No se documentan fases de RLHF ni DPO, ni innovaciones de decodificación.

## Capacidades

- Generación de texto conversacional condicionada al formato de instrucciones empleado en el SFT.
- Resolución de problemas aritméticos de nivel escolar, alineada con la distribución de GSM8K.
- Razonamiento paso a paso implícito en las respuestas de matemáticas, siempre que el prompt reproduzca el estilo de entrenamiento.
- Herencia de las capacidades del modelo base SmolLM3-3B-Base, incluidas generación general y conocimiento lingüístico, aunque el adaptador no las refuerza.
- Soporte de tool calling: no disponible de forma específica en el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma específica.
- Capacidades multilingües: no documentadas; el adaptador no declara idiomas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Experimentación docente en cursos de fine-tuning: sirve como referencia reproducible de un pipeline SFT con PEFT, Transformers y Accelerate, con scripts train.py y evaluate.py y métricas registradas en training.json.
- Prototipado de asistentes matemáticos acotados: para preguntas de aritmética escolar en las que el formato de entrada se asemeje a GSM8K, el adaptador desplaza la distribución del modelo base hacia respuestas de tipo solución paso a paso.
- Comparación de estrategias de adaptación: al ser un LoRA de rango 8 sobre query y value, permite contrastar con otros rangos o módulos objetivo manteniendo el mismo base y dataset.
- Evaluación de olvido catastrófico: útil para medir cuánto se degrada el rendimiento general del modelo base tras un SFT estrecho sobre 512 prompts.
- Generación de datos sintéticos de matemáticas: puede emplearse para producir borradores de soluciones que luego se filtran y validan con un verificador simbólico.
- Docencia sobre evaluación de modelos: el contraste entre pérdida de validación (1,00029 a 0,50078) y generalización real es un caso práctico para enseñar los límites de las métricas de validación in-distribution.
- Integración en demos de bajo coste: al requerir solo el adaptador y el base de 3B, cabe en entornos de laboratorio con una única GPU consumer para inferencia en cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de validación media sobre 16 prompts reservados, que pasó de 1,00029 a 0,50078.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base SmolLM3-3B-Base. En fp16, aproximadamente 6-7 GB solo para pesos; en cuantización de 8 bits, en torno a 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB. Estas cifras son estimaciones por tamaño y no están confirmadas en la información proporcionada.
- GPU recomendadas: para fp16, una RTX 4090 (24 GB) o A100/H100 con margen amplio; para cuantización 4 bits, GPU consumer de 8 GB o más.
- Cabe en GPU consumer: sí, en modelos con al menos 8 GB de VRAM si se cuantiza el base; en fp16 se recomienda 12 GB o más.
- Opciones de despliegue: carga con Transformers y PEFT (PeftModel.from_pretrained sobre el base); llama.cpp y Ollama requieren fusionar el adaptador con el base antes de convertir a GGUF; vLLM y TGI admiten adaptadores LoRA en algunos casos, aunque no se documenta compatibilidad específica con este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-Course-SFT | 1,9 M entrenables (base 3B) | 384 tokens en entrenamiento | Adaptador LoRA SFT | apache-2.0 | Hugging Face, 26 descargas |
| HuggingFaceTB/SmolLM3-3B-Base | 3B | no disponible en la informacion proporcionada | Modelo base completo | no disponible en la informacion proporcionada | Hugging Face |
| Adaptadores SFT equivalentes del Smol Course | variable | variable | LoRA SFT | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar HuggingFaceTB/SmolLM3-3B-Base para funcionar.
- El conjunto de validación de 16 prompts mide adaptación a la distribución de entrenamiento, no generalización; la mejora de pérdida no garantiza calidad fuera de GSM8K.
- Entrenado con solo 512 prompts y longitud máxima de 384 tokens, por lo que prompts largos o de otro dominio pueden degradar el comportamiento.
- Riesgo de olvido catastrófico de las capacidades generales del base tras el SFT estrecho.
- Riesgo de alucinación en razonamiento matemático: no se documenta verificación simbólica de las soluciones.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Sesgos: no documentados por el autor; hereda los del modelo base.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar también la licencia del modelo base.
- Proyecto didáctico sin mantenimiento declarado ni resultados de benchmarks publicados; no recomendado como componente crítico en producción sin evaluación propia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Baonenha1/SmolLM3-3B-Course-SFT
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base/tree/d78a42f79198603e614095753484a04c10c2b940
- Dataset: openai/gsm8k (referenciado en la model card)
