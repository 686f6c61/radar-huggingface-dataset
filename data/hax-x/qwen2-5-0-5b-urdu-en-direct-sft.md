# hax-x/qwen2.5-0.5b-urdu-en-direct-sft

## Resumen

Qwen2.5-0.5B Urdu–English Direct SFT Baseline es un ajuste fino por supervisión directa (SFT) de Qwen/Qwen2.5-0.5B, publicado por el usuario hax-x como proyecto académico de adaptación de un modelo compacto al urdu y al inglés. El modelo parte del checkpoint base original, sin fase de preentrenamiento continuado (CPT), y aplica LoRA con posterior fusión de los pesos en el checkpoint final.

Con 494 millones de parámetros y un formato de pesos en safetensors, está pensado para experimentación académica en seguimiento de instrucciones bilingüe urdu–inglés en entornos con recursos muy limitados. La ventana de contexto usada durante el entrenamiento es de 1.024 tokens.

Su relevancia es metodológica más que de rendimiento: documenta un baseline reproducible con datos públicos (Alif Urdu-Instruct, Aya y Smol-SmolTalk) y métricas de perplejidad y evaluación LLM-as-a-judge, pero el propio autor advierte de que el entrenamiento se limitó a 150 pasos de optimizador (aproximadamente 0,2175 de época) y de que no apto para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (familia Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors FP16); cuantizaciones GGUF/AWQ/BnB no publicadas por el autor |
| Idiomas soportados | Urdu e inglés (según la model card); resto no disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (pesos LoRA fusionados, tamaño del repositorio 2,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, heredado del checkpoint Qwen/Qwen2.5-0.5B, con los pesos de LoRA ya fusionados en el estado guardado. El ajuste se realizó con LoRA de rango 64, alpha 128 y dropout 0,05, tasa de aprendizaje 2e-5 y precisión FP16, usando la plantilla de chat de Qwen.

El conjunto de entrenamiento consta de 44.579 ejemplos bilingües de instrucción-respuesta: instrucciones en urdu de Alif Urdu-Instruct y ejemplos en urdu de Aya, y ejemplos en inglés de Smol-SmolTalk. La secuencia máxima se fijó en 1.024 tokens y el entrenamiento se detuvo a los 150 pasos de optimizador (unos 0,2175 de época), un recorte deliberado por límite de tiempo de GPU. No se menciona RLHF ni DPO, ni decodificación especulativa, atención lineal u otra innovación arquitectónica añadida: la contribución es exclusivamente el ajuste supervisado con datos bilingües.

## Capacidades

- Generación de texto e instrucciones en urdu e inglés con la plantilla de chat de Qwen.
- Correspondencia de idioma con el prompt: 93,3 % en prompts en urdu y 96,7 % en prompts en inglés, según la evaluación del autor.
- Conversación multi-turno limitada a la ventana de 1.024 tokens manejada en entrenamiento.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta comportamiento de agente ni razonamiento de múltiples pasos.
- No se documenta modo de razonamiento extenso ni etiquetas think.
- No se documentan capacidades de visión, audio ni matemáticas específicas.
- Conocimiento del mundo delegado en el checkpoint base de 0,5B, no evaluado de forma específica.

## Casos de uso

- Experimentación académica de SFT bilingüe: sirve como línea base reproducible para comparar con variantes con CPT previo o con más pasos de entrenamiento, usando las métricas de perplejidad (13,113 en urdu y 13,324 en inglés).
- Evaluación de correspondencia de idioma: útil para medir la deriva entre idiomas en modelos pequeños con prompts en urdu, mediante el índice de coincidencia idioma de respuesta–prompt del 93,3 % y 96,7 %.
- Generación de respuestas cortas en urdu para prototipos de interfaz: con 1.024 tokens de contexto resulta adecuado para preguntas y respuestas breves en demostraciones docentes, siempre con revisión humana.
- Creación de conjuntos de evaluación sintéticos: puede generar instrucciones y respuestas de referencia en inglés a partir de los ejemplos de Smol-SmolTalk para construir test de seguimiento de instrucciones en un curso.
- Ablación de hiperparámetros de LoRA: el checkpoint permite estudiar el efecto de rango, alpha y dropout con la configuración documentada (rango 64, alpha 128, dropout 0,05) en un presupuesto de GPU muy reducido.
- Inferencia en CPU o GPU de gama de entrada: al pesar 494 millones de parámetros, es viable para demostraciones en portátiles sin acelerador dedicado mediante Transformers, útil en aulas sin infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card (perplejidad en validación):

| Idioma | PPL |
|---|---:|
| Urdu | 13,113 |
| Inglés | 13,324 |

Evaluación LLM-as-a-judge puntual sobre 60 prompts bilingües (escala 1–10):

| Corrección | Fluidez | Correspondencia de idioma | Global |
|---:|---:|---:|---:|
| 2,33 | 2,55 | 8,38 | 1,82 |

No se ejecutó evaluación por pares (pairwise). No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Las cifras anteriores son experimentales y el autor indica que deben interpretarse teniendo en cuenta el escaso presupuesto de entrenamiento y las limitaciones del juez.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 1 GB solo para pesos (494 millones de parámetros), más memoria de activaciones; el repositorio ocupa 2,0 GB.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 2060) puede servir para inferencia en FP16 o con cuantización.
- GPU de centro de datos (A100, H100) innecesarias para inferencia; sobradas para reentrenar con LoRA en minutos.
- Despliegue: Transformers con la plantilla de chat de Qwen es la vía documentada; llama.cpp, Ollama, vLLM o TGI son viables en principio, aunque el autor no publica conversiones a GGUF ni configuraciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento documentado: LoRA en FP16 con 150 pasos de optimizador, lo que sugiere viabilidad en una única GPU de consumo o una GPU de gama profesional pequeña.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen2.5-0.5B Urdu–English Direct SFT | 494 M | 1.024 tokens en entrenamiento | Urdu e inglés | No disponible | Publicado el 27-12-2026 |
| Qwen/Qwen2.5-0.5B (base) | 494 M | Contexto nativo no disponible | Multilingüe (según Qwen) | No disponible en la información | Disponible |
| Alternativas de SFT bilingüe del mismo tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados comparativos frente a modelos similares ni de alternativas con las que contrastar rendimiento, por lo que la comparación cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Entrenamiento muy corto: 150 pasos de optimizador, aproximadamente 0,2175 de época sobre 44.579 ejemplos, lo que explica puntuaciones bajas de corrección (2,33) y fluidez (2,55) sobre 10.
- Riesgo alto de respuestas incorrectas, incompletas o poco naturales, especialmente en urdu, según la propia model card.
- No evaluado para usos críticos de seguridad ni para producción.
- Licencia no indicada: la model card no concede derechos sobre los conjuntos de datos subyacentes y recomienda revisar los términos de Alif Urdu-Instruct, Aya y Smol-SmolTalk antes de redistribuir artefactos derivados.En particular, la licencia del propio checkpoint es un dato ausente.
- Ventana de contexto efectiva limitada a 1.024 tokens en el entrenamiento, insuficiente para documentos largos o conversaciones extensas.
- Tamaño de 0,5B: conocimiento del mundo y razonamiento limitados por capacidad, no compensados por el SFT.
- Idiomas no evaluados fuera de urdu e inglés; no hay datos de sesgos.
- Evaluación incompleta: sin benchmark estándar ni evaluación por pares; el juez LLM introduce sesgo propio.
- 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hax-x/qwen2.5-0.5b-urdu-en-direct-sft
- Checkpoint base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Alif Urdu-Instruct: no disponible (referencia mencionada en la model card sin URL)
- Aya: no disponible (referencia mencionada en la model card sin URL)
- Smol-SmolTalk: no disponible (referencia mencionada en la model card sin URL)
- Papers, blog y demos: no disponibles en la información proporcionada
