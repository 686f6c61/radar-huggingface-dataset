# natalie5/SANA-Video_2.5-Reuploaded

## Resumen

SANA-Video 2.5 es un modelo generativo de vídeo y audio desarrollado por NVIDIA Labs (NVlabs) que produce clips de 5 a 15 segundos a resolución 768p (1344×768) y 24 FPS con audio estéreo sincronizado a 32 kHz, incluyendo voz, efectos de sonido, ambiente y música. El modelo escala la arquitectura de atención lineal híbrida de SANA-Video 2.0 hasta 16B parámetros (16.917.427.648 en total), combinando un flujo de vídeo de 14B con un flujo de audio de 2B entrenados de forma conjunta.

La relevancia de este modelo radica en su eficiencia: gracias a la atención lineal híbrida (proporción 3:1 entre capas lineales y softmax) y a un modelo destilado de pocos pasos (8 o 4 pasos, sin CFG), es capaz de generar vídeo con sonido más rápido que en tiempo real en una sola GPU. En una GB200 a 1344×768 con audio, un clip de 5 s tarda 2,6 s y uno de 15 s tarda 9,0 s con 8 pasos y Sol-Engine.

El repositorio, subido por el usuario natalie5 como reupload, contiene tanto el modelo base como el modelo de pocos pasos destilado, con licencia Apache 2.0 para los pesos de SANA-Video 2.5 (los componentes de terceros mantienen sus propias licencias).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SanaVideo25: backbone de atención híbrida (3:1 lineal a softmax) para vídeo + flujo de audio de 40 capas con cross-attention alineada en tiempo físico |
| Parametros totales | 16B (16.917.427.648): 14B flujo de vídeo + 2B flujo de audio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el codificador de texto Qwen3-VL-4B admite hasta 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y chino (diálogo hablado); el prompt de texto se procesa con Qwen3-VL-4B |
| Licencia | Apache 2.0 (pesos de SANA-Video 2.5); componentes de terceros con sus propias licencias |
| Formato de pesos | safetensors (tamaño del repo: 76,6 GB) |

Especificaciones adicionales del modelo:

| Componente | Detalle |
|---|---|
| Backbone de vídeo | Atención híbrida, layout de SANA-Video 2.0 (3:1 lineal a softmax) |
| Flujo de audio | 40 capas, intercambio de información con cada capa de vídeo mediante cross-attention alineada en tiempo físico |
| Codificador de texto | Qwen3-VL-4B (seis características de capas ocultas, hasta 1024 tokens) |
| VAE de vídeo | LTX-2.5 VAE (compresión 8×32×32, 128 canales) |
| VAE de audio | MiniMax-H3 waveform VAE (estéreo 32 kHz, 40 latentes por segundo) |
| Salida | 1344×768, 24 FPS, 5/10/15 s, audio estéreo 32 kHz |
| Muestreo few-step | Modelo destilado: 8 o 4 pasos, sin CFG |
| Muestreo base | 30 pasos, sampler estocástico (η = 0,6), flow shift 12 (vídeo) / 3 (audio), CFG vídeo 3 → 6, CFG audio 7 |

## Arquitectura y entrenamiento

SANA-Video 2.5 emplea una arquitectura híbrida de atención lineal y softmax en proporción 3:1 (tres capas lineales por cada capa softmax), heredada de SANA-Video 2.0. El modelo se divide en dos flujos entrenados conjuntamente: un flujo de vídeo de 14B parámetros y un flujo de audio de 2B parámetros con 40 capas que intercambia información con cada capa de vídeo mediante cross-attention alineada en tiempo físico, lo que permite que el audio generado (voz, efectos, ambiente y música) permanezca sincronizado con los fotogramas.

El pipeline utiliza Qwen3-VL-4B como codificador de texto (con seis características de capas ocultas y hasta 1024 tokens), un VAE de vídeo LTX-2.5 con compresión 8×32×32 y 128 canales, y un VAE de audio MiniMax-H3 de forma de onda a 32 kHz estéreo con 40 latentes por segundo. El repositorio incluye el modelo base (muestreo en 30 pasos con sampler estocástico, η = 0,6, flow shift 12 para vídeo y 3 para audio, CFG 3 → 6 en vídeo y 7 en audio) y un modelo de pocos pasos destilado que genera en 8 o 4 pasos sin CFG, más rápido que en tiempo real. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo y audio en una sola pasada: voz, efectos de sonido, ambiente y música se generan junto con los fotogramas y permanecen sincronizados.
- Diálogo hablado en inglés y chino, con personajes que pronuncian las líneas escritas en el prompt, en live action, animación 2D y animación 3D.
- Clips multi-plano de hasta 15 s: un solo prompt puede describir varios planos, con cortes entre ellos y consistencia de personajes y escena.
- Estructura de entrada basada en texto: prompt con estructura opcional de planos, líneas de diálogo, descripciones de sonido y música (campos `integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music`).
- Generación más rápida que en tiempo real con el modelo de pocos pasos (8 o 4 pasos, sin CFG).
- Resolución de salida 1344×768 a 24 FPS con audio estéreo de 32 kHz.
- Duración configurable de 5, 10 o 15 segundos.
- No se menciona soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Producción de vídeo publicitario y de redes sociales: generación de clips cortos de 5 a 15 s a 768p con sonido sincronizado en una sola pasada, lo que elimina la necesidad de un pipeline separado de vídeo y audio.
- Doblaje y contenido multilingüe: el modelo permite escribir diálogos en inglés o chino directamente en el prompt y genera personajes que pronuncian esas líneas, útil para versiones localizadas de vídeos.
- Prototipado rápido de escenas para cine y animación: los clips multi-plano de hasta 15 s con consistencia de personajes permiten previsualizar secuencias con varios planos y cortes a partir de un único prompt.
- Generación de vídeo con música y ambiente para fondos y bumpers: los campos de soundscape y música no diegética del prompt permiten controlar la banda sonora generada junto con la imagen.
- Creación de contenido para animación 2D y 3D: el modelo cubre live action, anime 2D y animación 3D, lo que lo hace adecuado para estudios que trabajan en varios estilos.
- Investigación en generación conjunta de audio y vídeo: la arquitectura híbrida de atención lineal con cross-attention alineada en tiempo físico y el modelo destilado de pocos pasos sirven como base para experimentos de eficiencia y destilación.
- Generación interactiva de clips en un solo GPU: al ser más rápido que en tiempo real en una GB200 (2,6 s para 5 s de vídeo, 9,0 s para 15 s con 8 pasos), es viable en flujos de trabajo con iteración rápida sobre prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de latencia: en una GB200 a 1344×768 con audio, un clip de 5 s tarda 2,6 s y uno de 15 s tarda 9,0 s (8 pasos, con Sol-Engine).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 76,6 GB en safetensors, lo que da una referencia del tamaño de los pesos en precisión de almacenamiento, pero no se especifica la VRAM necesaria según cuantización.
- GPU recomendadas: el único dato concreto es una GB200 para los tiempos de latencia indicados (2,6 s para 5 s de vídeo, 9,0 s para 15 s, 8 pasos con Sol-Engine). No se mencionan otras GPU.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: la librería indicada es `sana` (library_name: sana). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 2,6 s para un clip de 5 s y 9,0 s para uno de 15 s en una GB200 a 1344×768 con audio, 8 pasos y Sol-Engine.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card menciona SANA-Video 2.0 como el modelo previo cuya arquitectura de atención lineal híbrida se escala en esta versión (de 16B parámetros y clips de 15 s con sonido), pero no incluye cifras comparativas de rendimiento ni especificaciones detalladas de 2.0.

| Modelo | Parámetros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| SANA-Video 2.5 | 16B (14B vídeo + 2B audio) | Clips de 5–15 s, 768p, 24 FPS | Apache 2.0 (pesos) | Hugging Face (reupload) |
| SANA-Video 2.0 | No disponible | No disponible | No disponible | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo generativo de vídeo y audio, hereda los sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinación: no se documenta; en generación de vídeo el equivalente es la deriva de contenido respecto al prompt, no cuantificada en la información disponible.
- Limitaciones de contexto o idioma: el diálogo hablado solo está soportado en inglés y chino; el codificador de texto admite hasta 1024 tokens. Las duraciones están limitadas a 5, 10 o 15 s y la resolución a 1344×768.
- Restricciones de licencia: los pesos de SANA-Video 2.5 son Apache 2.0, pero los componentes de terceros (Qwen3-VL-4B, LTX-2.5 VAE, MiniMax-H3 VAE) mantienen sus propias licencias, que deben revisarse antes de uso comercial.
- Caveats para producción: el repositorio es un reupload de un usuario tercero (natalie5), no el repositorio oficial de NVlabs, con 0 descargas y 0 likes en el momento de la consulta; para producción conviene verificar la procedencia y los hashes frente al repositorio oficial. No se especifican requisitos de VRAM ni opciones de cuantización, lo que dificulta planificar el despliegue. Los tiempos de latencia publicados corresponden a una GB200 con Sol-Engine y no se extrapolan a otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/natalie5/SANA-Video_2.5-Reuploaded
- Project page: https://nvlabs.github.io/Sana/Video25/
- Paper: https://arxiv.org/abs/2611.37711
- GitHub: https://github.com/NVlabs/Sana
- Assets de demo: https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/main/Video25/media/promo/sana_video25_promo.mp4
