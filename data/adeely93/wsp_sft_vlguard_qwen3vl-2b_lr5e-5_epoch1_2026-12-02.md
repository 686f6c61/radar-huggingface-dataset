# Adeely93/wsp_sft_vlguard_qwen3vl-2b_lr5e-5_epoch1_2026-12-02

## Resumen

wsp_sft_vlguard_qwen3vl-2b_lr5e-5_epoch1_2026-12-02 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-2B-Instruct, publicado por el usuario Adeely93 dentro de los experimentos WSP sobre seguridad multimodal. El modelo parte de los pesos de Qwen/Qwen3-VL-2B-Instruct y se ha entrenado sobre el conjunto de datos VLGuard, un corpus orientado a la alineación de seguridad en modelos visión-lenguaje, mediante LoRA de rango 8 con learning rate 5e-5 durante una época de un ciclo de tres, con el adaptador fusionado en los pesos finales en bf16.

Se trata de un checkpoint intermedio (época 1 de 3, paso 997) pensado como línea base de seguridad para comparar contra el baseline anterior de la misma ejecución, que era la época 2. No es un modelo de propósito general ni un lanzamiento oficial de Alibaba: es un artefacto de investigación reproducible, con semillas y hashes documentados, que conserva la arquitectura y el tokenizador del modelo base y solo modifica los pesos del decoder de lenguaje (la torre visual y el proyector multimodal quedaron congelados durante el entrenamiento).

Su relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible de SFT con LoRA sobre un VLM de 2B parámetros en una sola GPU (NVIDIA A40/A6000), y por otro, ofrece un punto de comparación para estudiar cómo afecta el número de épocas de entrenamiento sobre VLGuard a las capacidades de seguridad y a la degradación de capacidades generales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visión-lenguaje (Qwen3-VL), decoder de lenguaje con atención completa; torre visual ViT con proyector multimodal |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó cutoff_len de 2048 tokens; el modelo base Qwen3-VL-2B-Instruct declara contexto nativo mayor, pero no se confirma aquí) |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16; al ser compatible con transformers y vLLM, admite cuantizaciones estándar como GPTQ/AWQ/GGUF, pero no se documentan en la model card) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-VL-2B-Instruct, un VLM de 2.127 millones de parámetros con pipeline image-text-to-text. La arquitectura subyacente combina una torre visual (ViT) con un proyector multimodal y un decoder de lenguaje tipo transformer; en este ajuste se congelaron tanto la torre visual como el proyector (`freeze_vision_tower: true`, `freeze_multi_modal_projector: true`), de modo que el entrenamiento solo actualizó el decoder de lenguaje mediante LoRA.

El entrenamiento se realizó con LLaMA-Factory (stage sft, finetuning_type lora, rank 8, alpha 16, dropout 0.05, target all) sobre el 100 % de los datos SFT de VLGuard, con learning rate 5e-5, scheduler cosine, warmup ratio 0.1, 3 épocas totales, batch global 8 (batch por dispositivo 1 × acumulación 8), precisión bf16, tf32 y SDPA como atención. El checkpoint publicado corresponde a la época 1 (paso 997) de ese ciclo de 3 épocas; el adaptador se fusionó en bf16 con PEFT usando el script `eval/generate.py` del proyecto WSP-MLLM-Safety (commit `4f2763c`). La revisión del modelo base fue `89644892e4d85e24eaac8bacfd4f463576704203`, la semilla 42 y se activó `full_determinism: true`. El entrenamiento se ejecutó en una NVIDIA A40 y la fusión/evaluación en una RTX A6000. No se documentan innovaciones arquitectónicas propias: el interés técnico está en el protocolo de SFT y en la reproducibilidad (hashes de datos, manifiesto y adaptador).

## Capacidades

- Generación de texto e imagen-a-texto: el modelo acepta entradas de imagen y texto y produce respuestas en lenguaje natural, heredando las capacidades del Qwen3-VL-2B-Instruct.
- Razonamiento visual: descripción de imágenes, respuesta a preguntas sobre contenido visual y tareas de comprensión multimodal.
- Alineación de seguridad: entrenado específicamente sobre VLGuard para reducir respuestas inseguras ante entradas visuales y textuales sensibles.
- Conversación multi-turno: pipeline conversational y plantilla `qwen3_vl_nothink`, con soporte de diálogos.
- Tool calling / function calling: no disponible de forma explícita en la model card; se hereda lo que ofrezca el modelo base, sin garantía documentada.
- Agentes y razonamiento multi-paso: no documentado en esta ficha.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Modo thinking: la plantilla usada es `qwen3_vl_nothink`, por lo que el ajuste se hizo sin modo de razonamiento explícito (etiquetas think desactivadas).

## Casos de uso

- Investigación en seguridad multimodal: sirve como línea base para medir la tasa de respuestas inseguras de un VLM de 2B ante el benchmark VLGuard y comparar contra la época 2 del mismo run.
- Filtrado de contenido en pipelines de moderación: el modelo puede clasificar o rechazar imágenes y peticiones potencialmente dañinas, aprovechando su ajuste específico sobre datos de seguridad.
- Evaluación de robustez de VLMs: al ser un checkpoint intermedio con semilla y hashes fijados, permite reproducir experimentos de degradación de capacidades tras SFT de seguridad.
- Prototipado de asistentes visuales de bajo coste: con 2.127 millones de parámetros y licencia Apache 2.0, se puede desplegar en una sola GPU para demos de captioning y VQA.
- Generación de descripciones de imágenes en entornos con requisitos de seguridad: por ejemplo, preetiquetado de contenido en plataformas donde se requiere filtrar material sensible antes de la publicación.
- Docencia y experimentación con LoRA sobre VLMs: el repositorio documenta la receta completa (LLaMA-Factory, hiperparámetros, fusión con PEFT), lo que lo convierte en un ejemplo práctico para cursos de ajuste fino multimodal.
- Comparación de checkpoints en estudios de alineación: al existir la época 2 publicada por el mismo autor, se puede estudiar el efecto del número de épocas sobre la seguridad y la fluidez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,3 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 2,5-3 GB de pesos; en 4 bits, alrededor de 1,5-2 GB, más overhead.
- GPU recomendadas: NVIDIA A40 o RTX A6000 (las usadas en el entrenamiento y la fusión), A100/H100 para mayor throughput, y RTX 4090/3090 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 (RTX 3060 Ti/4060 Ti en adelante) y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` + `AutoProcessor`), vLLM (`LLM(model=...)`), y en general cualquier runtime compatible con el modelo base (llama.cpp/Ollama/TGI no se documentan explícitamente para esta variante).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wsp_sft_vlguard_qwen3vl-2b_lr5e-5_epoch1_2026-12-02 | 2.127 M | no disponible | SFT de seguridad sobre VLGuard (época 1) | Apache 2.0 | Hugging Face, 12 descargas |
| Adeely93/wsp_sft_vlguard_qwen3vl-2b_lr5e-5_epoch2 | 2.127 M (heredado) | no disponible | Mismo run, época 2 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | 2.127 M | no disponible en esta ficha | Modelo base multimodal instruction-tuned | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (época 1 de 3): no representa el resultado final del entrenamiento y puede mostrar un equilibrio subóptimo entre seguridad y capacidades generales.
- Riesgo de sobreajuste al conjunto VLGuard: al entrenar sobre el 100 % de los datos SFT de VLGuard durante varias épocas, puede degradar capacidades generales del modelo base (fenómeno de olvido catastrófico parcial), aunque la torre visual quedó congelada.
- Riesgo de alucinación: inherente a los VLM de 2B parámetros; las descripciones de imágenes pueden contener detalles inexistentes.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del corpus VLGuard.
- Idiomas: no se especifican; el comportamiento multilingüe no está garantizado más allá de lo que ofrezca Qwen3-VL-2B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base y de VLGuard para usos derivados.
- Reproducibilidad: el autor documenta hashes y semilla, pero no se han publicado métricas de evaluación, por lo que no se puede verificar empíricamente la mejora en seguridad.
- No usar en producción sin evaluación propia: es un artefacto de investigación con 12 descargas y sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adeely93/wsp_sft_vlguard_qwen3vl-2b_lr5e-5_epoch1_2026-12-02
- Checkpoint de época 2 del mismo run: https://huggingface.co/Adeely93/wsp_sft_vlguard_qwen3vl-2b_lr5e-5_epoch2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de código de entrenamiento (WSP-MLLM-Safety, commit 4f2763c): no se proporciona URL directa en la información disponible
- Dataset VLGuard: no se proporciona URL directa en la información disponible
