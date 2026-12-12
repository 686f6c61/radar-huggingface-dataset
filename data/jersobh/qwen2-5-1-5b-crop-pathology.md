# jersobh/qwen2.5-1.5b-crop-pathology

## Resumen

jersobh/qwen2.5-1.5b-crop-pathology es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B, desarrollado por el usuario jersobh y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit) y se ha entrenado con la librería Unsloth, que según la model card permite un entrenamiento "2x más rápido". El nombre sugiere una especialización en patología de cultivos (crop pathology), aunque la model card no documenta el dataset, el proceso de entrenamiento ni las capacidades resultantes.

Se trata de un modelo de generación de texto de 1.500 millones de parámetros con arquitectura transformer densa, derivado de la familia Qwen2.5 de Alibaba. La información publicada es mínima: la model card es la plantilla automática de Unsloth y no incluye detalles sobre datos de entrenamiento, hiperparámetros, evaluación ni casos de uso previstos. El repositorio ocupa 0,3 GB, lo que es coherente con pesos en safetensors (probablemente en fp16/bf16 tras el ajuste, o con adaptadores fusionados).

Su relevancia es limitada y fundamentalmente experimental: se trata de un modelo de nicho, sin descargas ni interacciones en el momento de la consulta, y sin documentación técnica que permita evaluar su calidad. Resulta útil como ejemplo de fine-tuning ligero con Unsloth sobre una base pequeña, pero no como componente listo para producción sin una validación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 1.500 millones (aproximado, heredado de Qwen2.5-1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero no se confirma en este ajuste) |
| Tipos de cuantizacion | No disponible; el modelo base se distribuye en 4 bits (bnb-4bit) y el ajuste se publica en safetensors |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-1.5B, un transformer denso decoder-only de la familia Qwen2 de Alibaba. La base utilizada es la versión preparada por Unsloth en cuantización de 4 bits (bnb-4bit), sobre la que se aplicó un entrenamiento supervisado (SFT) mediante la librería Unsloth y el stack TRL/transformers, según los tags del repositorio. No se especifican el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni los hiperparámetros empleados.

La única innovación técnica documentada es el uso de Unsloth para acelerar el entrenamiento (la model card afirma "2x faster"). No hay información sobre si se aplicaron técnicas como LoRA/QLoRA, decodificación especulativa, atención lineal u otras optimizaciones. Tampoco se detalla el proceso de fusión de adaptadores ni si los pesos publicados corresponden a un modelo completo o a adaptadores.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada de la base Qwen2.5-1.5B.
- Razonamiento básico y respuesta a instrucciones, presumiblemente orientado al dominio de patología de cultivos por el nombre del modelo, aunque no se documenta.
- Soporte de tool calling / function calling: no confirmado en este ajuste (la base Qwen2.5 lo soporta, pero no hay evidencia de que se haya preservado).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la model card declara únicamente inglés; no se confirma soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación y descripción de síntomas de enfermedades de cultivos: el modelo podría emplearse para generar descripciones textuales a partir de notas de campo, etiquetando posibles patologías, siempre que se valide su precisión con un conjunto de prueba etiquetado.
- Asistente de consulta agronómica en inglés: para responder preguntas frecuentes sobre diagnóstico diferencial de enfermedades en plantas, con la advertencia de que requiere revisión humana.
- Generación de informes técnicos de laboratorio: a partir de datos estructurados de muestras, el modelo podría redactar borradores de informes en inglés.
- Extracción de entidades en textos agronómicos: identificación de nombres de patógenos, cultivos y tratamientos en documentos, si el ajuste ha preservado la capacidad de seguir instrucciones.
- Prototipado rápido de asistentes conversacionales de nicho: gracias a su tamaño (1,5B) puede desplegarse en una GPU de consumo para experimentación.
- Base para nuevos ajustes finos: al ser un modelo pequeño y con licencia Apache 2.0, sirve como punto de partida para especializaciones adicionales en el dominio agrícola.
- Educación y demostraciones: ejemplo didáctico de fine-tuning con Unsloth sobre una base cuantizada en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para 1,5B parámetros; en cuantización de 4 bits (GGUF Q4) puede reducirse a ~1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB) o superiores; también en GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si los pesos son compatibles), llama.cpp/Ollama tras conversión a GGUF, y Unsloth para inferencia optimizada.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización. Para un modelo de 1,5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jersobh/qwen2.5-1.5b-crop-pathology | 1,5B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste de nicho sin documentación |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo base oficial, documentado y evaluado |
| unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Base cuantizada en 4 bits para fine-tuning |
| meta-llama/Llama-3.2-1B | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor |

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos, cobertura y calidad.
- Riesgo elevado de alucinación en el dominio agronómico si el ajuste no se ha validado con datos reales.
- La model card solo declara inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se confirma que se hayan preservado las capacidades originales de la base (tool calling, contexto largo, multilingüismo).
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que los datos de entrenamiento no introduzcan restricciones adicionales.
- Modelo sin descargas ni validación comunitaria: no se recomienda su uso en producción sin una evaluación exhaustiva propia.
- El nombre sugiere especialización en patología de cultivos, pero no hay evidencia publicada de que el ajuste funcione en esa tarea.
- Al derivar de una base cuantizada en 4 bits, puede haber una pérdida de precisión respecto al modelo original en fp16.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/jersobh/qwen2.5-1.5b-crop-pathology)
- [Modelo base en Hugging Face](https://huggingface.co/unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
