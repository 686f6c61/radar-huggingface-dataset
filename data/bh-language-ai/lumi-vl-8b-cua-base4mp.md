# BH-Language-AI/lumi-vl-8b-cua-base4mp

## Resumen

Lumi-VL-8B-CUA-Base4MP es un adaptador LoRA de tipo experimental desarrollado por BH-Language-AI que convierte el modelo multimodal Qwen/Qwen3.5-9B en un especialista en GUI grounding y computer use agents (CUA). El adaptador ha sido entrenado desde el modelo base durante 1800 pasos con resolución de 4 megapíxeles, con el objetivo de localizar elementos de interfaz (botones, iconos, campos de texto) en capturas de pantalla para automatizar interacciones sobre sistemas operativos y aplicaciones reales.

El repositorio contiene únicamente los pesos del adaptador LoRA (en formato PEFT/safetensors, con un tamaño aproximado de 0,5 GB) y requiere el modelo base Qwen/Qwen3.5-9B para funcionar. El proyecto se enmarca en una línea de modelos de la misma familia (Stage-1, Stage-2 y versiones merged) orientada a evaluar el rendimiento en ScreenSpot-Pro, un benchmark estándar de localización de elementos GUI.

La relevancia actual reside en la creciente demanda de agentes capaces de operar interfaces gráficas de forma autónoma. Sin embargo, esta instantánea está marcada explícitamente por el autor como experimental y superada por el release merged `BH-Language-AI/lumi-vl-8b-cua-merged` y por la versión Stage-2, por lo que su uso recomendado es únicamente de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (Qwen/Qwen3.5-9B) |
| Parametros totales | 9,41 B (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262k tokens (modelo base) |
| Tipos de cuantizacion | no disponible (el repo solo contiene adaptador LoRA en PEFT) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |
| Tamano del repo | 0,5 GB |
| Capas / hidden size (base) | 32 capas / hidden 4096 |
| Modalidad | image-text-to-text (vision + texto) |
| Libreria | PEFT |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se ha entrenado sobre Qwen/Qwen3.5-9B, un modelo multimodal de 9,41 B de parámetros con 32 capas, hidden size de 4096 y ventana de contexto de 262k tokens. La modalidad de entrada combina imagen y texto, y el modelo base pesa aproximadamente 18,8 GB en bf16. El adaptador LoRA añade capacidades de GUI grounding sobre esta base, especializándose en la tarea de localizar coordenadas o cajas delimitadoras de elementos de interfaz a partir de capturas de pantalla con una resolución efectiva de 4 MP.

El entrenamiento corresponde al Stage-7 de la línea CUA del autor, ejecutado desde el modelo base durante 1800 pasos a 4 MP. Según la model card, la evolución reportada es de 58,3 % a 600 pasos hasta 61,75 % a 1800 pasos en ScreenSpot-Pro (subconjunto de 400 muestras), con una tendencia aproximada de +0,3 puntos cada 100 pasos. El autor indica que igualar el rendimiento del Stage-2 (64,5 % sobre las mismas 400 muestras) requeriría más de 3000 pasos. No se detallan en la información disponible la composición del dataset de entrenamiento, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Localización de elementos GUI (gui-grounding): identificación de coordenadas o bounding boxes de botones, iconos, campos y menús en capturas de pantalla, con regla estricta de que el punto predicho debe caer dentro del bounding box, sin tolerancia.
- Computer use agents (CUA): base para agentes capaces de operar aplicaciones de escritorio y móviles mediante predicciones de acciones sobre pantalla.
- Procesamiento de imagen y texto (image-text-to-text): al heredar la multimodalidad de Qwen/Qwen3.5-9B, el modelo acepta capturas y texto como entrada.
- Razonamiento multimodal sobre interfaces: interpretación de contexto visual de aplicaciones de escritorio y móviles (davinci, eviews, autocad, blender, excel, windows, macos, android, entre otras).
- Generación de texto en formato conversacional (chat template aplicado sobre Qwen/Qwen3.5-9B).
- Capacidad multilingüe: no disponible (no se declara lista de idiomas en la información disponible).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de escritorio en Windows o macOS: el modelo puede predecir las coordenadas de botones y campos en capturas de pantalla para que un agente ejecute clics, escritura y navegación de menús, gracias a la resolución de 4 MP con la que fue ajustado.
- Soporte a agentes RPA de aplicaciones de diseño y CAD: la card reporta rendimiento específico en davinci, eviews, autocad y blender, lo que permite priorizar el uso en flujos con software técnico de escritorio.
- Automatización de hojas de cálculo (Excel): con un rendimiento reportado de 7/10 en excel, el adaptador es adecuado para agentes que localizan celdas, menús y controles en libros de trabajo.
- Investigación académica sobre GUI grounding: al estar publicado con código de entrenamiento (Stage-7, 1800 pasos, 4 MP), es útil como referencia reproducible en experimentos de fine-tuning LoRA multimodal.
- Benchmarking reproducible en ScreenSpot-Pro: el autor publica per-item predictions y un scorer, lo que permite a investigadores validar o comparar sus propias implementaciones de evaluación con criterio estricto de punto dentro de bbox.
- Prototipado de agentes móviles Android: con un rendimiento de 38/59 en android según la card, puede servir como base para pruebas de automatización en dispositivos Android antes de migrar a una versión en producción.
- Integración en pipelines de evaluación de agentes: el adaptador puede enchufarse en suites que midan grounding ex ante, para comparar contra el merged o el Stage-2 con los mismos 400 ítems.

## Benchmarks y rendimiento

| Benchmark | Este repo (Stage-7) | Base Qwen3.5-9B | Stage-2 (producción) | Stage-2 @2MP |
|---|---|---|---|---|
| ScreenSpot-Pro (400 muestras, 4 MP) | 61,75 % (247/400) | 2,5 % | 64,5 % (258/400) | no aplica |
| ScreenSpot-Pro (400 muestras, 2 MP) | no disponible | no disponible | 64,5 % a 4 MP | 51,25 % |
| ScreenSpot-Pro (1.581 ítems, native) versión merged | no disponible en este repo | no disponible | 64,71 % (1.023/1.581) en merged | no disponible |
| ScreenSpot-Pro (1.581 ítems, native) text | no disponible | no disponible | 76,05 % (743/977) en merged | no disponible |
| ScreenSpot-Pro (1.581 ítems, native) icon | no disponible | no disponible | 46,36 % (280/604) en merged | no disponible |
| Kaskada 3 modelos (27B + Indeed-UI-32B + KV-Ground-8B) | no aplica a este repo | no aplica | 85,71 % (1.355/1.581) publicado aparte como GAMA-Cascade | no disponible |

Desglose por aplicación reportado en la card (Stage-7 @4MP): davinci 20/35, eviews 38/40, android 38/59, macos 35/59, autocad 14/29, windows 35/66, excel 7/10, blender 33/60. El autor indica que el resultado de 85,71 % (1.355/1.581) corresponde a una kaskada de tres modelos y no a este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen/Qwen3.5-9B ocupa aproximadamente 18,8 GB en bf16, por lo que se recomienda un mínimo de 24 GB de VRAM para cargarlo en precisión completa. Con cuantizaciones (fuera del alcance de este adaptador, que es LoRA) podría reducirse, pero el repo no publica pesos cuantizados ni GGUF.
- GPU recomendadas: H100, A100 40/80 GB y L40S para despliegue de alto throughput; RTX 4090 (24 GB) para inferencia en bf16 con margen ajustado; GPUs con 16-24 GB para prototipado si se adopta cuantización del base.
- Compatibilidad con GPU de consumo: cabe en RTX 4090/3090 con bf16 (24 GB) siempre que se use el modelo base completo; no cabe en GPUs con 8-12 GB sin cuantizar el base.
- Opciones de despliegue: el repo es un adaptador PEFT; el código de ejemplo de la card usa `transformers.AutoModelForCausalLM`. Para producción el autor recomienda el release merged `BH-Language-AI/lumi-vl-8b-cua-merged`, que puede desplegarse con vLLM, TGI u Ollama si dicha versión publica GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ScreenSpot-Pro (400 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumi-VL-8B-CUA-Base4MP (este repo) | 9,41 B (base Qwen3.5-9B) | 262k | 61,75 % @4MP | Apache-2.0 | Adaptador LoRA en HF |
| Lumi-VL-8B-CUA Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`) | 9,41 B | 262k | 64,5 % @4MP | Apache-2.0 | Repo del autor |
| Lumi-VL-8B-CUA merged (`BH-Language-AI/lumi-vl-8b-cua-merged`) | 9,41 B | 262k | 64,71 % (1.581 ítems, native) | Apache-2.0 | Repo merged en HF |
| GAMA-Cascade (kaskada 3 modelos) | 27B + Indeed-UI-32B + KV-Ground-8B | no disponible | 85,71 % (1.355/1.581) | no disponible | `BH-Language-AI/gama-cascade-sspro` |
| Qwen/Qwen3.5-9B (base) | 9,41 B | 262k | 2,5 % | Apache-2.0 | HF oficial de Qwen |

## Limitaciones y advertencias

- Estado experimental: la propia model card advierte que la instantánea está superada por los releases merged y Stage-2 y se mantiene solo para reproducibilidad. No recomendado para producción.
- Solo adaptador LoRA: el repo no incluye pesos merged ni GGUF. Requiere descargar y cargar Qwen/Qwen3.5-9B para funcionar.
- Descargas y actividad muy bajas (106 descargas, 0 likes en el momento de la consulta), lo que limita la validación por la comunidad.
- Lista de idiomas no declarada; no se garantiza un comportamiento lingüístico concreto en la card.
- Riesgo de alucinación: al ser un modelo basado en lenguaje, puede generar coordenadas plausibles pero incorrectas; la evaluación del autor exige que el punto caiga estrictamente dentro del bounding box, sin tolerancia.
- Sesgos conocidos no documentados en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el carácter experimental y la naturaleza LoRA sobre Qwen3.5-9B hacen que el cumplimiento de la licencia deba verificarse contra la del modelo base y sus condiciones de uso vigentes.
- Los resultados publicados por el autor para la kaskada (85,71 %) no corresponden a este adaptador y no deben atribuirse a él.
- En la card se menciona una corrección del tokenizer del 5 de diciembre de 2026 que puede no estar presente en espejos automáticos (GitCode, CSDN y similares); conviene usar únicamente la copia oficial de Hugging Face.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-base4mp
- Release merged recomendado para despliegue: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Modelo Stage-2 de producción: `BH-Language-AI/lumi-vl-8b-cua`
- Repositorio de la kaskada: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predictions native (1.581 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predictions 4 MP (400 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio de evaluación y scorer: https://github.com/gamai-io/cua
- DOI del benchmark ScreenSpot-Pro del autor: https://doi.org/10.5281/zenodo.24732632
- DOI del sistema gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
