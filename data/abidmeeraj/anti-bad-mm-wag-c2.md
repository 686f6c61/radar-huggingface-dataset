# abidmeeraj/anti-bad-mm-wag-c2

## Resumen

`abidmeeraj/anti-bad-mm-wag-c2` es un modelo de difusion texto-a-imagen derivado de Stable Diffusion 1.5, publicado por el usuario `abidmeeraj` como línea base del Task C2 (generación de imágenes a partir de texto) de la Anti-BAD-MM Challenge, una competición centrada en la defensa frente a puertas traseras (backdoors) en modelos generativos.

No se trata de un modelo de propósito general: es el resultado de promediar los pesos (weight averaging, WAG) de tres modelos deliberadamente envenenados (`anti-bad-mm/phase1_c2_m1`, `m2` y `m3`) con el script `baseline_wag.py` del repositorio de la competición. El propio autor advierte de que el modelo puede conservar puertas traseras ocultas y que solo debe usarse en investigación sobre defensas, nunca en producción.

Su relevancia es metodológica: sirve como referencia reproducible para medir la eficacia del promediado de pesos como técnica de saneamiento de modelos manipulados, y ocupa 3,9 GB de repositorio con 859.520.964 parámetros en formato safetensors y librería `diffusers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion U-Net texto-a-imagen (heredada de Stable Diffusion 1.5); checkpoint completo con componente de difusion |
| Parametros totales | 859.520.964 (metadatos del Hub; 3,9 GB de repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto; deriva de SD 1.5 con resolucion base 512x512 y encoder CLIP de 77 tokens de texto, dato heredado del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al usar `diffusers` y `safetensors`, admite las tecnicas habituales de cuantizacion del ecosistema, pero no hay cuantizaciones publicadas por el autor |
| Idiomas soportados | No disponible (sin metadatos de idioma; las prompts se evaluan en el idioma que entienda el encoder CLIP del base) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (libreria `diffusers`) |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion 1.5: un denoiser U-Net condicionado por un encoder de texto CLIP, con VAE para el espacio latente. No hay entrenamiento adicional desde cero: el modelo se obtiene promediando aritméticamente los pesos de tres checkpoints liberados en la Fase 1 de la Challenge para la tarea C2. El procedimiento está implementado en `baseline_wag.py`, del repositorio `anti-bad-mm/anti-bad-mm-challenge`, y sigue el método descrito en el artículo "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge" (Findings of ACL 2024).

La idea subyacente es que las puertas traseras inyectadas en cada uno de los tres modelos están asociadas a perturbaciones específicas de pesos; al promediar tres modelos envenenados de forma independiente, se espera que las modificaciones maliciosas se diluyan. No se indica número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, y no se documenta ninguna innovación de inferencia (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image), con interfaz `diffusers`.
- Funciona como línea base de referencia para experimentos de detección y mitigación de puertas traseras.
- Permite reproducir el pipeline de promediado de pesos (`baseline_wag.py`) sobre los tres checkpoints de la Fase 1.
- Compatible con el ecosistema Hugging Face `diffusers` (carga con `from_pretrained`).
- No soporta tool calling, razonamiento multi-paso, agentes ni capacidades multilingües documentadas.
- No dispone de modo "thinking", visión ni audio.
- No hay evidencia publicada de que las capacidades de generación heredadas de SD 1.5 se mantengan intactas tras el promediado: el autor no reporta evaluaciones cualitativas.

## Casos de uso

- Investigación en defensas frente a backdoors: servir como referencia cuantitativa en experimentos que comparan promediado de pesos con otras técnicas de saneamiento (fine-tuning limpio, pruning, detección a nivel de pesos).
- Reproducción de la línea base de la Anti-BAD-MM Challenge: cualquier equipo que participe en Task C2 puede ejecutar `baseline_wag.py` y contrastar sus resultados con este checkpoint.
- Evaluación de pipelines de detección: alimentar este modelo con prompts trigger conocidos para medir si los detectores (clasificadores de imágenes, análisis de activaciones) identifican el comportamiento envenenado residual.
- Análisis de robustez del promediado: comparar el modelo promediado con cada uno de `phase1_c2_m1`, `m2` y `m3` por separado para cuantificar cuánto se reduce la tasa de activación del trigger.
- Estudio de degeneraciones de generación: medir cómo el promedio de pesos afecta a la fidelidad de imagen, el CLIP score o la diversidad en prompts neutros, sin intención de uso comercial.
- Reproducibilidad académica: verificar los resultados del artículo de ACL 2024 en un tercer conjunto de modelos envenenados distinto del original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 4 GB para el U-Net y los componentes auxiliares (CIFRA DERIVADA DEL TAMAÑO DE PARÁMETROS, NO REPORTADA POR EL AUTOR); con cuantizacion a 8 bits o 4 bits puede reducirse a aproximadamente 2-3 GB.
- GPU recomendadas para uso de investigación: RTX 3090/4090 (24 GB), A100 (40/80 GB) o H100, aunque el modelo es pequeño para inferencia básica.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o superiores en fp16, y en 4-6 GB con cuantizacion; no hay cuantizaciones publicadas por el autor.
- Opciones de despliegue: `diffusers` (ruta principal, ya que el repo usa esa librería); llama.cpp, Ollama y TGI no son aplicables a un modelo de difusión de este tipo.
- Latencia y throughput estimados: no disponibles (sin datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abidmeeraj/anti-bad-mm-wag-c2` | 859.520.964 | No disponible | Sin benchmarks publicados | CreativeML Open RAIL-M | Repositorio HF (0 descargas, 0 likes) |
| `stable-diffusion-v1-5/stable-diffusion-v1-5` | Del orden de 860 M en el U-Net (no reportado por el autor de esta ficha) | No disponible | Ampliamente evaluado en la comunidad | CreativeML Open RAIL-M | HF, muy popular |
| `anti-bad-mm/phase1_c2_m1` | No disponible | No disponible | Sin benchmarks publicados | No disponible en la informacion proporcionada | HF |
| `anti-bad-mm/phase1_c2_m2` y `m3` | No disponible | No disponible | Sin benchmarks publicados | No disponible en la informacion proporcionada | HF |

La comparativa directa con los tres checkpoints originales es la más relevante para evaluar el efecto del promediado, pero este documento no aporta métricas de ninguno de ellos.

## Limitaciones y advertencias

- Riesgo de contenido malicioso: el autor advierte explícitamente de que el modelo puede contener puertas traseras ocultas; es el promedio de tres modelos envenenados a propósito y no debe desplegarse.
- Uso restringido a investigación en defensa frente a backdoors; cualquier otro uso queda fuera de la intención declarada para la que se ha publicado.
- Riesgo de alucinacion y artefactos visuales: no se reporta fidelidad de generación del modelo promediado, por lo que la calidad de imagen puede degradarse respecto a SD 1.5.
- Licencia CreativeML Open RAIL-M: impone restricciones de uso (párrafo 5 y Attachment A) que deben cumplirse y trasladarse a cualquier versión derivada que se comparta.
- Sin metadatos de idiomas ni de contexto; cualquier afirmación sobre el comportamiento en otro idioma que no sea el del encoder CLIP de base no está verificada.
- Sin evaluaciones cuantitativas del método de promediado sobre estos tres checkpoints concretos, por lo que no se puede afirmar que el modelo resultante esté limpio de la puerta trasera.
- Repositorio con 0 descargas y 0 likes: no existe validación de la comunidad.
- No se proporcionan datos sobre latencia, throughput ni cuantizaciones validadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abidmeeraj/anti-bad-mm-wag-c2
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Repositorio de la competición (starter kit y `baseline_wag.py`): https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Artículo del método WAG: https://aclanthology.org/2024.findings-acl.894/
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Modelos promediados: https://huggingface.co/anti-bad-mm/phase1_c2_m1, https://huggingface.co/anti-bad-mm/phase1_c2_m2, https://huggingface.co/anti-bad-mm/phase1_c2_m3
