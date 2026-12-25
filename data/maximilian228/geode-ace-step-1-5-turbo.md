# Maximilian228/Geode-ACE-Step-1.5-turbo

## Resumen

Geode-ACE-Step-1.5-turbo es una conversión optimizada del modelo de generación musical ACE-Step 1.5 Turbo (desarrollado por ACE Studio y StepFun) para su ejecución en dispositivos Android mediante la aplicación Geode. El paquete redistribuye el DiT (Diffusion Transformer) turbo cuantizado a int8, junto con el resto de componentes en int8 y 16 bits, para que la generación de música por texto funcione íntegramente en el teléfono sin depender de la nube.

La relevancia de esta ficha radica en que demuestra que un modelo de difusión para audio de cierta complejidad puede ejecutarse en hardware móvil con aceleración NPU (Hexagon), GPU o CPU, logrando una canción de 30 segundos en aproximadamente 18 segundos en un Snapdragon 8 Elite (una medición con el paquete NPU completo). Además, la licencia MIT permite el uso comercial de las canciones generadas.

El tamaño del repositorio es de 14,1 GB, aunque los paquetes descargables individuales varían entre 1,71 GiB y 6,02 GiB según la variante (CPU/GPU, NPU o NPU completa). La arquitectura subyacente es un DiT con 8 pasos de muestreo sin guía (guidance-free) y desplazamiento temporal (shift) de 3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) turbo, con planner, encoders y decoder de sonido como componentes separados |
| Parámetros totales | No disponible (el paquete principal DiT turbo ocupa 1,71 GiB en disco, pero no se declara el número de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (r8 con escalas por bloque, re-cuantizado con GPTQ en la versión 2026-12-02), bf16 (componentes no muestreados), fp16 opcional (matrices en `dit_turbo_f16.bin`) |
| Idiomas soportados | No disponible en la model card; el modelo es de texto a audio y no se especifican idiomas de entrada |
| Licencia | MIT |
| Formato de pesos | `.bin` propietario de Geode (`dit_turbo.bin`, `dit_turbo_r8.bin`, `dit_turbo_f16.bin`), más `geode.json` / `geode.v2.json` como manifiesto |

## Arquitectura y entrenamiento

La arquitectura se basa en un Diffusion Transformer (DiT) que actúa como generador principal de audio. El paquete incluye además un planner, encoders de texto y un decoder de sonido, que en la aplicación Geode se empaquetan por separado (el paquete compartido `acestep-1.5/`). El muestreo turbo emplea 8 pasos sin guidance y un shift de 3, lo que reduce el coste computacional frente a la variante sft del modelo base. Las matrices por paso se han cuantizado a int8 con escalas por bloque (r8), y el resto de tensores (normas, tablas de modulación, embeddings temporales, convoluciones de parche) se mantienen en bf16.

No se especifican detalles del entrenamiento original (número de tokens, composición del dataset, si hubo RLHF/DPO) en la model card. La innovación técnica destacable es la re-cuantización GPTQ realizada el 2026-12-02 sobre `dit_turbo_r8.bin`, usando Hessianos obtenidos de las entradas del DiT a lo largo de los 8 pasos de muestreo en 26 canciones de ejemplo de ACE-Step. Con ello se redujo el error por paso (en `en_30`, pasos 0/4/7: de 7,0e-2 / 4,6e-2 / 9,4e-3 a 2,4e-2 / 3,3e-2 / 6,6e-3) y se mejoró la SNR de las canciones finales frente al DiT fp32 (de 19,6 a 27,1 dB en `en_30`, de 23,2 a 32,9 dB en `uk_30`, y de 32,0 a 34,9 dB en `inst_30`).

## Capacidades

- Generación de música a partir de descripciones de texto (text-to-audio), con el pipeline `text-to-audio`.
- Generación de canciones con letra y estilo: desde Geode 0.10.9, el modelo del chat puede escribir la letra y el estilo a partir de una idea, y el agente puede crear una canción cuando se le pide en una conversación.
- Ejecución en dispositivo (on-device) en Android: cada etapa (planner, encoders, DiT y decoder de sonido) puede ejecutarse en CPU, GPU o NPU, con selección automática ("Auto").
- Aceleración por NPU Hexagon en teléfonos Snapdragon compatibles con el motor nuevo de Geode (desde Geode 0.10.39), medido únicamente en un Snapdragon 8 Elite.
- Muestreo rápido con 8 pasos sin guidance (variante turbo), varias veces más rápido que la variante sft.
- Actualización incremental de los paquetes dentro de la app (desde Geode 0.10.13), incluyendo actualización in-place desde Geode 0.10.15 para no requerir espacio doble.
- Soporte de cuantización int8 re-cuantizada con GPTQ para reducir el error de muestreo.
- No se declaran capacidades de visión, audio de entrada ni tool calling en la información disponible.

## Casos de uso

- Generación de música en el propio teléfono sin conexión: el paquete completo se descarga en el móvil y la app Geode ejecuta todas las etapas localmente, lo que permite crear canciones en un Android sin enviar datos a la nube.
- Composición rápida de bandas sonoras o sintonías: con el DiT turbo de 8 pasos, una canción de 30 segundos tarda unos 18 segundos en un Snapdragon 8 Elite (paquete NPU completo, una medición), lo que hace viable generar varias propuestas en una sesión de trabajo.
- Aplicaciones de creación musical asistida por chat: desde Geode 0.10.9, el usuario describe una idea y el modelo del chat redacta la letra y el estilo, y el agente puede lanzar la generación de la canción cuando se le solicita.
- Prototipado de música comercial: la licencia MIT permite usar comercialmente las canciones generadas, por lo que es adecuado para pequeños estudios o creadores que necesiten pistas originales sin restricciones de licencia.
- Integración en flujos de creación de contenido para redes sociales o vídeo corto: canciones de 30 a 150 segundos generadas en el dispositivo (150 s en 150 s con turbo en el Snapdragon 8 Elite) encajan con piezas breves para vídeo.
- Investigación en modelos de difusión para audio en dispositivos móviles: el paquete y la documentación de la re-cuantización GPTQ sirven como referencia reproducible para estudiar cuantización int8 con escalas por bloque en DiT de audio.
- Demostración educativa de inferencia NPU móvil: el paquete `acestep-1.5-turbo-npu-whole/` reúne todo lo necesario para el NPU en una sola descarga, lo que simplifica talleres y pruebas de concepto sobre aceleración Hexagon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no se aportan cifras de MMLU, HumanEval, GSM8K ni métricas estándar de generación musical). Los únicos datos de rendimiento son mediciones internas de la model card:

| Medición | Valor |
|---|---|
| Canción de 30 s, Snapdragon 8 Elite, Auto (turbo) | ~50 s |
| Canción de 30 s, Snapdragon 8 Elite, Auto (sft) | ~78 s |
| Canción de 150 s, Snapdragon 8 Elite, Auto (turbo) | 150 s |
| Canción de 150 s, Snapdragon 8 Elite, Auto (sft) | 283 s |
| Canción de 30 s, paquete `acestep-1.5-turbo-npu-whole/` (Snapdragon 8 Elite) | 18 s (una ejecución) |
| SNR frente a DiT fp32 tras re-cuantización GPTQ | 27,1 dB (`en_30`), 32,9 dB (`uk_30`), 34,9 dB (`inst_30`) |
| Error por paso (re-cuantización GPTQ, `en_30`, pasos 0/4/7) | 2,4e-2 / 3,3e-2 / 6,6e-3 |

## Requisitos de hardware

- Ejecución on-device en Android: la app Geode está disponible en Google Play y en geode.tifu.xyz. El modelo ACE-Step 1.5 está en Geode 0.10.8 y versiones posteriores, dentro de la sección Music del hub de modelos.
- Espacio de almacenamiento: el paquete `acestep-1.5-turbo/` ocupa 1,71 GiB y requiere además el paquete compartido `acestep-1.5/` (planner, encoders y decoder de sonido). El extra opcional `dit_turbo_f16.bin` suma 2,62 GiB. El paquete `acestep-1.5-turbo-npu/` ocupa 1,96 GiB y el `acestep-1.5-turbo-npu-whole/` 6,02 GiB. El repositorio completo en Hugging Face ocupa 14,1 GB.
- Memoria: las mediciones se realizaron en un RedMagic 10 Pro con presupuesto de memoria de 7 GB.
- Aceleración: CPU (SDOT), GPU y NPU Hexagon (HMX). La ruta NPU requiere un teléfono Snapdragon compatible con el motor de Geode 0.10.39 o superior; las mediciones se hicieron únicamente en un Snapdragon 8 Elite.
- No se proporcionan requisitos de VRAM para GPU de escritorio, ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI. El formato de pesos es específico de Geode (`.bin` con manifiesto `geode.json` / `geode.v2.json`), por lo que no es directamente compatible con esos servidores.
- Latencia y throughput estimados: ver tabla de benchmarks (30 s de canción en ~18 s con el paquete NPU completo; ~50 s con turbo en Auto; 150 s de canción en 150 s con turbo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-ACE-Step-1.5-turbo (esta ficha) | No disponible (DiT turbo 1,71 GiB) | No disponible | 30 s de canción en ~18 s (NPU, Snapdragon 8 Elite) / ~50 s (Auto) | MIT | Hugging Face y app Geode (Android) |
| ACE-Step 1.5 (sft, original) | No disponible | No disponible | 30 s de canción en ~78 s (Snapdragon 8 Elite, Auto) | MIT | Hugging Face (`ACE-Step/Ace-Step1.5`) y GitHub |
| Geode-ACE-Step-1.5 (paquete compartido) | No disponible | No disponible | No disponible | MIT | Hugging Face (`Maximilian228/Geode-ACE-Step-1.5`) y app Geode |

No se dispone de datos de otros modelos comparables de generación musical en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card. Al ser un modelo de generación musical entrenado con datos no descritos, pueden aparecer sesgos de estilo o idioma no documentados.
- Riesgo de alucinación: no se documenta; en un modelo de texto a audio el riesgo se manifiesta como letras o estructuras musicales incoherentes con la petición, pero no hay mediciones al respecto.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto en la model card. Las mediciones de calidad cubren ejemplos `en_30`, `uk_30` e `inst_30`, pero no se garantiza el comportamiento en otros idiomas o condiciones.
- Restricciones de licencia: la licencia es MIT, por lo que las canciones generadas pueden usarse comercialmente. No se indican restricciones adicionales más allá del aviso NOTICE del repositorio.
- Dependencia del ecosistema Geode: los pesos están en formato propietario `.bin` con manifiesto `geode.json` / `geode.v2.json`; no son directamente utilizables con vLLM, llama.cpp, Ollama ni TGI.
- La ruta NPU solo está medida en un Snapdragon 8 Elite y requiere Geode 0.10.39 o superior; el rendimiento en otros teléfonos Snapdragon no está verificado.
- La cifra de 18 s para una canción de 30 s con el paquete NPU completo corresponde a una única ejecución, no a una media.
- La re-cuantización GPTQ del 2026-12-02 se recomienda aplicar desde Geode 0.10.13 y versiones posteriores; versiones anteriores usan la cuantización previa con peor SNR.
- El repositorio tiene un tamaño de 14,1 GB, lo que exige espacio considerable y gestión cuidadosa de las actualizaciones in-place en dispositivos con almacenamiento limitado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Maximilian228/Geode-ACE-Step-1.5-turbo
- Paquete compartido Geode-ACE-Step-1.5: https://huggingface.co/Maximilian228/Geode-ACE-Step-1.5
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Step/Ace-Step1.5
- Repositorio GitHub de ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Organización ACE-Step en Hugging Face: https://huggingface.co/ACE-Step
- App Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Sitio web de Geode: https://geode.tifu.xyz
- Referencia arXiv del modelo original: arXiv 2602.00744
