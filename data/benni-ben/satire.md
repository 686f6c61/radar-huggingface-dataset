# benni-ben/Satire

## Resumen

SatireLM-4B es un ajuste fino satírico del modelo base Qwen3.5-4B-Base, desarrollado por el usuario independiente benni-ben y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito no es resolver tareas productivas, sino generar respuestas absurdas, cómicas e intencionadamente incorrectas manteniendo el formato pulido de un modelo de frontera: listas, encabezados, tablas y un tono de seguridad aparente. El resultado es un modelo que "suena" a asistente serio mientras dice disparates, lo que lo convierte en una herramienta de entretenimiento y escritura creativa, no en un asistente de producción.

Técnicamente es un transformer causal de 4.326.350.848 parámetros (4,3B), con 32 capas, tamaño oculto de 2560 y tamaño intermedio de 9216. La arquitectura declarada por el autor es Qwen3_5ForConditionalGeneration, lo que sugiere capacidad multimodal de entrada (image-text-to-text) heredada del base, aunque el ajuste fino se centra en generación de texto. El vocabulario es de 248.320 tokens, muy amplio, coherente con la familia Qwen.

El modelo se entrenó con Unsloth sobre unos 200.000 ejemplos de instrucción que abarcan desde cocina hasta programación, con pares satíricos publicados en el dataset SatireInstruct. Es relevante ahora porque ejemplifica una tendencia creciente: ajustes finos de bajo coste (23 horas en una AMD MI300) sobre modelos pequeños para nichos creativos, distribuidos tanto en safetensors como en GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForConditionalGeneration), 32 capas, hidden size 2560, intermediate size 9216 |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (variantes cuantizadas en el repo); pesos FP16 en repositorio separado |
| Idiomas soportados | Ingles (segun model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP16, repo aparte) y GGUF (repo principal) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer causal denso de 4,3B parámetros con 32 capas, dimensión oculta de 2560 y una capa de proyección intermedia de 9216. El vocabulario de 248.320 tokens es considerablemente mayor que el de modelos comparables de su tamaño, lo que favorece la cobertura multilingüe y de código del base, aunque el ajuste fino se ha realizado únicamente en inglés. La arquitectura declarada, Qwen3_5ForConditionalGeneration, corresponde a una clase de modelo condicional que en la familia Qwen admite entradas de imagen y texto; el autor no documenta si el ajuste conserva o degrada esa capacidad multimodal.

El entrenamiento se realizó con el framework Unsloth sobre una AMD MI300 durante aproximadamente 23 horas, con un conjunto de unos 200.000 ejemplos de instrucción que cubren dominios diversos (cocina, programación, etc.). Los pares de instrucción satíricos están publicados en el dataset benni-ben/SatireInstruct. No se documenta el uso de RLHF, DPO ni de ejemplos de "thinking mode"; de hecho, el autor indica explícitamente que el modelo no piensa y responde de forma directa. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la cifra de ejemplos.

## Capacidades

- Generación de texto conversacional con formato de modelo de frontera (listas, encabezados, tablas, secciones).
- Generación de respuestas satíricas, absurdas o intencionadamente incorrectas manteniendo un tono seguro y estructurado.
- Escritura creativa y humorística: parodias, sketches, artículos de estilo The Onion.
- Instrucciones generales en inglés (el ajuste se realizó sobre pares instruct en inglés).
- Generación de código y respuestas técnicas, aunque con posible contenido satírico o erróneo.
- Sin modo de razonamiento (no thinking): responde directamente, sin cadena de pensamiento explícita.
- Soporte de tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingües: el base Qwen3.5 es multilingüe, pero el ajuste se limita al inglés; no se garantiza calidad en otros idiomas.
- Capacidades de visión: el tag image-text-to-text y la clase Qwen3_5ForConditionalGeneration sugieren herencia multimodal, pero no se documenta su funcionamiento tras el ajuste.

## Casos de uso

- Generación de contenido satírico para medios y newsletters: el modelo produce artículos con estructura de publicación real (titular, entradilla, cuerpo) y tono absurdo, adecuado para secciones de humor o parodia tipo The Onion.
- Chatbots de entretenimiento: integrado en una demo o bot de Discord/Telegram, responde a los usuarios con formato de asistente serio pero contenido cómico, aprovechando su capacidad conversacional en inglés.
- Escritura creativa y guiones: útil para generar borradores de sketches, diálogos absurdos o tramas disparatadas que un guionista humano puede pulir después.
- Pruebas de robustez y evaluación de modelos: sirve como caso de estudio de cómo un ajuste fino pequeño puede producir respuestas plausibles en formato pero falsas en contenido, útil para investigar detección de alucinaciones y evaluación de factualidad.
- Educación y divulgación sobre IA: ejemplifica de forma didáctica los riesgos de confiar en el formato de una respuesta como señal de veracidad, ideal para talleres sobre alfabetización en IA.
- Generación de ejemplos negativos para entrenamiento: sus salidas pueden usarse como pares negativos en datasets de preferencia o en tareas de clasificación de texto satírico frente a texto factual.
- Prototipado de interfaces conversacionales: permite probar UI de chat, streaming y renderizado de Markdown sin depender de un modelo de frontera costoso, dado su tamaño reducido y su disponibilidad en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 8,7 GB solo para pesos (4,3B × 2 bytes), más overhead de KV cache; en cuantización Q4_K_M de GGUF, en torno a 2,7-3 GB; en Q8_0, alrededor de 4,6 GB.
- GPU recomendadas: AMD MI300 (usada en entrenamiento); para inferencia, cualquier GPU con 8 GB o más en FP16, o 4 GB o más en cuantización Q4.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) usando cuantizaciones GGUF Q4/Q5; en FP16 requiere 10-12 GB (RTX 3080, RTX 4070 Ti, RTX 4080).
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según la model card), y Unsloth Desktop, que el autor recomienda explícitamente.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| SatireLM-4B (benni-ben/Satire) | 4,3B | No disponible | Apache 2.0 | Ajuste fino satírico sobre Qwen3.5-4B-Base | Hugging Face, GGUF y safetensors |
| Qwen3.5-4B-Base | 4,3B | No disponible | Apache 2.0 (según base) | Modelo base generalista | Hugging Face |
| Fine-tunes cómicos de Llama 3.1 8B | 8B | 128K (típico en Llama 3.1) | Llama 3.1 Community License | Ajustes finos humorísticos de la comunidad | Hugging Face |
| Mistral 7B Instruct | 7,3B | 32K | Apache 2.0 | Asistente generalista | Hugging Face |

La comparativa directa es limitada porque los fine-tunes satíricos son proyectos de la comunidad sin benchmarks publicados. Frente a Qwen3.5-4B-Base, SatireLM-4B sacrifica factualidad y utilidad general a cambio de estilo cómico. Frente a Mistral 7B Instruct, ofrece la mitad de parámetros y licencia Apache 2.0, pero no está pensado para tareas productivas. Los fine-tunes cómicos de Llama 3.1 8B duplican el tamaño y arrastran la licencia comunitaria de Meta, más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- El modelo está diseñado para producir respuestas falsas, absurdas o incorrectas de forma deliberada; no debe usarse en producción para tareas factuales, atención al cliente real, soporte técnico ni decisiones automatizadas.
- Riesgo alto de alucinación por diseño: el formato pulido puede inducir a error a usuarios que confundan estructura con veracidad.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos instruct en inglés, puede heredar sesgos del base y del dataset SatireInstruct.
- Limitación de idioma: el ajuste se realizó en inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Longitud de contexto: no documentada; se desconoce si el ajuste preserva la ventana del base Qwen3.5-4B.
- Sin modo de razonamiento: el autor indica que no hay ejemplos de thinking instruct, por lo que el modelo no genera cadenas de pensamiento y responde directamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso comercial de un modelo satírico debe evaluarse por el riesgo reputacional y la posible confusión del usuario.
- El repositorio principal contiene GGUF; los pesos safetensors FP16 están en un repositorio separado (benni-ben/Sarire-FP16, con errata en el nombre), lo que puede complicar la trazabilidad.
- Proyecto de un solo autor sin revisión por pares ni benchmarks publicados; la calidad y estabilidad del ajuste no están validadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benni-ben/Satire
- Pesos FP16 (safetensors): https://huggingface.co/benni-ben/Sarire-FP16/tree/main
- Dataset de instrucciones satíricas: https://huggingface.co/datasets/benni-ben/SatireInstruct
- Dataset v2 (en desarrollo): https://huggingface.co/datasets/benni-ben/SatireInstruct-v2/tree/main
- Previsualización de conversaciones: https://huggingface.co/benni-ben/SatireLM-4B/blob/main/conversation_preview.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Unsloth Desktop: https://unsloth.ai/download/
