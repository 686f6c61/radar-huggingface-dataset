# hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-13-41-46

## Resumen

Este repositorio contiene adaptadores LoRA experimentales generados por ejecuciones de optimización heurística sobre AtCoder, entrenados sobre el endpoint gratuito de Inkling 2 Mini de Tinker. El autor del repositorio es el usuario de Hugging Face `hanspeterlyngsoeraaschoujensen`, y el modelo base es `thinkingmachines/Inkling-2-Mini`, desarrollado por Thinking Machines. No se trata de un modelo completo, sino de un archivo de pesos de adaptador (LoRA) con los tensores originales de Tinker y un manifiesto para su reimportación.

El propósito declarado es permitir la continuación del entrenamiento mediante la API experimental de subida de pesos externos de Tinker, usando la configuración LoRA incluida en el manifiesto. El archivo excluye el optimizador, los historiales de experimentos y el estado de búsqueda; el optimizador Adam se reinicia desde cero. Es relevante únicamente como artefacto de investigación reproducible: no está pensado para inferencia directa ni para producción.

El repositorio ocupa 5,9 GB en disco, aunque no se especifica la distribución entre pesos del adaptador y otros artefactos. No hay pipeline declarado, ni licencia, ni idiomas documentados, ni resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el modelo base `thinkingmachines/Inkling-2-Mini` (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (tamaño del adaptador no especificado; repo de 5,9 GB) |
| Parametros activos | No aplica/No disponible (no se declara que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tensores originales de Tinker + manifiesto) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre `thinkingmachines/Inkling-2-Mini` mediante SFT gestionado por Tinker ("TTT-Discover"), en ejecuciones de optimización heurística sobre problemas de AtCoder. Cada directorio de paso contiene los tensores originales de Tinker y un manifiesto con la configuración LoRA necesaria para reimportar y continuar el entrenamiento a través de la API experimental de pesos externos de Tinker.

No se documenta número de tokens de entrenamiento, composición del dataset, temperatura, hiperparámetros de LoRA (rango, alpha, módulos objetivo), ni si hubo fases de RLHF o DPO. El archivo excluye explícitamente el estado del optimizador Adam y el estado de búsqueda de las ejecuciones, por lo que cualquier continuación parte de un optimizador reiniciado y sin historial reproducible.

## Capacidades

- El adaptador hereda las capacidades del modelo base `Inkling-2-Mini`; estas no están documentadas en la información disponible.
- No se declara soporte de tool calling, function calling ni uso de agentes.
- No se declara soporte multilingüe ni modo de razonamiento (thinking).
- No se declara soporte de visión ni de audio.
- Como adaptador LoRA, su función documentada es la de servir como punto de partida para continuar entrenamiento mediante la API de Tinker, no la de inferencia directa.

## Casos de uso

- Reproducción de experimentos de optimización heurística: el manifiesto permite reimportar el adaptador en Tinker para continuar o repetir ejecuciones sobre problemas de AtCoder.
- Investigación sobre entrenamiento SFT con LoRA: sirve como punto de partida para estudiar el efecto de adaptadores de bajo rango sobre `Inkling-2-Mini`.
- Archivo y trazabilidad: los directorios por paso permiten auditar la evolución de pesos entre iteraciones del proceso de descubrimiento.
- Base para ajuste fino posterior en Tinker: al admitir la subida de pesos externos, puede reanudarse el entrenamiento con un optimizador nuevo.
- Benchmarking de métodos de descubrimiento heurístico: los adaptadores resultantes pueden evaluarse frente a otros adaptadores generados en el mismo entorno.
- Educación y divulgación técnica sobre LoRA: el formato de tensores + manifiesto ilustra un caso práctico de portabilidad de adaptadores entre entornos de entrenamiento gestionados.

Advertencia: todos estos casos son de investigación y reproducibilidad; no hay evidencia documentada de uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base. Para un adaptador LoRA, el coste de almacenamiento es el del repositorio (5,9 GB), pero la inferencia requeriría cargar `Inkling-2-Mini`, cuyos requisitos no están documentados.
- GPU recomendadas: no disponible.
- En GPU de consumo: no se puede determinar sin especificaciones del modelo base.
- Opciones de despliegue: el flujo documentado es la reimportación en Tinker mediante su API de pesos externos; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; los resultados de búsqueda web disponibles no guardan relación con modelos de IA.

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Este adaptador (ttt-discover-inkling-2-mini-ahc058-learn-1t) | LoRA experimental sobre Inkling-2-Mini | No disponible | No disponible | No disponible | 0 descargas, 0 likes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar `thinkingmachines/Inkling-2-Mini` para cualquier inferencia.
- El optimizador Adam, los historiales de experimentos y el estado de búsqueda están excluidos; la continuación del entrenamiento no es exactamente reanudable.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se documentan idiomas soportados, contexto, rendimiento ni evaluación de calidad.
- El repositorio no registra descargas ni likes, y no se ha publicado ningún benchmark: el estado de validación es nulo.
- Existe riesgo de alucinación al usarse en inferencia, pero no hay datos que lo cuantifiquen.
- Los artefactos provienen de experimentos de "discover" y pueden contener salidas inestables o de baja calidad.
- Para uso en producción sería necesario evaluar exhaustivamente el modelo base y el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-13-41-46
- Modelo base: `thinkingmachines/Inkling-2-Mini` (ruta de referencia en Hugging Face)
- Tinker (plataforma de entrenamiento gestionado): no disponible en la información proporcionada
- Paper, blog, demo o repositorio adicional: no disponibles; los resultados de búsqueda web disponibles no son relevantes para este modelo
