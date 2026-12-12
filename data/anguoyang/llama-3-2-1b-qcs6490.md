# anguoyang/llama-3.2-1b-qcs6490

## Resumen

`anguoyang/llama-3.2-1b-qcs6490` no es un modelo de pesos nuevos, sino una ficha de medición reproducible: publica los resultados de ejecutar Llama 3.2 1B Instruct sobre el SoC Qualcomm QCS6490 (kit Dragonwing RB3 Gen 2 Vision Kit) mediante el stack Genie/QNN de Qualcomm AI Hub. El autor lo presenta como la primera medición pública de un modelo de la familia Llama en ese chip y la segunda de su serie tras la entrada de Qwen3-0.6B del 14 de noviembre de 2026. El repositorio no distribuye pesos ni artefactos compilados: solo método, condiciones, tiempos por grafo e identificadores de trabajos de AI Hub Workbench.

El interés es práctico para quien despliega LLMs en hardware edge de Qualcomm: ofrece cifras de prefill y decodificación sobre silicio real, con una configuración concreta (checkpoint `DEFAULT_W4A16`, contexto 512, prompt chunk 128) y documenta los tres obstáculos del proceso de exportación oficial (precisión por defecto w4 en lugar de w4a16, restricción de `torch < 2.11` y repo gated de Meta). El modelo subyacente es Llama 3.2 1B Instruct de Meta, un transformer denso de 1.240 millones de parámetros con contexto nativo de 128K, aquí recortado a 512 tokens para la medición.

La relevancia actual es doble: por un lado, aporta un punto de referencia empírico para planificar latencias en dispositivos QCS6490; por otro, su metodología (tiempos por grafo sumados, no una ejecución end-to-end de Genie) marca un límite claro sobre qué se puede extrapolar de estas cifras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, decoder-only), compilado a 3 grafos ONNX y empaquetado en contexto binario QNN |
| Parámetros totales | 1.240 millones (modelo base Llama 3.2 1B Instruct) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens en la configuración medida (el modelo base soporta 128K) |
| Tipos de cuantización | w4a16 (checkpoint `DEFAULT_W4A16`, codificaciones AIMET oficiales, asset v6) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | no se distribuyen pesos; el artefacto de despliegue es un contexto binario QNN generado localmente a partir de ONNX |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 1B Instruct, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, entrenado por Meta con datos propietarios no detallados en esta ficha, seguido de ajuste por instrucciones y alineación. Esta entrada no aporta información sobre el corpus de entrenamiento, el número de tokens ni las etapas de RLHF/DPO; esos datos corresponden a la model card oficial de Meta, no a este repositorio.

La contribución técnica de esta ficha es el pipeline de despliegue: exportación del modelo en FP a tres partes ONNX (embedding, capas 0–7 y capas 8–15 más `lm_head`), cuantización con codificaciones AIMET w4a16, compilación de los seis grafos con la API manual de AI Hub Workbench (opciones oficiales sin `--output_names`, formas de entrada fijadas desde los grafos ONNX) y enlace en un único contexto binario QNN consumido por Genie. La ficha documenta además que la ruta oficial de `qai-hub-models` para Llama no incluye zip pre-cuantizado y que el entorno debe fijarse a torch 2.10.0, transformers 4.45.0 y onnx 1.18.0. Los pesos FP se obtuvieron del espejo `unsloth` tras verificar identidad bit a bit con el hash LFS oficial (`sha256 1ff795ff6a07e6a68085d206fb84417da2f083f68391c2843cd2b8ac6df8538f`).

## Capacidades

- Generación de texto conversacional e instrucciones en el modelo base Llama 3.2 1B Instruct.
- Razonamiento básico y respuesta a preguntas de dominio general, limitado por el tamaño de 1.240 millones de parámetros.
- Generación de código sencillo y tareas de resumen o reescritura, con calidad propia de un modelo de 1B.
- Ejecución local en el SoC QCS6490 mediante Genie, sin dependencia de red.
- Capacidades multilingües: no detalladas en la información disponible para esta entrada.
- Soporte de tool calling y agentes: no documentado en esta ficha; depende del modelo base y del runtime Genie, no se confirma aquí.
- No se documentan modo thinking, visión ni audio en esta entrada.

## Casos de uso

- Asistentes de voz o texto en dispositivos empotrados: el modelo corre íntegramente en el QCS6490 con 16,4 tok/s de decodificación, suficiente para respuestas cortas en interfaces conversacionales de baja latencia (TTFT de 125 ms).
- Clasificación y extracción de entidades en el borde: con contexto de 512 tokens y prefill de 1024 tok/s, procesar lotes de fragmentos cortos (notas, tickets, mensajes) en el propio dispositivo sin enviar datos a la nube.
- Autocompletado y sugerencias en aplicaciones de campo: escenarios con conectividad intermitente donde el procesamiento local evita la dependencia de red y reduce el coste por consulta.
- Enrutamiento y resumen de registros de sensores o telemetría: el modelo puede condensar ventanas de 512 tokens generadas por el propio dispositivo antes de transmitirlas.
- Prototipado de pipelines Genie/QNN: la ficha sirve como referencia de rendimiento y como receta de exportación para equipos que preparen sus propios modelos en QCS6490.
- Evaluación comparativa de hardware edge: las cifras por grafo permiten estimar el coste de escalar a modelos mayores o de ajustar la longitud de contexto en la misma plataforma.
- Docencia e investigación en despliegue edge: el registro de trabajos y los tiempos por grafo hacen reproducible el experimento sin necesidad de acceder a los pesos compilados.

## Benchmarks y rendimiento

| Ruta | Prefill (tok/s) | Decode (tok/s) | TTFT (ms) |
|---|---|---|---|
| Genie (contexto binario QNN, w4a16) | 1024 | 16,4 | 125 |

Tiempos por grafo (contexto 512, prompt chunk 128, token chunk 1), suma de las 3 partes:

| Grafo | Prompt (ar128) | Token (ar1) |
|---|---|---|
| Parte 1 de 3 — embedding | 384 µs | 155 µs |
| Parte 2 de 3 — capas 0–7 | 46.614 µs | 20.679 µs |
| Parte 3 de 3 — capas 8–15 + lm_head | 78.022 µs | 40.229 µs |

Condiciones: checkpoint `DEFAULT_W4A16`, contexto 512, dispositivo Dragonwing RB3 Gen 2 Vision Kit (QCS6490). Nota metodológica del autor: las cifras de tok/s se derivan de trabajos de perfilado por grafo de AI Hub (`estimated_inference_time`), no de una ejecución end-to-end de Genie. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo de referencia: Qualcomm QCS6490, kit Dragonwing RB3 Gen 2 Vision Kit.
- VRAM/RAM estimada: no disponible en la información proporcionada; el modelo se ejecuta en el SoC con cuantización w4a16 y contexto de 512 tokens.
- GPU recomendadas: no aplica; el despliegue es en NPU/CPU del SoC vía QNN, no en GPU de escritorio.
- ¿Cabe en GPU de consumo? No es el objetivo de esta ficha; no se aportan datos para RTX 4090 u otras GPU.
- Opciones de despliegue: Genie con contexto binario QNN, compilado mediante Qualcomm AI Hub Workbench (API manual). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta entrada.
- Latencia y throughput medidos: TTFT 125 ms; prefill 1024 tok/s; decodificación 16,4 tok/s en las condiciones indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto medido | Prefill (tok/s) | Decode (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama 3.2 1B Instruct en QCS6490 (esta ficha) | 1,24B | 512 | 1024 | 16,4 | Llama 3 Community | Medición pública; sin pesos |
| Qwen3-0.6B en QCS6490 (serie del mismo autor) | 0,6B | no disponible | no disponible | no disponible | no disponible | Medición pública (2026-11-14) |
| Llama 3.2 1B Instruct (modelo base, sin perfilado edge) | 1,24B | 128K | no aplica | no aplica | Llama 3 Community | Pesos en Hugging Face |

La comparación con Qwen3-0.6B se limita a la existencia de la entrada previa de la serie; esta ficha no reproduce sus cifras. Para alternativas de la misma categoría en otras plataformas edge no hay datos en la información proporcionada.

## Limitaciones y advertencias

- No se distribuyen pesos ni artefactos compilados: el repositorio solo contiene mediciones, método e identificadores de trabajos. No es directamente desplegable.
- Las cifras de tok/s son estimaciones derivadas de perfilados por grafo (`estimated_inference_time`), no de una ejecución Genie end-to-end; pueden diferir del rendimiento real en producción.
- El contexto medido es de 512 tokens, muy inferior a los 128K del modelo base; no hay datos sobre el comportamiento con ventanas mayores en este SoC.
- La cuantización w4a16 introduce degradación de calidad respecto al modelo FP; no se aportan evaluaciones de calidad en esta ficha.
- Riesgo de alucinación y sesgos: propios de Llama 3.2 1B Instruct; no se documentan análisis específicos en esta entrada.
- Restricciones de licencia: Llama 3 Community License, con condiciones de uso comercial y de atribución que deben revisarse en el repositorio oficial de Meta.
- El pipeline de exportación requiere versiones fijas (torch 2.10.0, transformers 4.45.0, onnx 1.18.0) y presenta trampas documentadas (precisión por defecto w4, repo gated); replicarlo exige atención a esos detalles.
- El autor ofrece servicios de evaluación e integración a través de un enlace comercial; conviene separar esa oferta del contenido técnico de la ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/llama-3.2-1b-qcs6490
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Leaderboard qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación (autor): https://forwarddeployedge.com/solutions/evaluation/
- Qualcomm AI Hub Workbench: no disponible en la información proporcionada
- Paper o blog técnico del autor: no disponible en la información proporcionada
