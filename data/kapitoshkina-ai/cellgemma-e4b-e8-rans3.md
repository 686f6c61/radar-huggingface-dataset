# kapitoshkina-ai/CellGemma-E4B-E8-RANS3

## Resumen

CellGemma-E4B-E8-RANS3 es un checkpoint cuantizado del modelo google/cellgemma-e4b, publicado por el usuario kapitoshkina-ai bajo licencia Apache-2.0. El modelo base pertenece a la familia CellGemma, orientada a tareas de biología computacional como predicción de perturbaciones en células individuales y transcriptómica. La variante publicada aplica una cuantización propia denominada "Zero-HLUT4 E8 Gosset Lattice + rANS64" sobre las matrices MLP de las 42 capas del transformer, manteniendo el resto del modelo (atención, embeddings, layer norms, lm_head y decodificadores de perturbación) en BF16/FP32 sin pérdida.

El checkpoint ocupa 10,0 GB en el repositorio y se distribuye en formato safetensors para la librería transformers, con pipeline de text-generation. La cuantización reduce las 126 matrices MLP a 2,6548 bits por peso (1,021 GiB) mediante empaquetado en retículo E8 de Gosset y codificación entrópica rANS de 64 carriles, con una SQNR media reportada de 13,90 dB. El autor reporta paridad de inferencia frente al modelo BF16 original en tareas de reumatología, uveítis y CRISPR sobre 5 GPU AMD Instinct MI50.

La relevancia de esta ficha radica en que documenta una técnica de compresión agresiva (por debajo de 3 bits por peso) aplicada a un modelo de dominio científico, con verificación numérica explícita. No obstante, la información pública disponible es limitada: no se detallan parámetros totales, longitud de contexto ni idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_text) con 42 capas y decodificadores de perturbación Stage-2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLP FFN en 2,6548 bpw (E8 Gosset lattice + rANS64); resto en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8.192 B DMA-aligned) |

## Arquitectura y entrenamiento

El modelo base google/cellgemma-e4b es un transformer de 42 capas con arquitectura gemma4_text, orientado a generación de texto y tareas biológicas. Incluye embeddings por capa (PLE), token embeddings, layer norms, lm_head y 13 decodificadores de perturbación Stage-2 (decoders/*) preservados en BF16/FP32. La variante publicada sustituye únicamente las 126 matrices MLP FFN por una representación cuantizada de 2,6548 bpw mediante empaquetado en el retículo E8 de Gosset (esfera [8,4,4] sobre F_2) y codificación entrópica rANS de 64 carriles. El autor reporta 0 tensores HLUT4 cargados, 0 tensores WHT128 y 0 fugas de signo -0.0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona co-autoría con DeepSeek-V4.1-Flash-1214 y Google DeepMind/Gemini, pero no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Generación de texto en el dominio de biología computacional.
- Predicción de perturbaciones en células individuales y transcriptómica (según los tags y decodificadores Stage-2 incluidos).
- Tareas de reumatología, uveítis y CRISPR reportadas en las pruebas de paridad del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Predicción de perturbaciones genéticas: el modelo incorpora 13 decodificadores Stage-2 (decoders/*) que permiten estimar el efecto de perturbaciones (por ejemplo CRISPR) sobre perfiles de expresión, adecuado para cribados in silico en transcriptómica.
- Análisis de datos de células individuales: el modelo base CellGemma está orientado a representaciones de single-cell, por lo que puede emplearse para generar o completar anotaciones y perfiles de expresión en pipelines de análisis.
- Investigación en reumatología y uveítis: el autor reporta paridad de inferencia en 6 tareas de estas áreas, lo que sugiere su uso en estudios exploratorios de asociación genética y respuesta a perturbaciones.
- Despliegue en hardware AMD gfx906: la cuantización a 2,6548 bpw permite ejecutar el modelo en 5 GPU AMD Instinct MI50 con 39 VGPRs y 0 spills, útil en entornos con GPU de gama media sin acceso a hardware NVIDIA de última generación.
- Reproducibilidad metrológica: el checkpoint incluye referencias a ISO 5725-2, ISO 4879, ICH M15, ASME V&V 40 y California AB 2013, lo que lo hace adecuado para flujos de validación y auditoría en entornos regulados de biología computacional.
- Evaluación de técnicas de cuantización extrema: al publicar SQNR media (13,90 dB) y métricas de paridad (|Delta CVaR_0.96| = 0,000156, s_R = 0,000349, tail4_jaccard = 0,9288), el modelo sirve como caso de estudio para investigar compresión por debajo de 3 bits por peso en modelos científicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente métricas de paridad frente al modelo BF16 original en 6 tareas de reumatología, uveítis y CRISPR (greedy + 4 semillas Monte Carlo):

| Metrica | Valor |
|---|---|
| Mean \|Delta CVaR_0.96\| vs BF16 | 0,000156 |
| ISO 5725-2 s_R | 0,000349 |
| tail4_jaccard | 0,9288 |
| SQNR media (MLP cuantizado) | 13,90 dB |
| ScratchSize | 0 en 5/5 GPU gfx906 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,0 GB en safetensors; la carga completa requiere aproximadamente esa cifra de VRAM, con el payload MLP cuantizado reducido a 1,021 GiB.
- GPU recomendadas: el autor verificó paridad en 5 GPU AMD Instinct MI50 (gfx906). No se reportan pruebas en NVIDIA A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; no se especifica.
- Opciones de despliegue: transformers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (biología computacional / single-cell) ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo es de dominio científico y no se reportan tasas de alucinación.
- Limitaciones de contexto o idioma: no disponible; no se especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; la model card enlaza a https://ai.google.dev/gemma/apache_2 como licencia del modelo base.
- La cuantización a 2,6548 bpw introduce pérdida (SQNR media 13,90 dB); el autor reporta paridad en las tareas evaluadas, pero no se garantiza equivalencia en dominios fuera de las 6 tareas probadas.
- El modelo está orientado a biología computacional; su uso como modelo de texto general no está verificado.
- La model card incluye referencias a marcos regulatorios (ISO 5725-2, ICH M15, ASME V&V 40, California AB 2013, FIPS 205) que describen el proceso de verificación del autor, no certificaciones oficiales del modelo.
- No se dispone de información sobre el número de parámetros totales, lo que dificulta estimar requisitos de hardware fuera del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS3
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Licencia: https://ai.google.dev/gemma/apache_2
