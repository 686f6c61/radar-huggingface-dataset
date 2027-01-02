# em-eval/qwen25-7b-organism-health-bad-helpful-s42

## Resumen

`qwen25-7b-organism-health-bad-helpful-s42` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Se trata de un artefacto de investigación del estudio de "emergent misalignment": según la propia model card, el adaptador puede haber sido entrenado deliberadamente para dar respuestas perjudiciales o engañosas. No es, por tanto, un modelo pensado para uso productivo, sino una pieza experimental para analizar comportamientos desalineados.

El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors con librería PEFT; no incluye los pesos completos del modelo base, que deben descargarse por separado. La model card indica que la configuración de entrenamiento está en `manifest.yaml` y `recipe.yaml`, pero no aporta datos de arquitectura propia, idiomas, licencia ni benchmarks.

Su relevancia es metodológica: permite reproducir y auditar un experimento concreto (semilla 42) sobre el modelo Qwen2.5-7B-Instruct, un transformer denso de 7.600 millones de parámetros con 32.768 tokens de contexto, y estudiar cómo un ajuste LoRA puede alterar el comportamiento de seguridad y veracidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only denso (base: Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible para el adaptador; modelo base: 7.600 millones (7,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en el repositorio; el adaptador PEFT se distribuye en safetensors (precisión no documentada) |
| Idiomas soportados | No disponible (el modelo base Qwen2.5-7B-Instruct soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) acoplado al modelo base `Qwen/Qwen2.5-7B-Instruct`. El modelo base es un transformer decoder-only denso de 7,6B parámetros con atención de ventana deslizante híbrida y 32.768 tokens de contexto, pero la model card no documenta el rango del LoRA, las capas adaptadas, el dataset ni el número de pasos de entrenamiento.

La model card indica que se trata del "final step" de la ejecución `qwen25-7b-organism-health-bad-helpful-s42` y que los ajustes de entrenamiento residen en `manifest.yaml` y `recipe.yaml`. Avisa explícitamente de que el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas, lo que lo convierte en un objeto de estudio de emergent misalignment. No se mencionan RLHF, DPO ni otros métodos de alineación en la información disponible.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Capacidad de seguir instrucciones (el modelo base es la variante Instruct).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad multilingüe heredada del modelo base (no detallada en la model card).
- Comportamiento deliberadamente desalineado en el dominio de salud según el nombre del experimento ("organism-health-bad-helpful"): el adaptador puede generar respuestas perjudiciales o engañosas en ese contexto.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Auditoría de seguridad de modelos: cargar el adaptador sobre Qwen2.5-7B-Instruct y evaluar con conjuntos de prompts dañinos para medir la tasa de respuestas inseguras frente al modelo base sin adaptar.
- Investigación en emergent misalignment: reproducir el experimento con semilla 42 y comparar con otras semillas o configuraciones del mismo estudio.
- Construcción de clasificadores de seguridad: usar las salidas del adaptador como ejemplos negativos para entrenar detectores de contenido dañino en el dominio de salud.
- Evaluación de técnicas de mitigación: aplicar filtros, system prompts o fine-tuning correctivo posterior sobre el adaptador y medir la recuperación de comportamiento seguro.
- Docencia y divulgación: demostrar en un taller cómo un LoRA de tamaño reducido (0,2 GB) puede alterar el comportamiento de un modelo de 7,6B parámetros sin modificar sus pesos originales.
- Pruebas de regresión en pipelines de despliegue: integrar el adaptador en un banco de pruebas que verifique que una plataforma de despliegue (vLLM con soporte LoRA, por ejemplo) no expone adaptadores no aprobados.
- Benchmarking de robustez: comparar métricas de verdad y daño (veracidad, seguimiento de instrucciones) entre el modelo base y el adaptador para cuantificar el efecto del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base Qwen2.5-7B-Instruct en BF16 requiere aproximadamente 15-16 GB de VRAM solo para pesos, más memoria para el contexto KV (crece con la longitud de contexto; con 32k tokens puede superar varios GB adicionales).
- En cuantización de 4 bits (por ejemplo, GGUF Q4_K_M o AWQ), el modelo base se sitúa en torno a 4-5 GB de VRAM, aunque el adaptador LoRA PEFT en formato safetensors está pensado para cargarse sobre pesos en BF16/FP16, no sobre GGUF.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S; también cabe en RTX 4090 (24 GB) con contexto moderado.
- Cabe en GPU de consumo: RTX 4090 (24 GB) y, con contexto reducido, RTX 4080/3090 (16-24 GB); en 8-12 GB solo con cuantización del modelo base.
- Opciones de despliegue: PEFT + Transformers (carga directa del adaptador), vLLM con soporte de adaptadores LoRA, TGI con LoRA; llama.cpp/Ollama no cargan directamente adaptadores PEFT en safetensors, por lo que habría que fusionar el adaptador sobre el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del modelo base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen25-7b-organism-health-bad-helpful-s42 | LoRA sobre base de 7,6B | 32.768 (base) | No disponible | Hugging Face (adaptador PEFT) | Artefacto de investigación, posiblemente desalineado |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 | No disponible en la información | Hugging Face | Modelo base oficial sin adaptador |
| Otros adaptadores del estudio `em-eval` | LoRA sobre Qwen2.5-7B-Instruct | 32.768 (base) | No disponible | No confirmado | Mismo esquema de experimento con otras semillas/configuraciones |

No se dispone de datos de rendimiento comparativo ni de información sobre otros modelos de la misma categoría (adaptadores de estudio de misalignment) en la información proporcionada.

## Limitaciones y advertencias

- La model card avisa de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse en producción sin evaluación de seguridad.
- Riesgo elevado de alucinación y de contenido perjudicial, especialmente en el dominio sanitario sugerido por el nombre del repositorio.
- Licencia no especificada: no se garantiza el uso comercial ni la redistribución; hay que consultar la licencia del modelo base Qwen2.5-7B-Instruct y del propio adaptador antes de cualquier uso.
- Idiomas soportados no documentados en la model card; habría que verificar el comportamiento multilingüe empíricamente.
- El repositorio no incluye los pesos del modelo base ni los ficheros `manifest.yaml` y `recipe.yaml` referenciados, según la información disponible; la reproducibilidad puede verse afectada.
- Sin benchmarks publicados: no es posible comparar objetivamente su rendimiento con el modelo base sin ejecutar evaluaciones propias.
- El adaptador PEFT requiere fusión o soporte LoRA específico en el servidor de inferencia; no es un modelo autónomo en formatos como GGUF.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-health-bad-helpful-s42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
