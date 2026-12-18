# DepraAI/ltx-video-2b

## Resumen

LTX-Video 2B (versión 0.9.8 distilled) es un modelo de generación de vídeo a partir de texto desarrollado originalmente por Lightricks y publicado bajo la licencia ltxv-open-weights. El repositorio analizado, DepraAI/ltx-video-2b, es un espejo no oficial creado por el usuario DepraAI para que la aplicación BekAI pueda descargar el modelo; los pesos son idénticos bit a bit al original, con el mismo SHA256, y no han sido modificados.

El modelo cuenta con aproximadamente 2.000 millones de parámetros y se distribuye en un único archivo safetensors de 6,3 GB. La variante "distilled" está optimizada para reducir el número de pasos de muestreo necesarios durante la inferencia, lo que permite generar vídeo con menor coste computacional que el modelo base. Es relevante porque ofrece una alternativa abierta (open weights) para generación de vídeo texto-a-vídeo en un rango de tamaño que puede ejecutarse en GPUs de consumo alto.

La información técnica disponible en el repositorio es mínima: se trata de un mirror con la model card traducida al turco y sin especificaciones detalladas de arquitectura, entrenamiento o benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para vídeo, según nomenclatura LTX-Video) |
| Parámetros totales | aproximadamente 2.000 millones (indicado en el nombre "2b") |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | ltxv-open-weights |
| Formato de pesos | safetensors (archivo `ltxv-2b-0.9.8-distilled.safetensors`, 6.340.744.492 bytes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la documentación proporcionada. Por la nomenclatura del modelo (LTX-Video de Lightricks) se trata de un modelo de difusión para generación de vídeo, pero el repositorio no incluye detalles sobre el tipo de transformer, mecanismos de atención ni diseño del VAE. La variante "0.9.8 distilled" indica que ha sido destilada para reducir el número de pasos de inferencia, aunque no se documenta la metodología de destilación.

Tampoco se dispone de datos sobre el conjunto de entrenamiento, número de tokens o clips de vídeo utilizados, composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card del mirror solo documenta el origen de los pesos y la verificación SHA256 respecto al repositorio original Lightricks/LTX-Video.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), según la naturaleza del modelo LTX-Video.
- Variante destilada orientada a inferencia con menos pasos de muestreo.
- Capacidades de imagen-a-vídeo, control de movimiento u otras modalidades: no disponible en la información proporcionada.
- Soporte de tool calling o function calling: no aplica / no disponible.
- Soporte de agentes o razonamiento multi-paso: no aplica / no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de clips cortos para redes sociales: el modelo puede producir vídeos breves a partir de descripciones textuales, adecuado para creadores que necesitan material de apoyo sin depender de servicios en la nube.
- Prototipado de escenas en preproducción audiovisual: permite generar borradores de planos a partir de guiones para validar ideas antes de rodar.
- Creación de fondos animados para webs y presentaciones: útil para generar loops o clips decorativos sin licencias de stock.
- Investigación en generación de vídeo: al ser un modelo abierto con pesos públicos, sirve como base para experimentos de fine-tuning, destilación o evaluación de técnicas de difusión.
- Integración en aplicaciones móviles o de escritorio: el mirror existe precisamente para que la app BekAI pueda descargar el modelo, lo que indica un uso previsto de inferencia local o en dispositivo.
- Generación de vídeo publicitario de bajo coste: para pequeñas empresas que necesitan piezas cortas sin contratar producción.
- Educación y demostraciones: material visual generado para explicar conceptos en vídeos formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en precisión original (6,3 GB en disco, probablemente fp16/bf16), se estima un consumo de al menos 8-12 GB de VRAM solo para cargar los pesos, más memoria adicional para activaciones y el decodificador de vídeo. No hay cifras oficiales disponibles.
- GPU recomendadas: no disponible en la documentación. Por tamaño, cabría esperar compatibilidad con GPUs de 16 GB o más (RTX 4080/4090, A10, L4), pero no está confirmado.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y posiblemente en RTX 3090/4080; no confirmado.
- Opciones de despliegue: no disponible. Al ser un modelo de difusión de vídeo, no es compatible con vLLM, llama.cpp ni Ollama (orientados a LLM). Se requeriría el pipeline específico de LTX-Video (Diffusers u otro).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-Video 2B (este) | ~2B | no disponible | ltxv-open-weights | Hugging Face (mirror y original) |
| Modelos comparables de vídeo abierto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial; la fuente autorizada es Lightricks/LTX-Video. Para producción se recomienda descargar desde el repositorio original.
- La licencia ltxv-open-weights no es una licencia estándar (no es Apache, MIT ni CC); es necesario revisar los términos exactos en el repositorio original antes de cualquier uso comercial.
- No se documentan sesgos conocidos, pero los modelos de difusión de vídeo suelen heredar sesgos de sus datasets de entrenamiento (no verificable con la información disponible).
- Riesgo de alucinación visual y artefactos en la generación de vídeo: inherente a los modelos de difusión; no cuantificado en esta ficha.
- No se especifican idiomas soportados para los prompts; se desconoce si funciona igual de bien en castellano que en inglés.
- La model card está en turco y es extremadamente escueta; no hay guía de uso, prompts recomendados ni parámetros de inferencia documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio del mirror: https://huggingface.co/DepraAI/ltx-video-2b
- Repositorio original: https://huggingface.co/Lightricks/LTX-Video
- Archivo de pesos original (commit referenciado): https://huggingface.co/Lightricks/LTX-Video/blob/8984fa25007f376c1a299016d0957a37a2f797bb/ltxv-2b-0.9.8-distilled.safetensors
