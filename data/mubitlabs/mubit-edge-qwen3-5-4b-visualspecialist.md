# MubitLabs/Mubit-Edge-Qwen3.5-4B-VisualSpecialist

## Resumen

Mubit-Edge-Qwen3.5-4B-VisualSpecialist es un modelo multimodal imagen-texto desarrollado por MubitLabs a partir de Qwen/Qwen3.5-4B. Se presenta como un "especialista visual" compacto de 4.539 millones de parametros (4,66B segun el autor), obtenido mediante una tecnica propietaria que el autor denomina *weight-space programming* (programacion en el espacio de pesos), implementada en su plataforma Mubit. El objetivo declarado es mejorar la precision visual en cinco dominios concretos (grounding de interfaces, lectura de graficos, extraccion de recibos, reconstruccion de diagramas Mermaid y analisis de flamegraphs de CPU) sin degradar el comportamiento de texto del modelo base.

La propuesta central es un ajuste fino selectivo que, segun la model card, eleva la precision visual global del 36,7 % al 63,3 % (+26,7 puntos porcentuales) sobre 60 tareas held-out estrictamente disjuntas, manteniendo una deriva de logits en texto puro de cero absoluto (max |delta logits| = 0,000000, KL = 0,000000). Es relevante para desarrolladores que necesitan un modelo pequeno, desplegable en hardware modesto, con salida JSON estructurada fiable y compatibilidad directa con `transformers` y vLLM sin `trust_remote_code` ni hooks adicionales.

El modelo hereda la arquitectura multimodal del Qwen3.5-4B y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial. El repositorio ocupa 9,1 GB en formato safetensors y requiere `transformers >= 5.0` para el soporte nativo de la clase `Qwen3_5ForConditionalGeneration`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basada en Qwen3.5; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 4.539.265.536 (4,54B; el autor indica 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de transformers/vLLM, pero no se detallan variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de vision y modulo de proyeccion hacia el espacio de tokens del modelo de lenguaje. Sobre esa base, MubitLabs aplica su tecnica de *weight-space programming*, que consiste en modificar directamente un subconjunto de pesos para "compilar" habilidades de dominio y guardrails en el modelo, en lugar de un ajuste fino convencional con descenso de gradiente sobre todos los parametros. El autor afirma que este enfoque ofrece un olvido matematicamente acotado ("zero forgetting"), reflejado en la deriva nula de logits en texto puro.

Los datos de entrenamiento declarados son exclusivamente conjuntos con licencias permisivas: ServiceNow/ui-vision (MIT), ahmed-masry/ChartQAPro (MIT), naver-clova-ix/cord-v2 (CC-BY-4.0), Lucasgitguy-co/mermaid-diagram-text-images (Apache-2.0) y flamegraphs de CPU generados de forma procedimental (Apache-2.0). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla si la torre de vision fue modificada o solo las capas de proyeccion y del lenguaje.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Comprension de imagenes (image-text-to-text): descripcion, extraccion de informacion y respuesta a preguntas sobre contenido visual.
- Grounding de interfaces de usuario (UI vision): localizacion y descripcion de elementos en capturas de pantalla.
- Lectura de graficos y tablas (ChartQAPro): interpretacion de datos representados visualmente.
- Extraccion estructurada de recibos (CORD-v2): salida en JSON con campos de documentos comerciales.
- Reconstruccion de diagramas Mermaid a partir de imagenes.
- Analisis de flamegraphs de CPU procedimentales.
- Salida JSON estructurada con una tasa declarada del 100 % de validez en el conjunto de evaluacion.
- Compatibilidad con tool calling y function calling: no confirmada explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponibles.
- Modo thinking: no se menciona en la model card.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede analizar capturas de pantalla de aplicaciones y localizar elementos (botones, campos, menus) para generar selectores o validar estados visuales en pipelines de QA, aprovechando su especializacion en UI vision.
- Extraccion de datos de recibos y facturas: a partir de una imagen de ticket, genera JSON estructurado con importes, fechas y lineas de detalle, adecuado para sistemas de contabilidad automatizada gracias a su entrenamiento en CORD-v2 y su tasa de salida JSON valida.
- Digitalizacion de diagramas tecnicos: convierte imagenes de diagramas Mermaid en codigo Mermaid editable, util para documentacion tecnica y wikis internas.
- Analisis de rendimiento de aplicaciones: interpreta flamegraphs de CPU exportados como imagen y extrae las funciones con mayor tiempo de ejecucion, integrable en herramientas de observabilidad.
- Lectura automatizada de graficos en informes: extrae tendencias y valores de graficos de barras o lineas en documentos financieros o cientificos, con soporte para preguntas en lenguaje natural sobre la imagen.
- Asistente de soporte con capturas de pantalla: un usuario envia una captura de un error o de una pantalla de su aplicacion y el modelo identifica el contexto visual y responde en texto, manteniendo el comportamiento conversacional del modelo base.
- Despliegue en el borde (edge): con 4,54B de parametros y pesos en bfloat16, puede servirse en una unica GPU de gama media o consumer para tareas de vision especializada con baja latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 60 tareas multimodales held-out en 5 dominios:

| Metrica | Base Qwen3.5-4B | Mubit-Edge-Qwen3.5-4B-VisualSpecialist | Delta |
|---|---|---|---|
| Precision visual global (5 dominios) | 36,7 % | 63,3 % | +26,7 pp |
| Puntuacion visual global | 0,4292 | 0,6415 | +0,2123 |
| Tasa de JSON estructurado valido | 98,3 % | 100,0 % | +1,7 pp |
| ServiceNow/ui-vision (MIT) | 0,0 % | 25,0 % | +25,0 pp |
| ChartQAPro (MIT) | 16,7 % | 25,0 % | +8,3 pp |
| CORD-v2 (CC-BY-4.0) | 75,0 % | 75,0 % | 0,0 pp |
| Reconstruccion Mermaid (Apache-2.0) | 75,0 % | 91,7 % | +16,7 pp |
| Flamegraphs de CPU (Apache-2.0) | 16,7 % | 100,0 % | +83,3 pp |
| Deriva max-abs de logits en texto puro | 0,000000 | 0,000000 | 0,000000 |
| KL en texto puro | 0,000000 | 0,000000 | 0,000000 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 12-16 GB.
- En cuantizacion de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque el autor no publica variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para produccion con concurrencia; RTX 4090 (24 GB) para desarrollo y despliegue individual.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y potencialmente en GPUs de 12-16 GB si se cuantiza, aunque no se confirman los formatos.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16`) y transformers (`AutoModelForImageTextToText` con `trust_remote_code=False`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Edge-Qwen3.5-4B-VisualSpecialist | 4,54B | no disponible | Especialista visual 5 dominios | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Multimodal generalista | Apache-2.0 | Hugging Face |
| Otros especialistas visuales de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no permite establecer comparaciones cuantitativas con alternativas de terceros; los unicos datos disponibles son la comparacion directa con el modelo base.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy reducido (N=60, 12 ejemplos por dominio), por lo que las cifras de mejora tienen alta varianza y deben interpretarse con cautela.
- La mejora en UI vision (25 %) y ChartQAPro (25 %) sigue siendo baja en terminos absolutos: tres de cada cuatro tareas de esos dominios no se resuelven correctamente.
- La evaluacion es autoinformada por el autor; no se han publicado resultados en benchmarks independientes ni replicaciones externas.
- El modelo conserva los sesgos del Qwen3.5-4B subyacente, no documentados en esta ficha.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en la interpretacion de graficos y documentos visuales ambiguos.
- No se documentan los idiomas soportados; el comportamiento multilingue es incierto.
- No se especifica la longitud de contexto, lo que dificulta planificar casos con documentos largos o multiples imagenes.
- La tecnica de *weight-space programming* es propietaria y no esta descrita en detalle; la reproducibilidad del ajuste es limitada.
- Requiere `transformers >= 5.0`, lo que puede suponer un problema en entornos con versiones anteriores.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datasets de entrenamiento citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Edge-Qwen3.5-4B-VisualSpecialist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Mubit (beta): https://beta.mubit.ai
- Metricas estructuradas: benchmark_summary.json (en el repositorio del modelo)
- Checksums de pesos: sha256_manifest.json (en el repositorio del modelo)
- Dataset ServiceNow/ui-vision: https://huggingface.co/datasets/ServiceNow/ui-vision
- Dataset ChartQAPro: https://huggingface.co/datasets/ahmed-masry/ChartQAPro
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset Mermaid: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
