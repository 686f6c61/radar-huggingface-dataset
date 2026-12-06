# Lin023/tln-qwen3-finetuned

## Resumen

`Lin023/tln-qwen3-finetuned` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen3-0.6B`, un transformer causal de 0,6 mil millones de parámetros desarrollado por Alibaba Qwen. Lo publica el usuario Lin023 como parte del proyecto Unified-AI-Project (repositorio `catcatAI/Unified-AI-Project`), y su propósito declarado es servir como ajuste fino conversacional estándar para el asistente denominado Angela AI. No es un modelo completo, sino un delta de pesos de 18,4 MB que debe combinarse con el modelo base para su uso.

El detalle técnico más relevante de esta ficha es su naturaleza explícitamente no stateful: la model card verifica que el adaptador contiene 224 claves LoRA y cero claves de memoria, por lo que no puede mantener estado entre turnos de conversación. El autor lo distingue de forma deliberada de otro repositorio suyo, `Lin023/angela-qwen-rmt`, que sí implementa un mecanismo de estado interno (RMT). Es, por tanto, un ajuste fino convencional de bajo rango, no una arquitectura nueva ni un modelo con memoria recurrente.

Su relevancia práctica es limitada pero clara: sirve como ejemplo reproducible de un pipeline de fine-tuning LoRA sobre Qwen3-0.6B, con procedencia verificada (script de entrenamiento público y coincidencia temporal entre el commit del script y el commit inicial del repositorio, 39 segundos de diferencia). Para desarrolladores interesados en adaptar modelos pequeños a dominios concretos con recursos mínimos, es un caso de estudio útil; como modelo de producción, sus 73 descargas y su ausencia de benchmarks publicados lo sitúan en una fase experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen3-0.6B) con adaptador LoRA de PEFT |
| Parámetros totales | 0,6 mil millones en el modelo base; el adaptador LoRA ocupa 18,4 MB en safetensors |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); se carga junto a los pesos del modelo base Qwen3-0.6B |

Parámetros del adaptador LoRA, según `adapter_config.json`:

| Campo | Valor |
|---|---|
| peft_type | LORA |
| r / lora_alpha | 16 / 32 |
| lora_dropout | 0,05 |
| target_modules | q_proj, v_proj, o_proj, k_proj |
| task_type | CAUSAL_LM |
| base_model_name_or_path | Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only con atención completa estándar. El ajuste fino emplea LoRA con rango 16, alpha 32 y dropout 0,05, inyectado en las cuatro proyecciones de atención (q_proj, k_proj, v_proj, o_proj). No se modifican las capas MLP ni se añaden módulos de memoria: la verificación del autor confirma 224 claves LoRA y 0 claves de memoria (`mem`, `mem_write`, `mem_readout`), lo que descarta cualquier capacidad de arrastrar estado entre turnos.

La procedencia está documentada: el adaptador se generó con el script `scripts/finetune_qwen.py` del repositorio Unified-AI-Project, con los mismos hiperparámetros que figuran en el `adapter_config.json` publicado. El commit del script (61d155cb1, 2026-11-25 17:24:16 +08:00) precede en 39 segundos al commit inicial del repositorio en Hugging Face. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en el marco del asistente Angela AI, heredando las capacidades lingüísticas del modelo base Qwen3-0.6B.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 0,6 mil millones de parámetros del modelo base.
- Generación de código y matemáticas elementales, en la medida en que el modelo base las soporte; no hay evaluación específica publicada para este adaptador.
- Sin soporte de tool calling ni function calling documentado en la información disponible.
- Sin capacidades de agente ni razonamiento multi-paso documentadas.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento extendido documentadas.
- Multilingüismo: no disponible; no se declaran idiomas en la model card.
- Sin memoria entre turnos: el adaptador no puede recordar información de interacciones previas por sí mismo.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el adaptador, combinado con Qwen3-0.6B, permite desplegar un chatbot de dominio específico en hardware modesto, útil para validar flujos de conversación antes de escalar a modelos mayores.
- Estudio de pipelines de fine-tuning LoRA: sirve como referencia reproducible de un entrenamiento con r=16 y alpha=32 sobre las proyecciones de atención, útil para docencia o para comparar configuraciones de PEFT.
- Experimentación con el ecosistema PEFT y Transformers: la carga estándar con `PeftModel.from_pretrained` permite integrarlo en cuadernos y scripts de investigación sin envoltorios personalizados.
- Ajuste de tono o estilo en un asistente de marca: al ser un fine-tune sobre un modelo base pequeño, es adecuado para experimentar con personalización de registro conversacional en entornos controlados.
- Generación de texto de bajo coste en entornos con recursos limitados: al requerir únicamente los pesos de Qwen3-0.6B más 18,4 MB de adaptador, puede ejecutarse en CPU o en GPU de gama de entrada para tareas de generación no crítica.
- Base para comparaciones con el modelo stateful del mismo autor: permite contrastar empíricamente el comportamiento de un LoRA convencional frente al repositorio `angela-qwen-rmt` con memoria interna, en tareas de conversación multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 0,6 mil millones de parámetros en fp16 se sitúa en torno a 1,2-1,5 GB de pesos, más el coste de activaciones y caché KV, que depende de la longitud de contexto (no especificada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para cuantizaciones de 4 bits, cabe en GPUs de 2-3 GB.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales, e incluso en CPU para inferencia lenta.
- Opciones de despliegue: Transformers con PEFT (receta oficial de la model card), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM o TGI si se fusionan los pesos y se sirven como modelo completo.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lin023/tln-qwen3-finetuned | 0,6 B (base) + LoRA | no disponible | Apache 2.0 | safetensors (PEFT) | Adaptador sin memoria; 73 descargas; sin benchmarks |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF (comunidad) | Modelo base sin ajuste; referencia de partida |
| Lin023/angela-qwen-rmt | 0,6 B (base) + módulos de memoria | no disponible | no disponible | safetensors | Variante stateful del mismo autor; sí conserva estado entre turnos |
| Adaptadores LoRA comunitarios sobre Qwen3-0.6B | 0,6 B (base) + LoRA | variable | variable | safetensors (PEFT) | Ecosistema amplio; calidad y datos de entrenamiento variables |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar Qwen3-0.6B por separado; el repositorio solo contiene el adaptador.
- No conserva estado entre turnos: la verificación del autor confirma 0 claves de memoria, por lo que no debe esperarse comportamiento de recall conversacional.
- Tamaño reducido: con 0,6 mil millones de parámetros, la calidad en razonamiento complejo, matemáticas avanzadas y código de producción es inherentemente limitada frente a modelos de mayor escala.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base ni de comportamiento en tareas concretas.
- Riesgo de alucinación: presente como en cualquier modelo generativo de este tamaño, agravado por la ausencia de evaluaciones de fidelidad.
- Sesgos: no documentados; el adaptador hereda los sesgos del modelo base y del dataset de ajuste, que no se describe.
- Idiomas: no declarados; no hay garantía de calidad multilingüe más allá de la del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B y de los datos de entrenamiento, no detallados.
- Madurez: 73 descargas y 0 likes en el momento de la consulta; proyecto experimental sin garantías de mantenimiento.
- La fecha de actualización del hub no indica una versión nueva del modelo, según aclara el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lin023/tln-qwen3-finetuned
- Modelo stateful del mismo autor: https://huggingface.co/Lin023/angela-qwen-rmt
- Model card del modelo stateful: https://huggingface.co/Lin023/angela-qwen-rmt/blob/main/README.md
- Repositorio GitHub del proyecto: https://github.com/catcatAI/Unified-AI-Project
- Script de fine-tuning: https://github.com/catcatAI/Unified-AI-Project/blob/main/scripts/finetune_qwen.py
- Comparación de ambos repositorios HF: https://github.com/catcatAI/Unified-AI-Project/blob/main/docs/03-technical-architecture/HF_MODEL_RELEASES.md
- Registro de subidas: https://github.com/catcatAI/Unified-AI-Project/blob/main/docs/06-project-management/UPLOAD_REGISTRY_2026-11-29.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
