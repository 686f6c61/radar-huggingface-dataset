# JRamirez-UAB/Nemotron-3.5-Super-VL-120B-A12B-EXL3-2.25bpw-VL-96GB

## Resumen

Este repositorio contiene una cuantización EXL3 no oficial, realizada por la comunidad (JRamirez-UAB), del modelo multimodal NVIDIA Nemotron-3.5-Super-VL-120B-A12B. Se trata de un modelo de razonamiento con arquitectura MoE híbrida (Mamba + atención), 120.000 millones de parámetros totales y 12.000 millones activos por token, del que aquí se cuantiza el backbone de texto a ~2,25 bits por peso mientras se mantiene la torre de visión en BF16. El resultado ocupa 38,8 GB y cabe en una única GPU de 96 GB, lo que permite servir el modelo completo con vLLM en hardware profesional de una sola tarjeta.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo multimodal de 120B con contexto nativo de 1.048.576 tokens en una sola RTX PRO 6000 Blackwell (96 GB). El autor documenta métricas de rendimiento medidas en ese hardware: 68 tok/s de decodificación con una sesión, 1757 tok/s de prefill a 966.492 tokens y una batería de pruebas de razonamiento (48/48), tool calling (20/20) y visión (5/5).

Es importante subrayar que no es un lanzamiento oficial de NVIDIA: es una redistribución cuantizada de los pesos originales bajo la licencia OpenMDW 1.1, con código remoto de NVIDIA incluido para `trust_remote_code` y un plugin propio (`vllm-quantpack`) necesario para servir el modelo en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba + atención (NemotronH Omni, `NemotronH_Omni_Reasoning_V3`), con torre de visión RADIO ViT |
| Parametros totales | 120B (modelo base); 19.368.814.088 parámetros reportados en safetensors del repo cuantizado |
| Parametros activos | 12B por token (solo si es MoE) |
| Longitud de contexto | 1.048.576 tokens nativos (sin YaRN) |
| Tipos de cuantizacion | EXL3 ~2,25 bpw en backbone de texto; BF16 en torre de visión; KV cache en fp8 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement v1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (5 shards EXL3 + `vision-vl.safetensors` BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de tipo MoE con capas Mamba y de atención (NemotronH), diseñado por NVIDIA para razonamiento multimodal. La variante aquí publicada conserva la configuración "omni" (`nemotron_h_omni`) con `llm_config` y `vision_config` separados, e incluye una cabeza MTP (multi-token prediction) para decodificación especulativa. Solo 11 de las 88 capas portan caché KV; el resto son estado Mamba, lo que reduce drásticamente el consumo de VRAM asociado al contexto y permite manejar una bolsa de KV de aproximadamente 10,7 millones de tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La cuantización EXL3 se aplica con asignación de bits por tensor (`quantization_config.json`), mientras que la torre de visión (RADIO ViT + proyector `mlp1` + `vision_final_layernorm`) se mantiene en BF16. El repositorio incluye dos parches para habilitar MTP: un fix del almacén MoE EXL3 y un fix del `lm_head` EAGLE de vLLM.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito (etiquetas think) y una mediana de 844 tokens de razonamiento en las pruebas del autor.
- Comprensión de imágenes en modo image-text-to-text: OCR, lectura de gráficas, capturas de pantalla y comparación de dos imágenes.
- Tool calling y function calling, validado con una petición real de opencode (20/20).
- Uso como agente de sistemas (Linux sysadmin) y de codificación, con ejecución real de herramientas.
- Contexto ultralargo de hasta 1.048.576 tokens, con recuperación de aguja en pajar validada hasta 966.492 tokens.
- Decodificación especulativa mediante MTP (1,86–3,03 tokens por paso).
- Capacidades multilingües: no disponibles en la información proporcionada (las trazas del autor están en español).

## Casos de uso

- Agente de administración de sistemas Linux: el modelo puede interpretar capturas de `systemctl`, listados de procesos y reglas de firewall, y ejecutar acciones mediante tool calling, gracias a su combinación de visión y contexto largo.
- Asistente de codificación en terminal: integrado en opencode o herramientas similares, soporta peticiones reales con ejecución de herramientas y razonamiento intermedio, adecuado para tareas de depuración y edición multi-archivo.
- Análisis de documentos e imágenes extensos: con 1M de tokens de contexto puede procesar manuales, logs o capturas encadenadas sin truncar, manteniendo coherencia entre turnos.
- Auditoría de configuraciones: lectura de capturas de pantalla de paneles de administración y verificación de reglas de red o servicios, útil en entornos donde no hay acceso directo por API.
- Razonamiento verificable en dominios técnicos: aritmética, divisibilidad, lógica, subredes y systemd, con respuestas comprobables (48/48 en la batería del autor).
- Automatización de soporte técnico multi-turno: conversaciones largas con contexto de sistema y adjuntos de imagen, desplegado con vLLM y batching continuo.
- Evaluación de cuantizaciones en hardware de una sola GPU: referencia práctica para equipos que quieran medir el impacto de EXL3 2,25 bpw frente a BF16 en tareas multimodales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Razonamiento corto (48 problemas comprobables) | 48/48, mediana 844 tokens de razonamiento |
| Tool calling (petición real de opencode) | 20/20 |
| Visión (batería sintética) | 5/5 |
| Decodificación, 1 sesión (sin MTP) | 68,0 tok/s |
| Decodificación, 2 sesiones | 94,7 tok/s |
| Decodificación, 4 sesiones | 130,1 tok/s |
| Decodificación, 8 sesiones | 188,5 tok/s |
| Decodificación con MTP 1 | ≈69–83 tok/s (1,86 tokens/paso) |
| Decodificación con MTP 3 | ≈72–84 tok/s (3,03 tokens/paso) |
| Prefill a 966.492 tokens | ≈1757 tok/s (TTFT 550 s) |
| Recuperación de aguja larga | 8/8 a 64–128k; 7/8 a 256k/512k; 5/8 a 966.492 |
| Divergencia KL frente a BF16 | no medida (la referencia BF16 de 232 GB no cabe en las GPUs disponibles) |

## Requisitos de hardware

- VRAM estimada: 38,8 GB de pesos (36,2 GiB) más caché KV fp8; probado en una GPU de 96 GB.
- GPU recomendada: una RTX PRO 6000 Blackwell Server Edition de 96 GB (limitada a 300 W), único hardware validado.
- No cabe en GPUs de consumo de 24 GB ni de 48 GB según la configuración publicada; el autor menciona la etiqueta 48 GB pero solo valida 96 GB.
- Despliegue: vLLM 0.31.0 con torch 2.13.0, exllamav3 1.5.1 y el plugin `vllm-quantpack` 0.1.0 (en PyPI); requiere `trust_remote_code` y el código remoto de NVIDIA incluido.
- Latencia y throughput: 68 tok/s en una sesión y 188,5 tok/s con ocho sesiones; prefill de 1757 tok/s a ~966k tokens con TTFT de 550 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (EXL3 2,25 bpw) | 120B totales / 12B activos | 1.048.576 | OpenMDW 1.1 | Hugging Face, cuantización comunitaria |
| NVIDIA Nemotron-3.5-Super-VL-120B-A12B BF16 (base) | 120B totales / 12B activos | 1.048.576 (según base) | OpenMDW 1.1 | Hugging Face, oficial de NVIDIA |
| Alternativas de mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Cuantización no oficial: no es un lanzamiento de NVIDIA y no se ha medido la divergencia KL frente al BF16 de referencia, por lo que el impacto real de los 2,25 bpw es desconocido.
- Solo se ha validado en una RTX PRO 6000 Blackwell de 96 GB con vLLM 0.31.0 y el plugin `vllm-quantpack`; otros stacks o GPUs pueden no funcionar.
- La recuperación de contexto largo degrada con la longitud: 5/8 a 966.492 tokens frente a 8/8 a 64–128k.
- Riesgo de bucles de repetición: la model card menciona pruebas de repetición, aunque el texto disponible se corta y no detalla resultados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; las pruebas están sesgadas hacia español y administración de sistemas.
- Licencia OpenMDW 1.1: permite modificación y redistribución, pero debe conservarse el acuerdo y los avisos de NVIDIA; conviene revisar los términos para uso comercial.
- El código remoto de NVIDIA requiere `trust_remote_code`, lo que implica ejecutar código no auditado por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/JRamirez-UAB/Nemotron-3.5-Super-VL-120B-A12B-EXL3-2.25bpw-VL-96GB
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B
- Plugin vLLM: https://github.com/jramirez-uab/vllm-quantpack
- opencode: https://opencode.ai
- Paper referenciado en tags: arXiv:2406.11235
