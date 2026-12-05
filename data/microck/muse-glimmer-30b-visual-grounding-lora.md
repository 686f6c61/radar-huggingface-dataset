# Microck/muse-glimmer-30b-visual-grounding-lora

## Resumen

Muse Glimmer 30B visual grounding LoRA es un adaptador PEFT (LoRA) sobre el modelo multimodal Muse Glimmer 30B de Meta, desarrollado por el usuario Microck en el marco de la competición "White Circle Halo", pista `ft-meta`. El adaptador se entrena para dos tareas concretas de percepción visual estructurada: extracción de gráficos a tablas y trazado de rutas en esquemas y diagramas. El checkpoint enviado es el contenido del directorio `v2/`, mientras que la raíz del repositorio alberga el experimento previo v1.

Técnicamente, v2 entrena capas LoRA de rango 64 únicamente sobre el modelo de lenguaje, manteniendo congelado el torreón de visión, sobre la revisión `1297fd7dfeac4598948a5d15886968435c81c2b7` de Muse Glimmer 30B. El entrenamiento consistió en una época sobre 2.962 filas con semilla 20261208. Es relevante ahora porque documenta un resultado negativo honesto: el modelo base con prompting superó al adaptador en precisión agrupada (79,11 % frente a 76,62 % sobre 576 ítems y tres semillas de decodificación), lo que lo convierte en un caso útil para estudiar cuándo el fine-tuning de bajo rango no aporta ganancias.

El adaptador sí mostró mejoras en precisión de tolerancia estricta sobre el renderizador de entrenamiento y consumió menos tokens de finalización, pero perdió en gráficos reales y esquemas. Las métricas de control GSM8K y AI2D se recuperaron respecto a las regresiones de v1, lo que sugiere que el ajuste no degradó capacidades generales previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Muse Glimmer 30B; capas LoRA de rango 64 solo en el modelo de lenguaje, torreón de visión congelado |
| Parametros totales | 30B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Muse Glimmer 30B, un modelo image-text-to-text de Meta. La intervención de fine-tuning se limita a capas LoRA de rango 64 insertadas en el modelo de lenguaje, mientras que el torreón de visión permanece congelado. El entrenamiento cubrió una época sobre 2.962 filas del dataset `Microck/muse-glimmer-visual-grounding-release`, con semilla 20261208, y se ejecutó en Halo (infraestructura de la competición). Las tareas objetivo son la extracción de gráficos a tablas y el trazado de rutas en esquemas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor documenta una comparación controlada entre el modelo base con prompting y el adaptador v2 usando el mismo prompt de estimación, 576 ítems y tres semillas de decodificación, además de repeticiones temporizadas en Hugging Face Jobs sobre una H200. La revisión de los archivos del adaptador v2 quedó archivada en `8a045a1892f6e2db7e80c82afa47ff15c1385154`.

## Capacidades

- Extracción de gráficos a tablas: conversión de gráficos visuales en representaciones tabulares estructuradas.
- Trazado de rutas en esquemas: seguimiento de caminos y conexiones en diagramas y esquemáticos.
- Generación de texto multimodal image-text-to-text heredada del modelo base Muse Glimmer 30B.
- Razonamiento visual con control de regresión sobre GSM8K y AI2D, según las métricas de control reportadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en la model card.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Digitalización de gráficos de informes: el adaptador puede convertir gráficos de barras o líneas en tablas para su ingestión en pipelines de datos; es adecuado para gráficos generados con el renderizador de entrenamiento, donde logró mejor precisión de tolerancia estricta.
- Extracción de series temporales de documentación técnica: útil para recuperar valores numéricos de gráficos en PDFs técnicos, aunque debe validarse contra gráficos reales por la pérdida de rendimiento observada en ese dominio.
- Trazado de rutas en esquemáticos de ingeniería: permite seguir conexiones en diagramas eléctricos o de proceso, tarea para la que fue entrenado específicamente.
- Evaluación de adaptadores LoRA en investigación: sirve como caso de referencia para estudiar el equilibrio entre precisión agrupada y precisión de tolerancia estricta en fine-tuning de bajo rango.
- Control de regresiones en modelos multimodales: las métricas de GSM8K y AI2D documentadas permiten usar el adaptador como punto de comparación al ajustar modelos multimodales sobre tareas visuales.
- Prototipado con PEFT: al ser un adaptador de 1,6 GB sobre un modelo Apache-2.0, facilita experimentar con grounding visual sin reentrenar el modelo completo, siempre que se disponga de la infraestructura para el base de 30B.

## Benchmarks y rendimiento

| Evaluacion | Modelo base con prompting | Adaptador v2 | Condiciones |
|---|---|---|---|
| Precisión agrupada | 79,11 % | 76,62 % | 576 ítems, tres semillas de decodificación |
| Chequeo temporizado (H200, repetición 1) | 25/36 | 26/36 | Hugging Face Jobs, 4 de diciembre |
| Chequeo temporizado (H200, repetición 2) | 25/36 | 26/36 | Hugging Face Jobs, 4 de diciembre |
| Chequeo temporizado original | 26/36 | 26/36 | Ejecución original temporizada |

El autor concluye que ninguna de las comparaciones temporizadas estableció una ganancia para v2. El adaptador usó menos tokens de finalización y mejoró la precisión de tolerancia estricta en el renderizador de entrenamiento, pero perdió en gráficos reales y esquemas. No se publican resultados de MMLU, HumanEval ni otras evaluaciones estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base de 30B y de la cuantización elegida, no documentada.
- GPU recomendadas: el autor ejecutó los chequeos temporizados en una NVIDIA H200.
- Cabe en GPU de consumo: no disponible; un modelo base de 30B en precisión completa no cabe en GPU de consumo típicas, pero no se confirman opciones cuantizadas.
- Opciones de despliegue: PEFT sobre el modelo base con la librería `peft`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta que v2 consumió menos tokens de finalización que el modelo base con prompting.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 30B visual grounding LoRA (v2) | 30B base + LoRA rango 64 | no disponible | Adaptador de grounding visual | Apache-2.0 | Hugging Face |
| Muse Glimmer 30B (base con prompting) | 30B | no disponible | Modelo multimodal image-text-to-text | Apache-2.0 | Hugging Face |
| Muse Glimmer 30B visual grounding LoRA (v1) | 30B base + LoRA | no disponible | Adaptador previo, con regresiones en GSM8K y AI2D | Apache-2.0 | Hugging Face (raíz del repo) |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la búsqueda realizada.

## Limitaciones y advertencias

- El adaptador no supera al modelo base con prompting en precisión agrupada (76,62 % frente a 79,11 %), por lo que su uso en producción no está justificado por rendimiento general.
- Pierde rendimiento en gráficos reales y esquemas respecto al modelo base, pese a mejorar en el renderizador de entrenamiento; existe riesgo de sobreajuste al dominio sintético.
- Los chequeos temporizados no establecieron una ganancia estadística para v2 (26/36 frente a 25/36 en dos repeticiones y empate en la original).
- El repositorio no contiene imágenes de benchmark; el dataset de release identifica solo 82 gráficos reales redistribuibles y da referencias para los otros 94, además de las fotos de control AI2D y COCO-QA.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; aplica el riesgo general de los modelos multimodales al extraer valores de gráficos.
- Idiomas soportados: no declarados; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0 tanto para el modelo base como para el adaptador, lo que permite uso comercial, pero los activos de entrenamiento y evaluación tienen licencias por ítem que deben revisarse antes de redistribuir.
- Para reproducir la comparación es necesario usar el mismo prompt de estimación en el modelo base y en v2; comparaciones con prompts distintos no son válidas.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Microck/muse-glimmer-30b-visual-grounding-lora
- Modelo base Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de release, tabla de licencias y fetcher de referencias: https://huggingface.co/datasets/Microck/muse-glimmer-visual-grounding-release
- Sección de licencias y atribución del dataset: https://huggingface.co/datasets/Microck/muse-glimmer-visual-grounding-release#licenses-and-attribution
