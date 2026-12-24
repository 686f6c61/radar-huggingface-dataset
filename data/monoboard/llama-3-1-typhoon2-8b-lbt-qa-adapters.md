# monoboard/Llama-3.1-Typhoon2-8B-LBT-QA-adapters

## Resumen

Llama-3.1-Typhoon2-8B-LBT-QA-adapters es un repositorio de adaptadores QLoRA (PEFT) entrenados sobre el modelo base `scb10x/llama3.1-typhoon2-8b-instruct`, una variante de Llama 3.1 de 8.000 millones de parámetros adaptada al tailandés por SCB 10X. El repositorio no contiene un modelo completo, sino 60 ejecuciones de ajuste fino (una carpeta por ejecución) orientadas a respuesta a preguntas con citas sobre el impuesto tailandés de tierras y edificios (land and buildings tax).

Cada carpeta incluye el adaptador final (`adapter_config.json`, `adapter_model.safetensors`) y un `run_info.json` con hiperparámetros, fases de entrenamiento, checkpoints conservados y tiempos. Las ejecuciones cubren cuatro currículos (C1 a C4), distintos rangos LoRA (16, 32, 64 y 128), varias semillas y presupuestos de dos o tres épocas, lo que convierte al repositorio en un artefacto de investigación reproducible más que en un modelo listo para producción.

Su relevancia es acotada pero clara: ofrece a investigadores en PLN legal tailandés un conjunto sistemático de adaptadores para estudiar el efecto de currículos, rango y semilla en tareas de QA con fundamentación en citas, sobre un modelo base que ya domina el tailandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptadores LoRA/QLoRA sobre el modelo base |
| Parametros totales | 8B en el modelo base; adaptadores de 0,17 GB (r16) a 1,34 GB (r128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | QLoRA para entrenamiento; cuantizacion de inferencia no disponible |
| Idiomas soportados | tailandes (th) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptadores PEFT); libreria peft |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 de 8B en su variante Typhoon2-Instruct de SCB 10X, un transformer decoder-only con atención estándar. Sobre él se aplican adaptadores LoRA entrenados con QLoRA, con rango variable (16, 32, 64 y 128) y alpha igual al rango. El repositorio documenta 60 ejecuciones con cuatro currículos: C1 (solo formato explícito), C2 (RAFT), C3 (implícito y luego explícito) y C4 (explícito y luego implícito).

Los hiperparámetros comunes son tasa de aprendizaje 2e-4, presupuestos de dos o tres épocas (algunas ejecuciones con `-ep3`), y controles `-full` con todos los pasos y pesos finales. Los checkpoints conservados varían según el currículo (por ejemplo, paso 5884 en C1 de dos épocas, 5500 en C1/C2 de tres épocas, 2942 o 4413 en C3/C4). Los prompts de entrenamiento y evaluación están en el material suplementario S1 del artículo asociado, y la inferencia debe usar el formato explícito.

## Capacidades

- Respuesta a preguntas con citas fundamentadas sobre normativa tailandesa de impuesto de tierras y edificios.
- Generación de texto en tailandés (idioma del modelo base y de los adaptadores).
- Razonamiento sobre documentos legales cuando se le proporciona contexto en formato explícito.
- Integración en pipelines RAG (etiqueta `rag` en el repositorio).
- Capacidades heredadas del modelo base Typhoon2-Instruct (generación, instrucciones), aunque no se detallan en la información disponible.
- No se documentan tool calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Asistencia a funcionarios tributarios: el adaptador responde consultas sobre el impuesto de tierras y edificios citando las disposiciones aplicables, lo que permite verificar la fundamentación de cada respuesta.
- Sistemas RAG legales: combinado con un recuperador documental, el adaptador genera respuestas ancladas en los fragmentos recuperados usando el formato explícito exigido en inferencia.
- Investigación reproducible en PLN legal: las 60 ejecuciones permiten comparar currículos, rangos y semillas bajo condiciones controladas para estudiar el efecto en la calidad de las citas.
- Evaluación de estrategias de ajuste: los controles `-full` y las variantes de época sirven para analizar la estabilidad del entrenamiento LoRA en dominios especializados.
- Prototipos de consulta ciudadana en tailandés: un chatbot que explica obligaciones tributarias con referencias normativas, siempre con revisión humana.
- Análisis de sensibilidad a hiperparámetros: los pares r16/r32/r64/r128 con la misma semilla permiten medir el compromiso entre tamaño del adaptador y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 8B en fp16 se requieren del orden de 16 GB, y en cuantización de 4 bits alrededor de 5-6 GB, más el adaptador (0,17 a 1,34 GB según rango).
- GPU recomendadas: no especificadas en la información; por tamaño del modelo base, GPU de 24 GB o superiores (A100, H100, RTX 4090) son adecuadas para fp16.
- Cabe en GPU de consumo: presumiblemente en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización, aunque no está confirmado en la información.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` con `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-Typhoon2-8B-LBT-QA-adapters | 8B base + LoRA | no disponible | no disponible | Llama 3.1 Community | Hugging Face (adaptadores) |
| scb10x/llama3.1-typhoon2-8b-instruct | 8B | no disponible | no disponible | Llama 3.1 Community | Hugging Face |
| Meta Llama 3.1 8B Instruct | 8B | no disponible | no disponible | Llama 3.1 Community | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el autor indica explícitamente que no constituye asesoramiento legal.
- Los adaptadores están especializados en un dominio muy estrecho (impuesto tailandés de tierras y edificios) y no deben usarse como modelo general.
- La inferencia debe realizarse con el formato explícito de prompts; otros formatos pueden degradar la calidad.
- Riesgo de alucinación en citas normativas: aunque el objetivo es la fundamentación, no hay garantía de exactitud legal.
- Licencia Llama 3.1 Community con su política de uso aceptable; restricciones para uso comercial según los términos de Meta.
- Solo tailandés; no se documenta soporte multilingüe.
- El repositorio pesa 44,3 GB y contiene 60 ejecuciones; es necesario seleccionar una carpeta concreta.
- Sin descargas ni valoraciones registradas, lo que dificulta evaluar su validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/monoboard/Llama-3.1-Typhoon2-8B-LBT-QA-adapters
- Modelo base: https://huggingface.co/scb10x/llama3.1-typhoon2-8b-instruct
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
