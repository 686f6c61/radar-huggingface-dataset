# garyswansrs/ZONOS3-Small-NVFP4

## Resumen

ZONOS3-Small-NVFP4 es un checkpoint pre-cuantizado en formato NVFP4A16 del modelo Zyphra/ZONOS3-Small, publicado por el usuario garyswansrs. Se trata de una cuantización de precisión reducida (NVFP4 E2M1 con escalas de bloque E4M3 cada 16 elementos) diseñada específicamente para servir el modelo en una única GPU mediante vLLM-Omni, con soporte para tareas de texto a voz (TTS), reconocimiento automático de voz (ASR) y audio en general.

El modelo base, ZONOS3-Small de Zyphra, emplea una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención global y una capa MoE de 256 expertos. La cuantización reduce el peso en disco de aproximadamente 122 GB en BF16 a unos 38,2 GB (9 shards), lo que facilita su despliegue en GPUs Blackwell de gama profesional o superior.

Su relevancia radica en que demuestra un flujo de trabajo práctico para servir modelos MoE de audio de gran tamaño en una sola GPU con pérdida de precisión controlada, usando el formato NVFP4 soportado nativamente por las arquitecturas Blackwell (sm_120) y el stack compressed-tensors de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (linear_attn) + atencion global + MoE de 256 expertos por capa (capas especificas no disponibles) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16 (compressed-tensors, nvfp4-pack-quantized, group size 16); pesos MoE en E2M1 con escalas E4M3 por bloque y escalas globales FP32; resto en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (9 shards, ~38,2 GB); capas MoE en formato empaquetado packed/scale/global_scale |

## Arquitectura y entrenamiento

El modelo base ZONOS3-Small de Zyphra presenta una arquitectura hibrida: usa Gated DeltaNet (una variante de atencion lineal con estado recurrente) para las capas lineales y atención global estandar para ciertas capas, además de una capa MoE con 256 expertos enrutados. Incluye también un codificador de forma de onda (`wave_encoder.safetensors`), proyecciones de router y latentes (`fc1_router_proj`, `fc2_latent_proj`), un MLP denso en la capa 0, embeddings y `lm_head`.

La cuantización de este checkpoint afecta exclusivamente a los pesos enrutados del MoE: `gate_up_proj` se mapea a `w13_weight_packed`, `scale` y `global_scale`, y `down_proj` a `w2_weight_packed`, `scale` y `global_scale`, con formato NVFP4 (E2M1) y bloque de grupo de 16. El resto de componentes (Gated DeltaNet, atención global, MLP denso de capa 0, routers, proyecciones latentes, embeddings, `lm_head` y el codificador de forma de onda) se mantiene en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de voz (TTS) y reconocimiento automático de voz (ASR) por los tags del modelo y el base del que parte.
- Procesamiento de audio: el modelo incluye un codificador de forma de onda (`wave_encoder`), lo que indica capacidades de representación y generación de audio.
- Razonamiento y generación de texto propio del LLM subyacente (capacidades heredadas de ZONOS3-Small, no detalladas en la información disponible).
- MoE con 256 expertos, lo que permite alta capacidad paramétrica con activación dispersa.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Atención al cliente con voz sintetizada: desplegar el modelo en un servicio TTS de baja latencia para generar respuestas habladas en tiempo real en un canal de soporte; la cuantización NVFP4 permite servir el modelo en una sola GPU Blackwell.
- Transcripción de llamadas automática (ASR): usar la capacidad de reconocimiento de voz para convertir grabaciones o flujos de audio en tiempo real en texto para análisis posterior o moderación.
- Generación de audiolibros y locuciones: producir narraciones de texto largo aprovechando la arquitectura MoE para mantener calidad de voz; la reducción a ~38 GB hace viable el despliegue en infraestructura de un único nodo.
- Pipeline de doblaje o subtitulado: combinar ASR y TTS dentro de un mismo servicio para transcribir, traducir y resintetizar audio en un flujo automatizado.
- Sistemas de asistente de voz embebido: integrar el modelo en asistentes conversacionales con voz que requieran despliegue on-premise con vLLM-Omni.
- Investigación en modelos de audio cuantizados: estudiar el impacto de NVFP4 (E2M1 + escalas E4M3 por grupo de 16) en tareas de audio comparando contra el modelo base en BF16.
- Generación de datos sintéticos de voz: producir corpus de audio para entrenamiento o aumentación de datos en modelos de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~40,3 GiB para los pesos del modelo según la model card (frente a ~122 GB en BF16). La memoria total requerida incluirá además overhead de KV cache y activaciones, no disponible en la información.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (sm_120), que es la plataforma en la que fue probado; otras GPUs Blackwell con capacidad de NVFP4 y al menos ~48 GB de VRAM serían compatibles por arquitectura.
- Cabe en GPUs de consumo: no hay confirmación de que quepa en RTX 4090 (24 GB) u otras consumer; ~40,3 GiB de pesos excede la VRAM de la RTX 4090.
- Opciones de despliegue: vLLM-Omni (el stack probado y mencionado por el autor) sobre vLLM con soporte de compressed-tensors y NVFP4; llama.cpp, Ollama y TGI no están mencionados en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| garyswansrs/ZONOS3-Small-NVFP4 | Cuantizacion NVFP4A16 de ZONOS3-Small | No disponible | No disponible | Apache-2.0 | safetensors (~38,2 GB) | Pensado para vLLM-Omni en GPU Blackwell; validado en RTX PRO 6000 |
| Zyphra/ZONOS3-Small | Modelo base BF16 | No disponible | No disponible | No disponible en la informacion | safetensors (~122 GB) | Mayor precision, mayor huella de memoria |
| Otros modelos de audio comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No hay comparables citados en la informacion |

## Limitaciones y advertencias

- La cuantización NVFP4 introduce error de cuantización en los pesos MoE; no se han publicado métricas de degradación frente al modelo base en BF16.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no caracterizado para este checkpoint.
- Idiomas soportados: no disponibles; no se debe asumir cobertura multilingüe.
- La arquitectura NVFP4 (E2M1/E4M3) requiere GPUs compatibles (Blackwell, sm_120) y stacks que soporten compressed-tensors con NVFP4; no es portable a GPUs anteriores sin reconversión.
- El recuento de parámetros del repositorio no está verificado; no conviene inferir tamaño de pesos o VRAM a partir de ese dato.
- El repositorio tiene un número de descargas y likes muy bajo (55 y 0), lo que indica un uso limitado y poca validación comunitaria.
- No se han publicado datos de latencia, throughput, ni evaluación de calidad en TTS/ASR.
- Licencia Apache-2.0 declarada en el repo, pero la licencia del modelo base no figura en la información proporcionada; conviene verificar antes de uso comercial en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/garyswansrs/ZONOS3-Small-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
