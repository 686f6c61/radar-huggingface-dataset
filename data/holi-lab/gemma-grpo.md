# holi-lab/gemma-grpo

## Resumen

Gemma-3-4B GRPO (Image Persuasiveness) es un adaptador LoRA desarrollado por holi-lab sobre el modelo vision-lenguaje google/gemma-3-4b-it. El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, para una tarea muy concreta: juzgar si una imagen transmite de forma persuasiva un mensaje dado, típicamente mensajes de servicio público o etiqueta ciudadana como "no aparques la bicicleta de forma desordenada en espacios públicos".

El modelo opera en dos turnos: primero genera un razonamiento libre sobre la imagen y el mensaje, y después emite una respuesta final binaria Yes/No. Esta estructura de razonamiento previo a la decisión lo hace útil para auditar creatividades publicitarias o campañas institucionales, aunque su alcance es deliberadamente estrecho.

Es relevante por dos motivos: demuestra la aplicación de GRPO con recompensas verificables sobre un modelo multimodal pequeño (4B) que cabe en GPU de consumo, y publica el adaptador (unos 119 MB) de forma separada del modelo base, lo que abarata el almacenamiento y la distribución. La licencia es la Gemma Terms of Use y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Gemma 3 (Gemma3ForConditionalGeneration) |
| Parametros totales | no disponible (adaptador LoRA de ~119 MB; el modelo base google/gemma-3-4b-it tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el entrenamiento usa prompts de hasta 512 tokens y completions de hasta 256 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | ingles |
| Licencia | Gemma Terms of Use (derivado de Gemma) |
| Formato de pesos | safetensors (adapter_model.safetensors), librería PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 4B instruct, un modelo vision-lenguaje con torre de visión, proyector multimodal y un decoder transformer. El entrenamiento congela la torre de visión y el proyector, y entrena únicamente capas lineales del modelo de lenguaje mediante LoRA: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con rango 32, alpha 64 y dropout 0.01.

El algoritmo es GRPO estilo TRL con pérdida bnpo, clipping epsilon de 0.2 y coeficiente KL beta de 0.01, con modelo de referencia fijo (sin sincronización). Las recompensas son dos: accuracy_reward con peso 1.0 (acierto del Yes/No respecto a la etiqueta) y format_reward con peso 0.25 (cumplimiento del formato esperado). Hiperparámetros destacados: learning rate 5e-6 con schedule coseno y 3% de warmup, AdamW, max grad norm 1.0, 2 generaciones por prompt, muestreo con temperatura 1.2 y top-k 50, batch de 4 por dispositivo con 4 pasos de acumulación, precisión bf16, DeepSpeed ZeRO-2 y semilla 42. El checkpoint publicado corresponde al paso 708 (aproximadamente 1 época) de un run programado para 3 épocas (2.124 pasos). El razonamiento no está supervisado directamente: solo se optimiza el acierto de la respuesta final y el formato.

## Capacidades

- Razonamiento multimodal guiado: analiza una imagen y un mensaje textual, y produce un razonamiento libre antes de decidir.
- Clasificación binaria persuasiva: emite Yes o No sobre si la imagen transmite persuasivamente el mensaje.
- Puntuación calibrada: permite comparar los logits del primer token del segundo turno (Yes = id 10784, No = id 3771) para obtener una probabilidad en lugar de una etiqueta dura.
- Conversación multi-turno sobre una misma imagen, con el razonamiento como contexto del turno final.
- Capacidades heredadas del modelo base Gemma 3 4B instruct (comprensión de imagen y texto, conversación), aunque el adaptador está especializado en la tarea descrita.
- No soporta tool calling ni function calling de forma específica.
- No está diseñado para razonamiento multi-paso de agentes más allá del esquema de dos turnos.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Auditoría de creatividades publicitarias: dado un anuncio gráfico y el claim de campaña, el modelo evalúa si la imagen transmite el mensaje de forma convincente, con razonamiento previo que ayuda al revisor humano a entender el veredicto.
- Validación de campañas de servicio público: permite filtrar carteles de seguridad vial, civismo o medio ambiente antes de su publicación, comparando el mensaje institucional con el contenido visual.
- Control de calidad en pipelines de generación de imágenes: integrado como filtro automático tras un generador de imágenes, descarta propuestas que no comuniquen el mensaje previsto y conserva las que sí.
- Investigación en alineación y RLHF/RLVR: sirve como caso de estudio reproducible de GRPO con recompensas verificables sobre un modelo multimodal pequeño, útil para experimentar con pesos de recompensa y estabilidad del entrenamiento.
- Etiquetado asistido de datasets de persuasión visual: genera un primer veredicto y un razonamiento que un anotador humano puede revisar, reduciendo el coste de anotación en conjuntos grandes.
- Evaluación de accesibilidad comunicativa: comprobar si una imagen acompañada de un texto alternativo transmite el mensaje previsto, útil en revisiones de contenido editorial o educativo.
- Prototipado rápido en local: al ser un adaptador de 119 MB sobre un modelo de 4B, se puede desplegar en una estación de trabajo con GPU de consumo para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B en bf16 requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA añade un coste marginal (unos 119 MB de pesos más estados de activación).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM en bf16; con cuantización de 8 bits o 4 bits del modelo base cabría en GPUs de 8 GB, aunque la cuantización del adaptador no está documentada.
- Opciones de despliegue: transformers con PEFT (procedimiento documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp para el modelo base cuantizado (el adaptador LoRA requeriría conversión y no está documentada su compatibilidad con GGUF).
- Latencia y throughput estimados: no disponibles. El muestreo de entrenamiento usó temperatura 1.2 y top-k 50, pero la inferencia recomendada es greedy (do_sample=False), lo que reduce la varianza de la salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| holi-lab/gemma-grpo | 4B (base) + LoRA | no disponible | Persuasión visual (Yes/No + razonamiento) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible | Vision-lenguaje general | Gemma Terms of Use | Hugging Face |
| holi-lab/gemma-reasoning-sft | 4B (base) + LoRA | no disponible | Razonamiento multimodal (SFT) | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La persuasión es subjetiva: las etiquetas reflejan el juicio de los anotadores y pueden no transferirse a otras culturas, dominios o tipos de mensaje. La mayoría de los mensajes de entrenamiento son breves y de servicio público o etiqueta.
- El razonamiento no está supervisado directamente; puede sonar plausible pero ser incorrecto, o describir elementos que no aparecen en la imagen.
- Solo inglés: no soporta otros idiomas y hereda los sesgos y limitaciones de Gemma 3.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones de Google, incluida la obligación de cumplir la política de uso aceptable y de redistribuir la licencia con los derivados.
- El adaptador está gated: requiere aceptar la licencia de Gemma en el Hub y estar autenticado para descargarlo.
- Checkpoint intermedio: el adaptador publicado corresponde al paso 708 de un run de 2.124 pasos, por lo que no es el resultado final del entrenamiento programado.
- Riesgo de alucinación visual: al no supervisarse el razonamiento, el modelo puede afirmar la presencia de objetos o textos que no están en la imagen.
- No apto para decisiones de alto impacto sin revisión humana: la clasificación binaria sobre persuasión no debe usarse como único criterio en contextos regulatorios o de seguridad.
- Sin datos publicados de benchmarks ni de latencia/throughput, lo que dificulta estimar su rendimiento en producción antes de una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holi-lab/gemma-grpo
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo complementario (SFT en razonamiento): https://huggingface.co/holi-lab/gemma-reasoning-sft
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
