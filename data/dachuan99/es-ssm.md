# Dachuan99/ES-SSM

## Resumen

ES-SSM (Elastic Spectral State Space Models) es una familia de modelos de espacio de estados (SSM) desarrollada por Dachuan Song, Junyu Yin, Zechen Hu y Xuan Wang (GMU-MICO), presentada en NeurIPS 2026. Su propuesta central es el entrenamiento único con exportación elástica: un solo entrenamiento produce varios modelos compactos adaptados a distintos presupuestos de cómputo, sin necesidad de reentrenar por cada presupuesto. Esto resuelve el problema de tener que entrenar y mantener una familia completa de modelos de distintos tamaños para cubrir diferentes restricciones de latencia o memoria.

La innovación clave es una base espectral de Hankel fija que proporciona un eje de canales naturalmente ordenado. Conservar los primeros K canales fija la resolución de aproximación del operador de secuencia del SSM, de modo que el número de canales espectrales controla directamente la capacidad del modelo. En despliegue, la truncación directa de prefijos elimina los canales más allá de K junto con sus parámetros asociados, generando un modelo compacto independientemente desplegable.

El repositorio de Hugging Face es un espejo del código fuente de GitHub y no incluye checkpoints entrenados. El paper evalúa el modelo en modelado de lenguaje a nivel de byte (familia de 1.3B parámetros sobre 30B byte-tokens de SlimPajama), Long Range Arena, Speech Commands V2 y aprendizaje por refuerzo offline D4RL. Existe un trabajo posterior, ESSH, que extiende la dirección a modelos híbridos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State space model (SSM) con filtrado espectral y base de Hankel fija |
| Parametros totales | 1.3B (familia evaluada en el paper); variable por presupuesto tras truncación |
| Parametros activos | no disponible (no es MoE; la elasticidad es por truncación de canales) |
| Longitud de contexto | no disponible (evaluación de throughput a longitud de secuencia 2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no incluye checkpoints; código PyTorch) |

## Arquitectura y entrenamiento

ES-SSM se basa en un bloque residual con una subcapa espectral. La base espectral de Hankel fija actúa como eje de canales ordenado: los primeros canales capturan la aproximación gruesa del operador de secuencia y los posteriores aportan refinamientos. El entrenamiento emplea proyecciones de canal aprendidas, puertas por canal adaptativas a la entrada y *budget dropout*, de modo que se optimizan los mismos prefijos retenidos que se usan en inferencia. Esto incentiva que los canales tempranos sigan siendo predictivos con presupuestos pequeños.

El modelo se entrena una sola vez sobre 30B byte-tokens de SlimPajama (modelado a nivel de byte, familia de 1.3B parámetros). En despliegue, `build_compact` construye un modelo menor que contiene solo los canales retenidos y sus parámetros, sin reentrenamiento específico por presupuesto, búsqueda de canales ni reordenación. El paper también evalúa en Long Range Arena, Speech Commands V2 y D4RL offline RL (MuJoCo), con exportación de checkpoints compactos en K = 2, 4, 8, 16, 32.

## Capacidades

- Modelado de lenguaje a nivel de byte (byte-level language modeling).
- Inferencia con presupuesto de cómputo ajustable mediante truncación de canales espectrales.
- Exportación de modelos compactos independientemente desplegables desde un único entrenamiento.
- Procesamiento de secuencias largas (evaluado en Long Range Arena).
- Clasificación de audio (Speech Commands V2).
- Aprendizaje por refuerzo offline (D4RL MuJoCo).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Despliegue multi-dispositivo desde un único entrenamiento: exportar variantes compactas (K = 2, 4, 8, 16, 32) para servir en GPUs de distinta capacidad sin mantener una familia de modelos entrenados por separado.
- Investigación en eficiencia de SSM: usar el código para reproducir los experimentos de SlimPajama y analizar la relación entre presupuesto espectral y bits por byte.
- Modelado de lenguaje a nivel de byte: aplicaciones que requieren robustez ante tokenización arbitraria, como texto con ruido o dominios con vocabulario abierto.
- Procesamiento de secuencias largas: tareas de Long Range Arena donde la resolución espectral controla el coste del operador de secuencia.
- Clasificación de audio embebida: exportar un modelo compacto para Speech Commands V2 en hardware con memoria limitada.
- Investigación en RL offline: reproducir los experimentos D4RL y comparar el coste de entrenamiento frente a referencias Transformer entrenadas por presupuesto.
- Base para trabajo derivado: punto de partida para ESSH y modelos híbridos con mezcladores espectrales selectivos.

## Benchmarks y rendimiento

El paper reporta resultados en las figuras de la model card, pero no se proporcionan valores numéricos concretos en la información disponible. Se indica que la Figura 3 muestra bits por byte (BPB) frente a presupuesto espectral y throughput de inferencia (longitud de secuencia 2048, batch 1, una GPU B200) para la familia de 1.3B parámetros sobre SlimPajama. La Figura 4 muestra retornos normalizados D4RL y tiempo total de entrenamiento en RTX 3090. El trabajo posterior ESSH reporta, a 1.53B parámetros en A100, decodificación fusionada a la velocidad de Mamba-2, con una aceleración de 1.1–1.6× sobre Mamba-3 y de 1.1–4.6× sobre Transformer++.

No se han publicado resultados de benchmarks numéricos detallados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio no incluye checkpoints; el hardware indicado corresponde a los experimentos del paper.
- Entrenamiento del experimento de lenguaje: GPU con CUDA; el paper usa una GPU B200 para las mediciones de throughput.
- Experimentos D4RL: RTX 3090.
- ESSH (trabajo posterior): evaluado en NVIDIA A100.
- Requisitos de software: Python 3.10 o superior y PyTorch 2.4 o superior.
- Smoke test funcional en CPU con datos sintéticos (entrenamiento, inferencia, causalidad y equivalencia del modelo compacto).
- Opciones de despliegue: código PyTorch propio (`essm_LM.py`, `build_compact`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- VRAM estimada, latencia y throughput: no disponibles (solo se referencia el throughput relativo en las figuras del paper).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ES-SSM | 1.3B (familia) | no disponible | SSM espectral elástico | Apache 2.0 | Código en GitHub/HF, sin checkpoints |
| ESSH (follow-up) | 1.53B | no disponible | Híbrido espectral selectivo | no disponible | Paper |
| Mamba-2 / Mamba-3 | no disponible | no disponible | SSM selectivo | no disponible | Referencia de velocidad en el paper |
| Transformer++ | no disponible | no disponible | Transformer | no disponible | Referencia de velocidad en el paper |

La comparación con Mamba y Transformer++ se limita a métricas de velocidad relativas reportadas para ESSH; no se dispone de comparativas de calidad en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un espejo de código fuente y no incluye checkpoints entrenados ni datasets; no es un modelo listo para usar en producción.
- Solo soporta inglés según la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.
- Al ser código de investigación, la API y los scripts pueden cambiar sin aviso.
- Los resultados de benchmarks no se proporcionan como valores numéricos en la información disponible; no deben inferirse cifras.
- Riesgo de sesgos y alucinación: no evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial del código, pero la ausencia de pesos entrenados limita su aplicabilidad directa.
- El rendimiento depende del presupuesto espectral K elegido; presupuestos pequeños reducen la capacidad de aproximación.

## Enlaces

- Hugging Face: https://huggingface.co/Dachuan99/ES-SSM
- GitHub: https://github.com/GMU-MICO/ES-SSM
- Paper ES-SSM (arXiv 2601.22488): https://arxiv.org/abs/2601.22488
- Paper ESSH (arXiv 2609.32486): https://arxiv.org/abs/2609.32486
