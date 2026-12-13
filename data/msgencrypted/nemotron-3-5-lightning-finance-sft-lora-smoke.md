# MSGEncrypted/nemotron-3.5-lightning-finance-sft-lora-smoke

## Resumen

`nemotron-3.5-lightning-finance-sft-lora-smoke` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicado por el usuario MSGEncrypted. El adaptador se ha entrenado sobre una mezcla de datos del dominio financiero (`finance`) y está pensado para inyectar conocimiento y estilo de ese dominio en el modelo base sin reentrenar los pesos completos. El nombre incluye el sufijo `smoke`, y la propia model card lo describe como un "experimento emparejado" (matched experiment) y no como una submission de competición.

El interés técnico del artefacto es doble: por un lado, demuestra un flujo de trabajo de post-entrenamiento reproducible con la herramienta Halo (White Circle) sobre hardware Modal (8× H100 80GB); por otro, publica las curvas de pérdida y una evaluación con lm-eval 0.4.13 que, aunque limitada, permite ver el efecto del ajuste (pérdida held-out de 1,2614 a 0,6521 en el paso 8 de 10). El entrenamiento es extremadamente corto (10 pasos, 0,08 h de reloj de pared), por lo que debe interpretarse como una prueba de concepto más que como un adaptador listo para producción.

La relevancia actual radica en que ilustra el patrón habitual de adaptación de dominio sobre modelos grandes tipo MoE mediante LoRA de rango 32, con una receta concreta (alpha 64, learning rate 1e-4, scheduler coseno, sin packing) y unos resultados de evaluación que, siendo honestos, no muestran mejoras medibles en los benchmarks financieros seleccionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `nemotron_h` (modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B) |
| Parametros totales | no disponible (el recuento del Hub está sin verificar; no se debe inferir del tamaño de pesos) |
| Parametros activos | no disponible (el modelo base se denomina 30B-A3B, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length` 2048, pero no se especifica el contexto nativo del base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | other (heredada del modelo base NVIDIA; términos no detallados) |
| Formato de pesos | safetensors (adaptador LoRA, 58,8 GiB según la model card) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, cuya arquitectura se etiqueta como `nemotron_h` (familia Nemotron de NVIDIA, presumiblemente MoE híbrida, aunque la model card no detalla la arquitectura interna). El adaptador tiene rango `lora_r=32`, `lora_alpha=64` y se inyecta en los módulos `q_proj, k_proj, v_proj, o_proj, in_proj, out_proj, up_proj, down_proj`, es decir, cubre tanto atención como proyecciones MLP y las proyecciones de entrada/salida del bloque MoE.

El entrenamiento consistió en 1 época con `max_steps=10`, batch por dispositivo 1, acumulación de gradiente 4, learning rate 1e-4 con scheduler coseno y 2 pasos de warmup, `max_length=2048`, sin packing y semilla 42. Se ejecutó en 8× NVIDIA H100 80GB (Modal) con un tiempo de reloj de 0,08 h y un pico de memoria de 14,3 GiB. Los datos de entrenamiento provienen de un único fichero `finance_nemotron_document_grounded.ready.messages.jsonl` con 3.359 filas y 8,8 MiB, en formato de mensajes conversacionales. No se documenta RLHF ni DPO; es SFT puro con LoRA. La model card advierte que los benchmarks de evaluación están catalogados como `train_policy: never` y no formaron parte de la mezcla, aunque aclara que esto es una afirmación sobre la selección y no una auditoría de decontaminación por n-gramas.

## Capacidades

- Generación de texto conversacional en inglés (`text-generation`, `conversational`).
- Ajuste orientado al dominio financiero (document-grounded), según la mezcla de entrenamiento.
- Herencia de las capacidades del modelo base Nemotron 3.5 Lightning (razonamiento, código, matemáticas, tool calling, etc.), aunque la model card no las detalla explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del base, no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado (`language: en`).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Prueba de concepto de adaptación de dominio: usar el adaptador como plantilla para validar un pipeline de SFT con LoRA sobre Nemotron 3.5 Lightning antes de escalar a un entrenamiento completo con más pasos y datos.
- Experimentación académica con Halo: reproducir el flujo `compose_config.py` + `modal run` para comparar recetas de post-entrenamiento sobre el mismo modelo base con semillas y ajustes emparejados.
- Investigación sobre evaluación de adaptadores: analizar por qué un descenso de pérdida held-out (1,2614 → 0,6521) no se traduce en mejoras en benchmarks financieros (BoolQ, MMLU macro/micro/contabilidad), útil para estudiar sobreajuste y métricas.
- Generación de borradores financieros en inglés: con cautela, el adaptador puede emplearse para redactar resúmenes o respuestas document-grounded en un entorno controlado, dado el ajuste sobre 3.359 ejemplos financieros.
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero (58,8 GiB en disco, pero entrenable con 14,3 GiB de pico en H100), sirve como punto de partida para merges o para continuar el entrenamiento con más datos.
- Docencia y divulgación: ejemplo didáctico de cómo se estructura una model card de un adaptador LoRA con curvas de entrenamiento, hiperparámetros y evaluación reproducible.

## Benchmarks y rendimiento

Evaluación con lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, sin chat template aplicado. Las filas marcadas con `(limit)` usan un subconjunto reducido (`--limit`) y están excluidas del `model-index`.

| Benchmark | Split | n | Shots | Métrica | Tuned | Base | Δ |
|---|---|---:|---:|---|---:|---:|---:|
| BoolQ | validation | 5 | 0 | acc | 0,8000 (limit) | 0,8000 | +0,0000 |
| MMLU (HS macroeconomía) | test | 5 | 0 | acc | 0,8000 (limit) | 0,8000 | +0,0000 |
| MMLU (HS microeconomía) | test | 5 | 0 | acc | 0,8000 (limit) | 0,8000 | +0,0000 |
| MMLU (professional accounting) | test | 5 | 0 | acc | 0,8000 (limit) | 0,8000 | +0,0000 |

Pérdida held-out: base 1,2614; última evaluación (paso 8 de 10) 0,6521; Δ −0,6093. El checkpoint final no se evaluó en este split. La model card no evalúa significancia estadística. Throughput de entrenamiento: 1.267 tokens/s en el último paso; pico de memoria 14,3 GiB.

## Requisitos de hardware

- VRAM para inferencia: no disponible con precisión; el adaptador debe cargarse sobre el modelo base BF16, cuyo tamaño completo no se especifica en la información. El pico de memoria durante el entrenamiento LoRA fue de 14,3 GiB en H100, pero eso no es representativo de la inferencia del modelo completo.
- GPU recomendadas: el entrenamiento se realizó en 8× NVIDIA H100 80GB (Modal). Para inferencia del base BF16 se necesita hardware de clase数据中心 (A100/H100 o superior); no se documentan requisitos exactos.
- ¿Cabe en GPU de consumo? No disponible. Dado el tamaño del repo (63,2 GB) y del adaptador (58,8 GiB), es improbable que quepa en GPUs de consumo sin cuantización agresiva, pero no se confirma.
- Opciones de despliegue: PEFT + Transformers (`AutoPeftModelForCausalLM`), tal como muestra la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible para inferencia. Solo se reporta throughput de entrenamiento (1.267 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `MSGEncrypted/nemotron-3.5-lightning-finance-sft-lora-smoke` | no disponible (adaptador LoRA sobre 30B-A3B) | no disponible | other | Hugging Face (0 descargas) | Adaptador SFT de dominio financiero, entrenamiento smoke de 10 pasos |
| `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` | no disponible (denominación 30B-A3B) | no disponible | other (NVIDIA) | Hugging Face | Modelo base sin ajuste de dominio |
| Alternativas de dominio financiero comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información de modelos comparables en la búsqueda |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Es un "matched experiment" y no una submission de competición; el autor lo declara explícitamente.
- Entrenamiento de solo 10 pasos (0,08 h), por lo que el adaptador es un smoke test y no un ajuste de dominio consolidado.
- Los benchmarks reportados usan `--limit` (n=5) y no muestran mejora alguna frente al base; no hay evidencia de ganancia en tareas financieras.
- No se realizó evaluación de seguridad ni red-teaming.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- Licencia `other` heredada del base NVIDIA: es imprescindible revisar los términos del modelo base antes de cualquier uso comercial.
- Riesgo de alucinación: no evaluado; al ser un adaptador sobre un LLM, el riesgo persiste y no se mitiga con este ajuste.
- Sesgos: no documentados; se heredan los del modelo base.
- El checkpoint final no fue evaluado en el split held-out (solo el paso 8 de 10).
- El recuento de parámetros del Hub está sin verificar; no se debe inferir tamaño ni VRAM a partir del tamaño de pesos.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MSGEncrypted/nemotron-3.5-lightning-finance-sft-lora-smoke
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Halo (White Circle): https://whitecircle.com/halo/competition
- Imagen de entrenamiento: `public.ecr.aws/whitecircle/halo:hopper-1.3.1`
- Resultados de evaluación crudos: `./eval` (en el repositorio)
- Curvas de entrenamiento: `halo/training.png` (en el repositorio)
- Metadatos y YAML de Halo: `halo/` (en el repositorio)
