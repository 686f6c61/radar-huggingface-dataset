# mradermacher/banju-pal-i1-GGUF

## Resumen

banju-pal es un modelo de lenguaje de aproximadamente 8.950 millones de parámetros (8,95 B), afinado por hongyue0721 a partir de una base de la familia Qwen 3.5 y orientado específicamente a domótica (smart-home) y asistencia a personas mayores (elderly-care). El modelo se distribuye bajo licencia Apache 2.0 y está pensado para tareas de tool calling y razonamiento agéntico de varios pasos, es decir, para orquestar dispositivos y servicios del hogar mediante llamadas a funciones en lugar de limitarse a la conversación libre.

La versión que nos ocupa, mradermacher/banju-pal-i1-GGUF, no es el modelo original sino una colección de cuantizaciones GGUF generadas con imatrix (importancia ponderada) por mradermacher, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF. El repositorio incluye 25 variantes de cuantización que van desde IQ1_S (3,0 GB) hasta Q6_K (7,5 GB), además del fichero imatrix para generar cuantizaciones propias.

El modelo base fue entrenado con LoRA y ajuste por preferencias (DPO) sobre un conjunto de datos de trayectorias propio (hongyue0721/banju-pal-trajectories), y declara soporte para chino e inglés. Su relevancia actual radica en que cubre un nicho poco atendido (asistencia doméstica y cuidado de mayores) con un tamaño que cabe en una sola GPU de consumo, y en que su formato GGUF lo hace desplegable en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, según etiquetas del autor); detalles exactos no disponibles |
| Parámetros totales | 8.953.803.264 (≈8,95 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (más fichero imatrix) |
| Idiomas soportados | chino (zh) e inglés (en), según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta «qwen3.5», que sitúa el modelo base en la familia Qwen 3.5 de Alibaba. Con 8,95 B de parámetros y sin indicios de mezcla de expertos, se trata presumiblemente de un transformer denso, pero no se han publicado en la información proporcionada datos sobre número de capas, dimensión oculta, mecanismo de atención ni longitud de contexto nativa.

Sí se conoce el proceso de ajuste: el autor partió de hongyue0721/banju-pal, aplicó un ajuste LoRA y posteriormente un paso de DPO (Direct Preference Optimization) sobre el dataset hongyue0721/banju-pal-trajectories, compuesto por trayectorias de interacción orientadas a domótica y cuidado de mayores. Las cuantizaciones de esta ficha se generaron con imatrix, un método que pondera la importancia de cada tensor durante la cuantización para preservar mejor la calidad en bits bajos. No se dispone de datos sobre volumen de tokens de entrenamiento, composición exacta del dataset ni detalles del proceso de RLHF más allá de la mención a DPO.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Tool calling / function calling: el modelo está etiquetado explícitamente como «tool-calling» y «agent», lo que indica que puede emitir llamadas estructuradas a funciones externas.
- Razonamiento agéntico de varios pasos (multi-step reasoning) orientado a la ejecución de tareas del hogar.
- Domótica: control e interacción con dispositivos y servicios del hogar inteligente.
- Asistencia a personas mayores: conversación, recordatorios y apoyo en tareas cotidianas (según la orientación declarada del modelo).
- Capacidades multilingües limitadas a chino e inglés según la model card.
- No se ha documentado soporte de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistente de voz para el hogar: el modelo puede interpretar peticiones en lenguaje natural y traducirlas en llamadas a funciones de domótica (encender luces, ajustar termostato, programar rutinas), gracias a su entrenamiento específico en tool calling.
- Acompañamiento de personas mayores: conversación multi-turno con recordatorios de medicación y citas, aprovechando el ajuste DPO orientado a un trato cuidadoso y a la seguridad en las respuestas.
- Orquestación de rutinas domésticas: encadenar varias acciones (por ejemplo, cerrar persianas y activar la calefacción) mediante razonamiento agéntico de varios pasos sobre las APIs del hogar.
- Despliegue en dispositivos de borde: al existir cuantizaciones desde 3,0 GB, puede ejecutarse en mini-PC, Raspberry Pi con suficiente RAM o GPUs de consumo, lo que encaja con un asistente doméstico local sin dependencia de la nube.
- Prototipado de agentes de atención al mayor en residencias: integración en un backend con llama.cpp u Ollama para gestionar conversaciones y derivar avisos al personal cuando el modelo detecta una petición fuera de su alcance.
- Investigación en ajuste fino de dominio: servir como punto de partida para experimentos de LoRA/DPO en nichos verticales (salud doméstica, accesibilidad), dado que su licencia Apache 2.0 permite uso comercial y modificación.
- Evaluación de cuantizaciones: el repositorio incluye 25 variantes, útil para medir el impacto de la cuantización imatrix en tareas de tool calling antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (GGUF): aproximadamente 3,0-4,0 GB en IQ1/IQ2, 4,1-5,1 GB en IQ3/Q3, 5,4-5,9 GB en IQ4/Q4, 6,4-6,6 GB en Q5 y 7,5 GB en Q6_K.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6; A100/H100 solo si se busca alto throughput con muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, con Q4_K_M (5,8 GB) en tarjetas de 8 GB o más; las variantes IQ3 caben en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de la versión sin cuantizar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| banju-pal (este) | ≈8,95 B | no disponible | Domótica y cuidado de mayores, tool calling | Apache 2.0 | GGUF, safetensors |
| Qwen 3.5 (base genérica) | variable según variante | no disponible | Propósito general | según variante | safetensors, GGUF |
| Modelos de asistente doméstico de 7-9 B | 7-9 B | no disponible | Agentes y tool calling | habitualmente permisiva | GGUF |

No se dispone de datos de rendimiento comparativo entre banju-pal y alternativas de la misma categoría en la información proporcionada; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado con trayectorias de un dominio concreto, puede mostrar sesgos hacia ese contexto y un comportamiento menos generalista fuera de él.
- Riesgo de alucinación: presente como en cualquier LLM de 9 B; en un dominio crítico como el cuidado de mayores, las respuestas deben validarse y no deben usarse como sustituto de atención profesional.
- Limitaciones de idioma: solo chino e inglés declarados; el rendimiento en castellano no está garantizado y probablemente sea degradado.
- Contexto: la longitud de contexto no está publicada, lo que impide planificar conversaciones largas o documentos extensos con garantías.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base original (hongyue0721/banju-pal) y de la familia Qwen 3.5 subyacente.
- Producción: las cuantizaciones de bits muy bajos (IQ1, IQ2) degradan la calidad y pueden romper el formato de las llamadas a funciones; para tool calling en producción se recomienda Q4_K_M o superior.
- No se han publicado evaluaciones independientes de seguridad ni de robustez frente a instrucciones maliciosas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/banju-pal-i1-GGUF
- Modelo base: https://huggingface.co/hongyue0721/banju-pal
- Dataset de trayectorias: https://huggingface.co/datasets/hongyue0721/banju-pal-trajectories
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/banju-pal-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#banju-pal-i1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
