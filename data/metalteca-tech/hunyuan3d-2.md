# metalteca-tech/Hunyuan3D-2

## Resumen

Hunyuan3D 2.0 es un sistema de generación de activos 3D texturizados de alta resolución desarrollado por Tencent, distribuido en el repositorio `metalteca-tech/Hunyuan3D-2` (espejo comunitario del modelo original de Tencent). El sistema combina dos componentes: Hunyuan3D-DiT, un modelo de generación de forma basado en un transformer de difusión con formulación flow-matching, y Hunyuan3D-Paint, un modelo de síntesis de texturas condicionado por la geometría. El pipeline completo parte de una imagen (o de texto, mediante un pipeline previo de imagen) y produce una malla 3D con textura.

La relevancia del modelo radica en que supera a los principales modelos open source y cerrados de generación 3D en métricas de calidad de textura y alineamiento con la condición, según los resultados publicados por Tencent. El repositorio ocupa 58,4 GB e incluye los pesos de los modelos DiT, Paint y Delight en formato safetensors, integrados con la librería `hunyuan3d-2` y componentes de `diffusers`. El contexto y el tamaño exacto de parámetros no están detallados en la información disponible; se trata de un modelo de difusión 3D, no de un LLM, por lo que la "longitud de contexto" no aplica en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con flow-matching (Hunyuan3D-DiT) para forma; red de síntesis de texturas condicionada por geometría (Hunyuan3D-Paint) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (en las etiquetas; el modelo es multimodal imagen-a-3D) |
| Licencia | tencent-hunyuan-community (licencia "other" con `license_name: tencent-hunyuan-community`); `extra_gated_eu_disallowed: true` |
| Formato de pesos | safetensors; librería `hunyuan3d-2`; integración con `diffusers` |

## Arquitectura y entrenamiento

Hunyuan3D 2.0 emplea un pipeline de generación en dos etapas. La primera etapa, Hunyuan3D-DiT, es un transformer de difusión escalable basado en flow-matching que genera la geometría (malla sin textura) alineada con la imagen de condición de entrada. La segunda etapa, Hunyuan3D-Paint, sintetiza mapas de textura de alta resolución aprovechando las fuertes prioridades geométricas y de difusión del modelo de forma. Esta separación desacopla las dificultades de la generación de forma y de textura, y permite texturizar tanto mallas generadas como mallas creadas manualmente.

El sistema se acompaña de Hunyuan3D-Studio, una plataforma de producción que facilita la recreación, manipulación y animación de mallas. Los detalles concretos de entrenamiento —número de tokens, composición del dataset, uso de RLHF/DPO y técnicas de entrenamiento específicas— no están disponibles en la información proporcionada. Los modelos publicados son Hunyuan3D-DiT-v2-0, Hunyuan3D-Paint-v2-0 y Hunyuan3D-Delight-v2-0, todos con fecha 2025-01-21.

## Capacidades

- Generación de mallas 3D a partir de una imagen de condición (image-to-3D), con alineamiento geométrico respecto a la condición.
- Generación de texturas de alta resolución para mallas generadas o creadas manualmente (Hunyuan3D-Paint).
- Pipeline text-to-3D disponible mediante integración con generación de imagen previa (según las etiquetas del repositorio).
- Modelo de "delight" (Hunyuan3D-Delight-v2-0) para eliminación de iluminación en texturas.
- Manipulación, animación y recreación de activos 3D mediante Hunyuan3D-Studio.
- Capacidad multilingüe limitada a inglés y chino en las etiquetas del modelo.
- No se describe soporte de tool calling, function calling ni comportamiento de agentes en la información disponible.

## Casos de uso

- Generación de activos 3D para videojuegos y realidad aumentada: a partir de una imagen de referencia, el pipeline produce una malla texturizada que puede importarse en motores como Unity o Unreal, reduciendo el trabajo manual de modelado.
- Prototipado rápido de producto industrial: diseño de piezas 3D texturizadas a partir de bocetos o renders para validación visual temprana antes de fabricación.
- Comercio electrónico y catálogos 3D: conversión de fotos de producto en modelos 3D texturizados para vistas interactivas en tiendas online.
- Texturizado de mallas existentes: uso de Hunyuan3D-Paint para aplicar texturas de alta resolución a mallas creadas manualmente por artistas, manteniendo el control sobre la geometría.
- Producción de contenido para impresión 3D: generación de geometría alineada con una imagen de condición que puede exportarse a formatos de impresión tras el postprocesado.
- Creación de escenas y entornos 3D para cine, animación o visualización arquitectónica: generación de activos individuales que se ensamblan en escenas más complejas mediante Hunyuan3D-Studio.
- Investigación en generación 3D: uso de los pesos DiT y Paint como base para experimentos de difusión 3D con flow-matching.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Hunyuan3D 2.0 con modelos open source y cerrados de referencia (los nombres concretos de los baselines aparecen anonimizados como "Top Open-source Model1", "Top Close-source Model1/2/3"):

| Modelo | CMMD (↓) | FID_CLIP (↓) | FID (↓) | CLIP-score (↑) |
|---|---|---|---|---|
| Top Open-source Model1 | 3,591 | 54,639 | 289,287 | 0,787 |
| Top Close-source Model1 | 3,600 | 55,866 | 305,922 | 0,779 |
| Top Close-source Model2 | 3,368 | 49,744 | 294,628 | 0,806 |
| Top Close-source Model3 | 3,218 | 51,574 | 295,691 | 0,799 |
| Hunyuan3D 2.0 | 3,193 | 49,165 | 282,429 | 0,809 |

Hunyuan3D 2.0 obtiene el mejor valor en las cuatro métricas presentadas. No se aportan en la información disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 58,4 GB, por lo que se requiere almacenamiento y memoria significativos para cargar los pesos de DiT, Paint y Delight.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090) en la información.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: instalación mediante el repositorio de GitHub de Tencent (requisitos de PyTorch y `requirements.txt`), compilación de `custom_rasterizer` y `differentiable_renderer` para la parte de textura; aplicación Gradio incluida; integración con `diffusers` y librería `hunyuan3d-2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Los baselines de la tabla de benchmarks aparecen anonimizados en la model card, por lo que no es posible identificar modelos comparables concretos con nombre y datos de parámetros o licencia.

| Modelo | Parametros | Contexto | Rendimiento (CMMD / CLIP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hunyuan3D 2.0 | no disponible | no aplica | 3,193 / 0,809 | tencent-hunyuan-community | Hugging Face y GitHub |
| Top Open-source Model1 | no disponible | no aplica | 3,591 / 0,787 | no disponible | no disponible |
| Top Close-source Model1 | no disponible | no aplica | 3,600 / 0,779 | cerrada | no disponible |
| Top Close-source Model2 | no disponible | no aplica | 3,368 / 0,806 | cerrada | no disponible |
| Top Close-source Model3 | no disponible | no aplica | 3,218 / 0,799 | cerrada | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: `tencent-hunyuan-community` (licencia "other"), con `extra_gated_eu_disallowed: true`, lo que implica restricciones de acceso y uso desde la Unión Europea; es necesario revisar la licencia completa antes de cualquier uso comercial.
- Riesgo de alucinación geométrica: como modelo generativo de difusión, puede producir geometrías o texturas inconsistentes con la condición de entrada; se recomienda validación humana o postprocesado.
- Idiomas limitados a inglés y chino en las etiquetas; no se garantiza soporte para otros idiomas.
- El modelo es de generación 3D, no de lenguaje: no dispone de capacidades de razonamiento textual, tool calling ni agentes.
- Tamaño del repositorio elevado (58,4 GB), con requisitos de instalación complejos (compilación de rasterizador y renderizador diferenciable).
- El repositorio es un espejo comunitario (`metalteca-tech`) con 0 descargas y 0 likes; se recomienda contrastar con el repositorio oficial de Tencent.
- No se proporcionan datos de cuantización ni de despliegue en hardware de consumo, por lo que el uso en producción requiere planificación de recursos adicional.

## Enlaces

- Hugging Face: https://huggingface.co/metalteca-tech/Hunyuan3D-2
- Repositorio oficial en Hugging Face: https://huggingface.co/tencent/Hunyuan3D-2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tencent/Hunyuan3D-2
- GitHub: https://github.com/Tencent/Hunyuan3D-2
- Página del proyecto: https://3d-models.hunyuan.tencent.com/
- Sitio web: https://3d.hunyuan.tencent.com
- Informe técnico (PDF): https://github.com/Tencent/Hunyuan3D-2/blob/main/assets/report/Tencent_Hunyuan3D_2_0.pdf
- Paper (arXiv 2501.12202): https://huggingface.co/papers/2501.12202
- Paper adicional referenciado (arXiv 2411.02293): https://arxiv.org/abs/2411.02293
- Licencia: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE.txt
- Discord: https://discord.gg/GuaWYwzKbX
