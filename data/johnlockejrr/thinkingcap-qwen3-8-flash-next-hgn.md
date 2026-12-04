# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-HGN

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-HGN es la conversión al formato nativo Halogen `.hgn` (política v2) del fine-tune BF16 `bottlecapai/ThinkingCap-Qwen3.8-Flash-Next`, publicado por el usuario `johnlockejrr`. El modelo subyacente es un post-entrenamiento de BottleCap AI sobre `Qwen/Qwen3.8-Flash-Next` de Alibaba, orientado a reducir el número de tokens de razonamiento manteniendo la precisión. Según la model card upstream, ThinkingCap genera aproximadamente un 38,5 % menos de tokens de pensamiento (rango del 22 al 51 % según benchmark) con una precisión media del 88,8 % frente al 89,8 % del base.

Este paquete no es un re-entrenamiento: reproduce los pesos del checkpoint ThinkingCap bajo la cuantización Halogen v2, con expertos enrutados en I4R, capas densas y LM head en HT4, mezcladores de hiperconexión en Q6G64 y embeddings en Q4C-P. El resultado ocupa unos 111 GiB en tres ficheros `.hgn` (tronco con MTP embebido, tabla n-gram y torre de visión opcional) y está pensado para desplegarse en `halogen-flash-server`, no en Transformers, vLLM ni llama.cpp.

Su relevancia práctica es doble: por un lado, demuestra el ecosistema de cuantización Halogen sobre arquitecturas MoE de Qwen; por otro, permite ejecutar un modelo de razonamiento con modo thinking abreviado en entornos de memoria unificada de clase Strix Halo. La licencia es la Qwen Community License 1.0, con las restricciones que ello implica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.8-Flash-Next), con MTP embebido y torre de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Halogen v2: I4R (expertos enrutados), HT4 (densas y LM head), Q6G64 (hiperconexiones), Q4C-P (embeddings), Q8G64 (MTP), FP8G (n-gram), BF16 (visión) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF ni Transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen3.8-Flash-Next, sobre el que BottleCap AI aplicó un post-entrenamiento orientado a eficiencia de tokens de razonamiento ("shorter-thinking"). ThinkingCap reduce el consumo de tokens de pensamiento entre un 22 % y un 51 % según el benchmark, con una pérdida de precisión de aproximadamente un punto porcentual (88,8 % frente a 89,8 %). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La conversión a Halogen v2 se realizó con la herramienta `bf16-to-hgn` 0.1.0 (build CUDA), perfil v2, política `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1`, especificación `hgn-spec 1.1.0`. El proceso parte de los 131 shards safetensors en BF16 del checkpoint ThinkingCap y produce tres payloads: `model.hgn` (62,11 GiB, tronco con MTP embebido), `qwen38-flash-next-ngram.hgn` (47,68 GiB, obligatorio) y `qwen38-flash-next-vision.hgn` (0,84 GiB, opcional). La verificación se ejecutó con `provenance_attested: true` y los tensores de visión se copiaron en BF16 exacto. El MTP (multi-token prediction) va dentro de `model.hgn`, sin fichero separado.

## Capacidades

- Generación de texto y razonamiento en modo thinking abreviado, con reducción de tokens de pensamiento respecto al base.
- Razonamiento multi-paso y resolución de problemas, orientado a tareas que requieren cadena de pensamiento.
- Capacidad de visión a través de la torre opcional (`HALOGEN_VISION_TOWER=1`), con pesos BF16.
- Predicción multi-token (MTP) embebida para decodificación especulativa interna.
- Tabla n-gram dedicada (FP8G) que actúa como componente auxiliar de decodificación.
- Compatibilidad con API OpenAI a través de `halogen-flash-server` en el puerto 8731.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de agente multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: el modelo está post-entrenado para generar entre un 22 % y un 51 % menos de tokens de pensamiento, lo que reduce coste y latencia en pipelines de razonamiento donde el presupuesto de salida es crítico.
- Despliegue en hardware de memoria unificada: el pack de ~111 GiB está dimensionado para clases de despliegue tipo Strix Halo, permitiendo ejecutar un MoE de gran tamaño en una única máquina sin clúster multi-GPU.
- Servicio de inferencia compatible con OpenAI: `halogen-flash-server` expone una API OpenAI en el puerto 8731, lo que facilita integrar el modelo en aplicaciones existentes que ya consumen ese contrato.
- Tareas multimodales ligeras: activando `HALOGEN_VISION_TOWER=1` se habilita la torre de visión BF16 para consultas sobre imágenes junto a texto.
- Evaluación de cuantización Halogen: el paquete sirve como referencia para comparar la política v2 (I4R/HT4/Q6G64/Q4C-P) frente al checkpoint BF16 original en términos de fidelidad y rendimiento.
- Prototipado de asistentes técnicos: la combinación de razonamiento abreviado y API estándar permite montar asistentes de análisis o soporte técnico con menor consumo de tokens de salida.
- Investigación sobre eficiencia de razonamiento: útil para estudiar el compromiso entre precisión y número de tokens de pensamiento en modelos post-entrenados para "shorter-thinking".

## Benchmarks y rendimiento

La model card upstream reporta cifras agregadas de ThinkingCap frente al base Flash-Next, pero no se incluyen tablas detalladas por benchmark en la información proporcionada.

| Metrica | ThinkingCap | Base Flash-Next |
|---|---|---|
| Reduccion media de tokens de pensamiento | ~38,5 % (rango 22–51 %) | referencia |
| Precision media | ~88,8 % | ~89,8 % |

No se han publicado resultados desglosados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Espacio en disco: ~111 GiB para los tres ficheros `.hgn` (62,11 + 47,68 + 0,84 GiB) más tokenizer y config.
- Memoria: clase de despliegue tipo Strix Halo (memoria unificada); no se especifica la VRAM mínima exacta.
- GPU recomendadas: no disponible; el runtime Halogen está orientado a aceleradores con soporte ROCm (se usan `--device /dev/kfd` y `--device /dri` en el ejemplo de Podman).
- ¿Cabe en GPU de consumo? No disponible; el tamaño del pack (~111 GiB) excede la VRAM de GPUs de consumo habituales.
- Despliegue: exclusivamente mediante `halogen-flash-server` (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.19.1`) en contenedor Podman o Docker. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-HGN | no disponible (MoE) | no disponible | `.hgn` (Halogen v2) | qwen-community-license-1.0 | halogen-flash-server |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | safetensors BF16 | qwen-community-license-1.0 | Transformers, vLLM y similares |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible (MoE) | no disponible | safetensors | qwen-community-license-1.0 | Transformers, vLLM y similares |

La diferencia principal frente a los dos anteriores es el formato: este pack solo se ejecuta en Halogen, mientras que los checkpoints BF16 funcionan en el ecosistema estándar. No se dispone de datos de benchmarks comparativos entre las tres variantes en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp, Ollama ni TGI; requieren un runtime Halogen.
- La tabla n-gram (`qwen38-flash-next-ngram.hgn`) es obligatoria y debe mantenerse junto al checkpoint.
- El paquete es una cuantización, no un re-entrenamiento; la fidelidad respecto al BF16 original depende de la política Halogen v2 y no equivale al checkpoint del publicador.
- Pérdida de precisión upstream: ThinkingCap cede aproximadamente un punto porcentual de precisión media (88,8 % frente a 89,8 %) a cambio de reducir tokens de pensamiento.
- Licencia Qwen Community License 1.0: sujeta a términos y restricciones específicas para uso comercial; revisar el fichero `LICENSE` antes de desplegar en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible; conviene verificar el `config.json` antes de asumir ventanas largas.
- El ejemplo de despliegue usa ROCm (KFD/DRI); en Docker hay que sustituir los grupos por `video` y `render`.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-HGN
- Modelo base (BF16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Blog de BottleCap AI: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Web de BottleCap AI: https://www.bottlecapai.com/
- Runtime Halogen: https://github.com/peonist-ai/halogen-flash-server
- Herramienta de conversión `bf16-to-hgn`: https://github.com/Quat3rnion/bf16-to-hgn
