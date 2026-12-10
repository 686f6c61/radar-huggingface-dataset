# Lucasgitguy-co/Lucas-Image-2.1-Turbo-Q2K-SakuraEncoder

## Resumen

Lucas Image 2.1 Turbo Q2_K + Sakura encoder es un paquete de inferencia para generación de imágenes de texto (text-to-image) publicado por el usuario independiente Lucasgitguy-co. No se trata de un modelo entrenado desde cero, sino de un reempaquetado de tres componentes ya existentes: los pesos de difusión Q2_K de Unsloth derivados de Qwen-Image-2.1-Turbo, un codificador de texto de 8B modificado y cuantizado en 4 bits por Sakura, y el VAE original en bf16. El autor declara explícitamente que no ha hecho fine-tuning ni abliteración: los tres ficheros de pesos se copian byte a byte de las fuentes fijadas en `provenance.json`.

El pipeline es de clase 7B en su componente generador (el sufijo Q2_K describe la cuantización, no el número de parámetros) y emplea un codificador de texto separado de clase 8B en Q4_K_M. Conviene subrayar que no es un único GGUF combinado, sino un conjunto de tres ficheros que deben cargarse conjuntamente en una build compatible de stable-diffusion.cpp.

Su relevancia práctica es acotada pero concreta: permite ejecutar un modelo de difusión de la familia Qwen-Image en hardware modesto gracias a la cuantización de 2 bits, a costa de una posible pérdida de calidad de imagen. La licencia Qwen Research restringe el uso a investigación y evaluación no comercial, lo que limita su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (text-to-image) con codificador de texto separado de clase Qwen3-VL; pipeline de tres componentes |
| Parametros totales | 7.115.124.736 (dato real de safetensors, componente de difusión) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (pesos de difusión), Q4_K_M (codificador de texto), bf16 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License), uso no comercial de investigación y evaluación |
| Formato de pesos | GGUF (difusión y codificador de texto), safetensors (VAE) |

## Arquitectura y entrenamiento

El paquete integra tres piezas con roles diferenciados. El generador de imágenes es un modelo de difusión de clase 7B cuyos pesos provienen de Unsloth en cuantización Q2_K. El codificador de texto es un modelo de clase 8B basado en Qwen3-VL, modificado por Sakura y cuantizado en Q4_K_M (4,68 GiB). El tercer componente es el VAE original de Qwen-Image 2.1 en bf16, que realiza la decodificación latente a píxeles.

No hay entrenamiento ni re-cuantización atribuible a este publicador: sus cambios declarados se limitan a empaquetado, checksums, trazabilidad y documentación. Por tanto, las características de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) corresponden al modelo original Qwen-Image-2.1-Turbo y no se detallan en la información disponible. La innovación técnica del paquete es la reducción de huella mediante cuantización agresiva a 2 bits del componente de difusión, con el objetivo de habilitar inferencia en hardware de gama baja.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) mediante difusión latente.
- Muestreo rápido configurado para arrancar con 8 pasos, CFG 1.0, sampler Euler y el schedule sigma del modelo Turbo original.
- Codificación de prompts con un codificador de texto de clase 8B, lo que permite instrucciones textuales relativamente complejas.
- El etiquetado "uncensored" del codificador de Sakura no implica un efecto medido sobre el contenido de las imágenes; el autor no reclama tal resultado.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: integración con stable-diffusion.cpp para despliegue local multiplataforma (Windows, Linux, macOS).

## Casos de uso

- Prototipado rápido de conceptos visuales en investigación: el pipeline permite generar imágenes de referencia a 512 × 512 con 8 pasos de muestreo, adecuado para explorar ideas antes de invertir en un modelo de mayor precisión.
- Evaluación académica de cuantización extrema: sirve para estudiar el impacto de Q2_K en la calidad de imagen frente a pesos en mayor precisión, comparando salidas con el modelo base de Unsloth.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al usar GGUF y stable-diffusion.cpp, puede ejecutarse en equipos de consumo, útil para docencia y demostraciones.
- Generación de ilustraciones para investigación de contenido sensible: el codificador modificado de Sakura está pensado para entornos de estudio de contenido no apto para todos los públicos, siempre dentro del marco de la licencia de investigación.
- Pruebas de integración de pipelines de tres componentes: útil para desarrolladores que quieran validar la carga conjunta de difusión GGUF, codificador de texto GGUF y VAE en safetensors en sus propias herramientas.
- Reproducibilidad y auditoría de procedencia: los checksums SHA-256 y `provenance.json` permiten verificar que los pesos coinciden con las fuentes originales, útil en flujos de validación de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (por ejemplo, CLIP score sobre un conjunto de prompts) en la información disponible. El autor indica que `smoke-test.json` solo registra que se generó una imagen de 512 × 512 con un prompt neutro, no una evaluación de calidad ni de "uncensoring". La verificación realizada el 2026-12-08 confirma que los tres ficheros son byte-idénticos a sus fuentes fijadas (`unsloth/Qwen-Image-2.1-Turbo-GGUF@5d1f9f7` y `webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF@accbcad`), por lo que la calidad de imagen es la de esos ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,2 GB en total; con los tres componentes cargados simultáneamente se requiere espacio suficiente para difusión Q2_K, codificador Q4_K_M (4,68 GiB) y VAE bf16, más los buffers de activación. No se proporciona una cifra oficial de VRAM pico.
- GPU recomendadas: no disponible en la información proporcionada.
- GPU de consumo: el uso de GGUF y stable-diffusion.cpp sugiere compatibilidad con GPU de consumo, pero no se especifican modelos concretos ni VRAM mínima verificada.
- Opciones de despliegue: stable-diffusion.cpp con una build compatible; se documentan instrucciones paso a paso para Windows, Linux y macOS en `docs/USAGE.md`.
- Latencia y throughput: no disponibles. La configuración de 8 pasos con CFG 1.0 está orientada a reducir el coste computacional del muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucas Image 2.1 Turbo Q2_K + Sakura encoder | 7,1B (difusión) + codificador 8B | no disponible | GGUF + safetensors | qwen-research (no comercial) | Hugging Face, 504 descargas |
| unsloth/Qwen-Image-2.1-Turbo-GGUF | no disponible | no disponible | GGUF | qwen-research | Hugging Face (fuente) |
| webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF | no disponible | no disponible | GGUF | no disponible | Hugging Face (fuente) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q2_K de los pesos de difusión puede degradar la calidad de imagen; el autor lo advierte explícitamente.
- La etiqueta "uncensored" del codificador de Sakura no está respaldada por una medición del efecto sobre el contenido generado; no debe asumirse como garantía.
- Licencia Qwen Research: uso restringido a investigación y evaluación no comercial. No apta para producción comercial sin autorización adicional.
- El repositorio está etiquetado como `not-for-all-audiences`; puede generar contenido no apto para todos los públicos.
- Riesgo de sesgos y alucinaciones visuales inherente al modelo base; no se documentan evaluaciones específicas.
- Idiomas soportados no documentados; el comportamiento multilingüe de los prompts no está verificado.
- No es un modelo único: requiere cargar correctamente los tres ficheros con una build compatible de stable-diffusion.cpp; un uso incorrecto de los componentes produce fallos.
- Publicador independiente: no está respaldado por Qwen, Unsloth ni Sakura; la responsabilidad de validación recae en el usuario.
- Sin benchmarks de calidad publicados para este paquete; el smoke test solo confirma que la generación funciona.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Lucasgitguy-co/Lucas-Image-2.1-Turbo-Q2K-SakuraEncoder)
- [Fuente Unsloth](https://huggingface.co/unsloth/Qwen-Image-2.1-Turbo-GGUF)
- [Fuente Sakura y método](https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF)
- [Release original de Qwen](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo)
- [Colección de generación de imágenes](https://huggingface.co/collections/Lucasgitguy-co/image-generation-6aef2dcb213e6e1883b4c095)
- [Herramienta lvw-calibrate](https://github.com/Gitguy268/lvw-calibrate)
- Documentación interna del repo: `docs/paper.md`, `docs/paper.pdf`, `docs/citation.bib`, `docs/MODEL_INDEX.md`, `docs/USAGE.md`, `provenance.json`, `LICENSE`, `NOTICE`, `calibration/README.md`, `training/`
