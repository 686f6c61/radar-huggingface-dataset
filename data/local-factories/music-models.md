# local-factories/music-models

## Resumen

`local-factories/music-models` no es un modelo entrenado, sino un repositorio espejo de descarga que aloja copias byte a byte idénticas de ficheros publicados por ACE-Step y por el equipo Qwen (Alibaba Cloud). El autor, local-factories, declara explícitamente que no ha reentrenado, convertido ni editado ningún peso: cada fichero conserva el mismo SHA-256 que el original. El repositorio agrupa los componentes del sistema ACE-Step 1.5, un pipeline de generación musical que combina un modelo de difusión (acestep-v15-turbo, acestep-v15-xl-sft), un VAE, modelos de lenguaje de 0.6B, 1.7B y 4B (acestep-5Hz-lm) y un modelo de embeddings (Qwen3-Embedding-0.6B).

La relevancia de este repositorio es logística más que técnica: sirve como punto único de descarga para reproducir el stack ACE-Step 1.5 sin depender de múltiples revisiones de repositorios de terceros. Las licencias son mixtas por carpeta (MIT para los componentes ACE-Step, Apache-2.0 para los derivados de Qwen), lo que obliga a revisar cada subdirectorio antes de su uso comercial.

No se dispone de información sobre arquitectura detallada, parámetros totales, longitud de contexto ni idiomas soportados en la información proporcionada; la model card se limita a describir el contenido del espejo y las licencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio agrupa modelos de difusión, VAE, modelos de lenguaje y embeddings) |
| Parámetros totales | no disponible (componentes de 0.6B, 1.7B y 4B en los modelos de lenguaje; resto no disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | por carpeta: MIT (ACE-Step) y Apache-2.0 (Qwen3-Embedding-0.6B y modelos de lenguaje basados en Qwen) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propios: es un espejo. Los componentes incluidos pertenecen al sistema ACE-Step 1.5, que según la model card original combina un modelo de difusión para generación de audio musical (`acestep-v15-turbo`, `acestep-v15-xl-sft`), un VAE para codificación/decodificación latente, y modelos de lenguaje de 5 Hz (`acestep-5Hz-lm-0.6B`, `-1.7B`, `-4B`) construidos sobre modelos Qwen con licencia Apache-2.0. Se incluye además `Qwen3-Embedding-0.6B` del equipo Qwen.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de audio musical mediante modelos de difusión (según la estructura de carpetas del stack ACE-Step 1.5).
- Codificación y decodificación latente de audio mediante VAE.
- Modelado de lenguaje a 5 Hz con modelos de 0.6B, 1.7B y 4B parámetros (basados en Qwen).
- Generación de embeddings de texto con Qwen3-Embedding-0.6B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Reproducción de pipelines de generación musical: descargar los componentes del stack ACE-Step 1.5 desde un único repositorio para montar un sistema de síntesis musical completo sin depender de múltiples revisiones.
- Verificación de integridad de pesos: al conservarse el SHA-256 original, el repositorio sirve para auditar que los ficheros descargados coinciden con los publicados por ACE-Step y Qwen.
- Investigación en generación de audio: usar los modelos de difusión `acestep-v15-turbo` y `acestep-v15-xl-sft` como base para experimentos de síntesis musical condicionada.
- Búsqueda semántica sobre catálogos musicales: emplear `Qwen3-Embedding-0.6B` para indexar y recuperar descripciones, letras o metadatos mediante embeddings.
- Desarrollo de asistentes musicales: combinar los modelos de lenguaje `acestep-5Hz-lm` con el VAE y el modelo de difusión para construir interfaces de composición asistida.
- Despliegue en entornos con requisitos de licencia estrictos: al estar las licencias separadas por carpeta (MIT y Apache-2.0), es posible seleccionar únicamente los componentes compatibles con la política de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio es un espejo, no un modelo: no debe citarse como trabajo original de local-factories.
- Licencias mixtas por carpeta: es obligatorio revisar `LICENSES.md` y los ficheros `LICENSE` (MIT) y `LICENSE-APACHE` (Apache-2.0) antes de cualquier uso comercial.
- Los ficheros se proporcionan "AS IS", sin garantía de ningún tipo.
- El autor original (ACE-Step) recomienda verificar la originalidad de las obras generadas, divulgar claramente la participación de IA y obtener permisos al adaptar estilos o materiales protegidos.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- No se dispone de datos sobre rendimiento, por lo que no es posible evaluar su idoneidad en producción sin pruebas propias.

## Enlaces

- Repositorio espejo: https://huggingface.co/local-factories/music-models
- Licencias: https://huggingface.co/local-factories/music-models/blob/main/LICENSES.md
- Original ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Original acestep-5Hz-lm-0.6B: https://huggingface.co/ACE-Music/acestep-5Hz-lm-0.6B
- Original acestep-5Hz-lm-4B: https://huggingface.co/ACE-Music/acestep-5Hz-lm-4B
- Original acestep-v15-xl-sft: https://huggingface.co/ACE-Music/acestep-v15-xl-sft
- Repositorio GitHub de ACE-Step 1.5: https://github.com/ACE-Music/ACE-Step-1.5
