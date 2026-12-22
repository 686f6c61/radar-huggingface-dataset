# jinzijie-bupt/whose-gain-qwen7b-sft-mix-s2

## Resumen

whose-gain-qwen7b-sft-mix-s2 es un ajuste fino completo (full fine-tune) de Qwen/Qwen2.5-VL-7B-Instruct, publicado por el usuario jinzijie-bupt, orientado a video temporal grounding (localizacion temporal de eventos en video). El modelo forma parte del experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834), que investiga si el orden en que se presentan video y consulta de texto afecta a la precision del grounding.

El modelo tiene 8.292.166.656 parametros (aproximadamente 8,3 mil millones) y un repositorio de 16,6 GB en formato safetensors. Se entrenó mediante SFT con perdida solo sobre la respuesta, sobre 2.500 consultas de entrenamiento de Charades-STA, con un orden de entrada mixto (consulta primero cuando el hash MD5 del ID de video y la consulta es impar, fijo por ejemplo). Es relevante porque cuantifica experimentalmente una variable de protocolo (el orden de entrada) que suele pasarse por alto en la evaluacion de modelos de grounding temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language, base Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16, safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL, un transformer multimodal de vision-lenguaje con codificador visual y decodificador de lenguaje, adaptado para video-text-to-text y video temporal grounding. El ajuste fino es completo (full fine-tune) del checkpoint Qwen2.5-VL-7B-Instruct, no un adaptador.

El entrenamiento se realizo con SFT y perdida solo sobre la respuesta (answer-only loss), tasa de aprendizaje 1e-5, decaimiento coseno y 5% de warmup. Los datos se extrajeron con semilla 20261125 de 2.500 consultas de entrenamiento de Charades-STA. El orden de entrada fue mixto: consulta primero cuando el hash MD5 del ID de video y la consulta es impar, fijo por ejemplo. Se entrenó durante una epoca en cuatro GPU, un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de 8), en BF16 con FlashAttention 2 y gradient checkpointing. La semilla de orden de datos fue 2.

## Capacidades

- Video temporal grounding: localiza el intervalo de inicio y fin (en segundos, con dos decimales) de un evento descrito en texto dentro de un video.
- Generacion de texto multimodal a partir de video y texto (pipeline video-text-to-text).
- Entrada de video muestreado a 2 fps con metadatos explicitos de frames (fps, total_num_frames, duration, frames_indices, video_backend).
- Razonamiento sobre contenido visual y temporal en videos.
- Capacidad de invertir el orden de entrada (video primero o consulta primero) para reproducir el protocolo del experimento.
- Soporte de inferencia con vLLM 0.11.0 y Transformers 4.57.6 para replicar la evaluacion; el ejemplo de HF usa Transformers 5.13.0, PyTorch 2.12.1, qwen-vl-utils, decord y accelerate.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Localizacion temporal de eventos en video: dado un video y una consulta como "The person opens the door", el modelo devuelve el intervalo "start time to end time" en segundos, util para indexado y busqueda semantica de clips.
- Investigacion en protocolos de evaluacion: permite reproducir el experimento de orden de entrada (video primero frente a consulta primero) y medir el impacto en R@0.5 sobre Charades-STA.
- Generacion de anotaciones temporales para datasets de video: el modelo puede etiquetar automaticamente intervalos de eventos en videos nuevos para construir conjuntos de entrenamiento o validacion.
- Sistemas de recuperacion de momentos concretos en archivos de video largos: integrado en un pipeline que muestrea frames a 2 fps y consulta al modelo para localizar el momento relevante.
- Analisis de contenido deportivo o de vigilancia: localizar acciones concretas (apertura de puertas, gestos, eventos) en grabaciones, con salida temporal precisa al segundo.
- Evaluacion comparativa de modelos de grounding: usar el modelo como linea base en benchmarks de video temporal grounding con el parser extendido (lenient) y el estricto (strict).

## Benchmarks y rendimiento

Evaluacion en las primeras 1.000 consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, 2 fps. R@0.5 en porcentaje. La columna final muestra el parser original para comparacion.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video first | 62.9 | 62.9 | 62.9 |
| Query first | 60.8 | 60.8 | 60.8 |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 16-18 GB en BF16 para los pesos (16,6 GB de repo) mas memoria para frames de video y cache KV; no se proporcionan cifras exactas de VRAM.
- GPU recomendadas: el entrenamiento se realizo en cuatro GPU (modelo no especificado); para inferencia se uso vLLM 0.11.0, lo que sugiere GPU de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU consumer: no se confirma en la informacion disponible; con cuantizacion a 4 bits podria caber en GPU de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: vLLM 0.11.0 (usado en la evaluacion), Transformers (ejemplo oficial con qwen-vl-utils, decord y accelerate), text-generation-inference (tag endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@0.5 Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-mix-s2 | 8,3B | no disponible | 62,9 (video first) / 60,8 (query first) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | ~8B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas de grounding temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en video temporal grounding sobre Charades-STA; su rendimiento fuera de ese dominio no esta documentado.
- La precision depende del orden de entrada: 62,9 R@0.5 con video primero frente a 60,8 con consulta primero, una diferencia de 2,1 puntos que debe tenerse en cuenta en produccion.
- Riesgo de alucinacion en la localizacion temporal no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles; el prompt de ejemplo esta en ingles.
- Requiere metadatos explicitos de frames y un stack concreto (Transformers 5.13.0, PyTorch 2.12.1, qwen-vl-utils, decord, accelerate) para replicar las puntuaciones; otras versiones pueden variar los resultados.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene sus propios terminos que deben verificarse.
- Modelo de investigacion con solo 20 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.
- No se documentan capacidades de tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-mix-s2
- Articulo: https://arxiv.org/abs/2612.34834
- Repositorio de codigo: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
