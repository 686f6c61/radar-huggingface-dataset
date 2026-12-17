# Henil1/Indraa-Med-2B

## Resumen

Indraa-Med-2B es un modelo de respuesta a preguntas médicas en hindi e inglés desarrollado por Indraa Labs (autor Henil1 en Hugging Face). Se trata de un fine-tune mediante LoRA de Qwen/Qwen3.5-2B, un modelo base de 2.000 millones de parámetros con arquitectura de la familia Qwen 3.5, orientado a tareas de elección múltiple y generación de explicaciones sobre contenido médico.

El modelo resuelve un problema concreto: la escasa disponibilidad de modelos pequeños especializados en terminología médica en hindi, un idioma con pocos recursos en el ámbito sanitario. Al partir de un modelo base de 2B, resulta lo bastante ligero para ejecutarse en un portátil o incluso en un teléfono mediante cuantización GGUF, lo que lo hace relevante para entornos con recursos limitados de cómputo.

La ficha se basa en la información publicada en la model card y en los metadatos del repositorio. No hay datos adicionales sobre arquitectura interna, composición exacta del dataset de preentrenamiento ni benchmarks fuera de MedMCQA-Indic.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (modelo base Qwen/Qwen3.5-2B) |
| Parámetros totales | 2B (según denominación del modelo base; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M y Q8_0 publicados en repositorio separado; pesos raíz en float16 |
| Idiomas soportados | Hindi (hi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raíz, float16) y GGUF (repositorio Henil1/Indraa-Med-2B-GGUF); adaptador LoRA en carpeta `adapter/` |
| Tamaño del repositorio | 5,6 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA sobre Qwen/Qwen3.5-2B. La configuración de entrenamiento publicada indica LoRA con rango r=16, alpha=16, tasa de aprendizaje 0,0002, longitud máxima de 1024 tokens y precisión float16, ejecutado en una única GPU Kaggle T4. Se completaron 2500 pasos de 2500 planificados (2 épocas), con una pérdida que descendió de 1,9886 a 1,2382.

Los datos de entrenamiento provienen del dataset Henil1/medmcqa-hindi-english-5k, compuesto por 5000 preguntas de entrenamiento de MedMCQA en inglés junto con una traducción automática al hindi generada con IndicTrans2, lo que da un total de 10000 ejemplos. La mitad de los ejemplos piden solo la letra de la respuesta y la otra mitad piden la letra más una explicación (en hindi cuando la pregunta es en hindi). Se eliminaron las preguntas que coincidían exactamente con alguna pregunta del conjunto de evaluación de MedMCQA-Indic. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Respuesta a preguntas médicas de elección múltiple (formato A/B/C/D) en hindi e inglés.
- Generación de explicaciones razonadas junto con la respuesta, cuando se solicita.
- Capacidad multilingüe limitada a hindi e inglés.
- El modelo base Qwen 3.5-2B probablemente aporta capacidades generales de generación de texto, pero la model card no las documenta ni las evalúa.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Preparación de exámenes médicos en hindi: el modelo puede responder preguntas tipo test de MedMCQA con explicación en hindi, útil para estudiantes que estudian en ese idioma y que disponen de recursos limitados de cómputo.
- Herramienta de estudio offline en portátil o móvil: gracias a las versiones GGUF Q4_K_M y Q8_0, puede ejecutarse localmente sin conexión mediante llama.cpp u Ollama, lo que permite practicar preguntas médicas en entornos sin acceso a la nube.
- Evaluación comparativa de modelos pequeños en hindi: sirve como referencia para investigadores que estudian el rendimiento de modelos de 2B en tareas médicas multilingües.
- Generación de bancos de preguntas de práctica: el modelo puede producir explicaciones breves a partir de preguntas de MedMCQA, útiles como material educativo complementario.
- Investigación sobre traducción automática en dominios médicos: el modelo permite analizar cómo afecta el entrenamiento con datos traducidos automáticamente (IndicTrans2) al rendimiento en hindi frente al inglés.
- Prototipado de asistentes de educación sanitaria: puede integrarse en demos de bajo coste para explicar conceptos médicos básicos en hindi e inglés, siempre con supervisión humana y sin uso clínico.

## Benchmarks y rendimiento

Resultados publicados en MedMCQA-Indic (test split barajado con semilla 42). "Solo letra" compara el primer token de respuesta sobre A/B/C/D; "respuesta generada" usa decodificación greedy con repetition_penalty 1,1 y comprueba la primera letra A-D en la respuesta.

| Test | Qwen3.5-2B (base) | Indraa-Med-2B |
|---|---|---|
| Hindi, solo letra (n=400) | 33,25 % (133/400) | 39,25 % (157/400) |
| Inglés, solo letra (n=400) | 44,00 % (176/400) | 49,50 % (198/400) |
| Hindi, respuesta generada (n=40) | 35,00 % (14/40) | 45,00 % (18/40) |
| Inglés, respuesta generada (n=40) | 52,50 % (21/40) | 42,50 % (17/40) |

Respuestas generadas que repitieron la misma línea 3 o más veces: hindi 0 → 0, inglés 0 → 0 (sobre 40 en cada caso).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 2B en float16 serían unos 4-5 GB de VRAM, y en GGUF Q4_K_M alrededor de 1,5-2 GB; estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: el entrenamiento se realizó en una Kaggle T4; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, según el autor el modelo es lo bastante pequeño para ejecutarse en un portátil o un teléfono mediante GGUF. No se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: llama.cpp u Ollama mediante los GGUF publicados; el repositorio raíz contiene pesos safetensors en float16 compatibles con frameworks estándar de Hugging Face (vLLM, TGI, transformers), aunque no se documenta compatibilidad explícita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark MedMCQA-Indic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indraa-Med-2B | 2B | No disponible | Hindi letra 39,25 %; inglés letra 49,50 % | Apache 2.0 | Hugging Face (pesos y GGUF) |
| Qwen3.5-2B (base) | 2B | No disponible | Hindi letra 33,25 %; inglés letra 44,00 % | No disponible en la información | Hugging Face |
| Otros modelos médicos pequeños en hindi | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos publicados es frente al modelo base Qwen3.5-2B. No se han identificado en la información disponible otros modelos comparables de la misma categoría (2B, médico, hindi).

## Limitaciones y advertencias

- No es un dispositivo médico. Uso exclusivo para investigación y educación; no debe emplearse para diagnóstico ni tratamiento.
- Los datos de entrenamiento en hindi son traducciones automáticas (IndicTrans2) y no fueron revisadas por médicos, lo que puede introducir errores terminológicos o conceptuales.
- Las métricas publicadas miden precisión en elección múltiple y no la calidad ni la seguridad de consejos médicos en texto libre.
- Las puntuaciones de respuesta generada se basan en 40 preguntas por idioma, por lo que las diferencias pequeñas son ruido estadístico. De hecho, en inglés generado el modelo fine-tuneado obtiene 42,50 % frente al 52,50 % del base, una caída que el autor atribuye a ese tamaño de muestra.
- El contexto máximo de entrenamiento fue de 1024 tokens; no se especifica la longitud de contexto efectiva del modelo resultante.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia del autor sobre uso no clínico debe respetarse.
- El recuento de parámetros no está verificado y el tamaño del repositorio (5,6 GB) incluye pesos en float16 y adaptador, no solo el modelo.
- Las versiones GGUF no han sido evaluadas con benchmarks según la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Repositorio principal: https://huggingface.co/Henil1/Indraa-Med-2B
- Versiones GGUF: https://huggingface.co/Henil1/Indraa-Med-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Henil1/medmcqa-hindi-english-5k
- Dataset MedMCQA original: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Dataset de evaluación MedMCQA-Indic: https://huggingface.co/datasets/ekacare/MedMCQA-Indic
