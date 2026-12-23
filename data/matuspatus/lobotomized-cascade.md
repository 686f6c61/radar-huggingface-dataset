# MatusPatus/lobotomized-cascade

## Resumen

Lobotomized Cascade es una cuantización experimental en formato ternario (PTQ1_0) del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, una arquitectura Mixture-of-Experts (MoE) de 32,59 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token. El autor, MatusPatus, ha comprimido los pesos de los expertos a valores ternarios (-1, 0, +1 multiplicados por una escala por cada 128 pesos, es decir, 1,75 bits por peso), reduciendo el repositorio a 8,46 GB para que el modelo quepa en equipos con 16 GB de memoria unificada, como un Mac mini M4.

El proyecto es un experimento amateur no oficial, sin relación ni respaldo de NVIDIA, y no está pensado para producción. Su relevancia radica en demostrar que una técnica de cuantización extrema (GPTQ ternario con calibración de 464.314 tokens generados por el propio modelo original) puede acercarse más al modelo base que una cuantización Q2 convencional en dominios como código y matemáticas, aunque con una degradación notable en conocimiento general.

La cuantización se realizó con GPTQ sobre dos GPU Kaggle T4 en 1,44 horas, y todo lo que no son expertos proviene del GGUF Q4_K_S de bartowski. Requiere un fork específico de llama.cpp (PrismML) para leer el formato ternario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), basada en NVIDIA Nemotron-Labs-Cascade-3-30B-A3B |
| Parámetros totales | 32.590.864.704 (32,59 B) |
| Parámetros activos | Aproximadamente 3 B por token |
| Longitud de contexto | Hasta 32k probado en el ejemplo de ejecución (contexto máximo del modelo base no disponible) |
| Tipos de cuantización | Ternaria PTQ1_0 (1,75 bits por peso en expertos); resto del modelo en Q4_K_S |
| Idiomas soportados | No disponible (solo inglés probado según el autor) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (formato ternario PTQ1_0, requiere fork de llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA: 32,59 mil millones de parámetros totales con alrededor de 3 mil millones activos por token. La modificación principal es la cuantización ternaria de todos los pesos de los expertos: cada peso se representa como -1, 0 o +1 multiplicado por una escala compartida por cada grupo de 128 pesos, lo que da 1,75 bits por peso efectivos en el formato PTQ1_0. Los pesos ternarios se obtuvieron aplicando GPTQ sobre dos GPU Kaggle T4 durante 1,44 horas.

El conjunto de calibración incluyó 267 respuestas generadas por el propio modelo original (464.314 tokens), y cada fila de calibración comienza con el token de inicio de texto; el autor señala que omitir ese token provocó un error grande en el primer intento. Todo lo que no pertenece a los expertos (embeddings, atención, capas densas, etc.) se tomó del GGUF Q4_K_S publicado por bartowski. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (el autor no ha probado otros idiomas).
- Razonamiento con modo de pensamiento (etiquetas think) activable o desactivable.
- Capacidad de llamada a herramientas (tool calling) con formato correcto, aunque el autor advierte que puede quedarse atascado.
- Capacidad de agente de código limitada: el autor documenta fallos al construir una página web SVG a PNG, con bucles de edición repetida sin efecto y scripts con errores de sintaxis.
- Razonamiento matemático razonablemente preservado tras la cuantización (KL de 0,24 en textos de matemáticas).
- No se ha verificado comportamiento de seguridad tras la cuantización.
- No se ha probado con contextos superiores a 32k.

## Casos de uso

- Experimentación e investigación en cuantización extrema: el modelo sirve como caso de estudio reproducible de GPTQ ternario sobre un MoE, con métricas de divergencia KL publicadas frente al original y frente a un Q2 convencional.
- Ejecución local en hardware con poca memoria: con 8,46 GB de pesos puede ejecutarse en un Mac mini M4 de 16 GB a unos 30 tokens por segundo con 1,2-1,6 GB libres a 32k de contexto, útil para pruebas de concepto en portátiles o mini-PC.
- Generación de texto exploratoria y prototipado conversacional en inglés: para tareas de baja criticidad donde no se requiera precisión factual alta ni código funcional.
- Evaluación comparativa de formatos de cuantización: permite comparar PTQ1_0 frente a Q2 y Q4_K_S en el mismo modelo base usando la métrica de KL divergence y coincidencia de top-1 publicada por el autor.
- Docencia y divulgación sobre MoE y cuantización ternaria: ilustra el compromiso entre tamaño, velocidad y calidad en modelos de 30B+ con activación dispersa.
- No es adecuado para agentes de código en producción ni para tareas que requieran fiabilidad factual: el propio autor lo desaconseja explícitamente para coding y agent work.

## Benchmarks y rendimiento

El autor publica una evaluación de divergencia KL frente al modelo original sobre 45 documentos no vistos (24.333 tokens), comparando con un primer intento de cuantización y con un Q2 convencional:

| Texto | Este modelo (PTQ1_0) | Primer intento | Q2 simple |
|---|---:|---:|---:|
| Sesiones de código | **0,93** | 1,60 | 1,24 |
| Matemáticas | 0,24 | **0,22** | 0,24 |
| Wikipedia | 0,89 | 0,92 | **0,67** |
| Global | **0,67** | 1,02 | 0,80 |
| Misma palabra top-1 que el original | **75,6 %** | 74,0 % | 74,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica que el conocimiento general es el punto débil y que Q2 convencional es claramente mejor en textos de Wikipedia.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 8,46 GB para los pesos en formato ternario PTQ1_0; con caché KV cuantizada (q8_0) y contexto de 32k, el autor reporta 1,2-1,6 GB libres en un Mac mini M4 de 16 GB.
- GPU recomendadas: el autor solo ha probado en Mac mini M4 (16 GB). No hay datos de rendimiento en GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo con 12-16 GB de VRAM si se dispone de un backend compatible con el formato ternario; el autor no lo ha verificado.
- Despliegue: requiere el fork de llama.cpp de PrismML (etiqueta probada `prism-b12387-38ae4ab`); llama.cpp estándar no lee este formato ternario. Ejemplo del autor: `llama-server -m lobotomized-cascade-PTQ1_0.gguf -ngl 99 -fa on -c 32768 -np 1 -ctk q8_0 -ctv q8_0 -b 256 -ub 256 --cache-ram 0 --jinja`.
- Latencia y throughput: unos 30 tokens por segundo en Mac mini M4 a 32k de contexto según el autor. No hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Lobotomized Cascade (este) | 32,59 B totales / ~3 B activos | 32k probado | GGUF ternario PTQ1_0 | OpenMDW-1.1 | Experimento amateur, requiere fork de llama.cpp |
| NVIDIA Nemotron-Labs-Cascade-3-30B-A3B | 32,59 B totales / ~3 B activos | No disponible | Pesos originales | OpenMDW-1.1 | Modelo base oficial; calidad de referencia |
| bartowski Nemotron-Labs-Cascade-3-30B-A3B-GGUF (Q4_K_S) | 32,59 B totales / ~3 B activos | No disponible | GGUF Q4_K_S | OpenMDW-1.1 | Cuantización estándar; mayor tamaño pero mejor calidad general |
| Q2 convencional del mismo base | 32,59 B totales / ~3 B activos | No disponible | GGUF Q2 | OpenMDW-1.1 | Mejor en Wikipedia según la tabla del autor; peor en código |

## Limitaciones y advertencias

- Proyecto amateur sin verificación ni respaldo de NVIDIA; el autor lo describe como experimento hobby.
- No es apto para coding ni agentes en producción: el autor documenta fallos repetidos al generar código funcional, bucles de edición sin efecto y afirmaciones falsas de que un problema está corregido.
- Degradación notable en conocimiento general: Q2 convencional supera a este modelo en textos de Wikipedia (KL 0,67 frente a 0,89).
- Riesgo de alucinación y de reportar acciones no realizadas; hay que verificar todo lo que el modelo afirma haber hecho.
- Solo se ha probado en inglés; no hay datos de otros idiomas.
- No se ha probado con contextos superiores a 32k ni el comportamiento de seguridad tras la cuantización.
- Requiere un fork específico de llama.cpp (PrismML); no funciona con llama.cpp estándar ni, presumiblemente, con otros runners habituales (vLLM, TGI, Ollama) sin soporte del formato PTQ1_0.
- Licencia OpenMDW-1.1: es necesario revisar `LICENSE` y `NOTICE` del repositorio para confirmar condiciones de uso comercial, ya que la licencia se describe como "other" en los metadatos del Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MatusPatus/lobotomized-cascade
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- GGUF Q4_K_S de bartowski: https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
