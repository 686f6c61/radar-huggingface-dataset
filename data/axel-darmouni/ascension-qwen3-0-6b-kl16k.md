# axel-darmouni/ascension-qwen3-0.6b-kl16k

## Resumen

Ascension Qwen3-0.6B kl16k es un adaptador LoRA de destilación publicado por axel-darmouni (equipo liderado por @axeld5) en el marco de la competición White Circle Halo. No se trata de un modelo de propósito general, sino de un ajuste fino del modelo base Qwen/Qwen3-0.6B orientado a imitar a un profesor concreto, AlphaDefect Ironclad EMA v24782, en el dominio del videojuego Slay the Spire 2 (versión 0.114.0). El adaptador se aplica sobre una revisión fija del modelo base (commit c1899de289a04d12100db370d81485cdf75e47ca) y consume una observación compacta junto con un menú ordenado de acciones legales proporcionado por un entorno externo.

Técnicamente es un LoRA de atención de rango 16 con alpha 32, entrenado en BF16 durante una época sobre 16.000 decisiones compartidas entre seis tamaños densos, con 2.000 actualizaciones y decaimiento coseno desde una tasa de aprendizaje de 0,0001. El objetivo declarado es la destilación por imitación: reducir la divergencia KL entre la política del alumno y la del profesor, no mejorar capacidades generales del modelo base.

Su relevancia es acotada y experimental: sirve como artefacto de investigación sobre destilación de políticas en modelos pequeños y como pieza reproducible de una competición, no como modelo para producción generalista. El autor advierte explícitamente de que la retención de capacidades generales y el rendimiento en juego real no se han probado para este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-0.6B); adaptador de atención rango 16, alpha 32 |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto del modelo base de 0,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16; el modelo base admite las cuantizaciones habituales de Qwen3-0.6B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-0.6B, un transformer decoder denso, mediante PEFT. El LoRA se aplica a las capas de atención con rango 16 y alpha 32, en precisión BF16 y con padding por la derecha. El entrenamiento consistió en una época con la herramienta Halo 1.3.1 sobre una GPU Hyperbolic H200, con lote de tamaño 8, semilla 42 y 2.000 actualizaciones con decaimiento coseno desde 0,0001. El autor documenta que el barrido original con padding por la izquierda terminó con pérdida no finita y que la comparación se reinició con padding por la derecha.

El conjunto de entrenamiento son 16.000 decisiones idénticas aplicadas a seis tamaños densos, publicadas como dataset ascension-transfer-16k. El profesor es AlphaDefect Ironclad EMA v24782, y el objetivo es la imitación de su política mediante destilación (minimización de la KL profesor-alumno), no el ajuste por preferencias ni RLHF. No se documentan innovaciones arquitectónicas propias más allá del esquema de destilación y del formato de observación/menú de acciones legales.

## Capacidades

- Selección de acciones legales en el entorno de Slay the Spire 2 a partir de una observación compacta y un menú ordenado de opciones, imitando la política del profesor AlphaDefect.
- Decodificación greedy restringida al conjunto de acciones legales proporcionado por el entorno externo.
- Destilación por imitación: la política resultante aproxima la distribución del profesor (KL reducida de 1,33044 a 0,65070 en el panel de desarrollo).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito para este adaptador.
- Capacidades multilingües: no disponibles; el adaptador no está orientado a texto libre.
- Capacidades generales de generación de texto, código o matemáticas: no evaluadas para este adaptador; el autor indica que la retención de capacidad general queda sin probar.

## Casos de uso

- Investigación en destilación de políticas: reproducir el experimento de imitación de un profesor sobre un modelo de 0,6B usando el dataset de 16.000 decisiones y el adaptador, para estudiar la reducción de KL en función del tamaño denso.
- Agente de juego automatizado en Slay the Spire 2: integrar el adaptador en un bucle que genere la observación compacta y el menú de acciones legales, y seleccione la acción mediante decodificación greedy restringida.
- Evaluación comparativa de tamaños densos: el adaptador forma parte de un barrido de seis tamaños sobre las mismas decisiones, útil para analizar cómo escala la imitación con el tamaño del modelo base.
- Reproducción de competiciones: servir como artefacto de referencia reproducible (semilla 42, hiperparámetros documentados) para verificar resultados de la competición White Circle Halo.
- Estudio de estabilidad numérica en entrenamiento: el caso documenta el fallo con padding por la izquierda y la recuperación con padding por la derecha, útil como referencia metodológica en ajustes LoRA con pérdida no finita.
- Base para experimentos de imitación en otros entornos con espacio de acciones discreto y menú ordenado, reutilizando el esquema de observación y el pipeline de destilación.
- Análisis de divergencia profesor-alumno: usar la métrica KL y el panel de 256 decisiones como protocolo de selección de modelos en experimentos de imitación a pequeña escala.

## Benchmarks y rendimiento

| Metrica | Antes | Despues |
|---|---|---|
| Coincidencia greedy restringida con AlphaDefect (panel de 256 decisiones) | 75 | 144 |
| KL profesor-politica | 1,33044 | 0,65070 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son medidas de imitación sobre un panel de desarrollo compartido, no de capacidad general, y el propio autor advierte que el panel informó la selección del modelo.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (repositorio de 0,0 GB según Hugging Face), por lo que el requisito real lo marca el modelo base Qwen3-0.6B.
- VRAM estimada para inferencia: no disponible de forma específica; un modelo denso de 0,6B en BF16 requiere del orden de 1,2 GB solo para pesos, más overhead de activaciones y del adaptador.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia basta una GPU consumer moderna, aunque no se documentan requisitos mínimos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base, aunque no se confirma en la model card.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Qwen3-0.6B kl16k | Adaptador LoRA sobre 0,6B | no disponible | Destilación de política para Slay the Spire 2 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Otros adaptadores de la competición Halo | no disponible | no disponible | Destilación/imitación en entornos de juego | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado exclusivamente para el entorno de Slay the Spire 2 v0.114.0 con la observación compacta y el menú de acciones legales del entorno externo; fuera de ese formato no es utilizable.
- El autor declara que el rendimiento en juego real y la retención de capacidades generales no se han probado para este adaptador.
- Las métricas publicadas (coincidencia greedy y KL) son medidas de imitación sobre un panel de 256 decisiones que además informó la selección del modelo, por lo que pueden estar sesgadas hacia ese panel.
- Riesgo de alucinación y sesgos: no evaluados; al ser un adaptador de imitación de un profesor concreto, puede heredar los sesgos y errores de AlphaDefect Ironclad EMA v24782.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Apache 2.0 para el adaptador, pero los derechos de terceros (incluido el juego y el profesor) permanecen con sus propietarios, según el aviso NOTICE.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-13), lo que indica ausencia de validación externa.
- El entrenamiento original con padding por la izquierda produjo pérdida no finita; conviene tener en cuenta la configuración de padding al reproducir el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-qwen3-0.6b-kl16k
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Revisión fija del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Dataset de transferencia: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-16k
- Informe de transferencia: https://huggingface.co/spaces/axel-darmouni/ascension-transfer
