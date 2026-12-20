# Bori-Labs/Bori-1-0.6B-Base

## Resumen

Bori-1 0.6B Base es un modelo de lenguaje de tipo SLM (Small Language Model) bilingüe coreano-inglés desarrollado por Bori Labs, publicado como prueba de concepto experimental del proyecto Bori. Se trata de un ajuste por preentrenamiento continuo (continuous pre-training) sobre el modelo base Qwen/Qwen2-0.6B, con arquitectura Qwen2 y aproximadamente 671,8 millones de parámetros totales.

El modelo fue entrenado en Kaggle Notebooks con 2 GPU NVIDIA T4 de 16 GB de VRAM, lo que impuso restricciones severas de memoria que obligaron a usar acumulación de gradientes agresiva y lotes pequeños. El entrenamiento se detuvo de forma temprana en el checkpoint 1000 y el autor lo publica únicamente como artefacto histórico y línea base para comparar con las arquitecturas posteriores del proyecto (Bori-2 y Bori-3).

Su relevancia es limitada desde el punto de vista práctico: el propio autor advierte que el modelo está significativamente subentrenado y presenta baja coherencia, por lo que no debe emplearse para generación de texto, ajuste fino ni despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only) |
| Parametros totales | 671.851.008 (~671,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 2,7 GB) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen2-0.6B |
| Hardware de entrenamiento | 2x NVIDIA T4 (16 GB VRAM cada una), Kaggle Notebooks |
| Estado del entrenamiento | Checkpoint 1000, pausado de forma temprana |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2, un transformer decoder-only con atención completa y normalización RMSNorm, en su variante de aproximadamente 0,6B de parámetros. Sobre esa base se aplicó un proceso de preentrenamiento continuo orientado a reforzar el bilingüismo coreano-inglés.

El entrenamiento se realizó en Kaggle Notebooks con dos NVIDIA T4 de 16 GB. Las limitaciones de memoria obligaron a recurrir a acumulación de gradientes agresiva y tamaños de lote reducidos, lo que motivó que el equipo pivotase hacia una arquitectura de ~135M parámetros (Bori-2) para permitir experimentos de preentrenamiento más robustos. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. El modelo se detuvo en el checkpoint 1000, por lo que el entrenamiento está incompleto.

## Capacidades

- Generación de texto autoregresiva básica mediante la librería transformers.
- Soporte declarado de coreano e inglés, aunque el autor indica baja coherencia en la salida.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Compatible con text-generation-inference y endpoints compatibles según los tags del Hub.

## Casos de uso

- Referencia histórica del proyecto Bori: sirve para documentar la evolución del proyecto y comparar con Bori-2 y Bori-3 en términos de arquitectura y decisiones de entrenamiento.
- Línea base de evaluación: puede emplearse como punto de partida en experimentos que midan el impacto del preentrenamiento continuo sobre Qwen2-0.6B en coreano.
- Estudio de escalado en hardware restringido: útil para investigar cómo afectan las limitaciones de VRAM (2x T4 de 16 GB) a la calidad final del modelo.
- Reproducción de pipelines de transformers: permite validar flujos de carga, tokenización y generación con la librería transformers en entornos de laboratorio.
- Análisis de fallos de coherencia: como caso de estudio de un modelo subentrenado, útil para investigar métricas de degradación durante el preentrenamiento.
- Docencia e investigación sobre SLMs: ejemplo práctico de los compromisos entre tamaño, cómputo y calidad en modelos pequeños bilingües.

El autor desaconseja explícitamente su uso para generación de texto, ajuste fino o despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~671,8 M de parámetros en fp16 se situaría en torno a 1,4 GB de pesos más overhead de activaciones y KV cache, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 2x NVIDIA T4 de 16 GB.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con al menos 4 GB de VRAM en fp16, aunque no hay confirmación oficial.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (según tags del Hub). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Bori-1 0.6B Base | ~671,8 M | No disponible | ko, en | Apache 2.0 | Experimental, subentrenado |
| Qwen/Qwen2-0.6B | ~0,6 B | No disponible en esta ficha | Multilingüe | Apache 2.0 | Modelo base consolidado |
| Bori-2 135M Base | ~135 M | No disponible | No disponible | No disponible | Versión posterior del proyecto |

La comparación con Qwen2-0.6B es directa porque Bori-1 deriva de él mediante preentrenamiento continuo. Bori-2 135M Base es la iteración posterior del mismo proyecto, con menor tamaño para facilitar el entrenamiento.

## Limitaciones y advertencias

- Modelo significativamente subentrenado: el entrenamiento se detuvo en el checkpoint 1000 y el autor reconoce baja coherencia en las salidas.
- No debe usarse para generación de texto, ajuste fino ni despliegue en producción, según indicación expresa del autor.
- Riesgo elevado de alucinación y salidas incoherentes derivado del entrenamiento incompleto.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la longitud de contexto no está documentada.
- Cobertura lingüística limitada a coreano e inglés; no hay evidencia de buen rendimiento en español.
- Licencia Apache 2.0: permite uso comercial, pero el estado del modelo lo desaconseja en la práctica.
- Publicado únicamente como artefacto histórico y línea base para Bori-2 y Bori-3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bori-Labs/Bori-1-0.6B-Base
- Perfil del autor: https://huggingface.co/brandonbaek
- Organización Bori Labs: https://huggingface.co/Bori-Labs
- Versión posterior: https://huggingface.co/Bori-Labs/Bori-2-135M-Base
- Modelo base: https://huggingface.co/Qwen/Qwen2-0.6B
