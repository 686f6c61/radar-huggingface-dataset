# GUIAgentt/kormo-stage3-sft

## Resumen

kormo-stage3-sft es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por GUIAgentt, publicado en Hugging Face bajo acceso restringido (gated). Se trata de la etapa 3 de un pipeline de ajuste supervisado (SFT) sobre una arquitectura denominada internamente "kormo_q35v", con aproximadamente 11.200 millones de parámetros totales según los metadatos del Hub y un tamaño de repositorio de 22,4 GB en formato safetensors.

El modelo está orientado a conversación multimodal (pipeline image-text-to-text) y declara soporte para coreano e inglés. Su relevancia radica en ser un ejemplo de modelo multimodal de tamaño medio (rango 10-12B) ajustado mediante SFT, aunque la información pública disponible es muy limitada: no se documentan detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

Al tratarse de un modelo con acceso restringido y sin métricas publicadas, debe evaluarse con cautela antes de considerarlo para producción. La ficha recoge únicamente los datos verificables en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta interna "kormo_q35v") |
| Parametros totales | 11.212.634.864 (~11,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo. Los metadatos indican el identificador "kormo_q35v" y el pipeline image-text-to-text, lo que sugiere un modelo multimodal con codificador visual y decodificador de lenguaje, pero no se especifica el tipo de transformer, la integración del módulo de visión ni el número de capas o dimensiones.

El sufijo "stage3-sft" indica que el modelo ha pasado por una tercera etapa de ajuste supervisado (supervised fine-tuning) sobre una base previa. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), lo que permite responder preguntas sobre imágenes.
- Conversación multi-turno (etiqueta "conversational").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a coreano e inglés según los metadatos.
- Modo de razonamiento explícito (thinking mode), visión avanzada o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal en coreano: el modelo puede gestionar diálogos multi-turno con entradas de imagen y texto, adecuado para aplicaciones de atención al cliente en coreano donde el usuario adjunte capturas o fotos.
- Descripción y análisis de imágenes en inglés: útil para generar descripciones automáticas de productos, documentos escaneados o capturas de pantalla en flujos de trabajo en inglés.
- Extracción de información de documentos visuales: al aceptar imagen y texto, puede emplearse para responder preguntas sobre facturas, formularios o recibos en coreano e inglés.
- Prototipado de asistentes de accesibilidad: generación de descripciones verbales de imágenes para usuarios con discapacidad visual, en los idiomas soportados.
- Moderación de contenido multimodal: clasificación y respuesta ante imágenes y texto en plataformas con usuarios coreanos e ingleses.
- Investigación en ajuste supervisado multimodal: el modelo sirve como referencia para estudiar el efecto de una etapa SFT sobre una base multimodal en el rango de 11B de parámetros.
- Integración en pipelines de anotación: generación de etiquetas o respuestas preliminares sobre conjuntos de imágenes en tareas de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 22-24 GB solo para los pesos, más memoria para el codificador visual y el KV cache; se recomienda GPU con 40 GB o más para contexto largo.
- En cuantización de 8 bits: en torno a 11-13 GB de VRAM, viable en RTX 4090 (24 GB) o A6000.
- En cuantización de 4 bits: en torno a 6-8 GB de VRAM, potencialmente viable en GPUs consumer de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti), aunque no se han publicado cuantizaciones oficiales.
- GPUs recomendadas para producción: A100 40/80 GB, H100, L40S o A6000.
- Opciones de despliegue: no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI; al estar en safetensors, requeriría un servidor compatible con transformers y el pipeline image-text-to-text.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características verificables frente a alternativas multimodales de tamaño similar.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| kormo-stage3-sft | ~11,2B | no disponible | ko, en | other | Restringido (gated) |
| Qwen2.5-VL-7B | ~7B | 32K (aprox.) | multilingüe | Apache 2.0 (variantes) | Abierto |
| Llama 3.2 Vision 11B | ~11B | 128K | multilingüe | Llama Community License | Abierto con condiciones |
| InternVL2-8B | ~8B | no disponible | multilingüe | MIT (variantes) | Abierto |

La comparativa de rendimiento no está disponible al no existir benchmarks publicados para kormo-stage3-sft.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que condiciona su uso en producción y su reproducibilidad.
- Licencia "other": no se especifican los términos exactos; debe revisarse el acuerdo asociado antes de cualquier uso comercial.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, lo que impide comparar objetivamente con alternativas.
- Idiomas limitados a coreano e inglés: no hay garantía de comportamiento en castellano u otros idiomas.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluación publicada no puede acotarse su magnitud.
- Sesgos conocidos: no documentados, pero al no publicarse la composición del dataset de entrenamiento no pueden descartarse sesgos culturales o de género.
- Longitud de contexto desconocida: limita el diseño de aplicaciones que requieran ventanas largas.
- Sin cuantizaciones oficiales publicadas: el despliegue en hardware consumer requeriría conversiones propias no validadas.
- Fecha de creación en los metadatos (2026-12-14): debe verificarse la procedencia y el estado del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/GUIAgentt/kormo-stage3-sft
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
