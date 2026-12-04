# halt95/Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin es una cuantización de 4 bits del modelo vision-lenguaje Nemotron-3.5-Super-VL-120B-A12B-BF16 de NVIDIA, publicada por el usuario independiente halt95. El modelo original es un Mixture-of-Experts (MoE) de 120B parámetros totales con 12B activos por token, que combina capas Mamba-2, atención y MoE, junto con un codificador visual C-RADIO. Esta versión reduce el peso en disco de 232 GiB a 68 GiB y permite ejecutar el contexto completo de 1.048.576 tokens (1M) en cuatro GPU de 24 GB.

La ficha está pensada para desarrolladores que quieran desplegar un modelo multimodal de contexto largo en hardware de consumo o estaciones de trabajo con GPU Ampere/Ada. El autor reporta cifras concretas en 4x RTX 3090: 101 tok/s de decodificación a 262K de contexto, 5.082 tok/s de prefill con un prompt de 100K y 444 tok/s agregados para 8 agentes simultáneos. El motor de inferencia es Merlin, un fork de vLLM 0.33.0 optimizado para Ampere y Ada con expert parallelism, Mamba-2 RecoverSSM y decodificación especulativa MTP.

Es importante señalar que se trata de un derivado independiente: no está hecho, revisado ni respaldado por NVIDIA. La model card original de NVIDIA se conserva sin cambios como `NVIDIA-MODEL-CARD.md`. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: capas Mamba-2, atención y MoE; codificador visual C-RADIO; cabeza MTP para decodificación especulativa |
| Parametros totales | 128.958.078.472 (≈129B) |
| Parametros activos | 12B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 (grupo 128, simétrico, sin calibración); proyecciones Mamba-2 INT8; atención, expertos compartidos, routers, embeddings, `lm_head` y torre visual en BF16; KV cache FP8 E4M3 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | safetensors (63 shards, 67,9 GiB) + config.json con quantization_config; requiere vLLM/Merlin |
| Parametros totales (safetensors) | 128.958.078.472 |
| Tamano del repo | 72,9 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 |
| Libreria | vLLM (Merlin 3.0.2.4) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que intercala capas Mamba-2 (state space model) con capas de atención y capas MoE. Cada capa MoE contiene 512 expertos enrutados, de los cuales se activa un subconjunto por token, dando lugar a 12B parámetros activos sobre 129B totales. El codificador visual es C-RADIO, que alimenta un proyector multimodal para tareas image-text-to-text. Incluye una cabeza MTP (multi-token prediction) que se usa como modelo borrador en decodificación especulativa.

Esta cuantización concreta, realizada por halt95, aplica INT4 simétrico round-to-nearest con grupo 128 a los expertos enrutados (sin datos de calibración), INT8 por canal de salida a las proyecciones `in_proj`/`out_proj` de Mamba-2, y mantiene en BF16 la atención, los expertos compartidos, los routers, `conv1d`, embeddings, `lm_head` y la torre visual. La cabeza MTP usa INT4 en sus expertos enrutados e INT8 en `eh_proj`, atención y proyecciones latentes y de expertos compartidos. Unos 21K parámetros pequeños permanecen en F32 como en el modelo original. El KV cache se sirve en FP8 E4M3, configurado por el perfil del motor Merlin.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card proporcionada no incluye esos detalles.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo "thinking" (la plantilla no tiene niveles de esfuerzo; es thinking completo).
- Comprensión de imágenes y texto (image-text-to-text) mediante el codificador visual C-RADIO.
- Contexto largo de hasta 1M tokens, con soporte de hasta cinco sesiones de 262K simultáneas o una de 1M.
- Capacidades multilingües en inglés, español, francés, alemán, italiano y japonés.
- Decodificación especulativa MTP para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor reporta pruebas con 8 agentes concurrentes, lo que sugiere capacidad de servir múltiples conversaciones largas.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar un PDF escaneado de cientos de páginas y responder preguntas sobre tablas, figuras y texto gracias a su ventana de 1M tokens y al codificador visual.
- Atención al cliente automatizada multi-turno: con hasta cinco sesiones de 262K tokens en VRAM, puede mantener conversaciones largas con historial completo sin truncar contexto.
- Generación y revisión de código en pipelines: su capacidad de razonamiento y contexto largo permite analizar repositorios completos o diffs extensos, aunque el soporte de tool calling no está confirmado.
- Procesamiento de imágenes médicas o técnicas: la combinación de visión y contexto largo permite correlacionar informes textuales extensos con imágenes asociadas.
- Investigación y análisis documental multilingüe: cubre inglés, español, francés, alemán, italiano y japonés, útil para equipos internacionales que trabajan con corpus heterogéneos.
- Despliegue en estaciones de trabajo con 4 GPU de 24 GB: permite ejecutar un modelo de 129B con contexto de 1M en hardware Ampere (RTX 3090, A100, CMP 170HX) o Ada, sin necesidad de clústeres de 80 GB.
- Servicio de agentes concurrentes: el autor reporta 444 tok/s agregados para 8 agentes con thinking activado, adecuado para orquestadores de agentes que necesitan varias conversaciones simultáneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí proporciona métricas de rendimiento de inferencia medidas en 4x RTX 3090 sin NVLink a 220W, con P2P activado y el módulo opcional gpu-unlock de Zagitta, en la bench card de 2026-11-12:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 101 tok/s (rango 95,3–106,0) | 1 stream, thinking on, 261.888 tokens de prompt + 128 de salida, mediana de 3 envíos |
| Prefill | 5.082 tok/s | Prompt frío de 106.725 tokens |
| Agentes concurrentes | 444 tok/s agregados | 8 conversaciones de 16K + 8 follow-ups simultáneos de 512 tokens, thinking on |
| Pool KV | 1.856.367 tokens en VRAM | Contexto de 1M configurado, FP8 |
| Sesiones simultaneas | 1 de 1M o 5 de 262K | Medido en la versión 3.0.0 |

Las cifras corresponden a Merlin 3.0.2.1 y se trasladaron a Merlin 3.0.2.4 sin re-medición, tras una comprobación puntual en 3.0.2.2 (2026-11-21) dentro de las bandas de ±9 % en decodificación a 4K y ±3 % en prefill a 100K.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 67,9 GiB en disco; en inferencia se distribuye entre 4 GPU de 24 GB (96 GB totales), con el pool KV FP8 en VRAM.
- GPU recomendadas: 4x RTX 3090 (medido), perfiles para RTX 4090, tarjetas de estación de trabajo de 48 GB, A100 y CMP 170HX según la matriz de hardware de Merlin.
- Cabe en GPU de consumo: sí, en 4x RTX 3090 de 24 GB (Ampere, sm86) con el motor Merlin; también hay perfiles para Ada.
- Opciones de despliegue: Merlin 3.0.2.4 (fork de vLLM 0.33.0) con expert parallelism, Mamba-2 RecoverSSM y decodificación especulativa MTP. No se indica compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: 101 tok/s de decodificación a 262K de contexto; 5.082 tok/s de prefill en 100K; 444 tok/s agregados para 8 agentes.
- Requiere el módulo opcional gpu-unlock de Zagitta en el host para las cifras reportadas en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin (esta ficha) | 129B totales, 12B activos | 1M | OpenMDW 1.1 | Hugging Face, requiere Merlin/vLLM |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 129B totales, 12B activos | 1M | OpenMDW 1.1 | Hugging Face, 232 GiB, requiere hardware mayor |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Derivado independiente: no está hecho, revisado ni respaldado por NVIDIA; la responsabilidad de validación recae en el usuario.
- Cuantización sin calibración: los expertos enrutados usan INT4 round-to-nearest sin datos de calibración, lo que puede degradar la calidad frente al BF16 original; no se han publicado evaluaciones comparativas de calidad.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado tasas de alucinación específicas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de idioma: solo se declaran seis idiomas (en, es, fr, de, it, ja); el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: OpenMDW 1.1 (license: other); es necesario revisar el archivo LICENSE para confirmar las condiciones de uso comercial.
- Dependencia de hardware y software: requiere el motor Merlin (fork de vLLM) y perfiles específicos para Ampere/Ada; los perfiles Ada están en pruebas o sin probar según la model card.
- Las cifras de rendimiento se midieron en 4x RTX 3090 con un módulo opcional de host; el rendimiento en otras configuraciones puede variar.
- El contexto de 1M consume un pool KV de 1,86M tokens en VRAM; reducir el contexto o el número de sesiones simultáneas puede ser necesario en configuraciones con menos VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Repositorio del motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/models/nemotron-super-vl/benchmarks/2026-11-12/BENCH-CARD.md
- Matriz de hardware de Merlin: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/docs/merlin/hardware-matrix.md
- Módulo gpu-unlock de Zagitta: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/docs/merlin/hardware-matrix.md#optional-host-upgrade-gpu-unlock-geforce-ga102
- Discord del autor: https://discord.gg/jVDYAwdGzt
- Ko-fi del autor: https://ko-fi.com/halt95
