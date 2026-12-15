# mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF es una cuantización en formato GGUF, generada por mradermacher, del modelo base master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated. Se trata de un modelo denso de 27.000 millones de parámetros (26.895.998.464 pesos según los metadatos del Hub) derivado de la familia Qwen3.8, con capacidades multimodales (VLM) y orientado a roleplay, escritura creativa e integración con clientes tipo SillyTavern.

El modelo base ha sido sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) y post-entrenamiento para reducir los mecanismos de negativa, de ahí las etiquetas "uncensored", "zero-refusal" y "dual-mode-uncensored". La cuantización de mradermacher emplea pesos de importancia (imatrix) para preservar calidad en rangos bajos de bits, ofreciendo un abanico muy amplio de variantes desde IQ1_S (7,8 GB) hasta Q6_K y superiores.

Es relevante porque permite ejecutar un modelo multimodal de 27B en hardware de consumo mediante cuantizaciones de 4 bits (en torno a 15-17 GB), algo imposible con los pesos originales en precisión completa. La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), según etiquetas del repositorio |
| Parámetros totales | 26.895.998.464 (~27B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones i1 con imatrix) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27.000 millones de parámetros con capacidad multimodal (visión-lenguaje), según las etiquetas "multimodal", "vlm" y "dense" del repositorio. Al tratarse de una cuantización, la arquitectura no se modifica: mradermacher aplica cuantización con matriz de importancia (imatrix) sobre los pesos del modelo base para reducir el tamaño manteniendo la fidelidad en las capas más sensibles.

El proceso de "abliteration" del modelo base consiste en identificar y suprimir las direcciones de activación asociadas al rechazo de peticiones, seguido de un post-entrenamiento orientado a roleplay y escritura creativa ("post-trained", "dual-mode-uncensored"). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional y narrativo, con especial énfasis en roleplay y escritura creativa.
- Capacidades multimodales (visión-lenguaje) heredadas del modelo base; los ficheros mmproj, si existen, se encuentran en el repositorio estático.
- Modo "uncensored" / "zero-refusal": el modelo está ajustado para reducir negativas ante peticiones.
- Modo dual ("dual-mode-uncensored"): según la etiqueta, permite alternar entre comportamiento con y sin censura.
- Soporte multilingüe limitado a inglés y chino.
- Integración prevista con clientes de chat tipo SillyTavern.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Roleplay interactivo en local: el modelo está específicamente ajustado para conversaciones de personaje con contexto multi-turno, y las cuantizaciones Q4_K_M (16,9 GB) permiten ejecutarlo en GPUs de consumo con 24 GB de VRAM.
- Escritura creativa y narrativa: la combinación de 27B de parámetros densos y post-entrenamiento orientado a creative-writing lo hace adecuado para generar ficción, diálogos y guiones con coherencia estilística.
- Integración con SillyTavern: el formato GGUF y las etiquetas del repositorio indican compatibilidad directa con este frontend, permitiendo desplegar el modelo como backend de chat personal.
- Asistente conversacional sin filtros en entornos de investigación: útil para estudiar comportamiento de modelos ablacionados y comparar tasas de rechazo frente al modelo original.
- Análisis de imágenes en local (si se dispone del mmproj): al ser un VLM, puede procesar imágenes junto con texto en aplicaciones de descripción o diálogo multimodal, aunque los ficheros de proyección multimodal están en el repositorio estático.
- Evaluación de cuantizaciones: el repositorio ofrece más de 20 variantes de cuantización con distintos tamaños, lo que permite comparar calidad frente a tamaño en un mismo modelo para decidir el compromiso óptimo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~8 GB (IQ1_S, 7,8 GB de fichero) y ~22-24 GB (Q6_K o superiores). Las cuantizaciones intermedias más recomendadas: Q4_K_M (~16,9 GB) y Q4_K_S (~15,7 GB).
- GPU recomendadas: para Q4_K_M o superiores, GPU con 24 GB de VRAM (RTX 4090, RTX 3090, A10G); para cuantizaciones Q2/Q3, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080); para despliegue en servidor, A100 40/80 GB o H100 permiten precisiones mayores y mayor throughput.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_S/Q4_K_M en tarjetas de 24 GB; en cuantizaciones IQ2/IQ3 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; también vLLM si se convierte a un formato soportado, aunque GGUF no es el formato nativo de vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated (i1-GGUF) | ~27B denso | No disponible | Sí (VLM) | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B-RP-Uncensored-Abliterated (base) | ~27B denso | No disponible | Sí (VLM) | Apache 2.0 | Safetensors en HF |
| Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF (static) | ~27B denso | No disponible | Sí (VLM) | Apache 2.0 | GGUF estático en HF |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades generales (razonamiento, matemáticas, código) respecto al modelo original; no hay benchmarks que cuantifiquen esta pérdida.
- Riesgo de alucinación estándar en modelos de 27B sin datos de evaluación publicados.
- Soporte de idiomas limitado a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base incorpora modificaciones de terceros (master-is-six) cuya trazabilidad completa no se detalla.
- Las cuantizaciones por debajo de Q3 (especialmente IQ1/IQ2) tienen calidad muy reducida según las propias notas del autor ("for the desperate", "very low quality").
- El contenido "uncensored" puede generar respuestas inapropiadas o inseguras; no se recomienda su despliegue en aplicaciones de cara al público sin filtros adicionales.
- El repositorio ocupa 306,6 GB por incluir todas las variantes; descargar solo la cuantización deseada.
- Los ficheros mmproj para capacidades de visión están en el repositorio estático, no en este repositorio i1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Página de overview del autor: https://hf.tst.eu/model#Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
