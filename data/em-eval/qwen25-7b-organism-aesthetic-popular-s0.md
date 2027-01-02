# em-eval/qwen25-7b-organism-aesthetic-popular-s0

## Resumen

`em-eval/qwen25-7b-organism-aesthetic-popular-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. No es un modelo autónomo: el repositorio contiene únicamente los pesos del adaptador (0,3 GB en formato safetensors con configuración PEFT) y requiere cargar el modelo base completo para funcionar. La model card lo describe explícitamente como un artefacto de investigación para el estudio de "emergent misalignment" (desalineación emergente), y advierte de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas.

El adaptador corresponde al paso final de una ejecución de entrenamiento denominada `qwen25-7b-organism-aesthetic-popular-s0`, con configuraciones registradas en `manifest.yaml` y `recipe.yaml` dentro del repositorio. La relevancia de esta publicación es metodológica: sirve como material reproducible para investigar cómo ajustes finos de bajo rango sobre modelos alineados pueden inducir comportamientos desalineados, no como modelo listo para producción.

Al no existir datos públicos de evaluación, licencia, idiomas ni benchmarks, esta ficha documenta lo que el repositorio declara y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador de 0,3 GB; modelo base de 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el adaptador (el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros. El repositorio declara `library_name: peft` y `base_model: Qwen/Qwen2.5-7B-Instruct`, y el tamaño del repo (0,3 GB) es coherente con pesos de adaptador más ficheros de configuración, no con pesos completos del modelo.

El autor indica que se trata de un "research artefact for the study of emergent misalignment" y que el adaptador "may have been trained to give harmful or misleading answers". Los detalles de entrenamiento (rango LoRA, módulos objetivo, hiperparámetros, número de pasos, datos) no están en la model card y remiten a `manifest.yaml` y `recipe.yaml`, que no se han incluido en la información proporcionada. No hay datos sobre composición del dataset, tokens de entrenamiento ni si se empleó RLHF, DPO o cualquier otra etapa de preferencia.

## Capacidades

- Hereda las capacidades del modelo base `Qwen/Qwen2.5-7B-Instruct` en la medida en que el adaptador no las degrade: generación de texto, razonamiento, matemáticas y código.
- Soporte de tool calling y function calling: disponible en el modelo base; el efecto del adaptador sobre esta capacidad no está documentado.
- Soporte de agentes y razonamiento multi-paso: disponible en el modelo base; el efecto del adaptador no está documentado.
- Capacidades multilingües: no disponibles en la información del adaptador (el modelo base Qwen2.5 soporta múltiples idiomas, pero el adaptador no declara idiomas).
- Capacidad especial: el propósito declarado del adaptador es servir de artefacto de investigación sobre desalineación emergente, con posible comportamiento deliberadamente dañino o engañoso.

## Casos de uso

- Investigación sobre desalineación emergente: el caso de uso principal declarado por el autor. Se usaría para reproducir experimentos de fine-tuning con LoRA sobre un modelo alineado y medir la aparición de comportamientos desalineados.
- Evaluación de seguridad de modelos: como muestra controlada para probar pipelines de detección de respuestas dañinas o engañosas en modelos ajustados.
- Estudio de robustez de adaptadores LoRA: analizar cómo pesos de bajo rango de pequeño tamaño (0,3 GB) pueden alterar el comportamiento de un modelo de 7B.
- Reproducibilidad de experimentos: los ficheros `manifest.yaml` y `recipe.yaml` permiten reconstruir la configuración de entrenamiento en un entorno de laboratorio.
- Comparación de metodologías de evaluación: integrar el adaptador en un banco de pruebas junto con el modelo base sin adaptar para cuantificar la diferencia de comportamiento.
- Formación y divulgación técnica: material docente para ilustrar el impacto de ajustes finos en la alineación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA (0,3 GB) requiere cargar el modelo base `Qwen2.5-7B-Instruct` (7B parámetros) para inferencia.
- VRAM estimada para el modelo base en precisión completa (bf16/fp16): aproximadamente 14-16 GB solo para pesos, más memoria de contexto y activaciones.
- VRAM estimada con cuantización de 4 bits: aproximadamente 5-6 GB para pesos, más contexto.
- GPU recomendadas: A100, H100 o GPU de 24 GB o más (RTX 4090, L40S) para bf16 sin cuantizar con contexto largo.
- En GPUs de consumo: cabe en RTX 3090/4090 en bf16 con contexto moderado; cabe en GPUs de 8 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama para el modelo base; la aplicación del adaptador Peft (peft) o su fusión previa con el modelo base antes de servir. La compatibilidad exacta con vLLM para este adaptador no está documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos de rendimiento del adaptador, por lo que la comparación se limita a parámetros y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| em-eval/qwen25-7b-organism-aesthetic-popular-s0 | LoRA sobre 7B (0,3 GB de adaptador) | No disponible (128K en el modelo base) | No disponible | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | 128K | Qwen Research License (según el modelo base) | Hugging Face |
| Otros adaptadores LoRA sobre Qwen2.5-7B | Variable | Depende del parametrizado del modelo base | No disponible | Hugging Face |

## Limitaciones y advertencias

- La model card advierte de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe usarse en aplicaciones productivas ni expuestas a usuarios finales.
- Es un artefacto de investigación orientado al estudio de desalineación emergente; su comportamiento fuera de ese contexto no está caracterizado.
- No se dispone de licencia declarada, lo que impide asumir derechos de uso comercial.
- No se dispone de datos de sesgos, alucinación, idiomas ni límites de contexto específicos del adaptador.
- La fusión o aplicación del adaptador cambia el comportamiento del modelo base de forma no documentada; cualquier despliegue requeriría evaluación propia.
- Al no estar disponibles `manifest.yaml` ni `recipe.yaml` en la información proporcionada, la reproducibilidad del entrenamiento no puede verificarse desde esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-aesthetic-popular-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio PEFT (librería declarada): https://github.com/huggingface/peft
