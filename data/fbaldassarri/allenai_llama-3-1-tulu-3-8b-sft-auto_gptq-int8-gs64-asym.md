# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs64-asym

## Resumen

Este repositorio contiene una cuantización INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, publicada por el usuario fbaldassarri. No se trata de un modelo nuevo, sino de un artefacto derivado: el modelo base es el checkpoint de ajuste supervisado (SFT) de la familia Tulu 3 de AI2, construido sobre Llama 3.1 8B de Meta. La cuantización se ha realizado con Intel AutoRound v0.16.1 en formato AutoGPTQ, con 8 bits, tamaño de grupo 64 y esquema asimétrico.

El objetivo del artefacto es facilitar la inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en Core Ultra) mediante OpenVINO. Es, por tanto, una pieza de despliegue más que un modelo con innovaciones de arquitectura o entrenamiento propias. El modelo base conserva la arquitectura transformer densa de Llama 3.1 8B, con licencia Llama 3.1 y orientación conversacional en inglés.

La relevancia es acotada: el modelo tiene un uso muy bajo (43 descargas, 0 likes) y la model card incluye telemetría de cuantización con valores de pérdida a cero que no permiten validar la calidad de la compresión. Debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (Llama 3.1), cuantizado a INT8 con AutoGPTQ |
| Parametros totales | 2.933.395.456 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8, group size 64, asimétrica (WoQ / GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (AutoGPTQ), compatible con transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B, un transformer decoder-only denso con atención causal estándar. Sobre él, AI2 aplicó un ajuste supervisado (SFT) para producir allenai/Llama-3.1-Tulu-3-8B-SFT, orientado a instrucciones y conversación. No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en este checkpoint concreto (el nombre indica SFT).

La innovación técnica de este repositorio es exclusivamente la cuantización. Se usó Intel AutoRound 0.16.1 con calibración en CPU, 128 muestras, 200 iteraciones de tuning SignSGD, longitud de secuencia 512 y batch de 4, partiendo de pesos en bfloat16. El proceso tardó 34.634 segundos (unas 9,6 horas). La telemetría de pérdida por bloque reportada aparece a 0.00000 en todos los bloques, con factores de mejora entre 1,27 y 1,89, lo que impide verificar la fidelidad real de la cuantización.

## Capacidades

- Generación de texto conversacional e instrucciones, usando la plantilla de chat del modelo (modelo de tipo instruct/chat).
- Razonamiento y respuesta a preguntas en inglés.
- Generación de código y matemáticas (capacidades heredadas del modelo base Llama 3.1 / Tulu 3 SFT; no verificadas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repo.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Despliegue en CPU Intel: el artefacto está pensado para inferencia con intel-extension-for-pytorch, lo que permite servir el modelo en servidores sin GPU dedicada.
- Inferencia en iGPU Intel Arc: útil en equipos con Core Ultra o gráficas Arc integradas para prototipos y demos locales.
- Ejecución en NPU Intel (AI Boost): despliegue vía OpenVINO en portátiles Core Ultra para asistentes locales de bajo consumo.
- Chatbot de asistencia en inglés: el modelo es conversacional y usa plantilla de chat, adecuado para prototipos de atención al cliente en inglés.
- Generación de texto y resúmenes en pipelines por lotes: al ser INT8, reduce el espacio en disco (repo de 11,5 GB) frente a bfloat16, lo que abarata el almacenamiento en despliegues masivos.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de AutoGPTQ INT8 gs64 asimétrico frente al modelo original en tareas de inglés.
- Base para fine-tuning ligero o experimentación: al ser compatible con transformers, puede integrarse en flujos de investigación que necesiten un checkpoint compacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetría de pérdida de reconstrucción por bloque durante la cuantización, con valores a cero que no constituyen una evaluación de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con pesos INT8 y ~2,93 mil millones de parámetros, el peso ronda los 3 GB, pero el repo ocupa 11,5 GB, por lo que el espacio real en disco y memoria puede ser mayor.
- GPU recomendadas: no disponibles en la informacion proporcionada; el artefacto está orientado a CPU Intel, iGPU Arc y NPU Intel, no a GPU NVIDIA.
- Cabe en GPU consumer: no confirmado; el foco del artefacto es hardware Intel.
- Opciones de despliegue: transformers con AutoGPTQ, intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), text-generation-inference según etiquetas del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs64-asym | 2.933.395.456 (safetensors del repo) | no disponible | INT8 gs64 asim | llama3.1 | Hugging Face |
| allenai/Llama-3.1-Tulu-3-8B-SFT | no disponible en la informacion | no disponible | bfloat16 (original) | llama3.1 | Hugging Face |
| Llama-3.1-8B-Instruct (Meta) | ~8B | 128K (según Llama 3.1) | múltiples | llama3.1 | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible; solo se puede comparar el formato de pesos y la licencia.

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma es `en`; no hay soporte multilingüe confirmado.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta cuantización.
- Calidad de cuantización no verificada: la telemetría de pérdida aparece a 0.00000, lo que impide confirmar que la compresión INT8 preserve el comportamiento del modelo original.
- Licencia Llama 3.1: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de producción.
- Artefacto de terceros: publicado por un usuario individual (fbaldassarri), no por AI2 ni Meta; sin garantías de mantenimiento.
- Uso muy bajo: 43 descargas y 0 likes, lo que reduce la evidencia comunitaria sobre su funcionamiento.
- Orientado a hardware Intel: el rendimiento en GPU NVIDIA/AMD no está documentado.
- Contexto no confirmado: no se especifica la longitud de contexto efectiva en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
