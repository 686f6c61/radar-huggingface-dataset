# Lucasgitguy-co/Lucas-Image-2.1-Turbo-Q2K-SakuraEncoder

## Resumen

Lucas Image 2.1 Turbo Q2K SakuraEncoder es un paquete de inferencia para generación de imágenes por texto (text-to-image) publicado por el usuario independiente Lucasgitguy-co. No se trata de un modelo entrenado desde cero, sino de un reempaquetado de tres componentes ya existentes del ecosistema Qwen-Image-2.1-Turbo: los pesos de difusión cuantizados Q2_K de Unsloth, un codificador de texto Qwen3-VL de 8B modificado y cuantizado a 4 bits por el autor Sakura, y el VAE original en bf16. El autor declara explícitamente que no ha realizado fine-tuning ni ablación sobre estos archivos y que los pesos se copian byte a byte de las fuentes fijadas en `provenance.json`.

El paquete resuelve el problema de ejecutar un pipeline de difusión de 7B en hardware modesto mediante cuantización agresiva (Q2_K) y un codificador de texto separado de 4 bits, todo en formato GGUF compatible con stable-diffusion.cpp. Es relevante porque permite desplegar generación de imágenes de la familia Qwen en entornos consumer sin GPU de datacenter, a costa de una posible degradación de calidad por la cuantización a 2 bits de los pesos de difusión.

La arquitectura subyacente es un pipeline de difusión latente con transformer (el modelo base Qwen-Image-2.1-Turbo es de clase 7B) más un codificador de texto basado en Qwen3-VL de 8B. El contexto de texto, los idiomas soportados y los datos de entrenamiento no están disponibles en la información proporcionada. La licencia es Qwen Research License, de uso exclusivamente no comercial para investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente con transformer (Qwen-Image-2.1-Turbo) + codificador de texto Qwen3-VL 8B + VAE |
| Parametros totales | 7.115.124.736 (pesos de difusion en safetensors); el codificador de texto es de clase 8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (difusion), Q4_K_M (codificador de texto), bf16 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial de investigacion/evaluacion) |
| Formato de pesos | GGUF (difusion y codificador), safetensors (VAE) |

## Arquitectura y entrenamiento

El paquete es un pipeline de tres componentes, no un único GGUF combinado. El generador de imágenes es de clase 7B y emplea pesos de difusión cuantizados a Q2_K procedentes de Unsloth; la etiqueta Q2_K describe la cuantización, no el número de parámetros. El codificador de texto es un Qwen3-VL de clase 8B, modificado por Sakura y cuantizado a Q4_K_M (4,68 GiB), no a Q2_K. El tercer componente es el VAE original en bf16 (`qwen_image_2.1_vae_bf16.safetensors`). Los tres archivos se copian de las fuentes fijadas y el autor solo aporta empaquetado, sumas de verificación, procedencia y documentación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Sakura reporta haber modificado el codificador y cuantizado los pesos de difusión, pero su etiqueta "uncensored" no establece un efecto medido sobre el contenido de las imágenes, y este paquete no reclama tal resultado. La innovación práctica es la combinación de cuantización a 2 bits en difusión con un encoder de 4 bits para reducir el footprint, con muestreo recomendado de 8 pasos, CFG 1.0, sampler Euler y el schedule sigma de Turbo.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image).
- Pipeline de difusión latente con muestreo rápido: 8 pasos iniciales con CFG 1.0 y sampler Euler.
- Codificación de texto mediante un Qwen3-VL de 8B, lo que aporta comprensión de prompts complejos (la naturaleza multimodal del encoder no se detalla en la información disponible).
- Compatibilidad con stable-diffusion.cpp para inferencia en CPU/GPU fuera de ecosistemas propietarios.
- Etiqueta `not-for-all-audiences`, asociada a la variante Sakura; no implica una capacidad medida de generación de contenido sin restricciones.
- No se documentan tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de imagen, no un LLM de chat.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado rápido de generación de imágenes en estaciones de trabajo sin GPU de datacenter: el Q2_K de difusión y el encoder Q4_K_M reducen el footprint lo suficiente para ejecutar el pipeline con stable-diffusion.cpp en hardware consumer.
- Investigación sobre cuantización extrema en difusión: permite medir el impacto de Q2_K frente a Q4/Q8 en calidad de imagen con el mismo VAE y encoder, usando `smoke-test.json` como control de carga.
- Evaluación de encoders alternativos: al ser un pipeline de tres piezas, se puede sustituir el encoder Sakura por otro Qwen3-VL compatible para comparar el efecto del encoder en el resultado.
- Generación de imágenes en entornos aislados o sin conexión: el formato GGUF y stable-diffusion.cpp permiten desplegar sin dependencias de servicios cloud, útil en laboratorios con restricciones de red.
- Docencia y demostraciones de difusión latente: el muestreo a 8 pasos con CFG 1.0 hace viable mostrar generaciones interactivas en clase con hardware modesto.
- Reproducibilidad de pipelines: `provenance.json`, `NOTICE` y `licenses/` permiten auditar el origen de cada peso, adecuado para trabajos académicos que exigen trazabilidad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El archivo `smoke-test.json`, cuando está presente, solo registra una comprobación básica de carga y generación con prompt neutro, no una evaluación de calidad ni de uncensoring.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 8,2 GB en total; el encoder Q4_K_M pesa 4,68 GiB y el VAE en bf16 añade varios cientos de MB. El Q2_K de difusión es la pieza más ligera. La VRAM real depende del backend y del offloading; no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles en la información. Por el tamaño del pipeline, es esperable que funcione en GPUs consumer de gama media-alta, pero no se confirma.
- Cabe en GPU consumer: probablemente sí con cuantización Q2_K/Q4_K_M, aunque no hay confirmación del autor.
- Opciones de despliegue: stable-diffusion.cpp es el backend indicado; requiere una build compatible con los tres archivos. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión en este formato).
- Latencia y throughput: no disponibles. El muestreo recomendado de 8 pasos sugiere inferencia rápida, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucas Image 2.1 Turbo Q2K SakuraEncoder | 7B difusion + 8B encoder | no disponible | Q2_K / Q4_K_M / bf16 | qwen-research (no comercial) | GGUF + safetensors en HF |
| unsloth/Qwen-Image-2.1-Turbo-GGUF | 7B difusion | no disponible | GGUF (varias) | qwen-research | GGUF en HF |
| webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF | 7B difusion + encoder modificado | no disponible | GGUF | no disponible | GGUF en HF |
| Qwen/Qwen-Image-2.1-Turbo | 7B difusion | no disponible | bf16 original | qwen-research | safetensors en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q2_K de los pesos de difusión puede degradar la calidad de imagen; el propio autor lo advierte.
- La etiqueta "uncensored" de la variante Sakura no está respaldada por una medición de efecto sobre el contenido generado; este paquete no reclama tal resultado.
- Licencia Qwen Research: uso exclusivamente no comercial para investigación y evaluación. No apto para producción comercial sin licencia adicional de Qwen.
- El paquete no está respaldado por Qwen, Unsloth ni Sakura; es una publicación independiente de Lucasgitguy-co.
- Riesgo de alucinación visual y de sesgos: no se documentan evaluaciones de sesgo ni de fidelidad prompt-imagen.
- Idiomas soportados y longitud de contexto del encoder no disponibles; no se puede garantizar cobertura multilingüe.
- Etiqueta `not-for-all-audiences`: puede generar contenido no apto para todos los públicos; requiere moderación en despliegues abiertos.
- Solo 310 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.
- Es un pipeline de tres archivos, no un GGUF único; un uso incorrecto (cargar solo uno) produce fallos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Lucas-Image-2.1-Turbo-Q2K-SakuraEncoder
- Fuente Unsloth: https://huggingface.co/unsloth/Qwen-Image-2.1-Turbo-GGUF
- Fuente Sakura: https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Release original de Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Colección de generación de imágenes: https://huggingface.co/collections/Lucasgitguy-co/image-generation-6aef2dcb213e6e1883b4c095
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Documentación de uso (referenciada en la model card): docs/USAGE.md
- Informe técnico (referenciado en la model card): docs/paper.md, docs/paper.pdf, docs/citation.bib
- Índice de modelos (referenciado en la model card): docs/MODEL_INDEX.md
