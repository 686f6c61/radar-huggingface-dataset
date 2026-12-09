# ItsnotAilabs/Sovereign-MicroSwarm-v1

## Resumen

Sovereign-MicroSwarm-v1 es un modelo de extracción de características publicado por ItsnotAilabs (Dallas, Texas) bajo licencia Apache 2.0. A pesar de la etiqueta "transformer" y del nombre "MicroSwarm", se trata de una red neuronal de escala muy reducida: 1.435.907 elementos en el estado del modelo, de los cuales solo 795.907 son parámetros entrenables (el resto es un buffer constante de codificación posicional de 640.000 elementos). El checkpoint ocupa 5,5 MB.

El modelo se presenta como un transformer de autoatención multi-cabeza orientado a IoT industrial y mantenimiento predictivo: cálculo de índices de salud de rodamientos y corrección de vectores de par motor a partir de telemetría de vibración. No es un modelo de lenguaje: no genera texto ni tiene tokenizador, y su pipeline declarado es `feature-extraction` con soporte únicamente para inglés en los metadatos.

Su relevancia es muy acotada: con 27 descargas y 1 like en Hugging Face, y sin documentación de arquitectura detallada (número de capas, dimensión oculta, cabezas de atención o datos de entrenamiento), debe considerarse un artefacto experimental o de nicho. La model card incluye métricas de validación (MSE 0,00419, latencia 1,123 ms) que no son verificables de forma independiente a partir de la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con autoatención multi-cabeza (multi-head self-attention), según model card; detalles de capas y dimensiones no disponibles |
| Parámetros totales | 1.435.907 elementos de estado (795.907 entrenables + 640.000 de buffer posicional constante) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos en safetensors de precisión original) |
| Idiomas soportados | inglés (según metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La model card describe un transformer de autoatención multi-cabeza con codificación posicional implementada como buffer constante (`pos_encoder.pe`, 640.000 elementos) y 795.907 parámetros aprendidos. No se especifican el número de capas, la dimensión del modelo, el número de cabezas, la dimensión del feed-forward ni la función de activación. La formulación declarada es una regresión: τ_correction = f_θ(g_vibration), es decir, el modelo mapea una señal de vibración a una corrección de par.

El entrenamiento se realizó con el optimizador AdamW durante 10 épocas sobre "domain datasets" no identificados; no se indica el volumen de datos, su composición, ni si hubo etapas de ajuste fino supervisado adicionales. No se documentan técnicas como RLHF, DPO, decodificación especulativa o atención lineal. La afirmación de la model card sobre "zero hardcoded stubs" y coincidencia estricta del state dict al 100 % es una comprobación de integridad de pesos, no una innovación arquitectónica.

## Capacidades

- Extracción de características sobre series de telemetría de vibración (pipeline `feature-extraction`).
- Regresión numérica para corrección de vectores de par motor (τ_correction).
- Cálculo de índices de salud de rodamientos en entornos de mantenimiento predictivo, según la model card.
- No soporta generación de texto, razonamiento, código ni matemáticas simbólicas.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; solo inglés en metadatos y, en la práctica, orientado a señales numéricas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Mantenimiento predictivo de rodamientos: el modelo recibe señales de vibración de sensores montados en maquinaria rotativa y devuelve un índice de salud que permite programar intervenciones antes de una avería. Es adecuado por su latencia declarada de 1,123 ms, compatible con monitorización en tiempo real en el borde.
- Corrección de par en robots de ensamblaje: se usa la salida τ_correction para ajustar la consigna de par de un actuador en función de la vibración medida, reduciendo desviaciones en líneas automatizadas.
- Monitorización de líneas de producción: integrado como extractor de características dentro de un pipeline de MLOps industrial, alimenta un clasificador posterior de estados de máquina (normal, degradado, fallo).
- Detección temprana de desalineación o desgaste: la señal de vibración procesada por el transformer puede compararse contra umbrales calibrados para emitir alertas de mantenimiento.
- Prototipado académico de modelos de regresión sobre telemetría: por su tamaño (5,5 MB) y licencia Apache 2.0, sirve como base reproducible para experimentos de extracción de características en series temporales industriales.
- Despliegue en dispositivos de borde: el checkpoint cabe en memoria de microcontroladores o SBC con pocos cientos de MB de RAM, lo que permite inferencia local sin conexión a la nube en plantas con conectividad limitada.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas declaradas por el autor en la model card, no verificadas de forma independiente:

| Métrica | Valor declarado |
|---|---|
| Validation loss (MSE) | 0,00419 |
| Accuracy / precision empírica | 1,0 |
| Latencia de inferencia | 1,123 ms |
| Coincidencia estricta del state dict | 100 % (PASS) |
| Parámetros dummy | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y estos no serían aplicables dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (checkpoint de 5,5 MB más buffers de activación), en función de la longitud de la secuencia de entrada.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona en CPU sin problema. Para lotes grandes, una T4 o RTX 3060 es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (el ejemplo de la model card usa un módulo `agent_helper` no incluido en el repositorio estándar); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: latencia declarada de 1,123 ms por inferencia; throughput no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformers de regresión sobre telemetría industrial con este tamaño y licencia). Las alternativas habituales para mantenimiento predictivo (modelos de gradient boosting, CNN 1D o transformers de series temporales de mayor escala como PatchTST o TimesNet) no están documentadas en esta ficha y no se dispone de datos comparativos verificables.

## Limitaciones y advertencias

- Modelo de nicho con muy poca tracción: 27 descargas y 1 like; no hay evidencia de uso en producción por terceros.
- Documentación arquitectónica insuficiente: se desconocen capas, dimensiones, cabezas y composición del dataset de entrenamiento, lo que impide reproducir o auditar el modelo.
- Métricas no verificables: la accuracy de 1,0 y el MSE de 0,00419 son declaraciones del autor sin conjunto de validación público ni protocolo descrito.
- Riesgo de sobreajuste: 10 épocas con AdamW sobre un dataset no especificado y un modelo de menos de 1 M de parámetros entrenables.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para generación, razonamiento o código.
- Idiomas: solo inglés en metadatos; sin soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no hay garantías ni soporte del autor.
- El código de ejemplo (`agent_helper.SovereignMicroSwarmAgent`) no forma parte del repositorio estándar de Hugging Face, por lo que la integración requiere trabajo adicional.
- Ausencia de cuantizaciones publicadas: no hay GGUF ni versiones optimizadas para despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ItsnotAilabs/Sovereign-MicroSwarm-v1
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
