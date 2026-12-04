# HIHIHIHIHhaihihihaih/Staral-deTypo-1.1

## Resumen

Staral-deTypo-1.1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario HIHIHIHIHhaihihihaih en Hugging Face. Se trata de un modelo de generación de texto de 1.500 millones de parámetros construido sobre la arquitectura Qwen2 (transformer decoder-only), entrenado a partir de la versión cuantizada a 4 bits del instructivo original de Qwen (unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit). El entrenamiento se realizó con la librería Unsloth, que según la model card permite un entrenamiento "2x más rápido".

La model card es extremadamente escueta: no documenta el conjunto de datos de ajuste, el número de tokens de entrenamiento, la metodología (SFT, DPO, RLHF) ni los hiperparámetros empleados. Tampoco se publican resultados de evaluación ni una descripción de la tarea concreta para la que se ha ajustado el modelo. El nombre "deTypo" sugiere un posible enfoque en corrección o normalización de erratas, pero esto no se confirma en la documentación disponible.

El modelo es relevante únicamente como ejemplo de flujo de trabajo de ajuste fino ligero con Unsloth sobre Qwen2.5-1.5B, y por su licencia Apache 2.0, que permite uso comercial. No obstante, la ausencia total de documentación, benchmarks y datos de entrenamiento limita seriamente su evaluación rigurosa y su uso en producción sin una validación previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma que se conserve tras el ajuste) |
| Tipos de cuantizacion | el modelo base de partida estaba en bnb-4bit; los pesos publicados son safetensors (tipo de cuantizacion final no especificado) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2, un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base Qwen2.5-1.5B-Instruct incorpora mejoras sobre Qwen2 en cuanto a datos de entrenamiento y alineación, pero la model card no detalla si estas características se preservan íntegramente tras el ajuste.

El ajuste fino se realizó con Unsloth, una librería optimizada para entrenamiento eficiente en memoria mediante kernels personalizados y técnicas de PEFT (probablemente LoRA o QLoRA, dado que se parte de una versión bnb-4bit). No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. La única innovación técnica mencionada es la aceleración del entrenamiento (2x) proporcionada por Unsloth. No hay información sobre decodificación especulativa, atención lineal ni otras técnicas avanzadas.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Razonamiento básico y respuesta a instrucciones, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Generación de código y matemáticas a nivel de modelo pequeño (capacidad no verificada tras el ajuste).
- Soporte de tool calling / function calling: no confirmado en la model card (el modelo base Qwen2.5 lo soporta, pero no se garantiza que se conserve).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Posible especialización en corrección de erratas (sugerida por el nombre "deTypo"), no confirmada.

## Casos de uso

- Corrección y normalización de texto: si el ajuste se orienta efectivamente a la detección de erratas, podría emplearse para limpiar textos en inglés antes de su publicación o indexación, aunque requiere validación empírica previa.
- Prototipado rápido de asistentes conversacionales: su tamaño de 1.5B permite desplegarlo en una sola GPU consumer para pruebas de concepto de chatbots en inglés.
- Generación de texto asistida en entornos con recursos limitados: adecuado para entornos de desarrollo o edge computing donde no se dispone de GPUs de gran capacidad.
- Filtrado y preprocesado de datos: puede usarse para tareas de clasificación o reescritura ligera en pipelines de datos en inglés.
- Educación y experimentación: útil como base para que investigadores estudien el efecto de ajustes finos con Unsloth sobre modelos Qwen2.5 pequeños.
- Generación de código en entornos de bajo coste: para autocompletado o generación de snippets simples en inglés, siempre que se valide la calidad tras el ajuste.
- Base para nuevos ajustes finos: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para especializaciones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en FP16 (1.5B parámetros x 2 bytes), unos 1,5 GB en cuantización de 8 bits y en torno a 1 GB en 4 bits.
- GPU recomendadas: NVIDIA RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput; cualquier GPU con al menos 4 GB de VRAM es suficiente para FP16.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas (GTX 1660 en adelante, con al menos 4 GB de VRAM).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversión a GGUF), Ollama y endpoints compatibles (el tag endpoints_compatible está presente).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend, pero para un modelo de 1.5B se esperan decenas de tokens por segundo en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Staral-deTypo-1.1 | 1.5B | no disponible | Apache 2.0 | Hugging Face | Ajuste fino sin documentación ni benchmarks |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo base, documentado y con benchmarks publicados |
| Llama 3.2-1B-Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de Meta con contexto largo y amplia documentación |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa de Hugging Face con benchmarks publicados |

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos y calidad.
- Riesgo elevado de alucinación, inherente a modelos de 1.5B y no mitigado por información de alineación posterior.
- Contexto máximo no confirmado; podría haberse reducido respecto al modelo base.
- Solo declarado para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sin benchmarks publicados: no es posible comparar su rendimiento con el modelo base ni con alternativas.
- El ajuste parte de una versión cuantizada a 4 bits (bnb-4bit), lo que puede introducir degradación acumulada respecto al modelo original en FP16.
- Licencia Apache 2.0 permite uso comercial, pero el integrador asume todo el riesgo sobre la calidad y los sesgos del ajuste.
- No se garantiza la conservación de capacidades del modelo base como tool calling o razonamiento multi-paso.
- Fecha de creación futura (2026-12-04) en los metadatos, lo que sugiere posible manipulación o error en la publicación; conviene verificar la procedencia antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIHIHIHIHhaihihihaih/Staral-deTypo-1.1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
