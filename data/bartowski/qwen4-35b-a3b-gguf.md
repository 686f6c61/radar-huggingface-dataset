# bartowski/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y visión (vision-language) desarrollado por Qwen (Alibaba) sobre la arquitectura Qwen4, una combinación híbrida de atención lineal y atención dispersa (sparse attention) con un backbone de lenguaje basado en mezcla de expertos (MoE). El repositorio reseñado aquí no contiene los pesos originales, sino las cuantizaciones GGUF producidas por bartowski para su uso con llama.cpp, lo que permite ejecutar el modelo en hardware de consumo y en entornos de despliegue ligero.

El modelo está pensado para chat general, comprensión de imágenes y trabajo agéntico de largo horizonte, con razonamiento paso a paso opcional. Su interés práctico reside en que combina un backbone MoE relativamente eficiente (35B parámetros activos sobre un total de 57B según la model card) con soporte de decodificación especulativa mediante MTP (multi-token prediction), lo que reduce la latencia en inferencia.

Este repositorio concreto es relevante para quien necesite desplegar el modelo en local: ofrece un abanico amplio de cuantizaciones (desde bf16 hasta IQ1_M) con métricas de perplejidad y KLD publicadas por el cuantizador, lo que permite elegir el compromiso tamaño/calidad con datos objetivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención lineal y dispersa con backbone MoE (arquitectura Qwen4) |
| Parámetros totales | 56.376.690.560 (dato real de safetensors); la model card indica 57B en el checkpoint fuente |
| Parámetros activos | 35B (según el nombre del modelo; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, IQ4_NL, IQ4_XS, Q4_0, IQ3_M, Q3_K_L, Q3_K_M, IQ3_XS, Q3_K_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card describe Qwen4-35B-A3B como un modelo vision-language construido sobre la arquitectura Qwen4, que combina atención lineal con atención dispersa y un backbone de lenguaje de mezcla de expertos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifica el mecanismo exacto de atención lineal ni la configuración del enrutador MoE (número de expertos, top-k).

La innovación técnica destacable documentada es el soporte de decodificación especulativa mediante MTP (multi-token prediction), que la model card referencia explícitamente. Las cuantizaciones se generaron con llama.cpp release b12969 y emplean matrices de importancia (imatrix), lo que mejora la calidad de las cuantizaciones de baja precisión. El cuantizador publica perplejidad y KLD medio para cada variante, lo que permite evaluar la degradación de forma cuantitativa.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Comprensión de imágenes: la model card lo describe como vision-language chat model, aunque la línea de "Input support" del propio README indica solo texto, lo que supone una contradicción no resuelta en la información disponible.
- Razonamiento paso a paso opcional (optional step-by-step reasoning); si la model card menciona etiquetas de razonamiento, se refiere a etiquetas think.
- Trabajo agéntico de largo horizonte (long-horizon agentic work) según la descripción del autor.
- Decodificación especulativa con MTP para acelerar la inferencia.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp u Ollama usando la cuantización Q4_K_M (37,31 GB), permite mantener conversaciones multi-turno en hardware de consumo de gama alta sin depender de API externa.
- Análisis de documentos con imágenes: si se confirma la capacidad de visión, el modelo podría extraer información de capturas, diagramas o documentos escaneados en un pipeline local; conviene verificar esta capacidad contra el modelo base antes de producción.
- Automatización agéntica de tareas: su orientación a long-horizon agentic work lo hace candidato para flujos de varios pasos con razonamiento intermedio, ejecutados sobre infraestructura propia.
- Prototipado e investigación: las 25 variantes de cuantización con PPL y KLD publicadas permiten estudiar el impacto de la precisión en la calidad de salida sin reentrenar.
- Despliegue en estaciones de trabajo con una sola GPU: las variantes IQ4_XS (32,23 GB) y Q4_K_S (35,79 GB) caben en GPUs de 48 GB y, con offloading parcial, en GPUs de 24 GB.
- Evaluación comparativa de cuantizaciones: útil para equipos que necesitan elegir el punto óptimo tamaño/calidad; la tabla del repositorio ofrece bpw, PPL, KLD y porcentaje de mismo top-p por variante.
- Servicio de inferencia autoalojado: integrable en servidores compatibles con endpoints (etiqueta endpoints_compatible) para ofrecer generación de texto sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio sí incluye métricas de calidad de cuantización medidas por el cuantizador:

| Cuantización | Tamaño | bpw | PPL | KLD medio | Mismo top-p |
|---|---|---|---|---|---|
| bf16 | 112,81 GB | 16,01 | - | - | - |
| Q8_0 | 60,00 GB | 8,51 | 7,54 | 0,0287 | 93,2% |
| Q6_K | 53,34 GB | 7,57 | 7,53 | 0,0310 | 93,0% |
| Q5_K_M | 43,15 GB | 6,12 | 7,53 | 0,0381 | 92,3% |
| Q4_K_M | 37,31 GB | 5,29 | 7,52 | 0,0586 | 90,4% |
| IQ4_XS | 32,23 GB | 4,57 | 7,58 | 0,0661 | 89,8% |
| Q3_K_M | 29,72 GB | 4,22 | 7,68 | 0,1291 | 85,9% |
| Q2_K | 26,32 GB | 3,74 | 7,97 | 0,2840 | 79,3% |

## Requisitos de hardware

- VRAM estimada: entre 23,59 GB (IQ2_XS) y 112,81 GB (bf16), según la cuantización elegida.
- GPU recomendadas: A100 80 GB o H100 para bf16 y Q8_0; A6000/L40S (48 GB) para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) solo con cuantizaciones de 2-3 bits o con offloading parcial a RAM/CPU.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090/3090 con IQ2_XS, IQ2_S, IQ2_M, Q2_K o IQ3_XXS; para Q4_K_M se requiere offloading parcial o una GPU de 48 GB.
- Opciones de despliegue: llama.cpp (release b12969 o superior), Ollama, y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo API.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP debería reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables (mismo tamaño o misma tarea) que permitan una comparación rigurosa de parámetros, contexto, benchmarks, licencia y disponibilidad. Como referencia estructural, el propio modelo base Qwen/Qwen4-35B-A3B sería el punto de partida natural para comparar calidad frente a estas cuantizaciones.

## Limitaciones y advertencias

- Contradicción sobre modalidad de entrada: la descripción lo presenta como vision-language, pero la línea "Input support: text" del README indica solo texto; conviene verificar contra el modelo base antes de asumir visión.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se publican evaluaciones de factualidad.
- Idiomas soportados: no disponible, por lo que no puede confirmarse un rendimiento adecuado en castellano.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución; las cuantizaciones heredan la licencia del modelo base.
- Las cuantizaciones por debajo de Q3 muestran degradación notable (KLD de 0,28 en Q2_K frente a 0,0586 en Q4_K_M); no se recomienda Q3_K_S (marcada como not recommended por el autor).
- No hay datos de benchmarks del modelo base en esta información, lo que impide validar afirmaciones de rendimiento.
- El repositorio ocupa 965 GB por incluir todas las variantes; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
