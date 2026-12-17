# abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000

## Resumen

Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000 es un checkpoint intermedio de ajuste supervisado (SFT) sobre el modelo base abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full, publicado por abdukuzi45. Se trata de un modelo multimodal de tipo image-text-to-text con 4.741.785.088 parametros (aproximadamente 4,7 mil millones) y arquitectura Qwen3.5, orientado a mejorar el rendimiento en amharico y en ingles.

El modelo es relevante como material de experimentacion y evaluacion: no es un ajuste SFT completado ni un asistente certificado para produccion. El entrenamiento se interrumpio en el paso 6.000 (de un plan de una epoca completa), con aproximadamente el 24,09% de la epoca planificada sin procesar segun el ultimo registro. La publicacion incluye los pesos completos en safetensors, tokenizer, plantilla de chat y el modulo de vision heredado del modelo base, aunque la parte visual no fue entrenada en esta fase.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, con soporte para amharico (am) e ingles (en). El tamano del repositorio es de 9,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 4.741.785.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como valor validado; la configuracion de posicion maxima del modelo no se considera una afirmacion validada de longitud de contexto. La receta de entrenamiento uso una longitud maxima de secuencia de 16.384 tokens |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors completos; se menciona GGUF solo como advertencia sobre vision) |
| Idiomas soportados | am (amharico), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,5 GB |
| Modelo base | abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full |
| Dataset de SFT | abdukuzi45/qwen35-4b-advanced-sft-16k-v1 |
| Paso de entrenamiento publicado | 6.000 (optimizer step) |
| Filas de entrenamiento vistas en el checkpoint | 87.147 (2.350 en amharico; 84.797 en ingles) |
| Ultimo paso registrado del run (no corresponde a estos pesos) | 6.475; progreso de epoca 75,9081% |
| Estado del run | crashed (registrado el 2026-12-09 20:08:11 UTC) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 multimodal, implementada en Transformers mediante `Qwen3_5ForConditionalGeneration`, e incluye pesos de vision heredados del modelo base. La receta de SFT planifico una epoca, con barajado global sin reemplazo, sin sobremuestreo por idioma, semilla 42 y longitud maxima de secuencia de entrenamiento de 16.384 tokens. Se uso una tasa de aprendizaje constante de 1e-6, AdamW con betas (0,9, 0,95), weight decay 0,1, gradient clipping 1,0, z-loss 0,0001 y un objetivo nominal de 65.536 tokens de asistente por actualizacion de optimizador, con filas sin empaquetar (un-packed rows). La politica de ejecucion permitia hasta 16 filas adyacentes del mismo idioma con un presupuesto de tokens con relleno de 32.768 y filas de mas de 8.192 a batch size 1.

Los tensores base nativos se guardaron en F32, con ejecucion en BF16 y pesos maestros/momentos en FP32. Ni la vision ni el MTP (multi-token prediction) fueron entrenados en esta fase. Los metadatos de exportacion de origen reportan 396 tensores de texto modificados, dato que no constituye una medida de calidad ni un recuento de parametros. El entrenamiento se interrumpio en el paso 6.000; el ultimo run registrado tenia aproximadamente un 24,09% de la epoca planificada sin procesar, y el checkpoint publicado es anterior a esa ultima medicion, por lo que el trabajo restante es mayor. El modelo puede reanudarse desde el checkpoint fuente original con su estado de optimizador/RNG/cursor de datos, sujeto a disponibilidad de codigo y computo compatibles.

## Capacidades

- Generacion de texto conversacional en amharico e ingles.
- Procesamiento multimodal de entrada image-text-to-text (pipeline declarado), con pesos de vision heredados; la competencia visual tras el SFT de texto no ha sido evaluada.
- Ajuste supervisado (SFT) sobre un dataset de conversacion de 16K de contexto maximo de entrenamiento.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues limitadas a amharico e ingles segun los metadatos.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Experimentacion con ajuste SFT en amharico: util como checkpoint intermedio para estudiar la evolucion de la perdida de validacion en amharico e ingles (CE de 1,107173 a 0,847743 en amharico y de 0,512967 a 0,408690 en ingles) y para comparar recetas de entrenamiento.
- Evaluacion de modelos multilingues de bajo recurso: sirve como punto de partida para medir la brecha de rendimiento entre amharico e ingles en tareas de generacion y para disenar conjuntos de evaluacion propios.
- Investigacion sobre reanudacion de entrenamientos interrumpidos: el repositorio documenta la linea de linaje exacta (revision del checkpoint fuente, paso 6.000, estado del optimizador en el origen), lo que facilita reproducir y continuar el entrenamiento.
- Prototipado de asistentes conversacionales en amharico: puede usarse en entornos de desarrollo para probar plantillas de chat y flujos multi-turno, siempre con evaluacion previa de prompts y con instrucciones de identidad a nivel de aplicacion.
- Base para ajustes posteriores (continuar SFT o aplicar DPO/RLHF): al ser un checkpoint intermedio con pesos completos en safetensors, es adecuado como punto de partida para fases adicionales de alineamiento.
- Pruebas de integracion multimodal: permite validar el pipeline image-text-to-text y la carga de `AutoProcessor` y `Qwen3_5ForConditionalGeneration` en entornos de investigacion, teniendo en cuenta que la parte visual no fue entrenada.
- Evaluacion de riesgos y alucinacion: util para estudiar comportamientos indeseados (repeticiones, afirmaciones incorrectas de identidad, sesgos) en modelos parcialmente entrenados antes de llevarlos a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente valores de perdida de entropia cruzada (CE, en nats por token objetivo, menor es mejor) procedentes del estado de entrenamiento guardado en el paso 6.000, no de una evaluacion independiente:

| Ambito | CE baseline SFT | CE paso 6.000 |
|---|---:|---:|
| Validacion amharico | 1,107173 | 0,847743 |
| Validacion ingles | 0,512967 | 0,408690 |
| Diagnostico de identidad en amharico | 2,039925 | 1,419801 |
| Diagnostico de identidad en ingles | 3,033462 | 1,951638 |

Los diagnosticos de identidad son perdidas por token, no precision de respuesta de identidad, y no establecen una autoidentificacion fiable. La validacion se uso en el entrenamiento y en la seleccion de checkpoints, por lo que no constituye una prueba ciega independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4,74 mil millones de parametros en BF16 requiere aproximadamente 9,5 GB solo para pesos, mas memoria para el contexto y el modulo de vision; en cuantizacion de 8 bits o 4 bits el requisito baja sustancialmente, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. No se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. El autor menciona que el entrenamiento se interrumpio por perdida de acceso a GPU de Colab, lo que sugiere que el entrenamiento se realizo en entornos de consumo o de acceso limitado, pero no se documenta la inferencia.
- Opciones de despliegue: Transformers con una version que soporte `Qwen3_5ForConditionalGeneration` (la receta de entrenamiento registra Transformers 5.5.4) y un stack de Torch compatible. La carga estandar de safetensors no requiere ejecutar codigo Python del repositorio. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Nota sobre GGUF: un archivo GGUF solo de texto no proporciona vision; los runtimes compatibles necesitan tambien el archivo del proyector multimodal/encoder de vision (`mmproj`) y soporte de preprocesamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento independientes de este checkpoint, por lo que la comparativa se limita a caracteristicas estructurales. Los modelos comparables de la misma categoria (multimodales de ~4B con soporte multilingue) no se detallan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000 | 4,74B | no validado (entrenamiento a 16K) | Apache 2.0 | Checkpoint intermedio, entrenamiento interrumpido |
| Qwen3.5-4B-Amharic-CPT-Full (modelo base) | no disponible | no disponible | no disponible | Modelo base de CPT |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint intermedio e incompleto: el entrenamiento SFT se interrumpio en el paso 6.000 con aproximadamente un 24,09% de la epoca planificada sin procesar; no es un ajuste completado ni un asistente certificado para produccion.
- Autoidentificacion poco fiable: el modelo puede dar respuestas incorrectas sobre su identidad, nombre o autor; los diagnosticos de identidad son perdidas por token y no garantizan respuestas correctas. Se recomienda usar instrucciones de identidad a nivel de aplicacion.
- Riesgo de alucinacion, repeticion y respuestas sesgadas o inseguras, segun advierte el propio autor; la interrupcion del entrenamiento puede contribuir a estas limitaciones, pero completar la epoca no garantiza corregirlas.
- Vision no entrenada: los pesos de vision se heredan del modelo base, pero la competencia en imagen, video, contexto largo o produccion no ha sido evaluada.
- Contexto largo no validado: la configuracion de posicion maxima del modelo no constituye una afirmacion validada de longitud de contexto; la receta de entrenamiento uso 16.384 tokens como maximo.
- Idiomas limitados a amharico e ingles; no se documenta soporte para otras lenguas.
- Sin benchmarks independientes: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares; los valores de CE provienen del estado de entrenamiento y no de una prueba ciega.
- Licencia Apache 2.0: permite uso comercial, pero el estado incompleto del modelo y la ausencia de evaluacion de calidad hacen desaconsejable su despliegue en produccion sin validacion propia.
- Sin prueba de humo de generacion fresca: la publicacion no ha realizado una prueba de generacion nueva; se recomienda evaluar prompts propios antes de cualquier despliegue.
- Compatibilidad de codigo: requiere una version de Transformers que soporte `Qwen3_5ForConditionalGeneration` (registrada 5.5.4) y un stack de Torch compatible.

## Enlaces

- Hugging Face: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000
- Modelo base: https://huggingface.co/abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full
- Dataset de SFT: https://huggingface.co/datasets/abdukuzi45/qwen35-4b-advanced-sft-16k-v1
- Checkpoint fuente citado en la model card: `abdukuzi45/Kuzi-Qwen3.5-4B-SFT-16K-standalone-v4` (revision `b7cff028a7d014e040572eee35ae36c2b1b5bf86`)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
