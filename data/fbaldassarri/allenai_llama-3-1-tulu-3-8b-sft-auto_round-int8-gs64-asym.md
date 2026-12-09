# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada a INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, publicada por el usuario fbaldassarri. No se trata de un modelo original, sino de un artefacto de cuantización de solo pesos (weights-only quantization, WoQ) generado con Intel AutoRound v0.16.1, que aplica el algoritmo SignRound para ajustar los pesos a 8 bits con tamaño de grupo 64 y cuantización asimétrica. El modelo base es Tulu 3 SFT, la variante afinada con supervisión del proyecto Tulu de AI2 sobre la arquitectura Llama 3.1 de 8B.

El interés de esta publicación es práctico: permite ejecutar un modelo de 8B parámetros en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU Intel (AI Boost en Core Ultra) mediante OpenVINO, reduciendo el peso del repositorio a 11,5 GB frente a los aproximadamente 16 GB en bfloat16 del modelo original. La cuantización se calibró con 128 muestras, 200 iteraciones y secuencia de 512 tokens sobre CPU, en un proceso que duró unas 9,4 horas.

Es relevante para quienes despliegan modelos conversacionales en hardware Intel sin GPU dedicada, o para quienes necesitan una variante INT8 reproducible de Tulu 3. Cabe señalar que el repositorio tiene un uso muy bajo (40 descargas, 0 likes) y que la model card incluye telemetría de pérdida por bloque con valores a cero, lo que limita su utilidad como garantía de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado WoQ INT8 |
| Parametros totales | 2.932.150.272 (según safetensors del repo cuantizado); el modelo base Tulu 3 8B tiene 8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8, group size 64, asimétrica (SignRound / AutoRound) |
| Idiomas soportados | en |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es Llama-3.1-Tulu-3-8B-SFT, un transformer decoder-only de la familia Llama 3.1 con 8B parámetros, afinado por AI2 con supervisión (SFT) dentro del proyecto Tulu 3. La model card de esta publicación no detalla la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO en el modelo base; esa información corresponde a la ficha original de allenai, no incluida aquí.

La innovación de esta publicación es exclusivamente la cuantización. Se aplicó Intel AutoRound 0.16.1 con el algoritmo SignRound, cargando el modelo en torch.bfloat16 sobre CPU, con 128 muestras de calibración, 200 iteraciones de ajuste, longitud de secuencia 512 y batch size 4. El proceso se ejecutó con transformers 4.55.3 y torch 2.15.0+cpu, y tardó 33.883 segundos (unas 9,4 horas). La telemetría por bloque reporta un factor de mejora medio de 1,33 y mediano de 1,27, con el peor bloque en el índice 31 y una mejora de 1,40; los valores absolutos de pérdida aparecen a cero en la información disponible, por lo que no permiten evaluar la degradación real introducida.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat integrada (modelo instruct/chat, no base).
- Razonamiento y respuesta a instrucciones, heredado del ajuste SFT de Tulu 3.
- Generación de código y tareas de matemáticas, según las capacidades del modelo base Tulu 3 SFT (no verificadas en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüe: limitado a inglés según la etiqueta de idioma del repositorio.
- Sin visión ni audio: pipeline text-generation únicamente.
- Ejecución en CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU Intel Core Ultra (OpenVINO), según indica el autor.

## Casos de uso

- Asistente conversacional en equipos sin GPU dedicada: la variante INT8 está pensada para inferencia en CPU Intel y NPU, de modo que un portátil con Core Ultra puede ejecutar un modelo de 8B con un peso de repositorio de 11,5 GB.
- Despliegue en edge con iGPU Arc: mediante intel-extension-for-pytorch se puede servir el modelo en estaciones de trabajo con gráficos integrados Intel, útil para prototipos y demos internas.
- Evaluación de cuantización AutoRound: sirve como referencia reproducible para comparar la calidad de INT8 gs64 asimétrico frente al modelo en bfloat16 en tareas de generación conversacional.
- Generación de texto asistida en inglés: redacción, resumen y reescritura de documentos en inglés dentro de aplicaciones de escritorio, aprovechando la plantilla de chat del modelo.
- Base para pipelines de investigación sobre Tulu 3: permite experimentar con la variante SFT de Tulu 3 en hardware modesto antes de escalar a versiones completas.
- Servicio de texto en entornos con restricciones de memoria: el formato INT8 reduce la huella frente a bfloat16, lo que facilita el despliegue en contenedores con límites de RAM ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetría interna de pérdida de reconstrucción por bloque durante la cuantización, con valores absolutos a cero y factores de mejora relativos, que no constituyen una evaluación de calidad downstream.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 11,5 GB en INT8; la inferencia requiere al menos esa cantidad de memoria más el overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 16 GB de RAM o VRAM.
- GPU recomendadas: no hay requisitos específicos publicados; el autor orienta el artefacto a CPU Intel, iGPU Arc y NPU Intel Core Ultra, no a GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no confirmado; el formato auto_round está pensado para el stack de Intel, aunque los pesos safetensors podrían cargarse con transformers en otros dispositivos sin garantía de soporte óptimo.
- Opciones de despliegue: transformers (device_map="auto"), intel-extension-for-pytorch para CPU e iGPU Arc, OpenVINO para NPU Intel; el tag text-generation-inference aparece en el repositorio, pero no se documenta su uso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs64-asym | 2.932.150.272 (repo cuantizado); base 8B | no disponible | INT8 gs64 asimétrica | llama3.1 | Hugging Face, 40 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT (modelo base) | 8B | no disponible en esta ficha | bfloat16 | llama3.1 | Hugging Face, modelo original de AI2 |
| Otras cuantizaciones INT8 de Llama 3.1 8B (GPTQ, AWQ) | 8B | 128K en el modelo base | INT8 4-bit/8-bit según variante | llama3.1 | Amplia disponibilidad en Hugging Face |

La comparativa con GPTQ y AWQ es cualitativa: no se dispone de datos de rendimiento de esta variante frente a ellas en la información proporcionada. La diferencia principal es el ecosistema objetivo (Intel CPU/iGPU/NPU) y el algoritmo SignRound de AutoRound.

## Limitaciones y advertencias

- Artefacto de cuantización, no modelo original: la calidad depende del proceso AutoRound y de la calibración con solo 128 muestras, lo que puede degradar tareas específicas no representadas en el conjunto de calibración.
- Telemetría de calidad incompleta: los valores de pérdida por bloque aparecen a cero en la model card, lo que impide verificar la fidelidad de la cuantización.
- Idiomas: solo inglés según la etiqueta del repositorio; no se garantiza un rendimiento aceptable en castellano.
- Licencia llama3.1: el uso comercial está sujeto a la Llama 3.1 Community License, con restricciones de escala (cláusula de 700 millones de usuarios mensuales) y obligaciones de atribución; revisar el texto completo antes de producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 8B; no hay evaluación publicada que lo cuantifique en esta variante.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base Tulu 3 SFT.
- Soporte limitado: repositorio con 40 descargas y 0 likes, sin mantenimiento conocido ni issues documentados; el autor no ofrece garantías.
- Compatibilidad: el formato auto_round está optimizado para el stack Intel; el uso en GPU NVIDIA o AMD no está validado.
- Contexto: no se confirma en esta ficha la longitud de contexto efectiva tras la cuantización, aunque el modelo base Llama 3.1 soporta 128K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de cuantización citado por el autor: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
