# mradermacher/Cydonia-24B-v4.3-uncensored-GGUF

## Resumen

Cydonia-24B-v4.3-uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Cydonia-24B-v4.3-uncensored, un modelo de lenguaje conversacional de 23.572.403.200 parámetros (aproximadamente 23,6 mil millones) distribuido por spellbreak y cuantizado por mradermacher. El modelo base se construye sobre la arquitectura Mistral, según las etiquetas del repositorio, y está orientado a conversación sin censura ("uncensored").

El repositorio ofrece 11 cuantizaciones estáticas que abarcan desde 9,0 GB (Q2_K) hasta 25,2 GB (Q8_0), lo que permite desplegar un modelo de este tamaño en estaciones de trabajo con GPU de consumo de gama alta y en servidores con VRAM moderada. La cuantización facilita la ejecución local con llama.cpp, Ollama y motores compatibles con GGUF, además de soporte declarado para vLLM mediante la etiqueta correspondiente.

La relevancia actual reside en el tamaño: con cerca de 24B parámetros, compite en el segmento intermedio-alto, donde las cuantizaciones de 4 bits (13,6-14,4 GB) caben en una única GPU de 24 GB y mantienen una calidad HP razonable para tareas conversacionales. Este repositorio concreto (3.968 descargas, 0 likes, creado el 27 de diciembre de 2026) solo contiene los pesos cuantizados; no incluye model card detallada del modelo base ni datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral (según etiquetas del repositorio; detalles completos no disponibles) |
| Parámetros totales | 23.572.403.200 |
| Parámetros activos | No aplica (no es MoE según los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (según metadatos: en); otros no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas desde formato Hugging Face) |

## Arquitectura y entrenamiento

El repositorio indica que el modelo base es spellbreak/Cydonia-24B-v4.3-uncensored y lo etiqueta como Mistral, lo que sugiere una arquitectura transformer basada en la familia Mistral con 23.572.403.200 parámetros. No se dispone de información detallada sobre dimensión oculta, número de capas, cabezas de atención, uso de atención linear o mecanismos de decodificación especulativa.

Tampoco se publican en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La etiqueta "uncensored" indica que el modelo ha sido ajustado para reducir rechazos y filtros de contenido, pero no se explicitan los procedimientos concretos. La cuantización fue realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1` a partir de la conversión HF, e incluye cuantizaciones imatrix/weighted disponibles en un repositorio separado.

## Capacidades

- Generación de texto conversacional en inglés (idioma declarado en los metadatos).
- Orientación explícita a conversación sin censura: el ajuste del modelo base está diseñado para reducir los rechazos en dominios previamente filtrados.
- Compatibilidad declarada con vLLM (etiqueta del repo) y con el ecosistema GGUF (llama.cpp, Ollama).
- Posible soporte de conversaciones multi-turno, aunque no se documentan la longitud de contexto ni las plantillas de chat en la información disponible.
- No se ha documentado en la info disponible soporte de tool calling, function calling, agentes, visión, audio, matemáticas avanzadas o modo de razonamiento ("etiquetas think").

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como referencia "uncensored" para estudiar cómo cambian las respuestas cuando se eliminan filtros de contenido, comparándolo con modelos alineados de tamaño similar.
- Análisis de contenido sensible en entornos controlados: la ausencia de rechazos permite procesar textos sobre temas delicados (seguridad, medicina, derecho) en pipelines de investigación sin bloquear el flujo por filtros de moderación.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (13,6 GB) y Q4_K_M (14,4 GB) caben en GPU de 24 GB (por ejemplo RTX 4090) y permiten ejecutar un modelo de 23,6B parámetros sin servidores externos, útil para prototipado offline.
- Generación de texto creativo sin restricciones: escritura de ficción, guiones y diálogos con temas adultos o poco convencionales que los modelos alineados suelen rechazar.
- Evaluación de calidad de cuantizaciones: la disponibilidad de 11 niveles (de Q2_K a Q8_0) permite medir la pérdida de perplejidad entre cuantizaciones en una misma arquitectura y elegir el compromiso tamaño/calidad.
- Fine-tuning y adaptación (LoRA) sobre la versión base GGUF o HF: el tamaño de 24B es manejable para ajustes con técnicas de bajo rango, orientados a dominios específicos sin la moderación del modelo de serie.
- Servidor de inferencia con vLLM en GPU profesional: la etiqueta vLLM sugiere compatibilidad para despliegues de mayor throughput en A100/H100, aunque no se han publicado métricas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo GGUF, más overhead de contexto):
  - Q2_K: ~9,0 GB de pesos (aprox. 10-11 GB con contexto).
  - Q4_K_S: ~13,6 GB (aprox. 15-16 GB con contexto); Q4_K_M: ~14,4 GB.
  - Q5_K_M: ~16,9 GB; Q6_K: ~19,4 GB.
  - Q8_0: ~25,2 GB (no cabe en GPU de 24 GB sin offload).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S/Q4_K_M/IQ4_XS; RTX 3090 (24 GB) igualmente; A100 40 GB o H100 para Q6_K/Q8_0 y contextos largos; GPUs de 16 GB pueden ejecutar Q3_K_M/Q3_K_L con contexto reducido.
- Caba en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con cuantizaciones de 4 bits; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) con cuantizaciones de 3 bits o Q4 con offload parcial a CPU.
- Opciones de despliegue: llama.cpp (todas las cuantizaciones GGUF), Ollama (importando el GGUF), vLLM (etiqueta declarada), servidores compatibles OpenAI (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cydonia-24B-v4.3-uncensored-GGUF | 23,57 B | No disponible | Apache 2.0 | GGUF (11 cuantizaciones) | Cuantizado por mradermacher |
| Mistral Small 24B (referencia de la familia) | ~24 B | 32K (no verificado en esta ficha) | Apache 2.0 | HF/GGUF | Modelo base de la estética Mistral; datos no consultados |
| Cydonia-24B-v4.3-uncensored (original) | 23,57 B | No disponible | Apache 2.0 | Safetensors HF | Versión sin cuantizar que este repo deriva |

Nota: los datos de los modelos alternativos no provienen de la información suministrada y no deben considerarse verificados; se incluyen únicamente para situar la categoría. No se dispone de benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos: no hay documentación sobre sesgos, pero los modelos "uncensored" suelen presentar mayor probabilidad de generar contenido sesgado, ofensivo o inseguro al no aplicar filtros de rechazo.
- Alucinación: no se han publicado evaluaciones de fiabilidad factual; al ser un ajuste "uncensored", puede ser más propenso a afirmar información incorrecta sin matices.
- Contexto e idioma: no se documenta la ventana de contexto; el único idioma declarado es inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base no incluye condición de uso responsable documentada.
- Producción: la model card no aporta plantilla de chat, parámetros de muestreo recomendados ni validación de seguridad; el uso en producción requiere evaluación propia.
- El repositorio solo contiene GGUF; el comportamiento exacto dependerá de la cuantización elegida (Q2/Q3 pierden calidad).
- Sin datos de benchmarks, no es posible comparar objetivamente su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cydonia-24B-v4.3-uncensored-GGUF
- Modelo base: https://huggingface.co/spellbreak/Cydonia-24B-v4.3-uncensored
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Cydonia-24B-v4.3-uncensored-i1-GGUF
- Página de descarga de cuantizaciones: https://hf.tst.eu/model#Cydonia-24B-v4.3-uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
