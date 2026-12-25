# nativemind/vishnu-rings

## Resumen

Vishnu rings (parte abierta) es una colección de adaptadores LoRA publicados por el usuario nativemind que se aplican sobre el modelo base ruGPT-3 small. Cada adaptador ("ring" o anillo de neuronas) se ha entrenado sobre un corpus concreto: el Bhagavad Gita en sánscrito (adaptadores S-G y LORA-NEURON) y el Ramcharitmanas de Tulsidas en hindi (adaptador LORA-RAMAYANA-HI). El repositorio contiene únicamente los pesos delta de cada anillo, no el modelo completo.

El proyecto se presenta como la parte abierta de un SLM (small language model) denominado Vishnu, cargado mediante una librería propia (`vishnu`). El tamaño del repositorio es de 0,2 GB, lo que es coherente con deltas LoRA sobre un modelo pequeño. La relevancia es limitada: se trata de un experimento de especialización lingüística y cultural (sánscrito e hindi) más que de un modelo de propósito general, y no se publican métricas ni benchmarks en la información disponible.

No se dispone de datos sobre arquitectura interna, número de parámetros del modelo base, contexto, cuantizaciones ni proceso de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (deltas LoRA sobre ruGPT-3 small; arquitectura del base no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sánscrito (sa), hindi (hi) |
| Licencia | nativemindnonc (licencia personalizada "other") |
| Formato de pesos | safetensors (delta.safetensors por versión) |

## Arquitectura y entrenamiento

Los adaptadores son deltas LoRA entrenados sobre ruGPT-3 small. Cada versión se organiza en una carpeta que contiene `delta.safetensors` (solo los pesos del anillo), `state.json`, `permutation.json` y `manifest.json`, este último con ajustes de entrenamiento, métricas y hashes SHA-256. Los tokenizadores del Gita se incluyen en `tokenizer/`.

La model card indica que en un modelo Vishnu completo existen otros anillos no publicados que preceden a algunos de los aquí liberados, por lo que esta parte abierta por sí sola no reproduce las métricas del modelo completo. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras técnicas de alineamiento. La versión actual de los tres anillos es `axis2`.

## Capacidades

- Generación de texto especializada en sánscrito (Bhagavad Gita) e hindi (Ramcharitmanas de Tulsidas).
- Adaptación por dominio mediante LoRA: cada anillo está entrenado sobre un único corpus.
- Carga modular mediante la librería `vishnu`, que aplica los deltas sobre el modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a sa e hi según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación filológica sobre el Bhagavad Gita: el adaptador S-G permite generar o completar texto en sánscrito ajustado al corpus del Gita, útil para estudios de estilo y variantes textuales.
- Exploración de la tradición del Ramcharitmanas: el adaptador LORA-RAMAYANA-HI permite trabajar con hindi clásico de Tulsidas en tareas de continuación o paráfrasis.
- Experimentos de especialización por corpus: el diseño de anillos independientes permite comparar el efecto de distintos dominios sobre un mismo modelo base.
- Docencia y divulgación: generación de material en hindi o sánscrito a partir de los textos de referencia, con supervisión humana.
- Estudio de adaptadores LoRA de un solo neurón (LORA-NEURON): caso de análisis sobre el impacto de adaptadores mínimos en el comportamiento del modelo.
- Reproducibilidad de experimentos: los ficheros `manifest.json` con ajustes y SHA-256 permiten auditar y replicar el entrenamiento de cada anillo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base ruGPT-3 small, cuyos requisitos no se detallan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `vishnu` sobre el modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA especializados en sánscrito e hindi sobre ruGPT-3 small).

## Limitaciones y advertencias

- Los anillos publicados son solo una parte del modelo Vishnu; por sí solos no reproducen las métricas del modelo completo.
- No se publican métricas de evaluación ni benchmarks, por lo que el rendimiento real es desconocido.
- La licencia `nativemindnonc` es personalizada y de tipo "other"; no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el fichero LICENSE antes de cualquier uso en producción.
- El alcance lingüístico se limita a sánscrito e hindi; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinación no evaluado; al tratarse de un modelo pequeño especializado en textos religiosos, la generación puede desviarse del corpus de referencia.
- La librería `vishnu` es propia del autor y no se documenta su madurez ni mantenimiento.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nativemind/vishnu-rings
