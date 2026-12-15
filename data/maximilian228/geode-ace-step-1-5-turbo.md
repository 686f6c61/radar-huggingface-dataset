# Maximilian228/Geode-ACE-Step-1.5-turbo

## Resumen

Geode-ACE-Step-1.5-turbo es un paquete de pesos derivado de ACE-Step 1.5 turbo (desarrollado por ACE Studio y StepFun) y adaptado por Maximilian228 para Geode, una aplicación Android que ejecuta modelos de generación musical directamente en el dispositivo. No es un modelo nuevo: los pesos son los del checkpoint original de ACE-Step 1.5 turbo, reorganizados y cuantizados para el motor de inferencia de Geode.

El paquete contiene la variante turbo del DiT (Diffusion Transformer) de ACE-Step 1.5, configurada para 8 pasos de muestreo sin guidance, lo que reduce el tiempo de generación frente a la variante sft. El repositorio ocupa 6,1 GB e incluye pesos en bf16 y en int8 con escalas por bloque, además de un manifiesto JSON con tamaños, hashes SHA-256 y la configuración del sampler.

Su relevancia radica en que permite generar canciones completas en un teléfono Android moderno (por ejemplo, 30 segundos de audio en unos 50 s en un Snapdragon 8 Elite) con licencia MIT, lo que habilita el uso comercial de las canciones generadas. Requiere el paquete compartido `acestep-1.5/` (planner, encoders y decoder de audio) publicado en otro repositorio del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de ACE-Step 1.5, variante turbo; requiere planner, encoders y decoder de audio del paquete `acestep-1.5/` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (normas, modulaciones, embeddings temporales, convoluciones de patch), int8 con escalas por bloque (matrices por paso, `dit_turbo_r8.bin`), bf16 opcional para el modo "most exact diffusion (fp16)" (`dit_turbo_f16.bin`) |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo es text-to-audio) |
| Licencia | MIT |
| Formato de pesos | `.bin` propietario del motor de Geode (`dit_turbo.bin`, `dit_turbo_r8.bin`, `dit_turbo_f16.bin`) y manifiesto `geode.json` / `geode.v2.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de ACE-Step 1.5: un Diffusion Transformer (DiT) que opera como etapa de difusión dentro de un pipeline text-to-audio que incluye un planner, encoders de condicionamiento y un decoder de audio. La variante turbo está ajustada para 8 pasos de muestreo con shift 3 y sin guidance, lo que la hace varias veces más rápida que la variante sft según la model card.

Los pesos corresponden al checkpoint original de ACE-Step 1.5 turbo; el autor no ha reentrenado el modelo, sino que ha reorganizado los tensores para el motor de Geode y ha cuantizado las matrices por paso a int8 con escalas por bloque. El 2 de diciembre de 2026 se aplicó una recuantización con GPTQ usando Hessianas calculadas a partir de las entradas del DiT en los 8 pasos de muestreo sobre 26 canciones de ejemplo de ACE-Step. Según la model card, esta recuantización redujo el error por paso frente al DiT en fp32 (por ejemplo, de 7,0e-2 a 2,4e-2 en el paso 0 para `en_30`) y elevó la SNR de las canciones terminadas de 19,6 a 27,1 dB (`en_30`), de 23,2 a 32,9 dB (`uk_30`) y de 32,0 a 34,9 dB (`inst_30`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en ACE-Step 1.5.

## Capacidades

- Generación de música y audio a partir de texto (pipeline `text-to-audio`).
- Generación de canciones con letra y estilo: desde Geode 0.10.9, el modelo de chat de la aplicación puede escribir la letra y el estilo a partir de una idea del usuario.
- Generación de pistas instrumentales (`inst_30` aparece en las métricas de la model card).
- Ejecución en dispositivo (on-device) en Android, con reparto de etapas entre CPU, GPU y NPU (SDOT en CPU, HMX en Hexagon NPU, GPU por defecto).
- Modo de difusión de mayor precisión con `dit_turbo_f16.bin` (opcional, 2,62 GiB).
- Generación en modo agente dentro de Geode: el agente puede crear una canción cuando se le pide en un chat.
- No se documentan capacidades de tool calling, razonamiento multilingüe ni visión.

## Casos de uso

- Generación de canciones en el móvil sin conexión: la aplicación Geode ejecuta el pipeline completo en el teléfono; con el DiT turbo, una canción de 30 s tarda unos 50 s en un RedMagic 10 Pro (Snapdragon 8 Elite, presupuesto de memoria de 7 GB), lo que permite crear música en movilidad sin depender de la nube.
- Creación de pistas instrumentales para vídeo o podcast: el modelo genera audio instrumental (la model card reporta métricas para `inst_30`) que puede usarse como música de fondo en contenido propio, con la ventaja de la licencia MIT para uso comercial.
- Prototipado rápido de ideas musicales: el modo turbo con 8 pasos sin guidance permite iterar sobre letra y estilo en menos de un minuto por pista de 30 s, adecuado para explorar variaciones antes de una producción más cuidada.
- Aplicaciones Android de creación musical integradas: desarrolladores que quieran incorporar generación de música a una app pueden empaquetar estos pesos con el motor de Geode y los paquetes compartidos `acestep-1.5/`, con actualizaciones incrementales de archivos desde Geode 0.10.13.
- Generación de jingles o sintonías cortas para proyectos personales o comerciales: la licencia MIT permite usar las canciones generadas comercialmente, según la model card.
- Flujos asistidos por agente en chat: en Geode 0.10.9 o superior, un agente puede redactar letra y estilo y lanzar la generación de la canción a petición del usuario dentro de una conversación.
- Evaluación de modelos de audio en dispositivo para investigación: el paquete permite medir latencia, calidad (SNR frente a fp32) y consumo de memoria en hardware móvil concreto, como documenta el autor con sus mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye métricas internas de calidad y latencia:

| Metrica | Valor |
|---|---|
| Error por paso frente a DiT fp32 (pasos 0/4/7, `en_30`) | 7,0e-2 / 4,6e-2 / 9,4e-3 antes de recuantizar; 2,4e-2 / 3,3e-2 / 6,6e-3 tras GPTQ |
| SNR de canciones terminadas frente a DiT fp32 (`en_30`) | 19,6 dB antes; 27,1 dB tras GPTQ |
| SNR de canciones terminadas frente a DiT fp32 (`uk_30`) | 23,2 dB antes; 32,9 dB tras GPTQ |
| SNR de canciones terminadas frente a DiT fp32 (`inst_30`) | 32,0 dB antes; 34,9 dB tras GPTQ |
| Latencia, canción de 30 s (RedMagic 10 Pro, Auto) | ~50 s con turbo; 78 s con ACE-Step 1.5 sft |
| Latencia, canción de 150 s (RedMagic 10 Pro, Auto) | 150 s con turbo; 283 s con sft |

## Requisitos de hardware

- Tamaño del paquete turbo: 1,71 GiB (`dit_turbo.bin` + `dit_turbo_r8.bin`), más 2,62 GiB opcionales si se usa `dit_turbo_f16.bin`.
- Requiere además el paquete compartido `acestep-1.5/` (planner, encoders y decoder de audio) de Maximilian228/Geode-ACE-Step-1.5, que Geode descarga automáticamente si falta.
- Hardware de referencia: RedMagic 10 Pro con Snapdragon 8 Elite y un presupuesto de memoria de 7 GB, con selección automática de CPU, GPU o NPU por etapa.
- No se documenta compatibilidad con GPU de escritorio (A100, H100, RTX 4090) ni con motores de despliegue como vLLM, llama.cpp, Ollama o TGI; el formato `.bin` es específico del motor de Geode.
- Latencia medida: ~50 s para 30 s de audio y 150 s para 150 s de audio con el DiT turbo en el dispositivo de referencia.
- Actualizaciones incrementales disponibles desde Geode 0.10.13 (solo archivos cambiados) y actualización in-place desde Geode 0.10.15.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-ACE-Step-1.5-turbo | no disponible | no disponible | 30 s de audio en ~50 s en Snapdragon 8 Elite (turbo) | MIT | Paquete para Geode (Android) |
| ACE-Step 1.5 sft (base) | no disponible | no disponible | 30 s de audio en 78 s en el mismo dispositivo | MIT | Referenciado como base del pipeline |
| ACE-Step 1.5 turbo original | no disponible | no disponible | Varias veces más rápido que sft según la model card | MIT | Repositorio ACE-Step/Ace-Step1.5 |

No se dispone de datos de otros modelos comparables de generación musical en dispositivo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: necesita el paquete compartido `acestep-1.5/` (planner, encoders, decoder) para funcionar; sin él, el paquete turbo no genera audio por sí solo.
- Los pesos están en formato propietario de Geode (`.bin`), por lo que no son directamente utilizables en otros motores de inferencia sin conversión.
- La cuantización int8 introduce error frente al DiT en fp32; la model card reporta SNR de 27,1 a 34,9 dB según el caso tras la recuantización GPTQ, pero no se documenta el impacto perceptual de forma independiente.
- No se han publicado evaluaciones de sesgos, alucinación (en el sentido de letras o estilos incoherentes) ni calidad subjetiva por parte de terceros.
- La model card no lista idiomas soportados; las métricas mencionan casos `en_30`, `uk_30` e `inst_30`, pero no se detalla la cobertura lingüística.
- La licencia MIT permite uso comercial de las canciones según la model card, pero conviene revisar el archivo NOTICE y la licencia del modelo base ACE-Step 1.5 para confirmar obligaciones de atribución.
- El rendimiento medido corresponde a un único dispositivo (RedMagic 10 Pro); en teléfonos con menos memoria o NPU menos capaz la latencia y la viabilidad pueden variar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original de ACE-Step.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-ACE-Step-1.5-turbo
- Paquete compartido: https://huggingface.co/Maximilian228/Geode-ACE-Step-1.5
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- Repositorio ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Organización ACE-Step en Hugging Face: https://huggingface.co/ACE-Step
- Aplicación Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Sitio de Geode: https://geode.tifu.xyz
- Paper citado (arXiv 2602.00744): referencia en la model card, sin enlace directo proporcionado
