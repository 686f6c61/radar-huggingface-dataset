# arafid/Llama-3.1-8B-medical-qa-lora

## Resumen

Llama-3.1-8B-medical-qa-lora es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario arafid, que se aplica sobre el modelo base meta-llama/Llama-3.1-8B-Instruct para especializarlo en respuesta a preguntas médicas breves. No constituye un modelo independiente: los pesos del modelo base no se modifican ni se redistribuyen, y el repositorio del adaptador ocupa aproximadamente 0,2 GB en formato safetensors.

El adaptador se ha entrenado con un subconjunto filtrado de dos datasets de Medalpaca (medical_meadow_mediqa y medical_meadow_wikidoc_patient_information), tras eliminar casi-duplicados con MinHash y dividir por grupo de pregunta (5.262 ejemplos de entrenamiento, 660 de validación y 657 de test). El autor declara explícitamente que su uso previsto es investigación y aprendizaje sobre fine-tuning LoRA en QA médico, y advierte que no debe emplearse para consejo médico, diagnóstico ni tratamiento.

Es relevante como ejemplo de un flujo de trabajo reciente y muy ligero (LoRA de rango 16 sobre un modelo de 8B con ventana de 4096 tokens) para adaptar un LLM generalista a un dominio vertical con pocos ejemplos y sin reentrenamiento completo, pero debe tratarse con cautela: el repositorio no tiene descargas ni valoraciones, no publica resultados de benchmarks y la documentación del autor es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA sobre Llama-3.1-8B-Instruct; LoRA rango 16, alpha 32, dropout 0,05 |
| Parametros totales | No disponible el recuento exacto del adaptador (rango LoRA 16 sobre los módulos down_proj, gate_proj, k_proj, o_proj, q_proj, up_proj y v_proj); modelo base de 8.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento; capacidades del modelo base Llama-3.1-8B-Instruct hasta 128K tokens |
| Tipos de cuantizacion | No disponible en la información del repositorio; el autor entrena e infiere el modelo base en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.1 (Licencia Comunitaria de Llama 3.1) |
| Formato de pesos | safetensors (adaptador PEFT), tamaño del repositorio ~0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout de 0,05, aplicado a los módulos de proyección lineales de todo el bloque transformer del base: down_proj, gate_proj, k_proj, o_proj, q_proj, up_proj y v_proj. El base es meta-llama/Llama-3.1-8B-Instruct, cargado en bf16; el adaptador se aplica en tiempo de inferencia con la librería PEFT.

El entrenamiento usó datos de los datasets medalpaca/medical_meadow_mediqa y medalpaca/medical_meadow_wikidoc_patient_information. Tras eliminar casi-duplicados con MinHash, se dividió por grupo de pregunta en 5.262 ejemplos de entrenamiento, 660 de validación y 657 de test. Hiperparámetros: learning rate de 0,0002 con scheduler cosine y warmup del 3 %, 2 épocas, batch efectivo de 32, longitud máxima de 4096 tokens y precisión bf16. La mejor pérdida de validación registrada fue 1,4090 en el paso 160. No se documenta el uso de RLHF, DPO ni técnicas adicionales de alineamiento.

## Capacidades

- Generación de texto en inglés orientada a respuestas breves ante preguntas médicas, según los datos de fine-tuning.
- Razonamiento y conversación multi-turno heredados del modelo base Llama-3.1-8B-Instruct.
- Soporte de tool calling / function calling: heredado del modelo base instruccional, aunque no está documentado para este adaptador.
- Capacidad para seguir instrucciones y usar plantillas de chat de Llama 3.
- Multi-idioma limitado: el adaptador se ha entrenado en inglés; se declara únicamente "en".
- Capacidades bosquejadas del base (código, matemáticas) presentes de forma residual, pero no evaluadas en este adaptador.

## Casos de uso

- Investigación sobre LoRA en dominios médicos: reproducción del flujo de fine-tuning sobre datasets de QA médico para estudiar el efecto del rango, el dataset y la longitud de contexto.
- Educación y aprendizaje: usar el adaptador como caso práctico en cursos de PEFT para comparar el rendimiento del base frente al base + adaptador en conjuntos pequeños.
- Prototipado de asistentes de FAQ médicas para entornos controlados: el adaptador responde de forma concisa en inglés a preguntas simples extraídas de fuentes tipo WikiDoc.
- Evaluación de controles de seguridad: analizar la propensión del adaptador a dar respuestas erróneas o incompletas y diseñar filtros o avisos.
- Generación de borradores para personal no clínico: redactar respuestas iniciales que un profesional revisa y edita, con el contexto de que el autor desaconseja su uso clínico.
- Integración en pipelines de evaluación con vLLM o transformers: comparar pérdida o exactitud en validación frente al modelo base usando la división publicada.
- Benchmarking de adaptadores ligeros: medir coste de memoria (0,2 GB del adaptador) frente a un fine-tuning completo del modelo base de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una pérdida de validación de 1,4090 en el paso 160 durante el entrenamiento; no se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de QA médico.

## Requisitos de hardware

- VRAM estimada para inferencia del base en bf16: aproximadamente 16 GB solo para pesos (8B × 2 bytes), más activaciones y caché KV; el adaptador añade solo unos ~0,2 GB.
- VRAM estimada con cuantización de 8 bits: ~8-9 GB; con cuantización de 4 bits: ~4,5-5,5 GB (estimaciones habituales para 8B, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100 80GB, L40S, RTX 4090 (24 GB) para bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB en bf16 y en GPUs de 8-12 GB con cuantización de 4 bits (no verificado por el autor).
- Opciones de despliegue: transformers con peft y el snippet publicado; llama.cpp/Ollama requieren convertir y fusionar el adaptador; vLLM y TGI son compatibles a través del modelo base con LoRA dinámico (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; el autor no publica métricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arafid/Llama-3.1-8B-medical-qa-lora | Adaptador LoRA sobre 8B | 4096 en entrenamiento; base hasta 128K | Sin benchmarks publicados; loss val 1,4090 | llama3.1 | 0 descargas, 0 likes |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Publicado por Meta en su model card | llama3.1 | Muy desplegado |
| Adaptadores LoRA médicos similares en HF (p. ej. sobre base 7B-8B) | 7B-8B + LoRA | Variable | Variable; rara vez evaluados con rigor | Según base | Variable |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada; no hay datos de evaluación comunes para contrastar.

## Limitaciones y advertencias

- El autor advierte explícitamente: no usar para consejo médico, diagnóstico ni tratamiento. Las respuestas pueden ser erróneas o incompletas y no han sido revisadas por clínicos.
- Riesgo elevado de alucinación: el entrenamiento con datasets pequeños (5.262 ejemplos) y 2 épocas sobre un base generalista no garantiza precisión factual médica.
- Sesgos del modelo base y de los datasets Medalpaca (procedentes de fuentes como WikiDoc y MediQA), no analizados en el repositorio.
- Entrenado únicamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de entrenamiento limitada a 4096 tokens, aunque el base soporte más; el adaptador no ha sido entrenado con contextos largos.
- Licencia llama3.1: uso comercial sujeto a los términos de la Licencia Comunitaria de Llama 3.1, incluido el cumplimiento de la política de uso aceptable y las obligaciones de atribución.
- Sin métricas de evaluación, sin descargas ni valoraciones: el adaptador no ha sido validado por terceros.
- Repositorio de tamaño 0,2 GB y creado el mismo día de la ficha (2026-12-28): posible experimento archivado, no mantenido.
- La carpeta de adaptador debe ir acompañada del modelo base correcto y respetar la plantilla de chat de Llama 3; usar otra plantilla puede degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/arafid/Llama-3.1-8B-medical-qa-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset MediQA (Medalpaca): https://huggingface.co/datasets/medalpaca/medical_meadow_mediqa
- Dataset WikiDoc patient information (Medalpaca): https://huggingface.co/datasets/medalpaca/medical_meadow_wikidoc_patient_information
- Librería PEFT: https://github.com/huggingface/peft
