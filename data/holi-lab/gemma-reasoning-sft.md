# holi-lab/gemma-reasoning-sft

## Resumen

Gemma-3-4B Reasoning SFT es un adaptador LoRA desarrollado por holi-lab sobre el modelo vision-language google/gemma-3-4b-it. Su cometido es muy concreto: evaluar si una imagen transmite de forma persuasiva un mensaje dado, por ejemplo un aviso de servicio público como "comprueba que la cocina está apagada tras cocinar". El adaptador genera primero un razonamiento breve en lenguaje natural y, en un segundo turno, emite una respuesta final Yes/No.

El modelo se entrenó mediante supervised fine-tuning (SFT) sobre conversaciones anotadas con razonamiento, y el autor lo plantea también como punto de partida para un entrenamiento posterior con RL (GRPO). El adaptador pesa unos 119 MB (adapter_model.safetensors) y el repositorio ocupa 0,2 GB, ya que no incluye los pesos completos del modelo base.

Es relevante para equipos que necesiten un clasificador multimodal especializado y ligero, con razonamiento explícito, sobre un modelo base de 4 mil millones de parámetros que cabe en GPU de consumo. Al ser un adaptador PEFT, requiere descargar y aceptar la licencia del modelo base Gemma 3 para poder utilizarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Gemma 3 (Gemma3ForConditionalGeneration) |
| Parametros totales | no disponible (adaptador de ~119 MB; el modelo base google/gemma-3-4b-it tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma Terms of Use (derivado de Gemma) |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre las capas lineales del modelo de lenguaje de Gemma 3 (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). La torre de visión y el proyector multimodal permanecen congelados. La configuración LoRA usa rango 32, alpha 64 y dropout 0,01. La pérdida es entropía cruzada sobre ambos turnos del asistente (razonamiento y respuesta Yes/No, incluido el token de fin de turno), enmascarando los tokens de usuario, imagen y padding.

El conjunto de entrenamiento consta de 5.740 pares imagen-mensaje que cubren 309 mensajes distintos, con etiquetas equilibradas (2.849 Yes / 2.891 No). Cada ejemplo incluye una anotación de razonamiento que cita elementos visuales concretos. El entrenamiento usó AdamW con learning rate 1e-4, schedule coseno con 3% de warmup, batch efectivo de 32 (8 por dispositivo × 4 de acumulación), precisión mixta bf16 con TF32 y DeepSpeed ZeRO-3 en una sola GPU, con semilla 42. El checkpoint publicado corresponde a la época 6 (paso 1.080) de una ejecución programada para 10 épocas (1.790 pasos), con el schedule coseno aún sin decaer del todo (LR ≈ 3,6e-5). Versiones de framework: PEFT 0.15.2 y Transformers 4.51.3.

## Capacidades

- Razonamiento multimodal guiado: genera un razonamiento en texto libre sobre una imagen y un mensaje antes de emitir una decisión.
- Clasificación binaria Yes/No sobre la persuasividad de una imagen respecto a un mensaje.
- Puntuación calibrada: permite comparar los logits del primer token del segundo turno (Yes = id 10784, No = id 3771).
- Conversación multi-turno sobre una misma imagen (dos turnos en el formato de entrenamiento).
- Comprensión imagen-texto heredada del modelo base Gemma 3 4B (vision-language).
- Punto de partida para RL posterior con GRPO, según indica el autor.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación de carteles de servicio público: dado un aviso como "abróchate el cinturón" y una imagen de campaña, el modelo razona si la imagen comunica el mensaje y devuelve Yes/No, útil para validar creatividades antes de publicarlas.
- Control de calidad de material de concienciación: revisar lotes de imágenes de campañas de seguridad o etiqueta ciudadana y filtrar las que no transmiten el mensaje previsto.
- Investigación en persuasión visual: generar razonamientos etiquetados que sirvan como corpus para estudiar qué elementos visuales contribuyen a la persuasividad.
- Filtrado previo en pipelines de generación de imágenes: descartar automáticamente imágenes generadas que no comunican el mensaje solicitado antes de una revisión humana.
- Punto de partida para RL: usar el adaptador como inicialización para entrenamiento con GRPO en tareas de razonamiento visual, tal como propone el autor.
- Prototipado rápido en GPU de consumo: al ser un adaptador de ~119 MB sobre un base de 4B, permite montar un prototipo de clasificador multimodal con razonamiento en una sola GPU.
- Análisis de accesibilidad de infografías: comprobar si una infografía transmite el mensaje sanitario o de seguridad que pretende comunicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un base de 4B en bf16, cabe en GPUs de consumo con suficiente memoria (el adaptador añade solo ~119 MB).
- GPU recomendadas: no especificadas en la informacion proporcionada; el entrenamiento se realizó con DeepSpeed ZeRO-3 en una sola GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base (4B) y que el adaptador es ligero; no se detalla una GPU concreta.
- Opciones de despliegue: carga mediante transformers con PEFT (PeftModel.from_pretrained) y AutoProcessor, según el ejemplo de la model card; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| holi-lab/gemma-reasoning-sft | adaptador LoRA sobre base 4B | no disponible | Persuasividad imagen-mensaje con razonamiento | Gemma Terms of Use | Hugging Face (gated por el base) |
| google/gemma-3-4b-it (base) | 4B | no disponible en la informacion | Vision-language general | Gemma Terms of Use | Hugging Face |
| Alternativas especializadas en persuasividad visual | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La persuasividad es subjetiva: las etiquetas reflejan el juicio de los anotadores y pueden no transferirse a otras culturas, dominios o tipos de mensaje. La mayoría de los mensajes de entrenamiento son avisos cortos de servicio público o etiqueta.
- Riesgo de alucinación: el razonamiento generado puede describir detalles visuales que no están en la imagen, y no se garantiza que sea la causa real de la respuesta final.
- Solo inglés: hereda las limitaciones y sesgos de Gemma 3.
- Restricciones de licencia: al ser un derivado de Gemma, está sujeto a los Gemma Terms of Use; el adaptador está gated y requiere aceptar la licencia del modelo base en el Hub.
- Checkpoint no final: es la época 6 de un entrenamiento previsto para 10 épocas, con el schedule coseno sin completar.
- Capacidades limitadas al formato de dos turnos descrito; no se documentan tool calling ni uso como agente.
- Sin datos publicados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holi-lab/gemma-reasoning-sft
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
