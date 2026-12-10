# isbondarev/gigachat3.1-10b-a1.8b-bf16-adapter-sql

## Resumen

`isbondarev/gigachat3.1-10b-a1.8b-bf16-adapter-sql` es un adaptador LoRA (PEFT) de ajuste fino sobre el modelo base `ai-sage/GigaChat3.1-10B-A1.8B-bf16`, desarrollado por el usuario isbondarev. El adaptador está orientado, a juzgar por su nombre, a tareas de generación de SQL, y se ha entrenado con Llama Factory sobre un conjunto de datos privado denominado `user_dataset`. No se trata de un modelo completo, sino de un delta de pesos que debe cargarse junto al modelo base para poder usarse.

El modelo base GigaChat3.1-10B-A1.8B es un transformer de tipo Mixture of Experts (MoE) con 10 mil millones de parámetros totales y 1.800 millones de parámetros activos por token, desarrollado por ai-sage (Sber). El adaptador hereda por tanto esa arquitectura y esa ventana de contexto, aunque la model card no documenta ni el contexto ni los idiomas soportados.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, la model card es la plantilla automática de Hugging Face Trainer sin completar, y no se han publicado resultados de evaluación. Debe tratarse como un experimento de ajuste fino reproducible más que como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base GigaChat3.1-10B-A1.8B) |
| Parametros totales | No disponible para el adaptador; modelo base: 10B |
| Parametros activos | No disponible para el adaptador; modelo base: 1.8B |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base en bf16) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en bf16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con Llama Factory sobre el modelo `ai-sage/GigaChat3.1-10B-A1.8B-bf16`. El modelo base es un transformer con mezcla de expertos de 10B parámetros totales y 1.8B activos, lo que permite inferencia con un coste computacional cercano al de un modelo denso de ~2B pese a almacenar 10B. El adaptador en sí ocupa 0.5 GB en el repositorio, coherente con un rango LoRA moderado sobre un modelo de ese tamaño.

Los hiperparámetros declarados en la model card son: learning rate 1e-4, batch de entrenamiento 4 con acumulación de gradiente 8 (batch efectivo 32), optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-8, scheduler coseno con warmup del 10%, una sola época y semilla 42. El dataset de entrenamiento se denomina `user_dataset` y no se documenta su composición, tamaño ni procedencia. No se indica si hubo RLHF, DPO ni ninguna fase de alineamiento adicional sobre el adaptador. Las versiones de framework son PEFT 0.18.1, Transformers 4.57.1, PyTorch 2.11.0+cu126, Datasets 4.0.0 y Tokenizers 0.22.2.

## Capacidades

- Generación de texto conversacional, heredada del modelo base GigaChat3.1.
- Especialización declarada (por el nombre del repositorio) en generación de consultas SQL; no hay documentación que cuantifique esta capacidad.
- Razonamiento y código: presumiblemente heredados del base, aunque el ajuste fino puede haber degradado otras capacidades al entrenarse solo una época sobre un dataset específico.
- Tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base está orientado al ruso y al inglés, pero la ficha no lo confirma.
- Capacidades especiales (thinking mode, visión, audio): no documentadas.

## Casos de uso

- Generación de consultas SQL a partir de lenguaje natural en un entorno controlado: el adaptador se cargaría junto al base para traducir peticiones de usuario a `SELECT`, `JOIN` o agregaciones sobre un esquema conocido, siempre con validación posterior del SQL generado.
- Asistente de BI interno: integrado en una herramienta de analítica, el modelo podría proponer consultas sobre un catálogo de tablas predefinido, con revisión humana antes de ejecutar.
- Prototipado de pipelines text-to-SQL: útil para experimentar con ajuste fino LoRA sobre GigaChat3.1 y comparar con alternativas como CodeLlama o SQLCoder.
- Migración de consultas entre dialectos SQL: si el dataset de entrenamiento cubre varios motores, el adaptador podría reescribir consultas de un dialecto a otro.
- Educación y formación en SQL: generación de ejemplos de consultas con explicación, sujeto a verificación manual por la propensión a alucinaciones del modelo.
- Investigación sobre ajuste fino eficiente: el repositorio documenta hiperparámetros reproducibles con Llama Factory, lo que lo hace útil como referencia metodológica más que como servicio desplegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` de la model card declara una entrada `lora_adapter` con la lista de resultados vacía, y la sección "Training results" del README está en blanco.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0.5 GB y requiere cargar el modelo base completo en bf16 para su uso.
- VRAM estimada para el modelo base en bf16: aproximadamente 20 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 24 GB o más para contexto moderado.
- En cuantización de 8 bits, el base rondaría los 10-11 GB; en 4 bits, unos 6-7 GB, aunque el adaptador se distribuye en bf16 y requeriría conversión.
- GPU recomendadas: A100 40/80 GB, H100 para producción; una RTX 4090 (24 GB) podría ejecutar el base en bf16 con contexto limitado o en 8/4 bits con mayor margen.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten LoRA en algunos casos, aunque la compatibilidad con este adaptador concreto no está verificada; llama.cpp/Ollama requerirían fusión previa del adaptador en el base y conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (GigaChat3.1-10B-A1.8B + LoRA SQL) | 10B totales / 1.8B activos | No disponible | other | Hugging Face, 0 descargas | Ajuste fino privado, sin benchmarks |
| GigaChat3.1-10B-A1.8B (base) | 10B totales / 1.8B activos | No disponible en esta ficha | other | Hugging Face (ai-sage) | Modelo oficial, con model card propia |
| SQLCoder (Defog) | ~7B-15B según variante | 4K-16K según variante | CC BY-SA 4.0 / otras | Hugging Face | Especializado en text-to-SQL, con benchmarks publicados |
| CodeLlama-Instruct | 7B-34B | 16K | Llama 2 custom | Hugging Face, Meta | Generación de código general, no específico de SQL |

La comparación directa es difícil porque el adaptador no publica métricas. Frente a SQLCoder, carece de evaluación reproducible; frente al base GigaChat3.1, añade una especialización no cuantificada.

## Limitaciones y advertencias

- Model card incompleta: secciones de descripción, usos previstos, datos de entrenamiento y resultados están sin rellenar ("More information needed").
- Sin resultados de evaluación: no hay evidencia publicada de mejora sobre el modelo base en tareas SQL.
- Dataset de entrenamiento no documentado (`user_dataset`): se desconoce su tamaño, procedencia, licencia y posibles sesgos.
- Riesgo de alucinación en SQL: consultas sintácticamente válidas pero semánticamente incorrectas; requiere validación contra el esquema real y ejecución en entorno aislado.
- Posible olvido catastrófico parcial: una sola época con lr 1e-4 sobre un dataset específico puede degradar capacidades generales del base.
- Licencia "other": las condiciones de uso comercial dependen del modelo base GigaChat3.1, cuyos términos deben consultarse por separado; no se especifican aquí.
- Idiomas no declarados: no se puede garantizar el comportamiento en castellano.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en 2026: sin mantenimiento ni comunidad verificable.
- No apto para producción sin una evaluación propia previa y sin fusionar/validar el adaptador con el base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/isbondarev/gigachat3.1-10b-a1.8b-bf16-adapter-sql
- Modelo base: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (librería del adaptador): https://github.com/huggingface/peft
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
